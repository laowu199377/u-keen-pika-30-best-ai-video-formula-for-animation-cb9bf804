# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/laowu199377/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/laowu199377/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Referral: golden-panda-13-3529

## What this is

A compact, repeatable formula for AI animation video: one prompt template,
one workflow, one tool chain and exact settings that hold one character, one
sound and one look across every scene. It is applied scene by scene to the
example story "Milo the Orange Cat and the Rain Lantern".

## Formula at a glance

`[CHARACTER] + [ACTION] + [LIGHT] + [CAMERA]` — seed 424242, reference
image `milo_ref.png`, eye-level slow push-in, in every prompt. One character
sheet, one voice, one style, carried scene to scene; a take is accepted only
after its first frame is checked against the reference.

## How it locks the three things

- **Character:** a character sheet pasted verbatim into every scene prompt,
  a fixed seed (424242) and a reference image (`milo_ref.png`) carried
  through every scene.
- **Sound:** one voice per character (Milo = ElevenLabs voice ID `milo_v1`),
  a stated sound design (rain loop at -18dB) and one music plan (piano,
  72bpm, C major) shared by all scenes.
- **Quality:** 9:16, 24fps, Pixar-style 3D, soft warm lighting, with motion
  kept smooth by generating 5-second clips and re-generating only drifted
  shots with the same seed.

## Run

```sh
python3 main.py
```

Writes the formula (under 1000 chars, inside the 1–1000 gate) to
`/output/entry.txt` (override with `OUTPUT_PATH`).
