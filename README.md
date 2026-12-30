<h1 align="center">Awesome Realtime Computer-Use Agents</h1>

<p align="center">
  Watch the screen. Listen while you talk. Act before the moment passes.
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs welcome"></a>
</p>

A realtime computer-use agent keeps watching and listening while it thinks, speaks and operates the computer. This list covers open-source agents in the style of OpenAI Skydive, the benchmarks that test them, and the papers behind them.

## Contents

- [OpenAI Skydive](#openai-skydive)
- [Open-Source Systems](#open-source-systems)
  - [Harnesses Around Existing Models](#harnesses-around-existing-models)
  - [Trained Realtime Models](#trained-realtime-models)
  - [Proactive Help and Memory](#proactive-help-and-memory)
- [Benchmarks](#benchmarks)
- [Papers](#papers)
  - [Duplex and Realtime Models](#duplex-and-realtime-models)
  - [Proactive Agents](#proactive-agents)
  - [Faster Agents](#faster-agents)
  - [Surveys](#surveys)
- [Tools for Building Your Own](#tools-for-building-your-own)
- [Contributing](#contributing)

**Companion pages:** [System notes](SYSTEMS.md) explain how each system works · [Benchmark results](BENCHMARKS.md) collect reported scores · [Visual background study](diagrams/skydive-background.html) shows the main mechanisms in diagrams (download it and open it in a browser)

## OpenAI Skydive

Skydive launched on 14 December 2026 and is the reference point for most systems below. It follows live screen video and voice, and it can start acting while you are still speaking.

- **Official:** [Launch post](https://openai.com/index/meet-skydive/) · [Help page](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) · [System card appendix](https://deploymentsafety.openai.com/gpt-6-1-terra/skydive)
- **Independent analysis:** [skydive-reverse-engineering](https://github.com/aezizhu/skydive-reverse-engineering) · [inside-skydive](https://github.com/ClementineY/inside-skydive)
- **Use the app with another agent:** [SkyBridge](https://github.com/OpenGCUA/SkyBridge) connects the official Skydive app to your own agent

## Open-Source Systems

Several unrelated projects are called Open Skydive or OpenSkydive, so check the owner.

### Harnesses Around Existing Models

These systems build the agent around models that already exist.

<table>
<thead>
<tr><th align="left">System</th><th align="left">Core idea</th><th align="left">Links</th></tr>
</thead>
<tbody>
<tr><td colspan="3" align="center"><b>Multi-Model Systems</b></td></tr>
<tr>
<td><b>Freefall</b></td>
<td>A planner streams commands through a safety gate while a small decision model makes quick judgments</td>
<td><a href="https://github.com/walidboulanouar/freefall">Code</a> · <a href="https://freefall.run">Website</a></td>
</tr>
<tr>
<td><b>SGLive</b></td>
<td>A text-only router runs simple commands itself and calls a vision executor for the rest</td>
<td><a href="https://github.com/sgl-project/sglang-omni/tree/main/examples/sglive">Code</a> · <a href="https://github.com/sgl-project/sglang-omni/blob/main/examples/sglive/docs/RESULTS.md">Results</a> · <a href="https://github.com/sgl-project/sglang-omni/issues/5370">Roadmap</a></td>
</tr>
<tr>
<td><b>OpenSky</b></td>
<td>Simple voice commands run locally with no model call; harder ones go to a vision model</td>
<td><a href="https://github.com/saadkamal/opensky">Code</a> · <a href="https://saadkamal.github.io/opensky/inside-opensky/">Blog</a></td>
</tr>
<tr>
<td><b>DeskDive</b></td>
<td>One background process routes work to five swappable roles: speech, planning, decisions, motor and verification</td>
<td><a href="https://github.com/lymvista/DeskDive">Code</a> · <a href="https://lymvista.github.io/DeskDive/notes/v0-4-architecture/">Blog</a> · <a href="https://github.com/lymvista/DeskDive/blob/main/docs/architecture.md">Design</a></td>
</tr>
<tr>
<td><b>Doppio</b></td>
<td>A fast model picks one visible control; a reasoning model takes uncertain or multi-step work</td>
<td><a href="https://github.com/bigai-nlco/Doppio">Code</a> · <a href="https://github.com/bigai-nlco/Doppio/blob/main/docs/architecture.md">Design</a> · <a href="https://huggingface.co/bigai-nlco/doppio-turn-detector-v1-mini">Weights</a> (turn detector)</td>
</tr>
<tr>
<td><b>Open Skydive</b> (Steelman Labs)</td>
<td>A large model writes the plan and a 0.8B action model moves the mouse</td>
<td><a href="https://github.com/Steelman-Labs/open-skydive">Code</a> · <a href="https://github.com/Steelman-Labs/dexter">Dexter-1</a> · <a href="https://huggingface.co/SteelmanLabs/Dexter-1-0.8B">Weights</a></td>
</tr>
<tr>
<td><b>NanoSkydive</b></td>
<td>A decision model acts at once and an instruction model reviews the result, in about 900 lines</td>
<td><a href="https://github.com/TianyuCodings/NanoSkydive">Code</a></td>
</tr>
<tr><td colspan="3" align="center"><b>Single-Model Systems</b></td></tr>
<tr>
<td><b>MiniSkydive</b></td>
<td>One model acts first, then verifies and plans over the same context</td>
<td><a href="https://github.com/MiG-NJU/MiniSkydive">Code</a> · <a href="https://arxiv.org/abs/2612.35593">Paper</a> · <a href="https://miniskydive.github.io">Project page</a></td>
</tr>
<tr>
<td><b>FlashCUA</b></td>
<td>Fast inference, short actions and partial screen uploads bring one turn to about 100 ms</td>
<td><a href="https://github.com/Pranjal2041/FlashCUA">Code</a> · <a href="https://cmu-l3.github.io/blog/2026/flashcua/">Blog</a></td>
</tr>
<tr>
<td><b>Open Skydive</b> (Anil-matcha)</td>
<td>A planner receives only changed screens, and each command runs as soon as its line is complete</td>
<td><a href="https://github.com/Anil-matcha/open-skydive">Code</a></td>
</tr>
<tr>
<td><b>iCode Dive</b></td>
<td>One realtime model sees, hears and calls tools under a policy layer, and can hand work to a coding agent</td>
<td><a href="https://github.com/icodehq/icode-dive">Code</a> · <a href="https://icodehq.github.io/icode-dive/blog/why-a-harness/">Blog</a> · <a href="https://icodehq.github.io/icode-dive/architecture/">Design</a></td>
</tr>
<tr><td colspan="3" align="center"><b>Action Control and Safety</b></td></tr>
<tr>
<td><b>Dive Makeup</b></td>
<td>The planner only proposes; a separate broker process checks, executes and can undo actions</td>
<td><a href="https://github.com/web-casa/divemakeup">Code</a> · <a href="https://github.com/web-casa/divemakeup/blob/main/docs/adr/0001-architecture-baseline.md">Design</a> · <a href="https://dive.makeup">Website</a></td>
</tr>
<tr>
<td><b>Open Skydive</b> (Valen Team)</td>
<td>A virtual pointer shows each target first, and verified low-risk steps can run automatically</td>
<td><a href="https://github.com/Valen-Team/open-skydive">Code</a> · <a href="https://valen-team.github.io/open-skydive/">Docs</a> · <a href="https://huggingface.co/spaces/Valen-Team/Open-Skydive">Demo</a></td>
</tr>
<tr>
<td><b>localdive</b></td>
<td>A local model scores a short list of actions and asks you when its confidence is low</td>
<td><a href="https://github.com/EschatiaLabs/localdive">Code</a> · <a href="https://github.com/EschatiaLabs/localdive/blob/main/docs/architecture.md">Design</a> · <a href="https://localdive.info">Website</a></td>
</tr>
<tr>
<td><b>OpenSkydive</b> (Mars-CRM-Agent)</td>
<td>An agent sends a whole plan in one MCP call, and each step is checked locally</td>
<td><a href="https://github.com/Mars-CRM-Agent/OpenSkydive">Code</a> · <a href="https://openskydive.bot">Website</a></td>
</tr>
<tr>
<td><b>vicfei/Skydive</b></td>
<td>Any model proposes actions; a Rust core permits, dispatches and records them</td>
<td><a href="https://github.com/vicfei/Skydive">Code</a> · <a href="https://github.com/vicfei/Skydive/blob/main/docs/architecture/design.md">Design</a></td>
</tr>
<tr><td colspan="3" align="center"><b>Language and Mobile Versions</b></td></tr>
<tr>
<td><b>StarDive</b> (formerly SeedDive)</td>
<td>Adapts Freefall to Mandarin voice control with Doubao and Qwen models</td>
<td><a href="https://github.com/starixs/StarDive">Code</a> · <a href="https://starixs.github.io/StarDive/">Website</a></td>
</tr>
<tr>
<td><b>Jiwa</b></td>
<td>Takes Hindi, English and Hinglish voice commands, and runs simple ones without an API key</td>
<td><a href="https://github.com/AryaBandhu/jiwa">Code</a></td>
</tr>
<tr>
<td><b>Freedive</b></td>
<td>Reads and operates Android apps through the accessibility service</td>
<td><a href="https://github.com/LarryWg/freedive">Code</a> · <a href="https://larrywg.github.io/freedive/">Demos</a></td>
</tr>
</tbody>
</table>

More clones, clients and tools are in [awesome-skydive-agents](https://github.com/RealtimeAgents/awesome-skydive-agents), a fuller directory and a discovery source for this list.

### Trained Realtime Models

These systems train the realtime behavior into the model and ship a harness to run it.

| System | Core idea | Links |
|:--|:--|:--|
| **AmphionLive** | A voice model talks and calls tools while a backend agent does longer work | [Code](https://github.com/AmphionTeam/AmphionLive) · [Paper](https://arxiv.org/abs/2612.13684) · [Design](https://github.com/AmphionTeam/AmphionLive/blob/main/docs/architecture/desktop.md) · [Weights](https://huggingface.co/AmphionLive) |
| **SkyDuplex** | One 4B model learns when to wait, think, speak and act | [Code](https://github.com/lose4578/skyduplex) · [Weights](https://huggingface.co/Traly/SkyDuplex-Qwen3.5-4B) |
| **OpenSkydive-9B** | A motor model turns recent frames into the next 200 ms of mouse and keyboard input | [Code](https://github.com/approximatelabs/OpenSkydive) · [Website](https://openskydive.ai) · [Weights](https://huggingface.co/approximatelabs/OpenSkydive-9B-preview) |
| **TickCUA** | Stores a visual key when a job briefly changes status and uses it to find the report after sorting | [Code](https://huggingface.co/sungguk/TickCUA-0.2M) · [Paper](https://arxiv.org/abs/2612.44286) · [Demo](https://sunggukcha.github.io/tickcua/) · [Data](https://huggingface.co/datasets/sungguk/TickCUA-Boards) |

### Proactive Help and Memory

These systems use past activity to offer help or recall earlier work.

| System | Core idea | Links |
|:--|:--|:--|
| **Coco** | A local observer learns when help is welcome, then wakes a stronger agent | [Code](https://github.com/collaborative-agents/coco) · [Paper](https://arxiv.org/abs/2611.13457) · [Project page](https://nvlabs.github.io/deep-personalization/) · [Hugging Face](https://huggingface.co/collaborative-agents) |
| **MineContext** | Turns captured screenshots into summaries, tips and to-dos | [Code](https://github.com/volcengine/MineContext) · [Design](https://github.com/volcengine/MineContext/blob/main/src/architecture-overview.md) |
| **Memory for Skydive** | Recalls earlier work before a task and saves the result afterwards, for five open agents | [Code](https://github.com/HUST-AI-HYZ/memory-for-skydive) |

## Benchmarks

Newest first within each topic. [Benchmark results](BENCHMARKS.md) lists reported scores.

<table>
<thead>
<tr><th align="left">Date</th><th align="left">Benchmark</th><th align="left">What it measures</th></tr>
</thead>
<tbody>
<tr><td colspan="3" align="center"><b>Computer Use and Realtime Control</b></td></tr>
<tr>
<td>2026‑12</td>
<td><a href="https://github.com/MiG-NJU/MiniSkydive/tree/main/skydive-arena">Skydive-Arena</a></td>
<td>13 interactive desktop tasks in five categories, introduced with MiniSkydive</td>
</tr>
<tr>
<td>2026‑12</td>
<td><a href="https://arxiv.org/abs/2612.32416">DuplexCUA-Bench</a></td>
<td>Spoken goal changes, side talk and stop requests across 15 web and 14 macOS apps</td>
</tr>
<tr>
<td>2026‑12</td>
<td><a href="https://arxiv.org/abs/2612.26760">DuplexGUI</a></td>
<td>Responsiveness, proactivity and task coordination on web, mobile and desktop</td>
</tr>
<tr>
<td>2026‑10</td>
<td><a href="https://arxiv.org/abs/2610.37567">Gym-Anything-RT</a></td>
<td>100 realtime minigames that can also be paused or slowed</td>
</tr>
<tr>
<td>2026‑10</td>
<td><a href="https://arxiv.org/abs/2610.22155">Realtime-Bench</a></td>
<td>Dynamic tasks under a wall clock, a paused clock and a token clock</td>
</tr>
<tr>
<td>2026‑04</td>
<td><a href="https://arxiv.org/abs/2604.00892">InterruptBench</a></td>
<td>Additions, revisions and retractions during web navigation</td>
</tr>
<tr>
<td>2025‑07</td>
<td><a href="https://xlang.ai/blog/osworld-verified">OSWorld-Verified</a></td>
<td>Verified release of OSWorld</td>
</tr>
<tr>
<td>2024‑04</td>
<td><a href="https://arxiv.org/abs/2404.07972">OSWorld</a></td>
<td>Open-ended tasks in real computer environments</td>
</tr>
<tr><td colspan="3" align="center"><b>Voice and Audio-Visual Interaction</b></td></tr>
<tr>
<td>2026‑12</td>
<td><a href="https://arxiv.org/abs/2612.30293">AICC Bench</a></td>
<td>Whether a voice assistant searches when evidence is missing and delivers the correct spoken answer by a deadline</td>
</tr>
<tr>
<td>2026‑12</td>
<td><a href="https://arxiv.org/abs/2612.14354">DuplexWorld-Omni</a></td>
<td>360 three-stage tasks in five simulated environments, including computer use</td>
</tr>
<tr>
<td>2026‑12</td>
<td><a href="https://arxiv.org/abs/2612.11004">AV-DuplexBench</a></td>
<td>845 clips that test when to change behavior and when to preserve it</td>
</tr>
<tr>
<td>2026‑11</td>
<td><a href="https://arxiv.org/abs/2611.12118">Joi-Bench-Task</a></td>
<td>Task tracking through request changes and interruptions</td>
</tr>
<tr>
<td>2026‑11</td>
<td><a href="https://arxiv.org/abs/2611.02430">InteractionBench</a></td>
<td>Timing, spoken-task accuracy, whisper and volume, and long-conversation groundedness</td>
</tr>
<tr>
<td>2026‑10</td>
<td><a href="https://arxiv.org/abs/2610.28405">DIVE</a></td>
<td>525 samples on proactive intervention, continuous engagement and coordination</td>
</tr>
<tr>
<td>2026‑09</td>
<td><a href="https://arxiv.org/abs/2609.38867">Talk2Agent</a></td>
<td>How much task information survives the voice interface of a computer-use agent</td>
</tr>
<tr>
<td>2026‑05</td>
<td><a href="https://arxiv.org/abs/2605.26485">OmniInteract</a></td>
<td>250 videos with 1,430 timed response slots</td>
</tr>
<tr>
<td>2026‑04</td>
<td><a href="https://arxiv.org/abs/2604.04847">Full-Duplex-Bench-v3</a></td>
<td>Multi-step tool use from real speech with disfluencies</td>
</tr>
<tr><td colspan="3" align="center"><b>Proactive Assistance</b></td></tr>
<tr>
<td>2026‑11</td>
<td><a href="https://arxiv.org/abs/2611.13457">OSWorld-Persona</a></td>
<td>Personalized proactive assistance, introduced with Coco</td>
</tr>
<tr>
<td>2026‑03</td>
<td><a href="https://arxiv.org/abs/2603.08013">PIRA-Bench</a></td>
<td>Intent recommendation from noisy, interleaved screen activity</td>
</tr>
<tr>
<td>2026‑02</td>
<td><a href="https://arxiv.org/abs/2602.04482">ProAgentBench</a></td>
<td>Timing and content of help over 500+ hours of real sessions</td>
</tr>
</tbody>
</table>

## Papers

One line per paper, newest first.

### Duplex and Realtime Models

| Date | Paper | Core idea |
|:--|:--|:--|
| 2026‑12 | [MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction](https://arxiv.org/abs/2612.35593) | One model acts first and verifies afterwards, over a shared context |
| 2026‑12 | [AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent](https://arxiv.org/abs/2612.13684) | A voice model stays in conversation while a backend agent works |
| 2026‑11 | [Duopra: From Full-Duplex Conversation to Full-Duplex Agency](https://arxiv.org/abs/2611.25773) | Trains a duplex model to call tools on time and revise calls after corrections |
| 2026‑09 | [LLMs are General Asynchronous Agents](https://arxiv.org/abs/2609.35427) | Runs inference as coroutines with overlapping memory, without task-specific training |
| 2026‑09 | [Realtime-Venus: A full-duplex interaction system with asynchronous delegation](https://arxiv.org/abs/2609.13814) | Two 9B models, one for speech and one for audio and video, hand tasks to an asynchronous harness |
| 2026‑09 | [Multimodal Duplex Interaction Agent](https://arxiv.org/abs/2609.08977) (Gander) · [code](https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent) | A live interaction model works with a separate reasoning model |
| 2026‑08 | [MOSS-VL Technical Report](https://arxiv.org/abs/2608.15045) · [code](https://github.com/OpenMOSS/MOSS-VL) | Takes in new frames while it generates, through gated cross-attention |
| 2026‑08 | [Aero Realtime: Fully Aligned Input-Output Streams for Low-Latency Streaming Multimodal Generation](https://arxiv.org/abs/2608.08469) | Input and output advance together on one time grid of about 80 ms |
| 2026‑06 | [JoyAI-VL-Interaction: Real-Time Vision-Language Interaction Intelligence](https://arxiv.org/abs/2606.14777) · [code](https://github.com/jd-opensource/JoyAI-VL-Interaction) | Chooses each second to speak, stay silent or delegate |
| 2026‑06 | [DuplexOmni: Real-Time Listening, Seeing, Thinking, and Speaking for Full-Duplex Interaction](https://arxiv.org/abs/2606.09186) | Joins a live interaction layer to a pluggable thinking layer |
| 2026‑04 | [MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction](https://arxiv.org/abs/2604.27393) · [code](https://github.com/OpenBMB/MiniCPM-V) | A 9B model sees, listens and speaks on a shared time axis |
| 2024‑09 | [Moshi: a speech-text foundation model for real-time dialogue](https://arxiv.org/abs/2410.00037) · [code](https://github.com/kyutai-labs/moshi) | Models its own speech and the user's as parallel streams |

### Proactive Agents

| Date | Paper | Core idea |
|:--|:--|:--|
| 2026‑11 | [Deep Personalization: Continuous Context Observation for Local Proactive Agents](https://arxiv.org/abs/2611.13457) (Coco) | A local observer learns when each user wants help |
| 2026‑09 | [PrecogUI: Proactive GUI Agents via Pre-cognitive Simulation and Experience Retrieval](https://arxiv.org/abs/2609.36923) | Forecasts the next screen and recalls past failures |
| 2026‑04 | [PASK: Toward Intent-Aware Proactive Agents with Long-Term Memory](https://arxiv.org/abs/2604.08000) · [code](https://github.com/xzf-thu/Pask) | Detects needs as they arise, with long-term memory |
| 2025‑05 | [Creating General User Models from Computer Use](https://arxiv.org/abs/2505.10831) (GUM) · [code](https://github.com/GeneralUserModels/gum) | Builds confidence-weighted statements about the user from everyday activity |
| 2024‑10 | [Proactive Agent: Shifting LLM Agents from Reactive Responses to Active Assistance](https://arxiv.org/abs/2410.12361) · [code](https://github.com/thunlp/ProactiveAgent) | Trains a reward model on which predictions people accept or reject |

### Faster Agents

| Date | Paper | Core idea |
|:--|:--|:--|
| 2026‑12 | [Eidolon: Accelerating OS Agent Serving with Speculative Action Execution](https://arxiv.org/abs/2612.21689) | Runs the likely next action in a forked desktop while the model is still thinking |
| 2026‑12 | [Action Decision Models for Computer Use](https://arxiv.org/abs/2612.11711) | Learns which of several candidate actions makes more progress |
| 2026‑12 | [HybridSpec-CUA: Accelerating Long-Horizon Computer-Use Agents with Hybrid Interfaces via Irreversibility-Aware Speculation](https://arxiv.org/abs/2612.00870) | Lets a weak model go ahead and holds back steps that look irreversible |
| 2026‑10 | [GUIFlow: Temporal Redundancy-Aware Incremental Inference for GUI Agents](https://arxiv.org/abs/2610.34959) | Updates only what changed between steps |
| 2026‑09 | [PastForward: Faster On-Device GUI Agents via Computational Experience Reuse](https://arxiv.org/abs/2609.32166) | Reuses outputs and screen transitions from earlier tasks on the device |
| 2026‑07 | [Why Are GUI Agents Correct but Late? Decode on the Decision-Time Critical Path, Tested with Pre-Compiled Policy Trees](https://arxiv.org/abs/2607.28399) (AAPT) | Prepares a tree of responses while the screen is idle |

### Surveys

- 2026‑09 · [Evaluating Real-Time Voice Agents: A Survey from Component Quality to Grounded Outcomes](https://arxiv.org/abs/2609.30798)
- 2026‑09 · [Efficient GUI Agents: A Systems Survey of Observation, Memory, Action, and Runtime Optimization](https://arxiv.org/abs/2609.02309)

## Tools for Building Your Own

Parts you can combine into a realtime agent, listed by the job they do.

| Job | Tools |
|:--|:--|
| **Call a hosted realtime model** | [Gemini Live](https://ai.google.dev/gemini-api/docs/live) · [OpenAI Realtime](https://platform.openai.com/docs/guides/realtime) · [Qwen-Omni-Realtime](https://www.alibabacloud.com/help/en/model-studio/realtime) |
| **Serve a model yourself** | [SGLang-Omni](https://github.com/sgl-project/sglang-omni) for interactive multimodal models · [CTI](https://github.com/mit-han-lab/cti-engine) for serving and fine-tuning one model on one GPU |
| **Read and control the desktop** | [Cua](https://github.com/trycua/cua) for drivers and sandboxes · [OmniParser](https://github.com/microsoft/OmniParser) for turning screenshots into elements |
| **Record and remember activity** | [Screenpipe](https://github.com/screenpipe/screenpipe) for continuous local recording · [MIRIX](https://github.com/Mirix-AI/MIRIX) for memory of on-screen activity · [Mem0](https://arxiv.org/abs/2504.19413) for salient facts |

## Contributing

Additions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
