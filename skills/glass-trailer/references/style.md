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

## Captions

Bottom centre, one line, 3-7 words, whole words appearing as they are said, only the 1-2 key words bold and coloured. Capital letter only where a sentence starts. No captions on a graphic that already shows the words. Never a letter-by-letter typewriter, never a cursor.

## Sound

- Music sits under the voice and rises in the gaps. Pick a track with a clear pulse and a lift, and put the lift on your best moment.
- One strong device: the music stops about 0.3 s before the punchline and returns after it (`"hush"`).
- Every visible event gets a small sound: letters, a card landing, a light sweep, a key word, a line drawing, a result. Soft, many, never louder than the voice.

## Music and sound design, the full method
1. **Music is cut to the story**, not laid under it. Map the track first (loudness curve + list of its big hits), then line up its hits with the 4-6 biggest picture moments. Join sections in its own silences or under an impact.
2. **Arc:** tension with single hits at the start, a climb through the proof, almost nothing under the most personal line, the fullest section near the end, everything stops 0.3-0.4 s before the punchline, two or three final blows.
3. **Intense classical works very well** and real recordings are free: Musopen collection on archive.org (public domain), US military orchestras (public domain), Wikimedia Commons (read each licence: avoid NC, credit CC BY). Beethoven Coriolan and Egmont, Vivaldi Winter and Summer, Grieg Mountain King. Save the licence link. Automatic claims can still happen: keep the proof.
4. **Dip the orchestra under each word**, its middle range (350-5000 Hz) more than bass and treble, and let it come back up in every gap.
5. **Three sizes of impact.** Four or five heroes only (sub drop + body + crack + air, with a reversed swell before), some medium, the rest tiny. The deepest sub only on heroes, or the low end turns to mud. Booms must not be louder than the music.
6. **Small sounds are tuned** to the key of the music, move left-right with the picture, get brighter as things speed up, and share one hall reverb with the orchestra.
7. Not every movement needs a sound. Remove any that you would only notice as noise.

## Learning from a reference

1. Get the clip (ask for the file, or download it if the person has the right to).
2. Make sheets: 4 frames per second for the overview, then every single frame of the 5 moments you like most.
3. Write down for each: what enters first, from where, how long, what moves while it rests, colours, sizes as % of the frame, what the sound does.
4. Watch the openings of 5-6 more videos from the same maker. What repeats is the style. What appears once is an idea.
5. Rebuild the principle with this project's own content and colours. Never their scene.
