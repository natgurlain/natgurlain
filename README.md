<div align="center">
  <img src="assets/hero-banner.svg" alt="Nat Gurlain (@natgurlain) — AI Agents, Local LLM Serving, and Local-First Tools" width="100%">
</div>

<p align="center">
  <a href="https://natgurlain.com"><img src="https://img.shields.io/badge/Site-natgurlain.com-a78bfa?style=for-the-badge&logo=googlechrome&logoColor=white" alt="natgurlain.com"></a>
  <a href="https://x.com/natgurlain"><img src="https://img.shields.io/badge/X-@natgurlain-000000?style=for-the-badge&logo=x&logoColor=white" alt="X"></a>
  <a href="https://natgurlain.substack.com"><img src="https://img.shields.io/badge/Substack-natgurlain-FF6719?style=for-the-badge&logo=substack&logoColor=white" alt="Substack"></a>
</p>

## Who I Am

Software engineer building AI agent systems, local LLM serving infrastructure, local-first tools, and AI products.

I focus on software that keeps you in control: agents with explicit approval cards and kill switches, reproducible single- and multi-GPU model setups pinned by commit and sha256, and zero-bloat macOS and browser tools that stay on your device.

---

## Projects

### 1. AI Agents & DeepSeek Harness

| Project | What It Does |
|---|---|
| [**Seraph**](https://seraph.quest) ([Repo](https://github.com/seraph-quest/seraph)) | Workspace-first AI assistant with long-term memory, proactive scheduling, tool and browser use, and an operator cockpit. |
| [**MAAS**](https://github.com/neurion-ai/maas) | Codex-first control plane for supervising autonomous coding agents with governed runs, explicit review and recovery, project memory, and full traces. |
| [**dsh-browser-agent**](https://github.com/natgurlain/dsh-browser-agent) | Browser extension + DeepSeek Harness plugin for real browser automation with approval cards, a kill switch, and rules that assume web pages are hostile. |
| [**dsh-remote**](https://github.com/natgurlain/dsh-remote) | SSH remote development for DeepSeek Harness: UI, models, and keys stay local while files, shell, search, and sandbox run on a remote host. |
| [**dsh-dreaming**](https://github.com/natgurlain/dsh-dreaming) | Memory consolidation for DeepSeek Harness that synthesizes past sessions into reviewed, versioned memory. |
| [**dsh-self-context**](https://github.com/natgurlain/dsh-self-context) | Graph-based context self-management as a DeepSeek Harness plugin. |
| [**dsh-hangar**](https://github.com/natgurlain/dsh-hangar) | GPU bay monitor, quota tracker, and model controls for Hangar inside DeepSeek Harness. |

<details>
<summary>9 more DeepSeek Harness plugins</summary>

- [**dsh-free-web-search**](https://github.com/natgurlain/dsh-free-web-search) — Free web-search provider for DeepSeek Harness (`ctx.web`) with Tavily, Brave, SearXNG, and keyless Wikipedia / Hacker News fallbacks.
- [**dsh-token-usage**](https://github.com/natgurlain/dsh-token-usage) — Token usage tracker aggregating every session by day, model, project, and workspace from DSH logs.
- [**dsh-approvals-relay**](https://github.com/natgurlain/dsh-approvals-relay) — Subagent approval cards in the lead conversation plus Mac or phone notifications while you are away.
- [**dsh-backup-model**](https://github.com/natgurlain/dsh-backup-model) — Automatic model failover when a local or primary model server cannot be reached.
- [**dsh-code-checker**](https://github.com/natgurlain/dsh-code-checker) — Surfaces type errors and missing imports to the agent immediately after an edit.
- [**dsh-dev-ports**](https://github.com/natgurlain/dsh-dev-ports) — Allocates dev server ports from your machine's port registry and exposes friendly URLs.
- [**dsh-health-check**](https://github.com/natgurlain/dsh-health-check) — Single-page diagnostic showing whether models, plugins, SSH hosts, and the browser work.
- [**dsh-prompt-improver**](https://github.com/natgurlain/dsh-prompt-improver) — Rewrites composer drafts using your project's real files and conversation context.
- [**dsh-queue-keeper**](https://github.com/natgurlain/dsh-queue-keeper) — Preserves queued conversation messages across DeepSeek Harness restarts.

</details>

### 2. Local LLM Serving & ML Research

| Project | What It Does |
|---|---|
| [**hangar**](https://github.com/natgurlain/hangar) | Serve open models on your own GPUs behind one OpenAI-compatible endpoint (`127.0.0.1:8081/v1`). Pinned TOML recipes with sha256 verification, per-GPU bays, swap on request, RTX 3090 tuned. |
| [**inkling-3090**](https://github.com/natgurlain/inkling-3090) | Pinned setup, OpenAI-compatible serving (384K context, vision), and reproducible `llamAmpere` vs. `maya-ik2` benchmarks on a single RTX 3090. |
| [**Kaggle Bible**](https://kaggle-bible.vercel.app) ([Repo](https://github.com/natgurlain/kaggle-bible)) | Evidence-backed field guide to Kaggle competitions covering validation, features, compute tradeoffs, failure modes, and what transfers. |
| [**awesome-llm-architectures**](https://github.com/natgurlain/awesome-llm-architectures) | Structured roadmap (48 implementation projects, 150-model catalog) for building language model architectures from scratch. |
| [**alpha-q**](https://github.com/natgurlain/alpha-q) | Deep reinforcement learning for Atari built step by step from DQN to Rainbow, with MLflow experiment tracking. |

### 3. Products

| Product | What It Does |
|---|---|
| [**Leitro**](https://leitro.xyz) | AI flashcards generated from your own material, with mnemonics for tricky parts and spaced repetition. |
| [**From The Greats**](https://fromthegreats.com) | Books recommended by great builders, investors, and thinkers, with every recommendation linked to its primary source. |
| [**StakeScope**](https://stakescope.app) | NEAR staking explorer to check stake, estimated rewards, validator health, and fees without connecting a wallet. |
| [**BrainFLOPS**](https://brainflops.xyz) | Interactive comparison of world AI compute against estimates of the compute needed to emulate a human brain, using Epoch AI data. |
| [**Certo**](https://github.com/natgurlain/certo) | Bonded refunds for paid AI agent API calls, verified on NEAR. |

### 4. Local-First Tools (macOS & Browser)

| Tool | What It Does |
|---|---|
| [**Utter**](https://github.com/natgurlain/utter) | Native Swift push-to-talk dictation for the macOS menu bar. Speech recognition runs 100% on-device; nothing is stored or sent anywhere. |
| [**WorkWall**](https://github.com/natgurlain/workwall) | Dependency-free browser extension that blocks distracting sites during focus hours, tracks active time, and measures the distraction reflex. |
| [**Hush**](https://github.com/natgurlain/hush) | Local, zero-library browser extension hiding feeds, Shorts, and trends on YouTube, X, Reddit, Facebook, Instagram, and LinkedIn. |
| [**Repaint**](https://github.com/natgurlain/repaint) | Restyle any website with your own CSS and a live editor; local-only, no account, no libraries. |
| [**Brace**](https://github.com/natgurlain/brace) | Collapsible JSON viewer and paste-and-format page with lossless numbers; local-only, no libraries. |

---

## The Stack

<div align="center">
  <img src="assets/stack.svg" alt="Nat Gurlain Local-First AI and Agent Stack" width="100%">
</div>

---

## Writing

- [**The Difference Between Knowing More and Being Smarter**](https://natgurlain.substack.com/p/the-difference-between-knowing-more) *(Apr 2026)*
- [All essays on Substack &rarr;](https://natgurlain.substack.com)

---

## Live GitHub Telemetry

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=natgurlain&amp;hide_border=true&amp;background=0a0a0b&amp;stroke=23232a&amp;ring=a78bfa&amp;fire=38bdf8&amp;currStreakLabel=a78bfa&amp;sideLabels=8b8b97&amp;dates=71717a&amp;currStreakNum=f4f4f5&amp;sideNums=f4f4f5">
    <img height="170" alt="GitHub streak" src="https://streak-stats.demolab.com?user=natgurlain&amp;hide_border=true">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=natgurlain&amp;theme=github_dark">
    <img height="170" alt="GitHub stats" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=natgurlain">
  </picture>
</p>

<p align="center">
  <sub>Local-first by default. Explicit approval for agents. Reproducible setups over vibes.</sub>
</p>
