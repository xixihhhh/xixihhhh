# xixihhhh Studio

我做本地视频交付工具，帮你沿用上一期的栏目版式，也查清改版后哪些镜头、字幕和配音需要重审。

**[用 15 秒试试 HotClip 审片挑战 · Try the review challenge](https://xixihhhh.github.io/hotclip/review-challenge.html)** · **[打开 CutStudio 统一制片总台](https://xixihhhh.github.io/cutstudio/)** · **[打开 BeatDeck 音频卡点动效引擎](https://xixihhhh.github.io/beatdeck/zh/)**

字幕里的站台号从 04 改成 07，旧版批准还能用吗？在浏览器里试一次，无需安装。换片源做下一期，见 [HotClip 两期交付案例](https://github.com/xixihhhh/hotclip/blob/v0.43.3/docs/recipes/README.md#无需模型的本地复跑)。

[《七号码头》60 秒成片与五步回执](https://xixihhhh.github.io/zh/workflows/e2e-delivery/) · [Watch the film and replay the edit](https://xixihhhh.github.io/workflows/e2e-delivery/) · [11 个免安装实测](https://xixihhhh.github.io/zh.html#proofs) · [SkillGate 开源技能安全公开榜](https://xixihhhh.github.io/mcptape/leaderboard.html)

**Wave-10 全生态里程碑（19 款开源产品 · 13 个 MCP 服务 · 155/155 全标注工具 · 19/19 官方目录就绪插件）**：全新推出 **CutStudio（统一六阶段视频制片总台）** 与 **BeatDeck（无代码音频卡点动效引擎 + 8 大模板 + 真透明 Alpha WebM）**；升级 **MCPTape v0.6.0** 5 层运行时沙箱防火墙（`mcptape guard`）、SkillGate 开源安全体检公开榜与 SVG 徽章；全生态 13 个 MCP 服务 **155/155** 个工具补齐 2026 标准 `annotations`，19 款插件全部配齐 512×512 PNG 品牌图标（`0 ICON_MISSING`）。

## Local video delivery · 从剪辑到交付

| Tool | What to check · 验收重点 |
|---|---|
| [HotClip](https://github.com/xixihhhh/hotclip) · [v0.43.3](https://github.com/xixihhhh/hotclip/releases/tag/v0.43.3) | [Reuse the layout for episode two](https://xixihhhh.github.io/tools/hotclip/) · 双语字幕光学断行、两遍 EBU R128 响度母带、IPv6 SSRF 加固与 16/16 全标注 MCP 工具 |
| [ClipForge](https://github.com/xixihhhh/clipforge) · [v0.20.1](https://github.com/xixihhhh/clipforge/releases/tag/v0.20.1) | [Timeline Patch v1, C2PA provenance & export QC](https://xixihhhh.github.io/tools/clipforge/) · 可逆 Timeline Patch v1（与 CutBridge/CutStudio 互通）、镜头级 C2PA 2.1 血统审计、Lightricks `LTX-2.5` 与 46/46 全标注 MCP 工具 |
| [CutBridge](https://github.com/xixihhhh/cutbridge) · [v0.9.1](https://github.com/xixihhhh/cutbridge/releases/tag/v0.9.1) | [Multi-track Timeline Patch & C2PA playground](https://xixihhhh.github.io/cutbridge/inspector.html) · 零依赖开源 Agentic `Timeline Patch v1` 与跨格式 C2PA 血统验真（16/16 全标注 MCP），另有 [13 组 OTIO 样本](https://xixihhhh.github.io/cutbridge/otio-benchmark.html)与 [88 例矩阵](https://xixihhhh.github.io/cutbridge/conformance-matrix.html?lang=zh) |
| [RevCut](https://github.com/xixihhhh/revcut) · [v0.4.1](https://github.com/xixihhhh/revcut/releases/tag/v0.4.1) | [Isochronous dub-fit preview](https://xixihhhh.github.io/revcut/dub-review-demo.html#dub-fit) · 多语言配音时长拟合与绿/黄/红分级无变调对齐（4/4 全标注 MCP），[三语闪避混音审听](https://xixihhhh.github.io/revcut/dub-review-demo.html?lang=zh) |
| [Dramake](https://github.com/xixihhhh/ai-short-drama-skill) · [v1.7.1](https://github.com/xixihhhh/ai-short-drama-skill/releases/tag/v1.7.1) | [Interactive animatic lab](https://xixihhhh.github.io/ai-short-drama-skill/animatic-lab.html) · 14 套 2027-01 一线模型预设、全量 `license_tier` 血统透传、`--commercial-safe-only` 路由与 9/9 全标注 Python MCP（SDK 1.x/2.x 双通） |
| [ScreenForge](https://github.com/xixihhhh/screenforge) · [v0.5.1](https://github.com/xixihhhh/screenforge/releases/tag/v0.5.1) | [Studio bezels, 3D tilt & keystroke HUD](https://xixihhhh.github.io/tools/screenforge/) · macOS/浏览器/手机三套设备边框、速度联动轻 3D 透视倾斜、快捷键 HUD 与 9/9 全标注 MCP 工具 |
| [CutStudio](https://github.com/xixihhhh/cutstudio) · [v0.1.0](https://github.com/xixihhhh/cutstudio/releases/tag/v0.1.0) | [Unified 6-stage NLE workbench](https://xixihhhh.github.io/cutstudio/) · **全新统一制片总台**：零依赖三栏式本地非编、中英文导演意图编译器、逐帧可逆 Timeline Patch v1、C2PA 2.1 血统与 8/8 全标注 MCP 工具 |
| [BeatDeck](https://github.com/xixihhhh/beatdeck) · [v0.1.0](https://github.com/xixihhhh/beatdeck/releases/tag/v0.1.0) | [No-code beat-driven motion studio](https://xixihhhh.github.io/beatdeck/zh/) · **全新无代码音频卡点动效引擎**：本地频谱通量 BPM 检出、确定性二阶弹簧物理、8 大商业模板、FFmpeg MP4 & 真透明 `yuva420p` Alpha WebM 与 8/8 全标注 MCP 工具 |

[中文工具目录](https://xixihhhh.github.io/zh.html) · [All 19 projects](https://xixihhhh.github.io/) · [Timeline tests](https://xixihhhh.github.io/benchmarks/timeline-fidelity/)

<details>
<summary>Media workflows · 视频工作流</summary>

- [NodeReel](https://github.com/xixihhhh/nodereel) · [v0.7.1](https://github.com/xixihhhh/nodereel/releases/tag/v0.7.1) · [DAG cascading C2PA 2.1 provenance (`nodereel.provenance.v1`), LTX-2.5 & `licenseTier` catalog, ComfyUI presets, `.nodereel.zip` & 13/13 annotated MCP tools](https://xixihhhh.github.io/tools/nodereel/).
- [MuxGate](https://github.com/xixihhhh/muxgate) · [v0.7.3](https://github.com/xixihhhh/muxgate/releases/tag/v0.7.3) · [47-model 2027-01 catalog (LTX-2.5 & HappyWan) with full `license_tier` compliance filtering, Sora deprecation guards, simulated ledger & 10/10 annotated MCP tools](https://xixihhhh.github.io/tools/muxgate/).

</details>

<details>
<summary>Agent verification · 开发者验证工具</summary>

- [TaskProof](https://github.com/xixihhhh/taskproof) · [v0.3.1](https://github.com/xixihhhh/taskproof/releases/tag/v0.3.1) · [Check the permission saved after an invitation (5/5 annotated MCP tools)](https://xixihhhh.github.io/tools/taskproof/).
- [MCPTape](https://github.com/xixihhhh/mcptape) · [v0.6.0](https://github.com/xixihhhh/mcptape/releases/tag/v0.6.0) · [5-layer runtime MCP firewall (`mcptape guard`), SkillGate Public Security Leaderboard & SVG badges (`mcptape badge`), offline static audit (`audit-skill` + SARIF 2.1.0) & `eval-skill`](https://xixihhhh.github.io/mcptape/leaderboard.html).
- [UIProof](https://github.com/xixihhhh/uiproof) · [v0.4.1](https://github.com/xixihhhh/uiproof/releases/tag/v0.4.1) · [Compare layout shifts in light and dark themes (8/8 annotated MCP tools)](https://xixihhhh.github.io/tools/uiproof/).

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
| ThumbLab · 封测实验室 | [Preview Twitch and YouTube Shorts overlays (3/3 annotated MCP tools)](https://xixihhhh.github.io/thumblab/) | [Code](https://github.com/xixihhhh/thumblab) · [v0.4.1](https://github.com/xixihhhh/thumblab/releases/tag/v0.4.1) |

</details>

## Install and verify · 按需安装

[Homebrew · ten formulas and two Apple silicon casks](https://github.com/xixihhhh/homebrew-tap) · [Windows Scoop bucket](https://github.com/xixihhhh/scoop-bucket) · [Agent setup](https://xixihhhh.github.io/#agents)

[19 plugins for Claude Code and Codex (13 MCP servers, 155 annotated tools, 0 ICON_MISSING)](https://github.com/xixihhhh/xixihhhh.github.io#install-one-plugin) · [中文安装说明](https://xixihhhh.github.io/zh.html#agents)

Use the tagged release or a fully qualified package name. Check the file digest and platform before installing. Local examples and connected providers have different data flows. Review the project guide before enabling a paid service.

## Project activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/portfolio-stats-dark.svg">
  <img alt="Repository, star, fork, release and asset download counts across 19 projects" src="./assets/portfolio-stats-light.svg" width="100%">
</picture>

<details>
<summary>ClipForge, HotClip and Dramake</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-stats-dark.svg">
  <img alt="Release activity for the three video projects" src="./assets/suite-stats-light.svg" width="100%">
</picture>
</details>

[GitHub snapshots](./assets/stats.json) refresh weekly. Downloads count individual release assets and can include repeated downloads and checksum files.
