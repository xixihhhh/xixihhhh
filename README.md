# xixihhhh Studio

I build open-source tools for video production and for checking what software agents actually did.

我在做开源视频工具和智能体验证工具。从剪辑、改版到最后核对结果，都能从一个小样例开始。

[Try TaskProof](https://xixihhhh.github.io/taskproof/) · [Try RevCut](https://xixihhhh.github.io/revcut/) · [All 17 projects](https://xixihhhh.github.io/) · [中文工具目录](https://xixihhhh.github.io/zh.html)

## Core Ecosystem — Open Video & Agent Verification

**[TaskProof](https://github.com/xixihhhh/taskproof) · [v0.3.0](https://github.com/xixihhhh/taskproof/releases/tag/v0.3.0)** · [中文演示](https://xixihhhh.github.io/taskproof/zh/)

Two invitations show the same success message. Reload the workspace to find the one that granted admin access. Try the [embeddable payment challenge](https://xixihhhh.github.io/taskproof/embed.html#en), run `taskproof demo` or connect an [external adapter](https://github.com/xixihhhh/taskproof/tree/v0.3.0/examples/cart) to the [GitHub Action](https://github.com/xixihhhh/taskproof/blob/v0.3.0/README.md#github-action).

**[RevCut](https://github.com/xixihhhh/revcut) · [v0.3.0](https://github.com/xixihhhh/revcut/releases/tag/v0.3.0)** · [改版指南](https://xixihhhh.github.io/zh/tools/revcut/)

Review a recut line by line. Keep approved takes, lower music and effects during speech, then send the edit back as FCPXML, OTIO or a shot manifest. [Try a line across two shots](https://xixihhhh.github.io/workflows/video-pipeline/).

| Task | Project | First result |
|---|---|---|
| Make a product video · 商品短片 | [ClipForge](https://github.com/xixihhhh/clipforge) · [v0.15.0](https://github.com/xixihhhh/clipforge/releases/tag/v0.15.0) | [Remix three samples or connect OpenRouter](https://xixihhhh.github.io/tools/clipforge/) |
| Edit a series · 栏目切片 | [HotClip](https://github.com/xixihhhh/hotclip) · [v0.41.1](https://github.com/xixihhhh/hotclip/releases/tag/v0.41.1) | [Try four recipes and correct captions with locked cuts](https://xixihhhh.github.io/tools/hotclip/) |
| Plan a short drama · 跨集核对 | [Dramake](https://github.com/xixihhhh/ai-short-drama-skill) · [v1.3.0](https://github.com/xixihhhh/ai-short-drama-skill/releases/tag/v1.3.0) | [Trace the letter from one episode to the next](https://github.com/xixihhhh/ai-short-drama-skill/blob/v1.3.0/skills/dramake/references/en/episode-continuity.md) |
| Convert a timeline · 工程互转 | [CutBridge](https://github.com/xixihhhh/cutbridge) · [v0.6.0](https://github.com/xixihhhh/cutbridge/releases/tag/v0.6.0) | [Export sync evidence and review markers](https://github.com/xixihhhh/cutbridge/tree/v0.6.0/examples/verify-sync) |
| Run a media graph · 节点工作流 | [NodeReel](https://github.com/xixihhhh/nodereel) · [v0.4.0](https://github.com/xixihhhh/nodereel/releases/tag/v0.4.0) | [Try four keyless templates including a ComfyUI bridge](https://xixihhhh.github.io/tools/nodereel/) |
| Edit a screen demo · 录屏运镜 | [ScreenForge](https://github.com/xixihhhh/screenforge) · [v0.4.0](https://github.com/xixihhhh/screenforge/releases/tag/v0.4.0) | [Check the H.264 encoder and voice level](https://xixihhhh.github.io/tools/screenforge/) |
| Route media requests · 媒体网关 | [MuxGate](https://github.com/xixihhhh/muxgate) · [v0.6.0](https://github.com/xixihhhh/muxgate/releases/tag/v0.6.0) | [Pause new jobs and inspect the dry-run ledger](https://xixihhhh.github.io/tools/muxgate/) |

[Reproduce the jump-cut and timeline tests](https://xixihhhh.github.io/benchmarks/timeline-fidelity/) · [ScreenForge vs Screen Studio](https://xixihhhh.github.io/alternatives/screen-studio/) · [Offline walkthrough](https://xixihhhh.github.io/workflows/video-pipeline/)

## Engineering Tools

- [MCPTape](https://github.com/xixihhhh/mcptape) · [v0.4.0](https://github.com/xixihhhh/mcptape/releases/tag/v0.4.0) · [Export OTLP spans and locate the first changed prefix byte](https://xixihhhh.github.io/tools/mcptape/).
- [UIProof](https://github.com/xixihhhh/uiproof) · [v0.4.0](https://github.com/xixihhhh/uiproof/releases/tag/v0.4.0) · [Compare light and dark themes and inspect layout shifts](https://xixihhhh.github.io/uiproof/assets/vitals-report.html).

## Labs — Offline Everyday Utilities

Open a sample in the browser. Let the first load finish before trying offline mode.

先用内置样例试用。首次加载并缓存完成后可断网操作，外部资源请求计数无法测量上传字节。

| Browser tool | Try it | Source |
|---|---|---|
| CleanScan · 净扫台 | [Build an A4 booklet from a folder](https://xixihhhh.github.io/cleanscan/) | [Code](https://github.com/xixihhhh/cleanscan) · [v0.5.0](https://github.com/xixihhhh/cleanscan/releases/tag/v0.5.0) |
| SubHunter · 刺客猎手 | [Export a renewal calendar](https://xixihhhh.github.io/subhunter/) | [Code](https://github.com/xixihhhh/subhunter) · [v0.5.0](https://github.com/xixihhhh/subhunter/releases/tag/v0.5.0) |
| FapiaoDesk · 报销台 | [Check rail and air tickets and print a claim cover](https://xixihhhh.github.io/fapiaodesk/) | [Code](https://github.com/xixihhhh/fapiaodesk) · [v0.5.0](https://github.com/xixihhhh/fapiaodesk/releases/tag/v0.5.0) |
| CullDesk · 挑片台 | [Sync camera clocks and export XMP ratings](https://xixihhhh.github.io/culldesk/) | [Code](https://github.com/xixihhhh/culldesk) · [v0.5.0](https://github.com/xixihhhh/culldesk/releases/tag/v0.5.0) |
| LoopDeck · 扒练台 | [Snap loops to the beat and map a MIDI pedal](https://xixihhhh.github.io/loopdeck/) | [Code](https://github.com/xixihhhh/loopdeck) · [v0.5.0](https://github.com/xixihhhh/loopdeck/releases/tag/v0.5.0) |
| ThumbLab · 封测实验室 | [Preview Twitch and YouTube Shorts overlays](https://xixihhhh.github.io/thumblab/) | [Code](https://github.com/xixihhhh/thumblab) · [v0.4.0](https://github.com/xixihhhh/thumblab/releases/tag/v0.4.0) |

## Install and verify

```sh
brew install xixihhhh/tap/taskproof
taskproof demo
```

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
