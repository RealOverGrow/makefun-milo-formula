# Scene-Locked: The Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/RealOverGrow/makefun-milo-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/RealOverGrow/makefun-milo-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun bounty **Scene-Locked: The Milo Animation Formula** — a formula a studio could hand to a model so AI animation video of Milo the Orange Cat and the Rain Lantern holds character, sound and visual quality steady scene after scene.

## The formula (994 characters)

> MILO — SCENE-LOCKED FORMULA. Prompt template: "[LOCK] + [BEAT] + [LIGHT] + [CAMERA]". LOCK (identical every shot): Milo, small orange tabby kitten, amber eyes, white chest patch, cream belly, big ears, red collar with brass bell; round paper lantern, warm gold glow, wooden handle. LIGHT: lantern rim-light, rain backlit gold, teal night. CAMERA: slow dolly or pan, 16:9, 24fps, shallow depth of field. TOOLS: Midjourney v6.1 (seed 42, ar 16:9, stylize 250) for keyframes; Runway Gen-4 (5s, motion 5) for motion; Topaz Video AI 4K; DaVinci Resolve, one LUT: teal shadows, gold highlights. SOUND (one bed, never swapped): rain loop + lantern hum + solo piano, 60bpm, minor key, -18dB. BEATS: 1 wet cobblestones, lantern dark; 2 paw touch, flicker; 3 lantern lights, rain turns gold; 4 Milo carries it home, puddles glowing; 5 window, Milo asleep, lantern burning. RULE: same seed, same LOCK, same LUT, same sound bed — if the stripes, collar or lantern change between shots, re-render that shot.

## How it works

1. **LOCK first.** Every shot opens with the same verbatim design block — Milo's coat, eyes, chest patch, ears, collar and bell, plus the lantern's shape and glow. Nothing is paraphrased, so nothing drifts between shots.
2. **One template.** Each scene prompt is built as `[LOCK] + [BEAT] + [LIGHT] + [CAMERA]` — the same four slots every time, so a stranger can generate any beat without asking a question.
3. **Fixed tool chain with exact settings.** Midjourney v6.1 keyframes at seed 42, Runway Gen-4 motion at 5 seconds and motion 5, Topaz 4K upscale, one DaVinci Resolve LUT (teal shadows, gold highlights) across all clips.
4. **One sound bed, never swapped.** Rain loop, lantern hum and solo piano at 60bpm in a minor key, mixed at −18dB, run unchanged from the first rainy street to the lantern's glow.
5. **Five beats, one arc.** Wet cobblestones with a dark lantern → paw touch and first flicker → lantern lights and rain turns gold → Milo carries it home through glowing puddles → window, Milo asleep, lantern burning.
6. **A closing rule, not a hope.** Same seed, same LOCK, same LUT, same sound bed; any frame where the stripes, collar or lantern change gets re-rendered.

## Why this formula

The 1000-character cap forces density, so every word does work: concrete descriptors a model can repeat (not adjectives it can reinterpret), real tool names with exact parameters (not "use an image generator"), and a beat list that stays on the story from the first rainy street to the lantern's glow. The lock is written to be pasted, the workflow to be followed, and the check to be run — that is what makes it production-ready rather than a clever sketch.

## Running it

```sh
python3 main.py
```

Writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and asserts the house gate: UTF-8 text, 1–1000 characters, not only whitespace. Standard library only; no network, no secrets.
