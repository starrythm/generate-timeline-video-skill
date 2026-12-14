# Example: bouncing ball

A complete pic2gif project, from plan to published GIF.

![A red ball bouncing in place on a loop](final.gif)

Eight stills, 100 ms each, 256×256, looping, 7 KB.

The stills are simple shapes drawn by `make_frames.py`, so the example stays small, reproducible and exactly measurable. In real use they would come from an image generator or an artist; everything after that point is the same.

## What each file shows

| File | Role |
| --- | --- |
| `gif.json` | The manifest and plan: cycle description, per-frame states, one measurement, two fixed regions, a size budget |
| `images/` | The eight source stills |
| `final.gif` | The published result |
| `review-record.json` | The checks, notes and measured values recorded during review |
| `make_frames.py` | Draws the stills from the planned positions |
| `measure.py` | Measures the ball centre in the decoded frames |

## How the loop closes

The ball falls for four frames, touches the ground squashed for one, and rises for three. The rise is the return path. Frame 7 sits just below the top, still moving up slowly, and frame 0 is the top, so the step across the join is the same small step as frame 0 to frame 1. No frame is duplicated.

The plan measures the ball's centre height in every frame with a tolerance of 0.01 of the canvas height and a speed limit. It sets no acceleration limit, because the bounce is a deliberate instant reversal.

## Run it

From the repository root:

```text
python pic2gif/scripts/still_gif.py plan-check examples/bouncing-ball/gif.json
python pic2gif/scripts/still_gif.py render examples/bouncing-ball/gif.json --output examples/bouncing-ball/preview.gif
python pic2gif/scripts/still_gif.py inspect examples/bouncing-ball/gif.json --output examples/bouncing-ball/preview.gif --review-dir examples/bouncing-ball/review-001
```

Open `review-001/index.html`, watch the GIF, and fill `review-001/review.json`. `python examples/bouncing-ball/measure.py examples/bouncing-ball/review-001` prints the measured values. Then:

```text
python pic2gif/scripts/still_gif.py review-status examples/bouncing-ball/review-001
python pic2gif/scripts/still_gif.py publish examples/bouncing-ball/review-001 --output examples/bouncing-ball/delivery/final.gif
```

## About the recorded review

A review directory stores absolute paths and file hashes, so it only verifies on the machine that created it and is not checked in. `review-record.json` keeps the part a reviewer writes.

That review was done by an AI agent, not a person. It opened the review page in a headless browser, captured the playing GIF 24 times over three and a half cycles, and read the captures alongside the frame windows. The notes say so. `tests/test_example.py` rebuilds the project from scratch and confirms the recorded values still pass.
