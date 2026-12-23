# System notes

[README](README.md) · [Benchmarks](BENCHMARKS.md) · [Visual background study](diagrams/skydive-background.html)

How eleven open systems work at module level, with Skydive as the reference. The notes come from papers, documentation and source code read on 22 and 23 December 2026. None of the systems was run for this comparison. Shorter descriptions of 14 more projects are under [Other systems](#other-systems).

| System | Version read | Primary sources |
|---|---|---|
| Skydive | Launch documentation | [Launch post](https://openai.com/index/meet-skydive/), [help page](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) |
| SGLive | `0568458` | [Code](https://github.com/sgl-project/sglang-omni/tree/main/examples/sglive), [roadmap issue](https://github.com/sgl-project/sglang-omni/issues/5370) |
| Freefall | `67d3757` | [Code](https://github.com/walidboulanouar/freefall) |
| MiniSkydive | `ff8065f` | [Paper](https://arxiv.org/abs/2612.35593), [code](https://github.com/MiG-NJU/MiniSkydive) |
| FlashCUA | `98aa3f4` | [Blog](https://cmu-l3.github.io/blog/2026/flashcua/), [code](https://github.com/Pranjal2041/FlashCUA) |
| Doppio | `7442b48` | [Code](https://github.com/bigai-nlco/Doppio), [design](https://github.com/bigai-nlco/Doppio/blob/main/docs/architecture.md) |
| OpenSkydive (Mars-CRM-Agent) | `706cc28` | [Code](https://github.com/Mars-CRM-Agent/OpenSkydive) |
| Coco | `ed2d01a` | [Paper](https://arxiv.org/abs/2611.13457), [app](https://github.com/collaborative-agents/coco) |
| Memory for Skydive | `545b7ad` | [Code](https://github.com/HUST-AI-HYZ/memory-for-skydive), [evaluation](https://github.com/HUST-AI-HYZ/memory-for-skydive/blob/main/docs/evaluation.md) |
| OpenSkydive-9B | `2f2d22d` | [Code](https://github.com/approximatelabs/OpenSkydive) |
| SkyDuplex | `231ef86` | [Code](https://github.com/lose4578/skyduplex) |
| AmphionLive Desktop | `6b43961` | [Paper](https://arxiv.org/abs/2612.13684), [code](https://github.com/AmphionTeam/AmphionLive) |

## Comparison

| System | Acts mid-sentence | Interrupt and steer | Checks outcome | Asks before risk | Remembers sessions | Offers help |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|
| *Skydive (closed)* | ✅ | ✅ | – | ✅ | – | – |
| **Freefall** | ✅ | 🟠 | ✅ | ✅ | 🟠 | ❌ |
| **MiniSkydive** | ✅ | ✅ | ✅ | 🟠 | ✅ | 🟠 |
| **SGLive** | 🟠 | ✅ | ✅ | ✅ | ❌ | ❌ |
| **FlashCUA** | ❌ | ✅ | 🟠 | ❌ | ❌ | ❌ |
| **Doppio** | 🟠 | ✅ | ✅ | ✅ | ❌ | 🟠 |
| **OpenSkydive** (Mars-CRM-Agent) | 🟠 | ✅ | ✅ | 🟠 | 🟠 | ❌ |
| **AmphionLive Desktop** | ❌ | ✅ | 🟠 | ✅ | 🟠 | ❌ |
| **SkyDuplex** | ❌ | ✅ | 🟠 | 🟠 | ❌ | ❌ |
| **OpenSkydive-9B** | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ |
| **Coco** | ❌ | 🟠 | 🟠 | 🟠 | ✅ | ✅ |

✅ built in · 🟠 partial or conditional · ❌ not found in the sources read · – not documented (closed system)

**What the columns mean**

- **Acts mid-sentence:** a desktop action can run before the user finishes speaking.
- **Interrupt and steer:** new input can stop or redirect a running task.
- **Checks outcome:** the system looks at the screen again before it reports success.
- **Asks before risk:** a mechanism outside the model's own judgment holds consequential actions for approval.
- **Remembers sessions:** information from earlier sessions informs later ones.
- **Offers help:** the system can start an interaction from what it observes.

## Skydive (reference)

Screen video and voice go directly to GPT-6.1 Terra, which writes and draws on the screen and operates the desktop. It can start the first step while the user is still describing the task, and it keeps seeing the screen while its actions run. OpenAI reports that it is over 10 times faster than its earlier ChatGPT computer use. User input always has priority: moving the mouse takes over. The agent pauses before actions such as sending or permanent deletion, and a separate realtime monitor can block a response or action.

The official pages do not describe a planner, an outcome check, memory beyond custom instructions, or help that the user did not start.

## SGLive

**Mechanism.** A gateway sends each request down the cheapest path that can handle it. Exact phrases such as "undo" need no model call. For other requests, a text-only router (Qwen3.8-27B) picks one tool. It can open an app, press a key, switch a tab or type dictated text without a screenshot, ignore speech that is not a request, or choose `look`. Only `look` starts the executor, which turns a screenshot into a few action lines, runs each line as soon as it is complete, and repeats until the task is done. Both paths pass the same action gate. The roadmap states the rule: "models propose, the gateway authorizes, and the local executor acts."

**Evidence**

- *Acts mid-sentence, partial:* `gateway/listen_ahead.py` drafts the first step from partial transcripts and holds it until the utterance ends. It is off by default and limited to the browser executor.
- *Interrupt and steer:* speech onset pauses the executor. A revised request cancels the old task.
- *Checks outcome:* a "done" that follows actions must be confirmed on a fresh screenshot.
- *Asks first:* `confirm` in `gateway/executor.py` and `ask_confirm` in `gateway/server.py`.
- *Memory:* session state is cleared when the last client disconnects.

## Freefall

**Mechanism.** A small decision model answers bounded questions, such as whether speech is addressed to the agent, whether the plan is stale and whether the task is done. A planner writes one command per line. Each line passes a safety gate before it runs, and fresh frames return to the planner.

**Evidence**

- *Acts mid-sentence:* `on_intent(partial)` in `src/freefall/audio/voice.py`, wired in `cli.py`.
- *Interrupt and steer, partial:* saying "stop" ends the task, and any other new request is refused while a task runs (`src/freefall/server/session.py`). `_replan_watch` in `src/freefall/brain/loop.py` replans after an unexpected screen change. The optional Live mode also stops running actions when the user talks over it.
- *Checks outcome:* `_verify_done` in the same file.
- *Asks first:* the safety gate combines rules, a risk score and confirmation.
- *Memory, partial:* the Mac app stores recent tasks and stated preferences in `~/.freefall/memory.json` (`app/Sources/FreefallCore/Memory.swift`).

The MiniSkydive paper describes Freefall as stateless and without verification. The code at the commit above contains both a done check and a small memory, so this table follows the code.

## MiniSkydive

**Mechanism.** Perception and execution run as separate streams. One vision-language model serves two modes over the same context. System 1 acts without reasoning. System 2 runs after an action burst to verify and plan. Older context is compacted, while raw history stays on disk for recall.

**Evidence**

- *Acts mid-sentence:* `_EARLY_PARTIAL_SAFE_VERBS` in `agent/runtime.py` limits early actions to listed types, including any click. Other commands wait for the full sentence. The prompt also asks for one safe, reversible action.
- *Interrupt and steer:* new speech cancels pending commands.
- *Checks outcome:* System 2, in `agent/reflector.py`.
- *Asks first, partial:* prompt rules plus a shell-command blocklist. `api/skydive_session.py` handles a `confirm.reply` event, but no code that issues an approval request was found.
- *Memory:* `build_startup_digest` in `context/history_store.py` carries earlier sessions forward.
- *Unprompted, partial:* `proactive_screen_watch = true` in `config.toml` wakes the agent on screen changes. It does not learn when help is wanted.

## FlashCUA

**Mechanism.** An ordinary vision-language model (Qwen4-35B-A3B by default) looks at the newest screenshot, writes one short action and looks again. The authors report about 100 ms per turn. Changed tiles or H.265 video travel over one QUIC connection. NVFP4 weights, custom CUDA kernels and speculative decoding shorten inference. Actions use a compact language called RIL. Older screenshots are shrunk and prefilled again while the GPU is idle.

**Evidence**

- *Acts mid-sentence:* a sentence enters the context whole (`live/session.py`).
- *Interrupt and steer:* new words join the running context at the next frame. Escape stops the current action.
- *Checks outcome, partial:* the prompt asks the model to wait until each effect shows on the screen (`live/prompt.txt`). No separate check was found.
- *Asks first and memory:* no approval step or memory across sessions was found.

The live turn loop normally waits for the client to report an applied action before it uses a new frame (`live/README.md`), so turns overlap less than the pipeline allows.

## Doppio

**Mechanism.** Speech recognition and a turn detector run together at a pause, and intent prediction starts on the provisional transcript. The result is kept only if the user has finished. A fast decision model then tries to pick one visible control within a time limit, and a reasoning model takes uncertain or multi-step work. The Mac app checks each proposal before input.

**Evidence**

- *Acts mid-sentence, partial:* preparation starts at the pause, but input requires a committed user turn (`docs/safety.md`).
- *Interrupt and steer:* a new utterance cancels pending work and queued audio, and late results are ignored (`README.md`).
- *Checks outcome:* the controller checks fresh evidence across steps (`README.md`).
- *Asks first:* purchases, payments and administrator-level changes need confirmation (`docs/safety.md`).
- *Memory:* conversation context is cleared when the session ends. Only preferences and custom instructions remain (`docs/interface.md`).
- *Unprompted, partial:* **Proactive hints** is an optional setting that starts off (`docs/windows.md`).

## OpenSkydive (Mars-CRM-Agent)

**Mechanism.** Any agent can connect through two MCP tools, `observe` and `act`. One `act` call carries a whole plan. OpenSkydive runs it in a background window, checks wait conditions locally through accessibility text, frame hashes or a vision model, and replies once.

**Evidence**

- *Acts mid-sentence, partial:* in voice mode, a phrase such as "open Notes" at the start of a sentence opens the app early, and a change of mind quits it again (`docs/voice-early.md`). Everything else waits for the full sentence.
- *Interrupt and steer:* `/agent/steer` and `/agent/stop` control the built-in agent (`docs/built-in-agent.md`).
- *Checks outcome:* wait conditions in `src/engine.js`. A failed step ends the plan and returns a screenshot.
- *Asks first, partial:* the task API can hold input steps for approval (`docs/agent-task.md`).
- *Memory, partial:* the built-in planner sees the last eight runs (`docs/built-in-agent.md`). Agents connected over MCP do not.

## Coco

**Mechanism.** A small local observer watches the screen and input. It writes down what the user is doing, the likely intent and whether help is useful. Only a "yes" wakes the execution agent. The user's response, including moments the observer missed, becomes training signal for prompt evolution or LoRA updates during idle time.

**Evidence**

- *Interrupt and steer, partial:* users accept or dismiss suggestions. Live steering during a task is not described.
- *Checks outcome, partial:* an instruction in the `cua-driver` skill.
- *Asks first, partial:* approval for folder access.
- *Memory and unprompted help:* the core contribution of the paper.

Coco observes over windows of several seconds. It is a proactive assistant, so the realtime-control columns fall outside its main goal.

## OpenSkydive-9B

**Mechanism.** A learned 9B motor model takes recent frames and actions about every 300 ms and emits 200 ms of mouse and keyboard input as six slices. A coordinator owns the goal and stop state. A slower planner wakes on key frames, stalls and goal changes, and decides when the task is complete.

No approval step was found. The project calls itself pre-alpha and asks for supervised use.

## SkyDuplex

**Mechanism.** One 4B model learns when to wait, think, speak and act. A visual gate keeps only novel screen patches and inserts them while the model is thinking. Before dispatch, a guard compares the target with a fresh frame, rejects stale actions and returns a receipt.

**Evidence**

- *Acts mid-sentence:* no speech input path is documented. Goals and hints are typed.
- *Checks outcome, partial:* receipts and the stale-target guard cover individual actions.
- *Asks first, partial:* `mac/console_confirm.py` applies a keyword heuristic. The console default is a short countdown that the user can cancel; `each` waits for approval of every action.

## AmphionLive Desktop

**Mechanism.** VoiceControl-9B takes audio directly, with no transcript in between. It replies, emits a tool call, or hands a visual request to a vision model. Target and approval checks sit in front of Chrome and Finder.

**Evidence**

- *Acts mid-sentence:* the documented path issues calls after speech ends.
- *Checks outcome, partial:* a `done` status can mean that the action was dispatched.
- *Memory, partial:* saved memories exist in the coding-agent mode and not in Desktop.

Only the Chrome path is documented as tested end to end.

## Memory for Skydive

**Mechanism.** An add-on that gives existing desktop agents long-term memory, with [MIRIX](https://github.com/Mirix-AI/MIRIX) as the store. Before a task, a router decides whether to recall, a BM25 keyword search finds related records, and the planner receives them as a private hint. After the task, the request, outcome and a few screenshots enter a queue on disk, and a vision model turns them into MIRIX records.

**Evidence** ([code](https://github.com/HUST-AI-HYZ/memory-for-skydive) at `545b7ad`)

- *Recall:* `ROUTER=cue` matches English and Chinese phrases about the past, and the named launchers default to recalling on every task. The search covers the whole query and up to six terms (`longterm.py`).
- *Supported agents:* Freefall, DeskDive, OpenSky, Open Skydive (Anil-matcha) and wr-web/openskydive. The Freefall patch covers only its typed Python planner.
- *Watch-along:* `native/mirix_watch.py` checks the screen every four seconds and serves a local search page for closed apps such as Skydive.
- *Results:* the authors report 79 of 80 passes with memory and 6 of 80 without it, over four agents and four synthetic two-day tasks (`docs/evaluation.md`). A fifth agent was tested under an earlier protocol.
- *Not yet available:* voice memory and preferences that build up with use are on the roadmap.

It does not control the computer, so it is left out of the comparison table.

## Other systems

Summarized from each project's own documentation.

| System | Runs on | How it works |
|:--|:--|:--|
| [OpenSky](https://github.com/saadkamal/opensky) | macOS, Windows, Linux | Simple commands take a path with no model call or screenshot: Whisper starts transcribing during the pause at the end of a sentence, and a match runs immediately. Harder requests go to a chosen vision model. A Gemini Live mode streams speech and checks the screen about once a second. |
| [DeskDive](https://github.com/lymvista/DeskDive) | macOS, Windows, Linux | One background process owns the desktop session and its safety checks. Work is split over five model roles: Speech, Brain, Decide, Motor and Verify. Only Brain is required. |
| [Open Skydive](https://github.com/Anil-matcha/open-skydive) (Anil-matcha) | macOS, Windows, Linux | Sends screenshots only when the screen changes. A planner writes one command per line, and each line passes a safety gate before it runs. It accepts an API key, a local model, or a ChatGPT or Claude subscription through their command-line tools. |
| [Dive Makeup](https://github.com/web-casa/divemakeup) | macOS, Windows, Linux | Works as a tutor that draws on the live screen, and can also operate the desktop. The planner only proposes actions. A separate broker process checks each target, executes the action and keeps an undo journal. |
| [Open Skydive](https://github.com/Valen-Team/open-skydive) (Valen Team) | macOS, Windows, Linux | Shows its target with a virtual pointer while you keep control of the mouse. In Smart mode, verified low-risk steps can run automatically. Dual mode also requires a second, independent location match before an automatic click. |
| [iCode Dive](https://github.com/icodehq/icode-dive) | macOS, Windows, Linux | One realtime model handles voice, active-window frames and tool calls in a single session. Actions go through a policy layer with approvals, limits and a check that the target has not changed. It can also turn speech plus screenshots into a confirmed prompt for a coding agent. |
| [localdive](https://github.com/EschatiaLabs/localdive) | macOS, Windows, Linux | Runs its whole pipeline on local models. A decision model scores a short list of labeled actions in one forward pass. If its confidence is high enough the action goes to the safety policy, and otherwise localdive asks you. |
| [Open Skydive](https://github.com/Steelman-Labs/open-skydive) (Steelman Labs) | macOS | Speech is transcribed on the Mac and a large model turns it into a plan. Dexter-1, a 0.8B vision-language-action model, carries out the mouse actions. The agent can start before you finish speaking and asks before irreversible steps. |
| [NanoSkydive](https://github.com/TianyuCodings/NanoSkydive) | macOS, Linux | A loop of about 900 lines. The decision model acts on a screenshot at once, then the instruction model reviews the result and states the next step in words. |
| [StarDive](https://github.com/starixs/StarDive), formerly SeedDive | macOS, Windows | Built on Freefall and tuned for Mandarin voice control with Doubao Seed and Qwen models. It can point to a control, rehearse the steps or carry them out. Its own additions are source-available with limits on commercial use. |
| [Jiwa](https://github.com/AryaBandhu/jiwa) | Windows, macOS | Voice control in Hindi, English and Hinglish. Simple commands such as opening an app or scrolling need no API key, and other requests go to a chosen cloud model. |
| [Freedive](https://github.com/LarryWg/freedive) | Android | Operates phone apps through Android's accessibility service. You can watch each step, change the request or stop it, and on supported phones the task can run on a second display. |
| [MineContext](https://github.com/volcengine/MineContext) | Desktop app | Captures desktop context such as screenshots, processes and stores it, and pushes daily summaries, tips and to-dos to a home page. |
| [vicfei/Skydive](https://github.com/vicfei/Skydive) | Linux (X11) first | A Rust core sits between the model and the desktop. The model only proposes, and the core permits, dispatches and records every action. It defines what cancelling means for an action already in flight and keeps a log for replay. |
