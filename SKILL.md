---
name: ae-reels-ui-motion
description: Turn a rendered app/UI motion video into a finished vertical Reels/TikTok promo in After Effects via the AE MCP — ElevenLabs voice-over and SFX on a free/low-credit budget, captions synced word-by-word to the VO, background music mixed for phone speakers, an App Store CTA outro, phone previews, final render, and WhatsApp/Instagram post captions. Use when the user wants to add VO, SFX, captions, music or an outro to a UI/app screen recording or render in After Effects, or asks for "reels", "promo video", "caption ikut VO", "tambah voice over", "outro download app".
---

# AE Reels from a UI motion render

Build a vertical (1080×1920) promo around an existing UI-motion render: VO + SFX + synced captions + BGM + CTA outro, then preview, render and write the post copy.

## 0. Ground rules (the user cares about these)

- **Never render without explicit confirmation.** No `ae_render_frame`, no render queue, no preview frames until the user says so ("render", "kirim preview"). Verify with data instead: `comp.sample`, `layer.bounds`, `property.get`. The user previews in AE.
- **Protect credits.** ElevenLabs free tier: always `generations_count: 1`, short SFX (`duration_seconds` 0.5), one take per line. If the tool says generations are busy, stop generating for that turn. Report credits spent and remaining after each generation.
- **Batch AE work.** One `batch.run` per logical step; read/verify ops ride in the same batch. Avoid trial-and-error loops: check property paths first with `property.list`.
- **Ask, don't guess, when a wrong guess costs credits** (e.g. "which word is mispronounced?" before regenerating).
- **No real secrets on screen**: QR codes / claim codes in UI must be randomized.
- No copyrighted system sounds (e.g. Apple UI sounds); generate originals.
- Speak the user's language; keep the closing message short: what changed, timings, what was not verified.

## 1. Project setup

