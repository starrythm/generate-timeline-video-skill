# pic2gif

[English](README.en.md)

把一组静帧按顺序和每帧停留时长合成为 GIF 的 Agent 技能（skill）。每张图就是实际显示的一帧，不做插帧、光流或混帧。

![循环弹跳的小球](examples/bouncing-ball/final.gif)

上图来自 [examples/bouncing-ball](examples/bouncing-ball)：8 张静帧，每帧 100 毫秒，首尾无缝循环，7 KB。

> 本仓库最初是一个把关键帧插值成 MP4 的技能，所以仓库名仍是 `generate-timeline-video-skill`。那套流程已停止演进，移到了 [legacy/](legacy)。

## 它做什么

- **规划**：生成图片之前，先写下完整循环、每帧状态和时长。
- **合成**：用 FFmpeg 按精确的逐帧时长编码 GIF，并核对结果。
- **审查**：生成一个本地审查页，用于原速播放和逐帧对照。
- **发布**：只有记录了审查结论的 GIF 才能发布为最终文件。

GIF 编码不会让稀疏的动作变顺。缺少的姿态需要真的画出来或生成出来；重复图片或提高帧率不能创造动作。

## 安装

需要 Python 3.10+ 和 FFmpeg，没有第三方 Python 依赖。生成素材时还需要所用 Agent 具备图像生成能力；也可以直接提供现成图片。

把 `pic2gif` 文件夹复制到所用 Agent 的 skills 目录：

| Agent | 目录 |
| --- | --- |
| Claude Code | `~/.claude/skills/`，或项目内的 `.claude/skills/` |
| Codex | `~/.codex/skills/` |

然后直接提出需求，例如：

```text
使用 pic2gif 做一个小猫挥手的循环 GIF。
```

## 手动使用

技能里的脚本也可以单独运行：

```text
python pic2gif/scripts/still_gif.py init my-gif --frames 12
# 填写 my-gif/gif.json 中的计划、每帧状态、时长和提示词
python pic2gif/scripts/still_gif.py plan-check my-gif/gif.json --allow-missing
# 把图片放进 my-gif/images/
python pic2gif/scripts/still_gif.py validate my-gif/gif.json
python pic2gif/scripts/still_gif.py render my-gif/gif.json --output my-gif/preview.gif
python pic2gif/scripts/still_gif.py inspect my-gif/gif.json --output my-gif/preview.gif --review-dir my-gif/review-001
# 打开 my-gif/review-001/index.html，把观察结果填进 review.json
python pic2gif/scripts/still_gif.py review-status my-gif/review-001
python pic2gif/scripts/still_gif.py publish my-gif/review-001 --output my-gif/delivery/final.gif
```

`render` 只说明文件在技术上正确。素材、时间线或成片有任何改动，都要重新 `inspect`，之前的审查结论随之失效。

## 限制

- GIF 最多 256 色，没有音轨。
- 不支持透明输出：图片按原比例缩放并补白，透明区域合成到白色背景。
- 每帧时长必须是 10 毫秒的整数倍，且不少于 20 毫秒。不同播放器对很短的延迟处理不一致。
- 自动检查覆盖尺寸、逐帧时长、帧数、循环设置和固定区域的像素差异。动作是否自然需要实际观看来判断。

## 文档

- [技能说明](pic2gif/SKILL.md)
- [循环规划与接头检查](pic2gif/references/loop-planning.md)
- [静帧的生成、保存与检查](pic2gif/references/source-frames.md)
- [`gif.json` 格式与编码选项](pic2gif/references/gif-schema.md)
- [计划字段、测量与审查记录](pic2gif/references/review-workflow.md)

## 开发

```text
python -m unittest discover -s tests -v
ruff check .
```

完整测试需要 FFmpeg 和 FFprobe 在 PATH 中。CI 在 Python 3.10 和 3.13 上运行同一套测试，其中包括把示例从头走完一遍，以及 `legacy/` 的回归测试。

## 许可

[MIT](LICENSE)
