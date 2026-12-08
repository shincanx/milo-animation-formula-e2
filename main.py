#!/usr/bin/env python3
"""Milo Animation Formula (entry 2): Flood Delivery arc.

Writes the studio-ready animation formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: same bytes on every run.
"""

import os

FORMULA = (
    "MILO FORMULA: FLOOD DELIVERY. CHARACTER LOCK (repeat word-for-word in every scene): "
    "Milo, ginger tabby cat, amber eyes, white chest patch, green scarf, same size and shape, 3/4 view. "
    "SOUND LOCK: steady rain -18dB, lantern hum 220Hz, music-box theme in C major, "
    "splashes synced to Milo's steps, no voices. "
    "VISUAL LOCK: the lantern is the only warm light in every scene; cold blue rain everywhere else. "
    "SCENES: 1 Rainy street: floodwater rising, Milo holds the lantern high, ripples catching light. "
    "2 Alley: waist-deep water, the lantern beam cuts the dark, slow tracking shot. "
    "3 Plank bridge: Milo crosses on a wobbling plank, lantern swaying, held breath. "
    "4 Window: grandmother's window glows ahead, Milo climbs and passes the lantern through. "
    "5 Glow: the window burns gold, rain softens, Milo curls up asleep. "
    "PIPELINE: seed 42 fixed; Kling 2.1, 24fps, 5s per scene, CFG 7, motion 5; "
    "image-to-video from one Milo reference; Topaz 2x upscale; teal-orange LUT; DaVinci mix at LUFS -14."
)


def main():
    # Gate: the scorer only accepts 1-1000 chars of non-blank UTF-8 text.
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars"
    assert FORMULA.strip(), "formula must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {len(FORMULA)} chars to {path}")


if __name__ == "__main__":
    main()
