# Planning and checking a seamless loop

A looping GIF plays its last frame and then its first, forever. The repeat flag only controls repetition. Whether the join is visible depends on the frames themselves, so the loop has to be designed before the first image exists.

## Design the full cycle first

Describe the cycle in `plan.summary`: its phases, how the motion returns to the start, and what happens across the closing interval. Then write the state, exposure and prompt for every frame, including the return path, before generating the anchor image.

- Budget real frames for the return. An outward action with no drawn return path cannot loop.
- The last frame is the state just before the next cycle's first frame. The first and last images do not need to be identical, and a copy of the starting pose at the end usually adds an unwanted pause. Add one only when a hold is intended.
- Match position, shape, scale, camera, background and lighting across the join. Also match direction, speed and the phase of any secondary motion. Two endpoint poses that look alike can still produce a jerk if the motion arrives at a different speed than it leaves.

## One-way events

Something that only happens once, such as an object breaking or a character leaving the frame, has no natural return. Plan a coherent reset or a recurring composition that fits the request. Do not automatically play an irreversible event backwards, and do not append a hard cut back to the start.

If no plausible cycle preserves the requested event, explain the conflict and ask the user which alternative they want before generating anything. Do not silently switch to one-shot playback.

## Check the join in the stills

Before treating a pilot as complete, look at both windows that cross the join:

- second-to-last, last, first
- last, first, second

If the gap between last and first is larger than the neighboring steps, generate the missing return poses or redesign the cycle. Repeating the GIF, duplicating the first frame or adding a long hold cannot repair a jump.

## Check the join in playback

For the `loop_join` check in `review.json`, record:

- what both wrap windows show
- what at least two uninterrupted cycles at original speed look like
- whether direction and speed carry across the join
- any visible reset, flicker or pause

A visible, unintended seam means `revise`. If playback could not be observed, the check stays `pending`. A loop flag in the file, or matching endpoint images, is not evidence of a seamless loop.

After changing the sequence or its loop mode, render and inspect again; an earlier acceptance does not apply to the new file.
