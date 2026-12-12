"""Small, citation-first YouTube research API."""

from __future__ import annotations

import re
from typing import Any, Callable


class ResearchError(RuntimeError):
    """Raised when a public target cannot be researched."""


def _citation(value: Any, source_url: str, field: str) -> dict[str, Any]:
    return {"value": value, "source_url": source_url, "field": field}


def _redact(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    value = re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", "[email redacted]", value)
    return re.sub(r"(?<!\w)\+?\d[\d .()\-]{7,}\d(?!\w)", "[phone redacted]", value)


def _metadata(info: dict[str, Any], url: str, redact: bool) -> dict[str, Any]:
    fields = ("id", "title", "description", "channel", "channel_id", "uploader", "upload_date", "duration", "view_count", "like_count", "webpage_url")
    result: dict[str, Any] = {}
    for field in fields:
        if field in info and info[field] is not None:
            value = _redact(info[field]) if redact else info[field]
            result[field] = _citation(value, info.get("webpage_url", url), field)
    return result


def _default_metadata(url: str) -> dict[str, Any]:
    try:
        import yt_dlp
    except ImportError as exc:  # pragma: no cover - exercised by install gate
        raise ResearchError("yt-dlp is required for live research") from exc
    options = {"quiet": True, "no_warnings": True, "skip_download": True, "extract_flat": False}
    try:
        with yt_dlp.YoutubeDL(options) as client:
            return client.extract_info(url, download=False) or {}
    except Exception as exc:
        raise ResearchError(f"metadata request failed: {exc}") from exc


def _default_transcript(video_id: str) -> list[dict[str, Any]]:
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError as exc:  # pragma: no cover - exercised by install gate
        raise ResearchError("youtube-transcript-api is required for transcripts") from exc
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
    except Exception as exc:
        raise ResearchError(f"transcript unavailable: {exc}") from exc
    return [dict(item) for item in transcript]


def research_video(url: str, *, include_transcript: bool = True, redact: bool = True,
                   metadata_loader: Callable[[str], dict[str, Any]] | None = None,
                   transcript_loader: Callable[[str], list[dict[str, Any]]] | None = None) -> dict[str, Any]:
    """Return metadata and, when available, transcript segments with citations.

    ``metadata_loader`` and ``transcript_loader`` make the function easy to test
    without network access. Live calls use the public pages and need no API key.
    """
    info = (metadata_loader or _default_metadata)(url)
    video_url = info.get("webpage_url", url)
    result: dict[str, Any] = {"kind": "video", "input": url, "metadata": _metadata(info, video_url, redact), "transcript": []}
    if include_transcript:
        video_id = info.get("id")
        if not video_id:
            raise ResearchError("metadata did not contain a video id")
        segments = (transcript_loader or _default_transcript)(video_id)
        for segment in segments:
            text = _redact(segment.get("text", "")) if redact else segment.get("text", "")
            result["transcript"].append({
                "text": _citation(text, video_url, "transcript"),
                "start": _citation(segment.get("start"), video_url, "transcript_start"),
                "duration": _citation(segment.get("duration"), video_url, "transcript_duration"),
            })
    return result


def research_channel(url: str, *, limit: int = 5, redact: bool = True,
                     metadata_loader: Callable[[str], dict[str, Any]] | None = None) -> dict[str, Any]:
    """Return cited channel metadata and a bounded list of public video entries."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    loader = metadata_loader or _default_metadata
    info = loader(url)
    source = info.get("webpage_url", url)
    videos = []
    for entry in (info.get("entries") or [])[:limit]:
        if entry:
            videos.append(_metadata(entry, entry.get("webpage_url", source), redact))
    channel_fields = {key: info[key] for key in ("id", "channel", "channel_id", "uploader", "description") if key in info}
    return {"kind": "channel", "input": url, "channel": _metadata(channel_fields, source, redact), "videos": videos}
