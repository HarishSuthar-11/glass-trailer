# Making scenes

`scenes.js` is a list of `shot(start, scene)`. A scene is `(L, s) => { build once; return t => { place everything for time t } }`. Never use timers, CSS animations or randomness: each frame must be drawable alone.

## How to invent a graphic

Ask three questions about the spoken line:

1. **What changes in this sentence?** (more, less, flips, breaks, replaces, spreads, repeats, hides) That verb is the animation.
2. **What real thing is it about?** (an app, a page, a price, a chat, a map, a list, a logo, a person) That thing is the object, shown as a glass or dark card, a screenshot or a logo.
3. **Which word is the punch?** The change happens on that word, `w('bite', n)`.

| Someone says | Do not | Do |
|---|---|---|
| "we lost half our users in a week" | a sad stock photo | a row of glass user tiles, half fall out of frame on "half" |
| "it answers before you finish typing" | the words on a card | a search field typing, the answer card lands before the sentence ends |
| "every model gives you a different answer" | four logos in a row | one question pill, lines to real logos, each opens a card with a different result |
| "I read the contract, page nine" | a paper illustration | the real page, camera dives to the clause, highlighter follows the voice |
| "that decision cost us two years" | "2 YEARS" in big type | a timeline line that draws, the camera travels it, one glowing gap |

If the answer to question 2 is "nothing real", stay on the face.

## The kit (`engine/kit.js`)

| Call | Does |
|---|---|
| `mesh(L,v)`, `bloom(L)` | background, light at the start. `m(t)`, `b(t-s.a)` |
| `world(L)`, `cam(W,K,t,push,s.a)` | a space larger than the screen and a camera. `K=[[0,x,y,zoom],[time,x,y,zoom,duration],...]`, x,y = what is in the centre |
| `word(P,text,css,{to:C.accent})` | big word. In the update: `x(t, start, seconds per letter)` |
| `small(P,text,css)` | small line, word by word |
| `box(P,x,y,w,h,'gl' or 'dk',html)`, `pill(P,x,y,size,icon,text)` | cards |
| `pop(e, t-start, {y,s,d,r})` | arrival with weight. `r` = extra transform such as `perspective(2200px) rotateY(8deg)` |
| `rise(e, t-start)` | soft arrival of anything |
| `wire(P, svgPath, {dash:1})` | glowing line: `x(progress, lightPosition)` |
| `win(P,x,y,w,h,'img/page.png',imgWidth,scale,offX,offY)`, `hl(win._in,x,y,w,h,time)` | real screenshot in a window, highlighter in image pixels (`{light:1}` on white pages) |
| `logo('openai',64)`, `icon(svgInner,64)`, `chk(60)`, `crs(60)`, `lines(...)` | small parts |
| `speaker('bite',{z,x,y,f})` | face shot, `f` adds something on top |
| `sf('sound',time,gain)` | hit boom whoosh zoom pop pops swipe scan line tap tick count lt glint land alert cut key tiles flips riser |
| `out out3 io3 bk mix cl` | easing (`out3((t-a)/0.4)` runs 0 to 1 in 0.4 s from time a) |

Colours: `C.dark C.deep C.mid C.warm C.light C.accent`, `SOFT` (nearly white), `INK` (text on pills), `rgba(C.warm,.5)`.

## Recipes (`engine/recipes.js`) - at most half of your graphics

`R.orbitWords` real logos or photos circling a word that can change · `R.splitIntro` two people with name tags · `R.docPush` screenshot, camera, highlighter · `R.bigStat` percentage ring · `R.gridFlip` a floor of tiles that all change · `R.journey` a line through several ideas · `R.twoCards` two results · `R.sidePills` bubbles beside a face · `R.wordBehind` a word behind the speaker · `R.endCard`. The options are in the comment above each one. Read them as worked examples of the kit, then make your own.

`wordBehind` needs cut-out pictures of the speaker: transparent PNGs, 1920x1080, in `cut/<speaker>/` with the same numbers as in `frames/<speaker>/`. Make them with any good video background remover (for example Robust Video Matting). Check headphones, hair and hands: if the edge is dirty, skip this scene.

## Timing

- After the last piece of a graphic has landed, it stays at least 1.2 s, and any graphic lasts at least 2 s in total. With several things to read: 3 s or more.
- Find that time by starting the graphic on the words before the punch and by a longer `gap` after the line. Not by speeding up the entrance.
- Entrances 0.45-0.75 s. Pieces 0.05-0.2 s apart. Camera moves 0.75-0.9 s.
- Something always moves a little: slow push, drift, a light on the line.
- Faces 1.2-4 s. About half of the trailer is faces. Not every line needs a graphic.

## Before the full render

`python scripts/film.py stills` and look at each scene at 4 %, 30 %, 60 % and 97 %. All four must look different. Then look for: text over the edge, text on a bright area, cards covering a mouth, a second colour family, empty scenes, half-heads in round photos.
