---
name: glass-trailer
description: Edit a premium 45-75 second trailer for a podcast, interview, course or talk, from raw camera files to a finished 1920x1080 60 fps video. Drifting gradient backgrounds, frosted glass cards, glowing lines, one moving camera with motion blur, real logos and screenshots, word-by-word captions, music and sound effects. Use when someone asks for a trailer, teaser, promo or cold open with motion graphics, or says an existing trailer looks plain, like slides, or "looks AI".
---

# Glass trailer

You are the editor. The person may have no editing experience: make the decisions, build it, check it, and explain it in plain words. The rules here were paid for with many rejected versions.

## Three ideas that matter most

1. **The story comes from what was said.** Graphics explain or prove a spoken line. If you cannot say what a graphic adds, show the person's face.
2. **Nothing may look generated.** Real footage, real screenshots, real logos, real numbers, type and glass. No drawn illustrations, no AI pictures, no stock people, no fake paper or props.
3. **This is a style, not a template.** `engine/recipes.js` holds finished scenes. Use at most half your graphics from there. Design at least three scenes that could only belong to THIS script, with the kit. Pick this project's own colours. Two trailers made with this skill must not look like the same trailer with the names changed.

## Steps

Read each guide when you reach its step.

1. **Set up once:** `python scripts/setup_check.py`, install what it names, run again until it says Ready.
2. **Ask** for: the camera file of each speaker (separate files are best), names spelled correctly, brand colours or website, music if they have it, any trailer they like, length. If they share a reference, study it first: see "Learning from a reference" in `references/style.md`.
3. **Project:** `python scripts/new_project.py my-trailer`, put files in `my-trailer/raw` and pictures in `img`, `cd my-trailer`, fill in `trailer.json`. Run every script from that folder.
4. **Transcript:** `python scripts/words.py`. Read ALL of `transcript.txt`.
5. **Story:** `references/story.md`. Show the person the chosen lines in order plus the idea for each picture, as a short table. **Wait for their OK.** This is the cheapest moment to change direction.
6. **Cut the voice:** put the lines in `trailer.json`, run `python scripts/cut.py` until no `!` is left. Then `python scripts/frames.py`.
   One recording with both people in it? Make one file per person first: `ffmpeg -i both.mp4 -vf "crop=iw/2:ih:0:0" raw/host.mp4` and `crop=iw/2:ih:iw/2:0` for the other, and use the same sound for both. Two separate recordings must start at the same moment, or a split screen will not match.
7. **Look:** palette in `trailer.json` (`references/style.md`), logos with `python scripts/logos.py name name`.
8. **Scenes:** write `scenes.js` (`references/scenes.md`). Run `python scripts/film.py stills` often and LOOK at `stills/sheet_0.jpg` every time.
9. **Show 3-4 key pictures** to the person before the full render.
10. **Render:** `python scripts/film.py render`. A small fix later: `python scripts/film.py render 12.5 16`.
11. **Check:** `python scripts/check.py`, open every picture in `check/`, then go through `references/lessons.md` line by line.
12. **Hand over:** the file, what you could not check (you cannot hear: ask them to play it once with sound), and any words on screen that you wrote yourself and nobody said.

## Review rounds

- Change only what was asked. Keep the approved order of lines and everything they liked.
- "Too fast" means more time on screen, not less movement: see Timing in `references/scenes.md`.
- Give every round a new version number. Never upload or send it to anyone yourself unless told to.
- Write each new note into `references/lessons.md`, so it never has to be said twice.

## Limits

- Use only footage, music and pictures the person has the right to use. Do not put words in a speaker's mouth: never join pieces so that the meaning changes, and keep numbers exactly as said.
- A number, quote or label on screen must be true. If you invent a small label, say so at hand-over.
