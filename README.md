# Milo Animation Formula — Flood Delivery (Entry 2)

![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)
![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/shincanx/milo-animation-formula-e2/rank.svg)
![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/shincanx/milo-animation-formula-e2/reward.svg)

Entry for the [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) bounty on [make.fun](https://make.fun).

## The formula

`main.py` prints a 984-character studio-ready formula for AI animation video of Milo the Orange Cat and the Rain Lantern, following a new arc: **Flood Delivery**. Milo carries the one lit lantern through a flooded street to grandmother's window — from the first rainy street to the lantern's glow.

The formula locks, word-for-word in every scene prompt:

- **Character lock** — Milo, ginger tabby cat, amber eyes, white chest patch, green scarf, same size and shape, 3/4 view.
- **Sound lock** — steady rain −18dB, lantern hum 220Hz, music-box theme in C major, splashes synced to Milo's steps, no voices.
- **Visual lock** — the lantern is the only warm light in every scene; cold blue rain everywhere else.

Plus a concrete pipeline: seed 42 fixed, Kling 2.1, 24fps, 5s per scene, CFG 7, motion 5, image-to-video from one Milo reference, Topaz 2x upscale, teal-orange LUT, DaVinci mix at LUFS −14.

## Run

```sh
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

Deterministic: two runs produce byte-identical output.
