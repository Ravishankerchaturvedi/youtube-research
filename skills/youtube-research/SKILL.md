---
name: youtube-research
description: Research public YouTube videos and channels with cited metadata and transcript segments. Use when an agent needs logged-out video research and source URLs for every value.
version: 0.1.0
author: Ravi Shanker Chaturvedi
license: MIT
platforms: [linux, macos, windows]
tags: [youtube, research, transcripts, citations, provenance]
---

# youtube-research

Install this skill with:

```bash
hermes skills install https://raw.githubusercontent.com/Ravishankerchaturvedi/youtube-research/main/skills/youtube-research/SKILL.md
```

Use `youtube-research video <url>` for one public video or
`youtube-research channel <url> --limit 5` for a bounded channel sample. Read
each returned `value` with its `source_url`; transcript segments are cited to
the video page. The default redacts contact-shaped text. Use public pages only:
do not log in, guess private data, use an API key, or bypass a CAPTCHA.
