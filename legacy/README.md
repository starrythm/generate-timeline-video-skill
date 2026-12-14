# Legacy: timeline-to-MP4 renderer

This directory holds the project's original workflow: render a narrative timeline of keyframes into an MP4, filling the gaps between keyframes with blending, optical flow or RIFE interpolation.

The maintained skill is [pic2gif](../pic2gif/SKILL.md). It takes the opposite approach, where every displayed frame is a real still, and it does not use anything in this directory. The code here is kept so existing projects keep working and its regression tests keep running; it is not installed as part of the skill.

| Path | Contents |
| --- | --- |
| `scripts/timeline_video.py` | The renderer and its `validate`, `render`, `probe`, `inspect` and `benchmark` commands |
| `references/workflow.md` | The original skill instructions |
| `references/` | Timeline schema, interpolation backends, motion planning and continuity checks |
| `examples/` | Three regression fixtures with keyframes and checked-in renders |

```text
python legacy/scripts/timeline_video.py validate legacy/examples/seaside-running-test/timeline.json
```

Requires Python 3.10+, FFmpeg and FFprobe. RIFE is optional and supplied separately; see `references/interpolation-backends.md`.
