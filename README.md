# ClipCost — AI Video Generation Cost Calculator

**Know what a film will cost *before* you burn the quota.** ClipCost estimates AI video generation cost including the two things everyone forgets: **retakes** and **failed generations** — then flips the math so you can plan shots from a budget.

> ⚠️ All rates are **editable estimates**, not official prices for any provider. Example tiers ship so the tool runs out of the box; replace `--rate` with your own plan's real per-second cost.

**Live demo:** https://nligu777-create.github.io/clipcost-ai-video/

## Why
A "90-second film" is never 90 seconds of generation. At 15 shots × 6s with 2 planned retakes and a 70% success rate you actually generate ~386 seconds — over 4× the final runtime. ClipCost makes that visible before you spend.

## Quick start
```bash
pip install -e .          # or just run: PYTHONPATH=src python -m clipcost
clipcost --shots 15 --seconds 6 --rate 0.15 --resolution 720p --retakes 2 --success-rate 0.7 --budget 50 --compare
```
Output: one clean pass cost, expected attempts per shot, expected total, cost per final second, seconds actually generated, and how many shots fit your budget. Add `--json` for scripts/agents.

## Model
`expected attempts per shot = (1 + retakes) / success_rate`
`expected total = shots × seconds × rate × resolution_factor × attempts`
Resolution factors (editable in code): 480p ×0.6 · 720p ×1.0 · 1080p ×1.8 · 4K ×3.5.

## Also inside
- `docs/index.html` — zero-dependency web calculator (GitHub Pages)
- `SKILL.md` — agent skill: estimate before every generation batch
- `examples/` — 90s short film and 30s product ad scenarios
- Tests: `python -m pytest tests/ -q`

MIT licensed. Sister tool: [ShotForge](https://github.com/nligu777-create/shotforge-ai-video) — prompt compiler & preflight checker (raise your success rate, then price it here).

---

# ClipCost — AI 视频生成成本计算器（中文）

**烧额度之前，先算清一部片子到底花多少。** ClipCost 把最容易被忽略的两项算进去：**重抽（retakes）** 和 **失败率**，还能反过来按预算规划能拍多少镜。

> ⚠️ 所有单价都是**可编辑估算**，不是任何平台的官方价格。内置示例档位只是让工具开箱能跑，请用 `--rate` 换成你自己套餐的真实每秒成本。

**在线演示：** https://nligu777-create.github.io/clipcost-ai-video/

## 为什么需要
"90 秒成片"从来不是只生成 90 秒。15 镜 × 6 秒、每镜计划重抽 2 次、成功率 70%，实际要生成约 386 秒——是成片时长的 4 倍多。ClipCost 在花钱之前把这笔账摊开。

## 快速开始
```bash
pip install -e .
clipcost --shots 15 --seconds 6 --rate 0.15 --resolution 720p --retakes 2 --success-rate 0.7 --budget 50 --compare
```
输出：干净一遍的成本、每镜预期尝试次数、预期总价、每成片秒成本、实际生成秒数、预算内能拍几镜。`--json` 供脚本/Agent 调用。

## 计算模型
`每镜预期尝试 = (1 + 重抽次数) / 成功率`
`预期总价 = 镜数 × 秒数 × 单价 × 分辨率系数 × 尝试次数`
分辨率系数（代码内可改）：480p ×0.6 · 720p ×1.0 · 1080p ×1.8 · 4K ×3.5。

MIT 协议。姊妹工具：[ShotForge](https://github.com/nligu777-create/shotforge-ai-video)——提示词编译器与生成前检查器（先用它提高成功率，再来这里算账）。

## Sister tools 姊妹工具

- [ShotForge](https://github.com/nligu777-create/shotforge-ai-video) — AI video prompt compiler & preflight checker
- [BeatSplit](https://github.com/nligu777-create/beatsplit-ai-video) — per-second beat splitter & timeline validator
- [AnchorSheet](https://github.com/nligu777-create/anchorsheet-ai-video) — character consistency anchor-sheet generator
