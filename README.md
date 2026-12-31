# xixihhhh Studio

我做本地视频交付工具，帮你沿用上一期的栏目版式，也查清改版后哪些镜头、字幕和配音需要重审。

**[用 15 秒试试 HotClip 审片挑战 · Try the review challenge](https://xixihhhh.github.io/hotclip/review-challenge.html)**

字幕里的站台号从 04 改成 07，旧版批准还能用吗？在浏览器里试一次，无需安装。换片源做下一期，见 [HotClip 两期交付案例](https://github.com/xixihhhh/hotclip/blob/v0.43.1/docs/recipes/README.md#无需模型的本地复跑)。

[《七号码头》60 秒成片与五步回执](https://xixihhhh.github.io/zh/workflows/e2e-delivery/) · [Watch the film and replay the edit](https://xixihhhh.github.io/workflows/e2e-delivery/) · [8 个免安装实测](https://xixihhhh.github.io/zh.html#proofs)

## Local video delivery · 从剪辑到交付

| Tool | What to check · 验收重点 |
|---|---|
| [HotClip](https://github.com/xixihhhh/hotclip) · [v0.43.1](https://github.com/xixihhhh/hotclip/releases/tag/v0.43.1) | [Reuse the layout for episode two](https://xixihhhh.github.io/tools/hotclip/) · 双语字幕光学断行与两遍 EBU R128 响度母带，硅基流动预设升级 DeepSeek-V4-Flash（不覆盖自定义配置） |
| [ClipForge](https://github.com/xixihhhh/clipforge) · [v0.19.1](https://github.com/xixihhhh/clipforge/releases/tag/v0.19.1) | [Check a price change & export QC](https://xixihhhh.github.io/tools/clipforge/) · 2026-12 一线视频模型全接（阿里 HappyWan 45s/70 参考 / Seedance 2.6 / MAGI-2.5 & 2 / Muse Video 2 / Wan 3.0 / Veo 3.1 / Vidu Q3 / LTX-2）、Sora 退役本地拦截、FFmpeg 出片硬质检与 NLE 工程直出 |
| [CutBridge](https://github.com/xixihhhh/cutbridge) · [v0.8.0](https://github.com/xixihhhh/cutbridge/releases/tag/v0.8.0) | [Zero-upload browser inspector](https://xixihhhh.github.io/cutbridge/inspector.html) · 零上传拖拽诊断台与显式工程修补，`cutbridge repair` 展平嵌套/分轨/校准同步，另有 [13 组 OTIO 样本](https://xixihhhh.github.io/cutbridge/otio-benchmark.html)与 [88 例矩阵](https://xixihhhh.github.io/cutbridge/conformance-matrix.html?lang=zh) |
| [RevCut](https://github.com/xixihhhh/revcut) · [v0.4.0](https://github.com/xixihhhh/revcut/releases/tag/v0.4.0) | [Isochronous dub-fit preview](https://xixihhhh.github.io/revcut/dub-review-demo.html#dub-fit) · 多语言配音时长拟合与绿/黄/红分级无变调对齐，[三语闪避混音审听](https://xixihhhh.github.io/revcut/dub-review-demo.html?lang=zh) |
| [Dramake](https://github.com/xixihhhh/ai-short-drama-skill) · [v1.6.1](https://github.com/xixihhhh/ai-short-drama-skill/releases/tag/v1.6.1) | [Interactive animatic lab](https://xixihhhh.github.io/ai-short-drama-skill/animatic-lab.html) · 12 套 2026-12 一线模型预设（含阿里 HappyWan 45s/70 参考免拆镜、MAGI-2.5/2、Muse Video 2、Veo 3.1、Vidu Q3、LTX-2）与 Sora 退役拦截、动态分镜与分层预算拆镜，另有[两集连续性靶场](https://xixihhhh.github.io/ai-short-drama-skill/continuity-lab.html?lang=zh) |
| [ScreenForge](https://github.com/xixihhhh/screenforge) · [v0.5.0](https://github.com/xixihhhh/screenforge/releases/tag/v0.5.0) | [Studio bezels, 3D tilt & keystroke HUD](https://xixihhhh.github.io/tools/screenforge/) · macOS/浏览器/手机三套设备边框、速度联动轻 3D 透视倾斜与快捷键 HUD 叠加 |

[中文工具目录](https://xixihhhh.github.io/zh.html) · [All 17 projects](https://xixihhhh.github.io/) · [Timeline tests](https://xixihhhh.github.io/benchmarks/timeline-fidelity/)

<details>
<summary>Media workflows · 视频工作流</summary>

- [NodeReel](https://github.com/xixihhhh/nodereel) · [v0.6.1](https://github.com/xixihhhh/nodereel/releases/tag/v0.6.1) · [2026-12 model catalog (incl. HappyWan 45s/70 refs), ComfyUI LTX-2/Wan 2.6+ presets, batch sweep & `.nodereel.zip` pack](https://xixihhhh.github.io/tools/nodereel/).
- [MuxGate](https://github.com/xixihhhh/muxgate) · [v0.7.1](https://github.com/xixihhhh/muxgate/releases/tag/v0.7.1) · [44-model 2026-12 pricing catalog (incl. HappyWan 45s) with Sora deprecation guards & simulated ledger](https://xixihhhh.github.io/tools/muxgate/).

</details>

<details>
<summary>Agent verification · 开发者验证工具</summary>

- [TaskProof](https://github.com/xixihhhh/taskproof) · [v0.3.0](https://github.com/xixihhhh/taskproof/releases/tag/v0.3.0) · [Check the permission saved after an invitation](https://xixihhhh.github.io/tools/taskproof/).
- [MCPTape](https://github.com/xixihhhh/mcptape) · [v0.4.0](https://github.com/xixihhhh/mcptape/releases/tag/v0.4.0) · [Audit a sample MCP configuration](https://xixihhhh.github.io/tools/mcptape/).
- [UIProof](https://github.com/xixihhhh/uiproof) · [v0.4.0](https://github.com/xixihhhh/uiproof/releases/tag/v0.4.0) · [Compare layout shifts in light and dark themes](https://xixihhhh.github.io/tools/uiproof/).

</details>

<details>
<summary>Labs · 六款日常离线工具</summary>

Open a sample and let the first load finish before going offline. 首次加载并缓存完成后可断网试用。

| Browser tool | Try it | Source |
|---|---|---|
| CleanScan · 净扫台 | [Build an A4 booklet from a folder](https://xixihhhh.github.io/cleanscan/) | [Code](https://github.com/xixihhhh/cleanscan) · [v0.5.0](https://github.com/xixihhhh/cleanscan/releases/tag/v0.5.0) |
| SubHunter · 刺客猎手 | [Export a renewal calendar](https://xixihhhh.github.io/subhunter/) | [Code](https://github.com/xixihhhh/subhunter) · [v0.5.0](https://github.com/xixihhhh/subhunter/releases/tag/v0.5.0) |
| FapiaoDesk · 报销台 | [Check rail and air tickets and print a claim cover](https://xixihhhh.github.io/fapiaodesk/) | [Code](https://github.com/xixihhhh/fapiaodesk) · [v0.5.0](https://github.com/xixihhhh/fapiaodesk/releases/tag/v0.5.0) |
| CullDesk · 挑片台 | [Sync camera clocks and export XMP ratings](https://xixihhhh.github.io/culldesk/) | [Code](https://github.com/xixihhhh/culldesk) · [v0.5.0](https://github.com/xixihhhh/culldesk/releases/tag/v0.5.0) |
| LoopDeck · 扒练台 | [Snap loops to the beat and map a MIDI pedal](https://xixihhhh.github.io/loopdeck/) | [Code](https://github.com/xixihhhh/loopdeck) · [v0.5.0](https://github.com/xixihhhh/loopdeck/releases/tag/v0.5.0) |
| ThumbLab · 封测实验室 | [Preview Twitch and YouTube Shorts overlays](https://xixihhhh.github.io/thumblab/) | [Code](https://github.com/xixihhhh/thumblab) · [v0.4.0](https://github.com/xixihhhh/thumblab/releases/tag/v0.4.0) |

</details>

## Install and verify · 按需安装

[Homebrew · eight formulas and two Apple silicon casks](https://github.com/xixihhhh/homebrew-tap) · [Windows Scoop bucket](https://github.com/xixihhhh/scoop-bucket) · [Agent setup](https://xixihhhh.github.io/#agents)

[17 plugins for Claude Code and Codex](https://github.com/xixihhhh/xixihhhh.github.io#install-one-plugin) · [中文安装说明](https://xixihhhh.github.io/zh.html#agents)

Use the tagged release or a fully qualified package name. Check the file digest and platform before installing. Local examples and connected providers have different data flows. Review the project guide before enabling a paid service.

## Project activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/portfolio-stats-dark.svg">
  <img alt="Repository, star, fork, release and asset download counts across 17 projects" src="./assets/portfolio-stats-light.svg" width="100%">
</picture>

<details>
<summary>ClipForge, HotClip and Dramake</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-stats-dark.svg">
  <img alt="Release activity for the three video projects" src="./assets/suite-stats-light.svg" width="100%">
</picture>
</details>

[GitHub snapshots](./assets/stats.json) refresh weekly. Downloads count individual release assets and can include repeated downloads and checksum files.
