# xixihhhh Studio

我做本地优先的开源视频制作、3D 产品发布、本地配音与多机位导播工具，全部免上传、零云端锁死，并面向 Claude Code / Codex 提供全标注 MCP 工具集。

**[打开 CutStudio v1.1 有声 4K 非编](https://xixihhhh.github.io/cutstudio/zh/)** · **[打开 DubForge v0.2 本地配音工作站](https://xixihhhh.github.io/dubforge/zh/)** · **[打开 OrbitReel v0.2 音频卡点 3D 台](https://xixihhhh.github.io/orbitreel/zh/)** · **[打开 HotClip v0.44 多机位导播](https://xixihhhh.github.io/hotclip/zh/multicam-studio.html)** · **[打开 BeatDeck v0.2.1 卡点动效](https://xixihhhh.github.io/beatdeck/zh/)** · **[查阅 MCPTape v0.7 安全公开榜](https://xixihhhh.github.io/mcptape/leaderboard.html)**

[《七号码头》60 秒成片与五步回执](https://xixihhhh.github.io/zh/workflows/e2e-delivery/) · [Watch the film and replay the edit](https://xixihhhh.github.io/workflows/e2e-delivery/) · [13 个免安装 Web Studio 与实测](https://xixihhhh.github.io/zh.html#proofs) · [HotClip 15 秒审片挑战](https://xixihhhh.github.io/hotclip/review-challenge.html)

**Wave-13 全生态里程碑（21 款开源产品 / 25 个仓库 · 15 个 MCP 服务 · 191/191 全标注工具 · 21/21 官方目录就绪插件 · 0 个未关闭 Issue）**：六大主力全面升级 —— **CutStudio v1.1.0**（纯 TS 双轨 `avc1` + `mp4a` AAC ISO-BMFF 封装器 + 浏览器 WebCodecs `AudioEncoder` 有声 4K MP4 直出）、**DubForge v0.2.0**（严格回环 `dubforge studio` 本地可视化配音工作站 + `206` Range 流媒体 + 固定 `.mcp.json`）、**OrbitReel v0.2.0**（纯 TS FFT 音频卡点 3D 运镜 + 内置 48kHz 立体声配乐有声 MP4 + 回环 `orbitreel studio` + **11/11** 全标注 MCP）、**BeatDeck v0.2.1**（零 404 固定 `.mcp.json` + 真机首屏视觉）、**Dramake v1.7.2**（动态故事板实验室 Hero 视觉与 6 镜实录 GIF）及 **CullDesk v0.6.0**（纯 TS 全主流相机 RAW 内嵌预览 `.ARW/.CR3/.NEF/.RAF/.DNG/.ORF/.RW2/.PEF` + Lightroom/Darktable `.xmp` & Capture One `.cos` 旁车导出）。

## Local video delivery · 从剪辑、配音、3D 到浏览器非编

| Tool | What to check · 验收重点 |
|---|---|
| [HotClip](https://github.com/xixihhhh/hotclip) · [v0.44.0](https://github.com/xixihhhh/hotclip/releases/tag/v0.44.0) | [Multi-Cam Auto-Director playground](https://xixihhhh.github.io/hotclip/multicam-studio.html) · 开源本地 Descript 多机位 GCC-PHAT 自动对齐、发言人自动导播、文本删词连带裁剪、BeatDeck/CutStudio 互导、双语光学排版、EBU R128 母带与 20/20 全标注 MCP 工具 |
| [ClipForge](https://github.com/xixihhhh/clipforge) · [v0.20.2](https://github.com/xixihhhh/clipforge/releases/tag/v0.20.2) | [CutStudio bundle export, Timeline Patch v1 & C2PA](https://xixihhhh.github.io/tools/clipforge/) · 一键导出 CutStudio 工程包（零本机路径泄漏）、可逆 Timeline Patch v1、镜头级 C2PA 2.1 血统审计、Lightricks `LTX-2.5` 与 47/47 全标注 MCP 工具（`clipforge-mcp@0.6.2`） |
| [CutBridge](https://github.com/xixihhhh/cutbridge) · [v0.9.1](https://github.com/xixihhhh/cutbridge/releases/tag/v0.9.1) | [Multi-track Timeline Patch & C2PA playground](https://xixihhhh.github.io/cutbridge/inspector.html) · 零依赖开源 Agentic `Timeline Patch v1` 与跨格式 C2PA 血统验真（16/16 全标注 MCP），另有 [13 组 OTIO 样本](https://xixihhhh.github.io/cutbridge/otio-benchmark.html)与 [88 例矩阵](https://xixihhhh.github.io/cutbridge/conformance-matrix.html?lang=zh) |
| [RevCut](https://github.com/xixihhhh/revcut) · [v0.5.0](https://github.com/xixihhhh/revcut/releases/tag/v0.5.0) | [Dub-fit & CutBridge Timeline Patch v1 export](https://xixihhhh.github.io/revcut/dub-review-demo.html#dub-fit) · 多语配音时长拟合确定性编译为 `cutbridge.timeline-patch.v1` JSON（红牌句隔离防加速）、三语 M&E 闪避混音与 5/5 全标注 MCP 工具 |
| [Dramake](https://github.com/xixihhhh/ai-short-drama-skill) · [v1.7.2](https://github.com/xixihhhh/ai-short-drama-skill/releases/tag/v1.7.2) | [Interactive animatic lab](https://xixihhhh.github.io/ai-short-drama-skill/animatic-lab.html) · 14 套 2027-01 一线模型预设、动态故事板首屏与 6 镜实录 GIF、全量 `license_tier` 血统透传、`--commercial-safe-only` 路由与 9/9 全标注 Python MCP（SDK 1.x/2.x 双通） |
| [ScreenForge](https://github.com/xixihhhh/screenforge) · [v0.6.0](https://github.com/xixihhhh/screenforge/releases/tag/v0.6.0) | [Smart Click Spotlight, 3D tilt & CutStudio overlay](https://xixihhhh.github.io/tools/screenforge/) · 120Hz 弹簧点击聚光灯暗角、`cutstudio.overlay.v1` V2 叠加轨导出、三套设备边框、3D 倾斜、快捷键 HUD 与 10/10 全标注 MCP 工具 |
| [CutStudio](https://github.com/xixihhhh/cutstudio) · [v1.1.0](https://github.com/xixihhhh/cutstudio/releases/tag/v1.1.0) | [WebGPU WGSL + sound-on WebCodecs 4K browser NLE](https://xixihhhh.github.io/cutstudio/) · **有声 4K 升级版**：纯 TS 双轨 `avc1` + `mp4a` AAC ISO-BMFF 封装器与浏览器 WebCodecs `AudioEncoder` 有声 MP4 直出、真 WebGPU 着色器调色/LUT/绿幕抠像、OPFS 工程库、回环 RFC-6455 实时 AI 桥接与 14/14 全标注 MCP |
| [DubForge](https://github.com/xixihhhh/dubforge) · [v0.2.0](https://github.com/xixihhhh/dubforge/releases/tag/v0.2.0) | [Loopback visual dubbing & lip-sync workstation](https://xixihhhh.github.io/dubforge/) · **回环本地工作站升级**：`dubforge studio`（`127.0.0.1` + Bearer Token + `206` Range 流媒体本地演示/上传/重渲）、Demucs/中侧 M&E 分离、−16 LUFS 声纹参考切片、8 语种等时拟合、MuseTalk/LatentSync/RunPod 口型同步与 10/10 全标注 MCP |
| [OrbitReel](https://github.com/xixihhhh/orbitreel) · [v0.2.0](https://github.com/xixihhhh/orbitreel/releases/tag/v0.2.0) | [Audio Beat-Sync 3D product launch & loopback studio](https://xixihhhh.github.io/orbitreel/) · **音频卡点 3D 升级**：纯 TS FFT 音频节拍驱动 3D 运镜与边缘光呼吸、内置 48kHz 立体声配乐有声 MP4 混流、回环 `orbitreel studio` 本地渲染台、5 套设备样机、8 套发布预设、透明 Alpha WebM 与 **11/11** 全标注 MCP |
| [BeatDeck](https://github.com/xixihhhh/beatdeck) · [v0.2.1](https://github.com/xixihhhh/beatdeck/releases/tag/v0.2.1) | [Caption-driven 12-template motion studio](https://xixihhhh.github.io/beatdeck/zh/) · 固定零 404 `.mcp.json` 与首屏真机演示、SRT/VTT/HotClip 逐词字幕导入吸附强拍、多场景 6 种物理转场、12 套商业模板、浏览器真 WebM 导出、FFmpeg 4K60/ProRes 4444 与 10/10 全标注 MCP |

[中文工具目录](https://xixihhhh.github.io/zh.html) · [All 21 products](https://xixihhhh.github.io/) · [Timeline tests](https://xixihhhh.github.io/benchmarks/timeline-fidelity/)

<details>
<summary>Media workflows · 视频工作流</summary>

- [NodeReel](https://github.com/xixihhhh/nodereel) · [v0.7.1](https://github.com/xixihhhh/nodereel/releases/tag/v0.7.1) · [DAG cascading C2PA 2.1 provenance (`nodereel.provenance.v1`), LTX-2.5 & `licenseTier` catalog, ComfyUI presets, `.nodereel.zip` & 13/13 annotated MCP tools](https://xixihhhh.github.io/tools/nodereel/).
- [MuxGate](https://github.com/xixihhhh/muxgate) · [v0.7.3](https://github.com/xixihhhh/muxgate/releases/tag/v0.7.3) · [47-model 2027-01 catalog (LTX-2.5 & HappyWan) with full `license_tier` compliance filtering, Sora deprecation guards, simulated ledger & 10/10 annotated MCP tools](https://xixihhhh.github.io/tools/muxgate/).

</details>

<details>
<summary>Agent verification · 开发者验证工具</summary>

- [TaskProof](https://github.com/xixihhhh/taskproof) · [v0.3.1](https://github.com/xixihhhh/taskproof/releases/tag/v0.3.1) · [Check the permission saved after an invitation (5/5 annotated MCP tools)](https://xixihhhh.github.io/tools/taskproof/).
- [MCPTape](https://github.com/xixihhhh/mcptape) · [v0.7.0](https://github.com/xixihhhh/mcptape/releases/tag/v0.7.0) · [12-rule runtime & static MCP firewall (`mcptape guard` with Tool Poisoning & SHA-256 Rug-Pull schema lock), 5 `guard-init` presets, GitHub `pr-comment` renderer & 25-entry SkillGate Security Leaderboard](https://xixihhhh.github.io/mcptape/leaderboard.html).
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
| CullDesk · 挑片台 | [Pure-TS RAW preview (.ARW/.CR3/.NEF/.RAF/.DNG/.ORF/.RW2/.PEF) & Lightroom/Darktable/Capture One sidecars](https://xixihhhh.github.io/culldesk/) | [Code](https://github.com/xixihhhh/culldesk) · [v0.6.0](https://github.com/xixihhhh/culldesk/releases/tag/v0.6.0) |
| LoopDeck · 扒练台 | [Snap loops to the beat and map a MIDI pedal](https://xixihhhh.github.io/loopdeck/) | [Code](https://github.com/xixihhhh/loopdeck) · [v0.5.0](https://github.com/xixihhhh/loopdeck/releases/tag/v0.5.0) |
| ThumbLab · 封测实验室 | [Preview Twitch and YouTube Shorts overlays (3/3 annotated MCP tools)](https://xixihhhh.github.io/thumblab/) | [Code](https://github.com/xixihhhh/thumblab) · [v0.4.1](https://github.com/xixihhhh/thumblab/releases/tag/v0.4.1) |

</details>

## Install and verify · 按需安装

[Homebrew · twelve formulas and two Apple silicon casks](https://github.com/xixihhhh/homebrew-tap) · [Windows Scoop bucket (5 packages + WinGet 1.28.0)](https://github.com/xixihhhh/scoop-bucket) · [Agent setup](https://xixihhhh.github.io/#agents)

[21 plugins for Claude Code and Codex (15 MCP servers, 191 annotated tools, 0 ICON_MISSING)](https://github.com/xixihhhh/xixihhhh.github.io#install-one-plugin) · [中文安装说明](https://xixihhhh.github.io/zh.html#agents)

Use the tagged release or a fully qualified package name. Check the file digest and platform before installing. Local examples and connected providers have different data flows. Review the project guide before enabling a paid service.

## Project activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/portfolio-stats-dark.svg">
  <img alt="Repository, star, fork, release and asset download counts across 21 projects" src="./assets/portfolio-stats-light.svg" width="100%">
</picture>

<details>
<summary>ClipForge, HotClip and Dramake</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-stats-dark.svg">
  <img alt="Release activity for the three video projects" src="./assets/suite-stats-light.svg" width="100%">
</picture>
</details>

[GitHub snapshots](./assets/stats.json) refresh weekly. Downloads count individual release assets and can include repeated downloads and checksum files.
