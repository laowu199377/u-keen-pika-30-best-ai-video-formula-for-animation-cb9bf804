"""Best AI Video Formula for Animation: writes the formula to /output/entry.txt.

The formula packs a prompt template, workflow, tool chain, settings and the
three locks (character, sound, quality) into under 1000 characters, then
applies it scene by scene to Milo and the Rain Lantern.
"""
import os

FORMULA = (
    "FORMULA: [CHARACTER] + [ACTION] + [LIGHT] + [CAMERA]. "
    "Seed 424242, ref milo_ref.png, eye-level slow push-in, in every prompt.\n"
    "CHARACTER SHEET (verbatim each scene): Milo, small orange tabby, "
    "big green eyes, blue knitted scarf, Pixar-style 3D, soft warm light.\n"
    "WORKFLOW: 1) Lock sheet+seed+ref. 2) Write scene prompts from template. "
    "3) Generate 5s clips, 9:16, 24fps. 4) Keep best take per scene; "
    "re-gen drifted shots with same seed. 5) Stitch, grade once, master.\n"
    "TOOLS: Runway Gen-4 video, ElevenLabs voice, Suno score, CapCut edit.\n"
    "SOUND: rain loop -18dB, piano 72bpm C major, Milo voice = ElevenLabs "
    "ID milo_v1 for every meow/line; same music bed all scenes.\n"
    "MILO & THE RAIN LANTERN: S1 walk in rain, lantern unlit, rain only. "
    "S2 lantern glows gold, rain turns to sparkles, piano enters. "
    "S3 friends share light under one umbrella, meow + piano swell.\n"
    "CARRY-OVER: same seed+ref+sheet+voice ID every scene; "
    "check frame 1 against ref before accepting a take."
)


def main():
    assert 1 <= len(FORMULA) <= 1000, f"entry length {len(FORMULA)} out of gate"
    assert FORMULA.strip(), "entry must not be only whitespace"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {len(FORMULA)} chars to {out}")


if __name__ == "__main__":
    main()
