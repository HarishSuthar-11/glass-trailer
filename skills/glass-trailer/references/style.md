# The style

It comes from studying the best educational tech channels frame by frame (LevelUp Labs / Aish Reganti on YouTube is a fine one to watch) and then many review rounds. Learn the principles. Do not copy anyone's scenes, characters or logo.

## Why it looks expensive

| Element | Rule |
|---|---|
| Background | A mesh gradient: 3-4 tones of ONE colour family plus a nearly black corner. Always drifting, very slowly. The same mood in every scene. Never flat, never a texture. |
| Type | One family (Inter is included). Big words weight 750, tracking -5 %, 150-250 px. A small line in weight 500 above or below. Contrast of size, not of fonts. |
| Big words | Letters light up from left to right, a warm colour turning white, about 0.045 s apart. They do not slide or bounce. |
| Small words | Word by word: fade, blur to sharp, rise about 20 px, 0.3 s. |
| Glass | Rounded card, 1.5 px light edge, 10-25 % white, soft deep shadow, one diagonal light sweep after it lands. |
| Dark card | For lists, documents, interfaces: nearly black, thin glowing edge in the brand colour. |
| Lines | Thin, glowing, they draw themselves, a small light travels along them. They connect cause and effect. |
| Camera | One scene = one world. The camera moves between ideas and pulls back at the end. Real motion blur from the real speed. |
| Tilt | Windows arrive tilted in 3D and settle at a slight angle that keeps moving a little. |
| Faces | Full frame, normal size, a slow 3 % push, a soft dark gradient at the bottom for captions. |
| Cuts | Straight cuts between face and graphic. A short bloom of light at the start of a graphic. No wipes, no zoom transitions on faces. |

## Colours

`trailer.json > palette`: `dark` (nearly black, tinted), `deep`, `mid`, `warm`, `light`, plus `letter` (what big letters light up from: a contrasting warm or bright tone) and `key` (key words in captions).

- Start from the client's brand: website, logo, thumbnail, or the colours in the room behind them. `mid` is close to the brand colour, `warm` and `light` are its brighter neighbours, `deep` its dark neighbour.
- Stay inside about 40 degrees of hue. A second hue that creeps in is the first thing people notice as wrong ("too bright", "not our colour").
- White text must be easy to read on `mid`. On `light` areas move the text or the gradient (`mesh(L,1)` mirrors it, `mesh(L,2)` turns it over).
- Green and red only for right and wrong.

Examples: teal `#04121a #0d4a5c #0f8a94 #28c3b2 #a4f0dc`, violet `#0c0618 #35177a #6a35d9 #9b6bff #d9c6ff`, blue `#030b1f #123a9c #1f5ae0 #3f8cff #a9d2ff`, forest `#06120c #14512f #1f8a4c #49c274 #c4f2cf`.

### Ready-made: orange

The warm orange look. Use it exactly as written when the user asks for "the orange palette" or "orange"; replace the whole palette line in `trailer.json`:

```
"palette": {"dark": "#150705", "deep": "#8f3412", "mid": "#d9541c", "warm": "#ff8a3c", "light": "#ffa561", "letter": "#ffb23c", "key": "#ff9350"},
```

Main text white `#ffffff`, text on light pills dark brown `#3a1608`. No blue, teal or purple anywhere.

**The teal in `examples/trailer.json` is only an example.** When the user gives colours, those replace it before anything is rendered, and stay fixed for the whole trailer.

## Captions

Bottom centre, one line, 3-7 words, whole words appearing as they are said, only the 1-2 key words bold and coloured. Capital letter only where a sentence starts. No captions on a graphic that already shows the words. Never a letter-by-letter typewriter, never a cursor.

## Sound

- Music sits under the voice and rises in the gaps. Pick a track with a clear pulse and a lift, and put the lift on your best moment.
- One strong device: the music stops about 0.3 s before the punchline and returns after it (`"hush"`).
- Every visible event gets a small sound: letters, a card landing, a light sweep, a key word, a line drawing, a result. Soft, many, never louder than the voice.

## Music and sound design, the full method
Rejected on the way: 60 effects of 15 kinds (messy, loud), 14 barely audible ones (nothing there), 40 effects from 6 repeated sounds (whoosh spam). Measured in the reference for this style: about 8 distinct sounds a minute, nearly all different, 13-20 dB under the voice, most graphics silent.
1. **Every effect sounds like the thing on screen.** Highlight = marker, pen, pencil or paper, a different one each time. Ring or bar filling = a rising loading tone. Chat bubble = a very light pop. Text lines appearing = a soft flutter. A drawn line = a soft harp or glass tone in the key of the music, not airy noise. A list getting longer = paper sliding faster. A card = card slide and snap. No mouse clicks. Key words get a low note, the title a glassy shimmer, the punchline a riser, silence and one impact. About 30 in a minute, start on the exact frame, nothing over shots of a person talking unless something appears.
2. **At most one or two whooshes in the whole trailer.** No ticking for numbers or captions. Change the length or pitch a little each time a sound returns.
3. **Tonal sounds in the key of the music,** about 3-8 dB under the voice with the bass included (7-14 was too soft to notice). Check them above 200 Hz too: a hit that is only deep bass disappears on small speakers.
4. **Music 16-18 dB under the voice while someone talks, and steady.** Dip once per sentence, slowly. Never word by word: that pumps and sounds unclear.
5. **One continuous track** with a clear build, a drop under the most personal line, a full return, a dead stop before the punchline and one last chord that is no louder than the music before it. Do not stitch a track from many pieces.
6. **Driving, intense, clean:** fast repeating strings, dark piano or solo violin. Old orchestra recordings sounded unclear.
7. **Generating the track** (for example ElevenLabs Music) lets you ask for the exact seconds: name the tempo, key, instruments, when to build, drop, stop and end, and "leave the middle register open for a speaking voice". Then shift the whole track so its accents land on the picture, and join only on the beat.
8. Nothing at all plays under a one-word punchline.
9. Offer 2-3 different tracks on the same picture and let the person choose.

## Learning from a reference

1. Get the clip (ask for the file, or download it if the person has the right to).
2. Make sheets: 4 frames per second for the overview, then every single frame of the 5 moments you like most.
3. Write down for each: what enters first, from where, how long, what moves while it rests, colours, sizes as % of the frame, what the sound does.
4. Watch the openings of 5-6 more videos from the same maker. What repeats is the style. What appears once is an idea.
5. Rebuild the principle with this project's own content and colours. Never their scene.
