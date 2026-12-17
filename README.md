# ae-reels-ui-motion — Claude skill

A [Claude](https://claude.com) skill that turns a rendered app/UI motion video into a finished vertical (1080×1920) Reels/TikTok promo in **Adobe After Effects** through an After Effects MCP server:

- **Voice-over & SFX** with ElevenLabs, on a free/low-credit budget (one take per line, short SFX, credit reporting)
- **Captions synced to the VO** using per-word timestamps, with a word-by-word blur-rise + dim→white "karaoke" text animation
- **Background music** mixed for phone speakers (measured, not guessed)
- **App Store CTA outro** (motion-out, opening frame returns, badge + final VO)
- **Phone previews** and final render — only after the user confirms
- **Post copy** for a WhatsApp group broadcast and an Instagram Reels caption

## Install

Copy the folder into your Claude skills directory:

```bash
git clone https://github.com/ewnxxiv/ae-reels-ui-motion.git ~/.claude/skills/ae-reels-ui-motion
```

## Requirements

- After Effects with an AE MCP server connected to Claude
- ElevenLabs connector (voice + sound effects)
- macOS (helper scripts use AVFoundation via `swift`, plus `afconvert`/`afinfo`/`sips`)

## Contents

| File | Purpose |
|---|---|
| `SKILL.md` | The workflow, rules and pitfalls |
| `references/caption-motion.md` | Caption animator recipe and timing example |
| `scripts/frame_grab.swift` | Grab an exact frame from a video as PNG |
| `scripts/trim_audio.swift` | Trim the first N seconds of any audio/video to .m4a |
| `scripts/wav_rms.py` | Measure RMS/peak of WAV sections (handles WAVE_FORMAT_EXTENSIBLE) |

## License

MIT
