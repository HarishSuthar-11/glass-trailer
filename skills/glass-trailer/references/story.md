# Choosing the story

A trailer sells a question, it does not summarise. 45-75 seconds, 8-12 spoken pieces.

## Shape that works

1. **Cold open, 0-5 s.** The most surprising, funniest or boldest line of the whole recording. No hello, no channel name, no "welcome".
2. **Both people, by 5-9 s.** A reaction from the other person, with names on screen.
3. **Proof, 9-40 s.** Two or three concrete stories: a number, a named company, something that went wrong. One idea leads to the next.
4. **The turn.** A line that makes it personal: "and that means you".
5. **Cliffhanger.** A question, then a one-word answer or no answer.
6. **End card, about 3 s.** The big question of the episode and the names.

## Picking lines

- Read the whole transcript and mark 25-30 candidates, then keep the 8-12 that need no explanation.
- Good: numbers, names, contradictions, admissions, short jokes, a strong verb. Bad: "I think what's really interesting is", definitions, thank-yous, anything that starts with "so as I said".
- The host's short questions and laughs are gold. They give the cut rhythm.
- Aim for 2-6 seconds a line. Remove the middle of a long sentence only if the meaning stays exactly the same.
- Put the speakers in turns: rarely more than two pieces in a row from one person.

## Cutting (`trailer.json`)

`ranges` are seconds in that speaker's own file: `"ranges": [[137.10, 137.74], [138.47, 142.42]]` keeps two parts of one line. `join` is the silence between the parts, `gap` the silence after the bite.

- Cut only in quiet spots. `cut.py` measures each edge, warns, and suggests a better time. A transcript time is not a cut point: the sound of a word starts before and ends after it.
- Keep the first consonant and the last breath of a word. Remove stutters, "um" and restarts.
- Gaps: 0.1-0.15 s for a quick exchange, 0.3-0.5 s after a joke, 0.6-1.0 s when a graphic needs reading time.
- No empty beat before someone starts to speak on a new shot: cut to them as they begin.
- If a face stays on screen after its line, check what the mouth does. Nobody may be seen talking without sound.
- `"both": true` on a bite also saves the other camera, for a split screen.

## The table to show before building

| # | Time | Who | Line | Picture |
|---|---|---|---|---|

"Picture" is either "face" or one sentence saying what moves and what it proves.
