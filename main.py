"""Lock the Character, Lock the Look — make.fun entry.

Writes one reusable AI video formula (original character KIKO) for a
short animated story to /output/entry.txt. Deterministic, no network,
no secrets, no file-mode changes.
"""

import os

FORMULA = (
    "KIKO 10: round face, copper bob, star clip, teal overalls, amber boots, "
    "freckles, head:body 1:3.\n"
    "1. REF SHEET: front/side/3-4, happy/sad/determined, walk/jump/sit; note "
    "face/hair/outfit/palette/proportions (#0E7C7B, #E8A33D, #F2C9A0); freeze "
    "as one block, reuse verbatim.\n"
    '2. SHOT: "[KIKO block] + action + camera(shot,angle,lens) + '
    "light(time,key,mood) + style(2D flat) + NEG(extra limbs, outfit change, "
    'face drift)"; 1 action/shot, 3-6s.\n'
    "3. CONTINUITY: seed 42, same ref image/shot; LoRA 0.6-0.8 if supported; "
    "lock wardrobe/props/background; change only action+expression; match cut "
    "on motion, 6f overlap, eyeline match.\n"
    "4. SOUND: voice girl, bright, 220Hz, 140wpm, TTS ID+seed; lines <=12 "
    "words, 0.4s pause; lip-sync phoneme/mouth per line; ambience -24dB, "
    "music -18dB, SFX on cue.\n"
    "5. QC: upscale 2x, 24-30fps, deflicker, reseed drift; export 1080p "
    "H.264 CRF18, AAC 192k.\n"
    "6. FIX: face drifts, re-add ref; voice shifts, re-clone; flicker, lower "
    "denoise; jump cut, 0.5s B-roll; pops, 10ms fades."
)


def main() -> None:
    os.umask(0o022)  # outputs must be world-readable for the grader
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    print(f"wrote /output/entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
