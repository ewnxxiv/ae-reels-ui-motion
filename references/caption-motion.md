# Caption motion recipe (word-by-word "product promo" style)

Look: clean grotesk/neo-grotesk, medium weight, ~92 px, centered, tracking −20, white on a dark (#171717) background. Inspired by modern product-promo reels: words rise out of a blur one by one, sit dim, then light up as the voice says them, and leave upward with a blur.

## Layers
One text layer per caption phrase (`CAP n - <text>`). Secondary line (e.g. "atau") can be smaller (52 px) and gray via `text.set_style_range`.

## Three animators per layer (all Range Selector, Start 0, End 100, Based On = Words)

| Animator | Properties | Offset keys (ease) |
|---|---|---|
| **In** | Position 3D `[0,60,0]`, Opacity `0`, Blur `[18,18]` | `0 → 100` over ~0.4 s from the caption in-point (outInfluence 40, inInfluence 90) |
| **Tone** | Fill Color `[0.20,0.20,0.21]` (dim) | `0 → 100` from the first spoken word to the last (≈ VO word timestamps) |
| **Out** | Position 3D `[0,-50,0]`, Opacity `0`, Blur `[18,18]` | `-100 → 0` over ~0.25 s ending at the out-point (outInfluence 70, inInfluence 40) |

Tone = dim until spoken, then 100% white. If the user says the dim state is not dim enough, lower Fill Color to ~0.14–0.20; keep the active state pure white.

## First headline of a sequence
Add layer Scale `128 → 100` over ~0.65 s (ease, inInfluence 90) so it lands "big to normal".

## AE MCP ops
```
property.remove      ["Text","Animators","In"]               # clear old animators
text.add_animator    {name:"In", properties:{"ADBE Text Position 3D":[0,60,0],"ADBE Text Opacity":0,"ADBE Text Blur":[18,18]}, rangeStart:0, rangeEnd:100, rangeOffset:0}
text.add_animator    {name:"Tone", properties:{"ADBE Text Fill Color":[0.2,0.2,0.21]}, ...}
text.add_animator    {name:"Out", properties:{...Position [0,-50,0]...}, rangeOffset:-100}
property.set         [..., "Selectors","Range Selector 1","Advanced","Based On"] = 3
keyframe.apply       [..., "Selectors","Range Selector 1","Offset"] {replace:true, interp:"ease", keys:[...]}
```
Generate the batch JSON with a small Python script when there are several captions — it avoids typos in long op lists.

## Timing example (VO word timestamps → caption)
VO "Di HSC Member kalian bisa akses lebih mudah untuk join kelas atau booking lapangan":
| Caption | In | Tone | Out |
|---|---|---|---|
| HSC Member | 3.75 | 3.95–4.75 | 5.10 |
| Akses lebih mudah | 5.45 | 5.60–6.50 | 6.72 |
| Join kelas sekali tap | 6.75 | 6.90–7.45 | 7.72 |
| atau / Booking Lapangan | 7.62 | 7.70–8.55 | 8.72 |
