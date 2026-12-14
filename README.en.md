# pic2gif

[中文](README.md)

An agent skill that assembles ordered still images into a GIF with an explicit duration for each frame. Every image is one displayed frame. Nothing is interpolated, flowed or blended.

![A ball bouncing on a loop](examples/bouncing-ball/final.gif)

This GIF comes from [examples/bouncing-ball](examples/bouncing-ball): eight stills, 100 ms each, seamless loop, 7 KB.

> This repository began as a skill that interpolated keyframes into MP4, which is why it is still named `generate-timeline-video-skill`. That workflow is no longer developed and lives in [legacy/](legacy).

## What it does

- **Plan**: before any image is made, write down the full cycle, each frame's state and its duration.
- **Encode**: build the GIF with FFmpeg at exact per-frame timing and verify the result.
- **Review**: generate a local review page for real-speed playback and frame-by-frame comparison.
- **Publish**: only a GIF with a recorded passing review can be published as the final file.

GIF encoding does not smooth out sparse motion. A missing pose has to be drawn or generated; repeating pictures or raising the frame rate does not create movement.

## Install

Requires Python 3.10+ and FFmpeg, with no third-party Python packages. Generating artwork also needs an agent with image generation; you can supply finished images instead.

Copy the `pic2gif` folder into your agent's skills directory:

| Agent | Directory |
| --- | --- |
| Claude Code | `~/.claude/skills/`, or `.claude/skills/` inside a project |
| Codex | `~/.codex/skills/` |

Then ask for what you want, for example:

```text
Use pic2gif to make a looping GIF of a kitten waving.
```

## Manual use

The skill's script also runs on its own:

```text
python pic2gif/scripts/still_gif.py init my-gif --frames 12
# Fill in the plan, frame states, durations and prompts in my-gif/gif.json
python pic2gif/scripts/still_gif.py plan-check my-gif/gif.json --allow-missing
# Put the images in my-gif/images/
python pic2gif/scripts/still_gif.py validate my-gif/gif.json
python pic2gif/scripts/still_gif.py render my-gif/gif.json --output my-gif/preview.gif
python pic2gif/scripts/still_gif.py inspect my-gif/gif.json --output my-gif/preview.gif --review-dir my-gif/review-001
# Open my-gif/review-001/index.html and record what you see in review.json
python pic2gif/scripts/still_gif.py review-status my-gif/review-001
python pic2gif/scripts/still_gif.py publish my-gif/review-001 --output my-gif/delivery/final.gif
```

`render` only shows that the file is technically correct. Any change to the images, the timeline or the output needs a new `inspect`, and the earlier review no longer applies.

## Limits

- GIF has at most 256 colors and no audio.
- Transparent output is not supported: images are scaled to fit, padded with white, and transparency is flattened onto white.
- Each frame duration must be a multiple of 10 ms and at least 20 ms. Players handle very short delays inconsistently.
- Automatic checks cover dimensions, per-frame timing, frame count, loop mode and pixel differences in declared fixed regions. Whether the motion looks natural has to be judged by watching it.

## Documentation

- [Skill instructions](pic2gif/SKILL.md)
- [Planning and checking a seamless loop](pic2gif/references/loop-planning.md)
- [Making, saving and checking the stills](pic2gif/references/source-frames.md)
- [`gif.json` format and encoding options](pic2gif/references/gif-schema.md)
- [Plan fields, measurements and review records](pic2gif/references/review-workflow.md)

## Development

```text
python -m unittest discover -s tests -v
ruff check .
```

The full suite needs FFmpeg and FFprobe on PATH. CI runs the same tests on Python 3.10 and 3.13, including an end-to-end run of the example and the regression tests for `legacy/`.

## License

[MIT](LICENSE)