1. New project/comp `1080×1920`, fps = the render's fps (check, don't assume). Import the render as `Video render`.
2. Add a solid `BG #171717` (match the render's background — sample it from a frame) at the bottom; set comp `bgColor` the same.
3. Keep the original motion project separate; this project only consumes its render.

## 2. Voice-over (ElevenLabs)

- Write the script from the on-screen flow (each line = one UI beat). Casual, spoken wording; avoid repeating a phrase used in the previous line.
- `creative_generate_speech`, model `eleven_v4`, expression tags like `[excited]`, `[warm]`. Pick a relaxed natural voice; if the user says "kaku/stiff", switch voice and loosen wording.
- Spell acronyms phonetically in the prompt the way the user wants them read (e.g. `HSC` → `Ha Es Ce`). Confirm the spelling with the user first.
- `creative_get_flow_run_status` returns **per-word timestamps** — save them; they drive caption timing (§4).
- Download with `curl`, import, one layer per sentence (trim in/out to the words). Name layers `VO2 n - <gist>`.
- To replace a line: `layer.replace_source` + `layer.set_timing` (startTime/in/out). Mute old ones with `audioEnabled:false` and an "(off)" suffix rather than deleting.

### Making room for a longer line
If a new line is longer than its slot, **hold the UI frame** instead of cramming:
- Time-remap freeze: add a key pair with the same source value (e.g. `15.2→10.3`, `16.65→10.3`), then shift every later VO/SFX layer by the same delta (`layer.set_timing {layer:[...], shift}`), extend comp duration, work area, BG/BGM/video out points, and move the BGM end fade.
- Verify with `comp.sample` that key beats still coincide (tap SFX on the button press, chime on the success state).

## 3. SFX

- Analyse a reference reel if the user gives one (see `scripts/wav_rms.py`, and the onset method in the ae-motion skill): clicks ≈ 15 ms attack ~6 kHz; swoosh ≈ 140 ms; taps/pops 20–50 ms at 0.4–1 kHz.
- Generate short originals (`eleven_text_to_sound_v3`, 0.5 s, `prompt_influence` 0.6): crisp click, short airy swoosh, soft pop, success chime. Normalize, note the peak offset, and place each so the **peak lands on the visual hit**.
- Typical levels: tap −10 dB, swoosh −8 dB, pop −6 dB, chime 0 dB.

## 4. Captions synced to the VO

- Captions show the **keyword phrase being spoken**, timed from the word timestamps: in ≈ 0.05–0.15 s before the first word, out ≈ end of the phrase. Add short filler captions so the screen isn't empty during long sentences (tell the user they can be removed).
- When captions sit over the UI, push the video down (Position y +170) and add a slow zoom during held frames; place captions in the freed top area (y ≈ 200–300).
- Style & animator recipe: see `references/caption-motion.md` (word-by-word blur rise, gray→white "karaoke" tone, upward blur exit, big-to-normal first headline).
- Check width with `layer.bounds`; keep ≥ 80 px side margins.
- Fonts: confirm the postscript name with `font.list {familyContains}`. Warn the user if the installed font is a **demo/trial** licence before publishing.

## 5. Background music

- If a music file "won't open", check the container (`afinfo`); DASH/M4A disguised as .mp3 is common. Trim with `scripts/trim_audio.swift` (AVFoundation, no ffmpeg needed) to slightly longer than the comp.
- Phone speakers lose bass: a bass-heavy track 9 dB under the VO sounds **inaudible**. Measure: VO RMS ≈ −20 dBFS; aim for music ≈ 4–6 dB under the VO (Audio Levels ≈ −6 dB for a −16 dBFS track). Lift +3 dB after the last VO line, then fade out over ~0.5 s at the end.
- Measure rendered previews with `scripts/wav_rms.py` when the user says it's too quiet/loud.

## 6. CTA outro (App Store)

1. Motion-out of the main video (~0.5 s): Scale 100→92, Opacity 100→0, Gaussian Blur 0→45, plus a swoosh.
2. Bring back the opening frame (e.g. app icon + name) by adding the render again with time remap frozen via expression (`"0.4"`), Scale 110→100, blur 40→0, fade in.
3. Badge PNG (convert WebP with `sips -s format png`), below the app name, rise 40 px + fade + scale up slightly, with a soft pop. Start small (≈ 14–20% of a 2000 px badge ≈ 280–400 px wide) — users find big badges too loud.
4. Final VO: "Download <App> sekarang, tersedia di App Store!" timed right after the icon lands.
5. If the user resizes things by hand, remind them: editing a keyed property at one time adds a key; select **all** keys of the property, then scrub, to scale the animation uniformly.

## 7. Preview on the phone and final render

- Only after the user asks. Preview: render queue, `Resolution: Half`, output `H.264 - Match Render Settings - 5 Mbps`, then `SendUserFile` (display `render`). Final: `Best Settings`, Full, H.264 15 Mbps.
- Spot-check 2–3 frames of the output with `scripts/frame_grab.swift` (reads the rendered file; not an AE render), and measure audio if levels were an issue.
- Tell the user where the file is; keep the laptop/AE awake during long renders.

## 8. Post copy

Write a WhatsApp group message (bold with `*…*`, ✅ bullets, CTA + `[link]` placeholder) and an Instagram Reels caption (short hook, 3–6 bullets, "link di bio", 5–8 hashtags). Pull facts (voucher names, points, validity) **from the UI frames**, not from memory; mark unknown values as `[… pts]` and ask the user to verify against the live app.

## Pitfalls (learned the hard way)

- `keyframe.apply replace:true` on **Time Remap** can fail ("property hidden") and freeze the video at 0. Instead toggle `timeRemapEnabled` false→true, then `keyframe.set_batch`, then `keyframe.remove` unwanted keys. Always `comp.sample` Time Remap after.
- `comp.set_work_area` duration must be ≤ comp duration minus one frame.
- `afconvert` stereo WAV is WAVE_FORMAT_EXTENSIBLE → Python `wave` can't read it; parse chunks manually (see `wav_rms.py`).
- After reopening a project the viewer may be blank: `timeline.set_active_comp`.
- `eval.run` may be disabled; use `property.set` / `property.add` / `text.add_animator` instead.
- Text animator selector paths: `["Text","Animators",<name>,"Selectors","Range Selector 1","Offset"]`; Based On: `[... ,"Advanced","Based On"]` (3 = words); animator props: `["Text","Animators",<name>,"Properties","Fill Color"]`.
