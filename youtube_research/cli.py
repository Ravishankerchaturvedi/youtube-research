"""Command-line interface."""

from __future__ import annotations

import argparse
import json
import sys

from .core import ResearchError, research_channel, research_video


def main() -> int:
    parser = argparse.ArgumentParser(prog="youtube-research", description="Research public YouTube videos and channels with citations.")
    sub = parser.add_subparsers(dest="kind", required=True)
    video = sub.add_parser("video", help="fetch one video's metadata and transcript")
    video.add_argument("url")
    video.add_argument("--no-transcript", action="store_true")
    video.add_argument("--keep-contacts", action="store_true", help="do not redact contact-shaped text")
    channel = sub.add_parser("channel", help="fetch channel metadata and a bounded video list")
    channel.add_argument("url")
    channel.add_argument("--limit", type=int, default=5)
    channel.add_argument("--keep-contacts", action="store_true")
    args = parser.parse_args()
    try:
        if args.kind == "video":
            result = research_video(args.url, include_transcript=not args.no_transcript, redact=not args.keep_contacts)
        else:
            result = research_channel(args.url, limit=args.limit, redact=not args.keep_contacts)
    except (ResearchError, ValueError) as exc:
        print(f"youtube-research: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
