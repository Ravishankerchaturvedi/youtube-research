# Real examples

These files are raw stdout from the CLI, saved on 2026-12-12. Each command used
the default redaction mode, which masks contact-shaped values if a public
description contains them. The sources are public, non-client video pages.

| Source | Command | Exit code | File |
| --- | --- | ---: | --- |
| Blender Foundation, Big Buck Bunny | `youtube-research video https://www.youtube.com/watch?v=aqz-KE-bpKQ --no-transcript` | 0 | `blender-foundation.json` |
| YouTube's first public upload | `youtube-research video https://www.youtube.com/watch?v=jNQXAC9IVRw --no-transcript` | 0 | `public-video.json` |
| Rick Astley official video | `youtube-research video https://www.youtube.com/watch?v=dQw4w9WgXcQ --no-transcript` | 0 | `public-music.json` |

The commands were run against the public video pages and used no API key. The
saved JSON keeps the source URL beside every metadata value.
