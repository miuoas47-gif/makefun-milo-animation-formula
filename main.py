#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula (a dense, scene-locked animation prompt workflow for
"Milo the Orange Cat and the Rain Lantern") to entry.txt in the output
directory. Deterministic: the same bytes on every run.
"""

import os

ENTRY_TEXT = (
    "TEMPLATE: [SHOT] Milo the orange cat \u2014 ginger tabby, round face, "
    "green eyes, cream belly, red scarf \u2014 [ACTION], rainy lantern-lit "
    "street, [CAMERA], [LIGHT], [SOUND]. LOCK: paste this cat line verbatim "
    "every prompt; never reword. LOOK: warm amber lantern glow vs cool blue "
    "rain, 24fps, 16:9. SOUND (all scenes): rain, lantern hum 60Hz, piano, "
    "no dialogue; Milo purrs/meows only.\n"
    "SCENES: 1) Milo shelters under an awning, rain, wide. 2) Milo spots "
    "the lantern glowing in a puddle, close-up. 3) Milo pads to the "
    "lantern, low tracking, rain easing. 4) Milo touches the lantern; glow "
    "blooms, warm light floods street, push-in. 5) Milo curls beside the "
    "lantern, glow steady, high wide, rain to drizzle.\n"
    "WORKFLOW: 1) Write 5 prompts from the template. 2) Stills: Midjourney "
    "--ar 16:9 --style raw, seed 42. 3) Animate: Runway Gen-4, 5s/clip, "
    "camera locked. 4) Topaz 4K upscale. 5) DaVinci: cut on action, grade "
    "amber/blue, rain+hum -18dB, piano -24dB. 6) QC: freeze-frame cat each "
    "cut; re-render drift."
)


def main():
    # Gate check: the entry must be 1..1000 UTF-8 chars, not only whitespace.
    if not 1 <= len(ENTRY_TEXT) <= 1000 or not ENTRY_TEXT.strip():
        raise SystemExit("entry text outside the 1..1000 char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
