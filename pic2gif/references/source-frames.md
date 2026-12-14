# Making, saving and checking the stills

Every displayed pose must exist as a source image. Use the user's artwork when it is provided; otherwise use the available image-generation capability and any skill that goes with it. Do not draw replacement artwork in code.

## Pilot first

Make a representative pilot before the full sequence. For a loop, the pilot covers one complete cycle including the return path. Expand only once the pilot holds together.

## Generating a consistent sequence

1. Establish an anchor image and inspect it before going further.
2. For each next frame, use the previously accepted frame as the reference for progression and the anchor as the reference for identity, where the generator supports reference inputs.
3. Match framing and scale from frame to frame.
4. When only part of the picture moves, ask for an edit limited to that region instead of regenerating the whole scene.
5. For the closing frames of a loop, also reference the first accepted frame as the upcoming target.

References guide the generator; they do not guarantee that fixed areas stay unchanged, so check them.

## Saving and bookkeeping

Save each returned image to its planned path before making the next call, then inspect it. Record the prompt actually used, the reference roles, the attempt number and whether the image was accepted.

If saving or parsing the tool result fails, recover the image that was already generated. Do not generate a new one just to get another save path.

Keep rejected candidates in a separate place. In the cost record, distinguish generation failures, quality revisions and save retries.

## Checking each new frame

Compare each new image with its planned state and with its neighbors as a three-frame window. Look at position, scale, timing, event order and any coupled properties. For loops, include the two windows across the join; see [loop-planning.md](loop-planning.md).

- When movement is measurable, compare actual positions and the displacement per exposure with the plan. A prompt that says "same height" is not a measurement.
- Judge drift in fixed areas separately from the intended changes.
- Do not use a single whole-image difference score as a verdict on naturalness.

## Fixing a failure

Fix the earliest failing frame or interval, using one of:

- regenerate the source image
- add a real pose that was missing
- simplify the action within what the user asked for
- change the timing, with a recorded reason

These do not fix a failure: raising the nominal frame rate, repeating pictures, changing a threshold, or writing the expected value where an observation belongs.

Keep revisions targeted and bounded. If a pilot still fails after them, keep a diagnostic preview and explain the specific limitation instead of expanding the sequence.

## Measurements and fixed regions

Declare these in the plan, before generation; the fields are specified in [review-workflow.md](review-workflow.md).

- Choose constraints from the intended behavior, not from the kind of subject.
- Units and reference space must match what will actually be measured. The tool does not infer physical coordinates.
- Some properties are discrete or cyclic. Do not put a continuous speed limit on a discrete event, and unwrap angles before treating them as linear values.
- A fixed region must really be fixed. Leave out areas with intended lighting changes, moving texture, effects or camera motion.
- Do not widen a tolerance to turn a failure green. If the plan legitimately changes, record the change and create a new review.
