# Glass Trailer

A skill for Claude Code that edits a 45-75 second trailer for a podcast, interview, course or talk: drifting gradients, glass cards, glowing lines, one moving camera, real logos and screenshots, captions, music and sound effects.

## Install

Open Claude Code and say:

> Install the skill from this GitHub link for me: copy the folder skills/glass-trailer into my ~/.claude/skills folder, then run its setup check.

Then add this page's link. Start a new session afterwards.

By hand: download this page with **Code > Download ZIP** and move `skills/glass-trailer` into `~/.claude/skills/` (Windows: `C:\Users\YOU\.claude\skills\`).

You need Google Chrome and your camera files. Claude helps you install the free tools (Python, ffmpeg, Node).

## The prompt

```
Use the glass-trailer skill to edit a trailer for me. Read its SKILL.md first and follow the steps.

My files: [folder with the camera files, one per speaker if possible]
What it is: [podcast episode / course / talk], about [topic]
Names, spelled correctly: [host], [guest]
My colours: [brand colours, website or logo, or "the orange palette"]
Length: [about 60 seconds]
Trailers I like: [links, or "none"]

How I want you to work:
- Read the whole transcript, then show me a table: the lines you picked in order, and one sentence for each picture saying what moves and what it proves. Wait for my OK.
- If I gave links, study them first: frame by frame for the best moments, then 5-6 more videos from the same channel. Tell me what you learned, then use the principles, not their scenes.
- Do not reuse the example scenes as they are. Design graphics that could only belong to my video, in my colours.
- No AI pictures, no drawn illustrations, no stock people. Real footage, real screenshots, real logos, big type, glass.
- About half of the trailer is just the person talking with captions. Graphics stay long enough to read.
- Show me 3-4 finished pictures before you render everything.
- Check every cut, caption and sound yourself before you give it to me, and tell me what you could not check.
```

## The orange palette

Want the warm orange look? Write "the orange palette" at **My colours**. These are the exact codes:

| Name | Code | Used for |
|---|---|---|
| dark | `#150705` | dark corners of the background |
| deep | `#8f3412` | background |
| mid | `#d9541c` | main orange, background |
| warm | `#ff8a3c` | bright orange, background and glow |
| light | `#ffa561` | soft peach, background, card edges, lines |
| letter | `#ffb23c` | big letters light up from this to white |
| key | `#ff9350` | key words in captions |

Already have the skill? Install it again from this page to get this palette, or paste the codes into Claude.

## Good to know

- Your first trailer will still need a round or two of notes. Say what you see and when: "at 0:14 it goes too fast". It saves each note in the skill, so it gets better every time.
- Bring your own music with a licence. The sound effects are made by the skill.
- Claude cannot hear. Always play the result once with sound.
