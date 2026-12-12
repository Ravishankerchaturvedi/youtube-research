# youtube-research

[![tests](https://github.com/Ravishankerchaturvedi/youtube-research/actions/workflows/tests.yml/badge.svg)](https://github.com/Ravishankerchaturvedi/youtube-research/actions/workflows/tests.yml)
![python](https://img.shields.io/badge/python-3.10%2B-blue)
![license](https://img.shields.io/badge/license-MIT-green)
![dependencies](https://img.shields.io/badge/dependencies-yt--dlp%20%2B%20transcript--api-brightgreen)

**Research public YouTube videos and channels with a citation attached to every returned value.**

Part #02 of the Influence Engine parts series (Watch step).

## Problem

Video research is easy to copy and hard to trust: a title, count, or transcript
line without its source URL is difficult for a person or an AI agent to verify.
`youtube-research` reads public YouTube pages, returns metadata and transcript
segments, and places `source_url` beside every value. It uses no YouTube API key.

## Install

```bash
pip install git+https://github.com/Ravishankerchaturvedi/youtube-research
```

Hermes Agent skill:

```bash
hermes skills install https://raw.githubusercontent.com/Ravishankerchaturvedi/youtube-research/main/skills/youtube-research/SKILL.md
```

## Quickstart

```bash
youtube-research video https://www.youtube.com/watch?v=aqz-KE-bpKQ --no-transcript

youtube-research video not-a-public-video
```

The second command is the documented bad-input check and returns status 2.

Real output from 2026-12-12 (trimmed to show the citation shape):

```json
{
  "kind": "video",
  "input": "https://www.youtube.com/watch?v=aqz-KE-bpKQ",
  "metadata": {
    "id": {"value": "aqz-KE-bpKQ", "source_url": "https://www.youtube.com/watch?v=aqz-KE-bpKQ", "field": "id"},
    "title": {"value": "Big Buck Bunny 60fps 4K - Official Blender Foundation Short Film", "source_url": "https://www.youtube.com/watch?v=aqz-KE-bpKQ", "field": "title"},
    "channel": {"value": "Blender", "source_url": "https://www.youtube.com/watch?v=aqz-KE-bpKQ", "field": "channel"}
  },
  "transcript": []
}
```

For captions, omit `--no-transcript`. For a channel, use
`youtube-research channel <url> --limit 5`.

## How it works

- `yt-dlp` reads the public video or channel page without downloading media.
- `youtube-transcript-api` reads the video's public captions when requested.
- Metadata fields and transcript text/timing are represented as `{value,
  source_url, field}` objects.
- Channel research is bounded by `--limit`; contact-shaped text is redacted by
  default so saved research is safer to share.
- Injected loaders make the Python API testable offline; live calls need no API
  key and do not log in.

## Use it with AI agents

The JSON is designed for an agent to quote a value and cite its adjacent
`source_url`. Exit codes: `0` means research completed and JSON was printed.
The invalid-input path returns status `2`; both statuses were observed from real runs on 2026-12-12:

- `0`: research completed and JSON was printed.
- `2`: the target could not be researched or arguments were invalid. A public
  channel handle that returned HTTP 404 produced `2` in the live check.

```python
from youtube_research import research_video

report = research_video("https://www.youtube.com/watch?v=aqz-KE-bpKQ")
title = report["metadata"]["title"]
print(title["value"], title["source_url"])
```

## Limits

This is a public-page reader, not a media downloader or a guarantee that a
transcript exists. Captions can be disabled, unavailable, translated, or
changed by the publisher. YouTube may rate-limit or change its page format;
there is no login, CAPTCHA bypass, proxy rotation, or private-data access.
Channel research is intentionally bounded. Respect the publisher's terms and
robots or access policies when deploying it.

## About

Built by Ravi Shanker Chaturvedi at RAD Media, Mumbai. youtube-research comes from the public video and channel research we run before building watch-step AI workflows; we build AI systems for growing businesses. Questions, bugs or a custom build: open an issue.
