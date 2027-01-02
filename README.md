# xixihhhh Studio

我做本地视频交付工具，帮你沿用上一期的栏目版式，也查清改版后哪些镜头、字幕和配音需要重审。

**[用 15 秒试试 HotClip 审片挑战 · Try the review challenge](https://xixihhhh.github.io/hotclip/review-challenge.html)**

字幕里的站台号从 04 改成 07，旧版批准还能用吗？在浏览器里试一次，无需安装。换片源做下一期，见 [HotClip 两期交付案例](https://github.com/xixihhhh/hotclip/blob/v0.43.2/docs/recipes/README.md#无需模型的本地复跑)。

[《七号码头》60 秒成片与五步回执](https://xixihhhh.github.io/zh/workflows/e2e-delivery/) · [Watch the film and replay the edit](https://xixihhhh.github.io/workflows/e2e-delivery/) · [9 个免安装实测](https://xixihhhh.github.io/zh.html#proofs) · [SkillGate 零上传技能安全审计台](https://xixihhhh.github.io/mcptape/skill-audit.html)

**2027 开年三大主线更新**：开源 Agent 非破坏性时间线补丁协议 **Timeline Patch v1**（CutBridge × ClipForge 可逆编辑与多轨演练台）· **SkillGate** 零云端安全审计与 `eval-skill` 回归评测（MCPTape 8 规则 + SARIF 2.1.0）· 跨工具 **C2PA 2.1 镜头级血统与商用许可合规链路**（ClipForge / NodeReel / CutBridge / Dramake / MuxGate + Lightricks `LTX-2.5` + IPv6 SSRF 安全加固）。

## Local video delivery · 从剪辑到交付

| Tool | What to check · 验收重点 |
|---|---|
| [HotClip](https://github.com/xixihhhh/hotclip) · [v0.43.2](https://github.com/xixihhhh/hotclip/releases/tag/v0.43.2) | [Reuse the layout for episode two](https://xixihhhh.github.io/tools/hotclip/) · 双语字幕光学断行、两遍 EBU R128 响度母带与零依赖 IPv6/IPv4 映射 SSRF 及逐跳 3xx 重定向安全加固 |
| [ClipForge](https://github.com/xixihhhh/clipforge) · [v0.20.0](https://github.com/xixihhhh/clipforge/releases/tag/v0.20.0) | [Timeline Patch v1, C2PA provenance & export QC](https://xixihhhh.github.io/tools/clipforge/) · 可逆非破坏性 Timeline Patch v1（与 CutBridge 互通）、镜头级 C2PA 2.1 商用血统审计包、Lightricks `LTX-2.5` Fast/Pro 与 IPv6 SSRF 加固（46 MCP 工具） |
| [CutBridge](https://github.com/xixihhhh/cutbridge) · [v0.9.0](https://github.com/xixihhhh/cutbridge/releases/tag/v0.9.0) | [Multi-track Timeline Patch & C2PA playground](https://xixihhhh.github.io/cutbridge/inspector.html) · 零依赖开源 Agentic `Timeline Patch v1`（5 原子操作 + 无损撤销）与跨格式 C2PA 血统验真，另有 [13 组 OTIO 样本](https://xixihhhh.github.io/cutbridge/otio-benchmark.html)与 [88 例矩阵](https://xixihhhh.github.io/cutbridge/conformance-matrix.html?lang=zh) |
| [RevCut](https://github.com/xixihhhh/revcut) · [v0.4.0](https://github.com/xixihhhh/revcut/releases/tag/v0.4.0) | [Isochronous dub-fit preview](https://xixihhhh.github.io/revcut/dub-review-demo.html#dub-fit) · 多语言配音时长拟合与绿/黄/红分级无变调对齐，[三语闪避混音审听](https://xixihhhh.github.io/revcut/dub-review-demo.html?lang=zh) |
| [Dramake](https://github.com/xixihhhh/ai-short-drama-skill) · [v1.7.0](https://github.com/xixihhhh/ai-short-drama-skill/releases/tag/v1.7.0) | [Interactive animatic lab](https://xixihhhh.github.io/ai-short-drama-skill/animatic-lab.html) · 14 套 2027-01 一线模型预设（新增 `LTX-2.5` Fast/Pro，含 HappyWan 45s）、全量 `license_tier` 血统透传与 `--commercial-safe-only` 商用安全路由，另有[两集连续性靶场](https://xixihhhh.github.io/ai-short-drama-skill/continuity-lab.html?lang=zh) |
| [ScreenForge](https://github.com/xixihhhh/screenforge) · [v0.5.0](https://github.com/xixihhhh/screenforge/releases/tag/v0.5.0) | [Studio bezels, 3D tilt & keystroke HUD](https://xixihhhh.github.io/tools/screenforge/) · macOS/浏览器/手机三套设备边框、速度联动轻 3D 透视倾斜与快捷键 HUD 叠加 |

[中文工具目录](https://xixihhhh.github.io/zh.html) · [All 17 projects](https://xixihhhh.github.io/) · [Timeline tests](https://xixihhhh.github.io/benchmarks/timeline-fidelity/)

<details>
<summary>Media workflows · 视频工作流</summary>

- [NodeReel](https://github.com/xixihhhh/nodereel) · [v0.7.0](https://github.com/xixihhhh/nodereel/releases/tag/v0.7.0) · [DAG cascading C2PA 2.1 provenance (`nodereel.provenance.v1`), LTX-2.5 & `licenseTier` catalog, ComfyUI presets & provenance-embedded `.nodereel.zip`](https://xixihhhh.github.io/tools/nodereel/).
- [MuxGate](https://github.com/xixihhhh/muxgate) · [v0.7.2](https://github.com/xixihhhh/muxgate/releases/tag/v0.7.2) · [47-model 2027-01 catalog (LTX-2.5 & HappyWan) with full `license_tier` compliance filtering, Sora deprecation guards & simulated ledger](https://xixihhhh.github.io/tools/muxgate/).

</details>

<details>
<summary>Agent verification · 开发者验证工具</summary>

- [TaskProof](https://github.com/xixihhhh/taskproof) · [v0.3.0](https://github.com/xixihhhh/taskproof/releases/tag/v0.3.0) · [Check the permission saved after an invitation](https://xixihhhh.github.io/tools/taskproof/).
- [MCPTape](https://github.com/xixihhhh/mcptape) · [v0.5.0](https://github.com/xixihhhh/mcptape/releases/tag/v0.5.0) · [SkillGate offline security audit (`audit-skill` + SARIF 2.1.0), deterministic `eval-skill` & zero-upload browser audit playground](https://xixihhhh.github.io/mcptape/skill-audit.html).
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
