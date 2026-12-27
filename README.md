# xixihhhh Studio

I build open-source tools for video production and for checking what software agents actually did.

我在做开源视频工具和智能体验证工具。从剪辑、改版到最后核对结果，都能从一个小样例开始。

[Try TaskProof](https://xixihhhh.github.io/taskproof/) · [Try RevCut](https://xixihhhh.github.io/revcut/) · [All 17 projects](https://xixihhhh.github.io/) · [中文工具目录](https://xixihhhh.github.io/zh.html)

## Core Ecosystem — Open Video & Agent Verification

**[TaskProof](https://github.com/xixihhhh/taskproof)** · [中文演示](https://xixihhhh.github.io/taskproof/zh/)

Two invitations show the same success message. Reload the workspace and check the saved role to find the one that granted admin access. Run `taskproof demo`, then try the [external adapter](https://github.com/xixihhhh/taskproof/tree/v0.2.0/examples/cart) or [GitHub Action](https://github.com/xixihhhh/taskproof/blob/v0.2.0/README.md#github-action).

**[RevCut](https://github.com/xixihhhh/revcut)** · [Guide / 改版指南](https://xixihhhh.github.io/zh/tools/revcut/)

Compare an edit with its approved language tracks. Import supported timelines through CutBridge, review changed lines and export checked stems. The [600-take fixture](https://github.com/xixihhhh/revcut/releases/tag/v0.2.0) covers a 30-minute project.

| Task | Project | First result |
|---|---|---|
| Make a product video · 商品短片 | [ClipForge](https://github.com/xixihhhh/clipforge) | [Review a portable video ZIP offline](https://xixihhhh.github.io/tools/clipforge/) |
| Edit a livestream · 直播切片 | [HotClip](https://github.com/xixihhhh/hotclip) | [Match feedback to the right video and captions](https://xixihhhh.github.io/tools/hotclip/) |
| Plan a short drama · 短剧预剪 | [Dramake](https://github.com/xixihhhh/ai-short-drama-skill) | [Render a local rough cut](https://github.com/xixihhhh/ai-short-drama-skill/tree/main/examples/quick-try) |
| Convert a timeline · 工程互转 | [CutBridge](https://github.com/xixihhhh/cutbridge) | [Test an audio offset with verify-sync](https://github.com/xixihhhh/cutbridge/tree/v0.5.0/examples/verify-sync) |
| Reuse a node graph · 节点工作流 | [NodeReel](https://github.com/xixihhhh/nodereel) | [Export a local MP4 and ZIP](https://xixihhhh.github.io/tools/nodereel/) |
| Edit a screen demo · 录屏运镜 | [ScreenForge](https://github.com/xixihhhh/screenforge) | [Mask a region before zooming](https://xixihhhh.github.io/tools/screenforge/) |
| Route media requests · 媒体网关 | [MuxGate](https://github.com/xixihhhh/muxgate) | [Start with the local dry run](https://xixihhhh.github.io/tools/muxgate/) |

[Reproduce the jump-cut and timeline tests](https://xixihhhh.github.io/benchmarks/timeline-fidelity/) · [ScreenForge vs Screen Studio](https://xixihhhh.github.io/alternatives/screen-studio/) · [Offline walkthrough](https://xixihhhh.github.io/workflows/video-pipeline/)

## Engineering Tools

- [MCPTape](https://github.com/xixihhhh/mcptape) · Inspect an MCP configuration and generate a [local audit report](https://xixihhhh.github.io/tools/mcptape/).
- [UIProof](https://github.com/xixihhhh/uiproof) · Compare browser states in a [real before-and-after report](https://xixihhhh.github.io/uiproof/assets/demo-report.html).

## Labs — Offline Everyday Utilities

Open a sample in the browser. Let the first load finish before trying offline mode.

先用内置样例试用。首次加载并缓存完成后可断网操作，外部资源请求计数无法测量上传字节。

| Browser tool | Try it | Source |
|---|---|---|
| CleanScan · 净扫台 | [Clean up a worksheet](https://xixihhhh.github.io/cleanscan/) | [Code](https://github.com/xixihhhh/cleanscan) |
| SubHunter · 刺客猎手 | [Find recurring payments](https://xixihhhh.github.io/subhunter/) | [Code](https://github.com/xixihhhh/subhunter) |
| FapiaoDesk · 报销台 | [Review invoice duplicates](https://xixihhhh.github.io/fapiaodesk/) | [Code](https://github.com/xixihhhh/fapiaodesk) |
| CullDesk · 挑片台 | [Compare burst photos](https://xixihhhh.github.io/culldesk/) | [Code](https://github.com/xixihhhh/culldesk) |
| LoopDeck · 扒练台 | [Loop a practice section](https://xixihhhh.github.io/loopdeck/) | [Code](https://github.com/xixihhhh/loopdeck) |
| ThumbLab · 封测实验室 | [Inspect thumbnail safe zones](https://xixihhhh.github.io/thumblab/) | [Code](https://github.com/xixihhhh/thumblab) |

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
