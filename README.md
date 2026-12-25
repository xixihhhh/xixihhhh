<p align="center">
  <a href="https://xixihhhh.github.io/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
      <img alt="Open AI Video Suite by xixihhhh" src="./assets/banner-light.svg" width="100%" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://xixihhhh.github.io/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-stats-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/suite-stats-light.svg" />
      <img alt="Live GitHub Stars, Forks, and Release Downloads across ClipForge, HotClip, and Dramake" src="./assets/suite-stats-light.svg" width="100%" />
    </picture>
  </a>
</p>

<p align="center">
  Building open-source, local-first AI video tools for creators and coding agents.<br />
  专注开源、本地优先、无水印的 AI 视频生产工具链。
</p>

<p align="center">
  <a href="https://xixihhhh.github.io/"><strong>Suite Hub</strong></a>
  &nbsp;·&nbsp;
  <a href="https://xixihhhh.github.io/zh.html">中文官网</a>
  &nbsp;·&nbsp;
  <a href="https://xixihhhh.github.io/clipforge/">ClipForge</a>
  &nbsp;·&nbsp;
  <a href="https://xixihhhh.github.io/hotclip/">HotClip</a>
  &nbsp;·&nbsp;
  <a href="https://xixihhhh.github.io/ai-short-drama-skill/">Dramake</a>
</p>

---

## The Open AI Video Suite

Three independent repositories covering highlight extraction, short-drama direction, and e-commerce short-video production — sharing one open interchange format (`shot-manifest.json` v1.0).

| Project | Role & Capabilities | Surfaces | Live Status |
| :--- | :--- | :--- | :--- |
| **[ClipForge](https://github.com/xixihhhh/clipforge)**<br />[Website ↗](https://xixihhhh.github.io/clipforge/) | **AI E-Commerce & UGC Short-Video Factory**<br />Product-locked image-to-video, 10 kinetic overlay cards, local TTS & lip-sync, N×M A/B variant matrix, and Jianying/CapCut drafts. | Next.js · Electron<br />Docker · CLI<br />MCP · Skill | [![Stars](https://img.shields.io/github/stars/xixihhhh/clipforge?style=flat-square&label=stars&color=1D4ED8)](https://github.com/xixihhhh/clipforge/stargazers)<br />[![Release](https://img.shields.io/github/v/release/xixihhhh/clipforge?style=flat-square&label=release&color=374151)](https://github.com/xixihhhh/clipforge/releases/latest)<br />[![License](https://img.shields.io/github/license/xixihhhh/clipforge?style=flat-square&color=374151)](https://github.com/xixihhhh/clipforge/blob/main/LICENSE) |
| **[HotClip](https://github.com/xixihhhh/hotclip)**<br />[Website ↗](https://xixihhhh.github.io/hotclip/) | **Local-First Open-Source Opus Clip Alternative**<br />10-signal multimodal evidence chain, live-chat/danmaku heat, local ASR, multi-segment stitching, 9:16 auto-reframe, FCPXML v1.10 & Jianying export. | Electron Desktop<br />Headless CLI<br />MCP · Skill | [![Stars](https://img.shields.io/github/stars/xixihhhh/hotclip?style=flat-square&label=stars&color=D9441A)](https://github.com/xixihhhh/hotclip/stargazers)<br />[![Release](https://img.shields.io/github/v/release/xixihhhh/hotclip?style=flat-square&label=release&color=374151)](https://github.com/xixihhhh/hotclip/releases/latest)<br />[![License](https://img.shields.io/github/license/xixihhhh/hotclip?style=flat-square&color=374151)](https://github.com/xixihhhh/hotclip/blob/main/LICENSE) |
| **[Dramake](https://github.com/xixihhhh/ai-short-drama-skill)**<br />[Website ↗](https://xixihhhh.github.io/ai-short-drama-skill/) | **AI Short-Drama Director Skill for Coding Agents**<br />Script adaptation, character/prop/voice bibles, dual-timescale storyboards, multi-model routing, 4-gate anti-slop QA & offline Python delivery toolchain. | Agent Skills<br />Python CLI<br />EDL · Jianying | [![Stars](https://img.shields.io/github/stars/xixihhhh/ai-short-drama-skill?style=flat-square&label=stars&color=0F766E)](https://github.com/xixihhhh/ai-short-drama-skill/stargazers)<br />[![Release](https://img.shields.io/github/v/release/xixihhhh/ai-short-drama-skill?style=flat-square&label=release&color=374151)](https://github.com/xixihhhh/ai-short-drama-skill/releases/latest)<br />[![License](https://img.shields.io/github/license/xixihhhh/ai-short-drama-skill?style=flat-square&color=374151)](https://github.com/xixihhhh/ai-short-drama-skill/blob/main/LICENSE) |

---

## Connected by `shot-manifest.json` v1.0

Use any tool standalone, or chain **`HotClip → Dramake → ClipForge`** through the versioned `shot-manifest.json` interchange contract: extract highlights from long footage in HotClip, expand and gate storyboards in Dramake, then batch-render product-locked variants and NLE drafts in ClipForge.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-flow-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/suite-flow-light.svg" />
    <img alt="HotClip to Dramake to ClipForge pipeline connected by shot-manifest.json v1.0" src="./assets/suite-flow-light.svg" width="100%" />
  </picture>
</p>

---

## Quick Start for AI Agents & Creators

### Desktop Install (macOS & Windows)

```bash
# macOS (Apple Silicon) via Homebrew Cask
brew install --cask xixihhhh/tap/clipforge
brew install --cask xixihhhh/tap/hotclip
```

```powershell
# Windows via Scoop
scoop bucket add xixihhhh https://github.com/xixihhhh/scoop-bucket
scoop install xixihhhh/clipforge xixihhhh/hotclip
```

### Coding Agents (Skills, Plugins & MCP)

All three repositories ship standard `SKILL.md` packages alongside native plugin manifests for **Claude Code** (`.claude-plugin/marketplace.json`), **OpenAI Codex** (`.agents/plugins/marketplace.json`), **Cursor**, and **MCP**.

```bash
# Install Agent Skills via skills.sh
npx skills add xixihhhh/clipforge
npx skills add xixihhhh/hotclip
npx skills add xixihhhh/ai-short-drama-skill --skill dramake-en

# Chinese-default Dramake director skill
npx skills add xixihhhh/ai-short-drama-skill --skill dramake
```

Claude Code native plugin marketplace:

```text
/plugin marketplace add xixihhhh/clipforge
/plugin marketplace add xixihhhh/hotclip
/plugin marketplace add xixihhhh/ai-short-drama-skill
```

---

## Design Principles

| Principle | Commitment |
| :--- | :--- |
| **Local-First** | Source footage, ASR transcripts, renders, and project files stay on your own machine. No mandatory cloud uploads. |
| **Strict BYOK** | Bring your own provider keys or run 100% offline with local models (Ollama, local ASR/TTS, ComfyUI / WanGP, FFmpeg). |
| **Zero Watermark** | No watermarks, no expiring monthly credit quotas, no arbitrary duration caps, and no account paywalls. |
| **Open Formats** | Every stage hands off via `shot-manifest.json` v1.0, editable Jianying/CapCut drafts, FCPXML v1.10, CMX 3600 EDL, and UTF-8 SRT. |
