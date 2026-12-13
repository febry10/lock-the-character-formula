# Lock the Character, Lock the Look

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/febry10/lock-the-character-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/febry10/lock-the-character-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the make.fun bounty **[Lock the Character, Lock the Look](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)**.

## What it does

`main.py` writes one reusable AI video formula for a short animated story to
`/output/entry.txt` (995 characters). The formula follows an original
character — **KIKO**, 10, round face, copper bob with a star clip, teal
overalls, amber boots, freckles — and covers, in six numbered steps:

1. **Reference sheet** — poses, expressions, face/hair/outfit/palette/proportions,
   frozen as one prompt block reused verbatim in every shot.
2. **Shot template** — slots for character block, action, camera, lighting,
   style, and a negative prompt; one action per 3–6 s shot.
3. **Continuity rules** — fixed seed, same reference image, LoRA range,
   locked wardrobe/props/background, match cuts, eyeline.
4. **Sound** — voice profile (pitch, pace, TTS ID + seed), dialogue timing,
   lip-sync check, ambience/music/SFX levels cued to the action.
5. **Quality control** — 2x upscale, 24→30 fps interpolation, deflicker,
   drift re-seed, 1080p H.264 / AAC export settings.
6. **Troubleshooting checklist** — one-line fix for each common failure
   (face drift, voice shift, flicker, jump cut, audio pops).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, no network, no secrets. Requires Python 3 only.

## License

MIT — see [LICENSE](LICENSE).
