---
name: youtube-research
description: Research public YouTube videos and channels, returning metadata and transcript segments with source citations. Use for logged-out research when every value must retain its YouTube source URL.
---

# youtube-research

Run `youtube-research video <url>` for one public video or `youtube-research channel <url> --limit 5` for a bounded channel sample. Read each returned `value` together with its `source_url`; transcript fields are cited to the video URL. The default redacts contact-shaped text for sharing. Public pages only, no API key, no login, and no CAPTCHA bypass.
