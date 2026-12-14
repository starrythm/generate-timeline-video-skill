---
name: pic2gif
description: Create and review animated GIFs from ordered still images, with explicit frame timing, motion or still intent, optional property measurements and fixed-region checks, and hash-bound acceptance before final publication. Use for 静帧生成GIF、图片序列动画、逐帧动图 and storyboard-to-GIF requests.
---

# pic2gif

Turn ordered still images into a GIF. Each still is one displayed frame with its own exposure time. Stills come from the user or from image generation; nothing is interpolated, so a pose that is not drawn is not shown, and encoding cannot make an incoherent sequence look natural.

The default result is an infinitely looping GIF whose last frame leads into the first without a visible seam. Use one-shot playback (`loop: false`) only when the user explicitly asks for it.

The work has four steps: plan, make the stills, render and review, publish. Requirements are Python 3.10+ and FFmpeg; the script is `scripts/still_gif.py` in this skill directory, written `<script>` below.

| Read | When |
| --- | --- |
| [loop-planning.md](references/loop-planning.md) | Before planning any looping GIF, and again when checking the join |
| [source-frames.md](references/source-frames.md) | Before generating, saving or repairing stills |
| [gif-schema.md](references/gif-schema.md) | When writing `gif.json` or choosing encoding options |
| [review-workflow.md](references/review-workflow.md) | When declaring measurements or fixed regions, and when filling `review.json` |

## 1. Plan before generating anything

```text
python <script> init <project> --frames N
python <script> plan-check <project>/gif.json --allow-missing
```

`init` writes a `gif.json` skeleton and reports any image paths that already exist; it never overwrites them, so inspect those before reuse.

Fill in the plan before the first image is made:

- **Size and timing.** Choose aspect ratio, duration and per-frame exposure from the request. A 512-pixel longest edge and 100 ms per frame are starting points. The frame count follows the changes, contacts, reversals and events the action needs, not a fixed budget of 8 or 12 poses.
- **Intent and source.** Set `plan.intent` to `motion` or `still`, and `plan.source_mode` to `generated` or `provided`. Give every frame a `state`; generated frames also need a `prompt`.
- **The whole cycle.** Set `loop: true` and describe in `plan.summary` how the motion gets back to its start. Budget real frames for the return path. See [loop-planning.md](references/loop-planning.md).
- **What changes and what stays.** Where a property can be measured meaningfully, declare it under `measurements`. Declare truly unchanging screen areas under `fixed_regions`. If there is a file-size limit, set `plan.max_bytes`. Choose tolerances now, from the intended behavior, before any candidate exists.

For characters, coordinate secondary features such as ears, tails, hair and clothing with the main action, allowing intentional stillness or lag. Scenes without characters use whichever properties matter: position, shape, lighting, scale, event boundaries.

`plan-check` verifies structure and numerical consistency. It cannot tell whether a prompt is visually meaningful or when the plan was written. If the plan changes later, keep the original, record the revision and its reason, and do not present analysis of finished images as a plan made in advance.

## 2. Make and check the stills

Follow [source-frames.md](references/source-frames.md). In short:

- Every displayed pose must exist as a source image. Use the user's artwork when given; otherwise use the available image-generation capability. Do not draw substitute artwork in code.
- Start with a pilot that covers one complete cycle, return path included, before scaling up.
- Save each image to its planned path and inspect it before making the next one.
- Compare each new image with its neighbors as a three-frame window, including both windows across the loop join.
- When a frame or interval fails, fix the earliest failure at its source. Repeating pictures, raising the nominal frame rate or loosening a threshold does not fix it.

## 3. Render a preview and review it

```text
python <script> validate <project>/gif.json
python <script> render <project>/gif.json --output <project>/preview.gif
python <script> inspect <project>/gif.json --output <project>/preview.gif --review-dir <project>/review-001
```

`render` produces a technically checked preview. `inspect` creates a new review directory holding the GIF, its decoded frames, automatic diagnostics, a review page and `review.json`. Any change to the plan, a source image or the output needs a fresh `inspect` into a new directory; earlier acceptance does not carry over.

Open `review-001/index.html` in a browser. If `file://` pages are not available, serve only that directory:

```text
python -m http.server 8779 --bind 127.0.0.1 --directory <project>/review-001
```

Watch the GIF at its real speed, for at least two full cycles if it loops. Look for wrong event order, unwanted pauses, palette artifacts and a visible seam at the join. Use the three-frame window to locate a fault, not as a substitute for playback: a screenshot of one frame says nothing about motion.

## 4. Record evidence, then publish

Edit `review.json`:

- Set each entry in `checks` to `pass` or `revise` with a concrete note describing what was actually seen. Leave it `pending` when the evidence is missing.
- List unresolved problems in `issues`.
- Fill each measurement's `observations` with values measured from the real frames, and say how they were measured. Never copy the expected values in.

```text
python <script> review-status <project>/review-001
python <script> publish <project>/review-001 --output <project>/delivery/final.gif
```

`review-status` exits 0 only for a passing review. `publish` copies exactly the reviewed bytes to the delivery path and refuses anything that has not passed. The tool cannot verify that a note is true, so never mark a check `pass` just to get through the gate. If visual review is not possible, deliver `preview.gif` and say plainly that it is an unaccepted preview.

## Output limits and delivery

GIF has at most 256 colors and no audio. The renderer fits each image without cropping, pads with white, and flattens transparency onto white; transparent GIFs are not supported.

Deliver the GIF with its manifest, source images and review evidence. State frame count, dimensions, duration, loop mode, byte size and any remaining limitations. Passing the technical checks and passing visual review are separate claims; report them separately.
