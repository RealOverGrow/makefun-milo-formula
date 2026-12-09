#!/usr/bin/env python3
"""Milo Animation Formula entry program.

Writes the scene-locked formula to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR or /output), asserting the house gate:
UTF-8 text, 1 to 1000 characters, not only whitespace.
Standard library only; no network, no secrets.
"""
import os

FORMULA = """MILO — SCENE-LOCKED FORMULA. Prompt template: "[LOCK] + [BEAT] + [LIGHT] + [CAMERA]". LOCK (identical every shot): Milo, small orange tabby kitten, amber eyes, white chest patch, cream belly, big ears, red collar with brass bell; round paper lantern, warm gold glow, wooden handle. LIGHT: lantern rim-light, rain backlit gold, teal night. CAMERA: slow dolly or pan, 16:9, 24fps, shallow depth of field. TOOLS: Midjourney v6.1 (seed 42, ar 16:9, stylize 250) for keyframes; Runway Gen-4 (5s, motion 5) for motion; Topaz Video AI 4K; DaVinci Resolve, one LUT: teal shadows, gold highlights. SOUND (one bed, never swapped): rain loop + lantern hum + solo piano, 60bpm, minor key, -18dB. BEATS: 1 wet cobblestones, lantern dark; 2 paw touch, flicker; 3 lantern lights, rain turns gold; 4 Milo carries it home, puddles glowing; 5 window, Milo asleep, lantern burning. RULE: same seed, same LOCK, same LUT, same sound bed — if the stripes, collar or lantern change between shots, re-render that shot."""


def main():
    text = FORMULA.strip()
    # House gate, asserted in the entry program itself:
    # UTF-8 text of 1 to 1000 characters, not only whitespace.
    assert 1 <= len(text) <= 1000, f"gate failed: length {len(text)} outside 1-1000"
    assert text.strip(), "gate failed: text is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
