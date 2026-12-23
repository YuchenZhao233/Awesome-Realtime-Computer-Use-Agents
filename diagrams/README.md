# Diagrams

[README](../README.md) · [System notes](../SYSTEMS.md) · [Benchmarks](../BENCHMARKS.md)

One mechanism diagram for each of eleven open systems. Blue perceives, purple decides, amber checks, green acts and gray remembers. Thick green lines are fast paths, and red dashed lines are interruptions.

The [visual background study](skydive-background.html) explains nine of these systems. Doppio and OpenSkydive-9B are covered only in the system notes. Download the study and open it in a browser.

## Landscape

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="landscape-dark.svg">
  <img src="landscape-light.svg" width="1020" alt="Realtime agents as a loop of five stages: see and hear, decide, check, act, remember. Each stage lists example projects.">
</picture>

## Turn-based and Skydive-type agents

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="timeline-dark.svg">
  <img src="timeline-light.svg" width="1080" alt="A turn-based agent alternates screenshot, thinking and action. A Skydive-type agent listens, watches, decides and acts in parallel. The timeline is illustrative.">
</picture>

## SGLive

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="sglive-dark.svg">
  <img src="sglive-light.svg" width="1080" alt="SGLive: a text-only router performs one fast action itself or starts an executor loop that looks at the screen. Both paths pass one action gate.">
</picture>

## Freefall

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="freefall-dark.svg">
  <img src="freefall-light.svg" width="1080" alt="Freefall: a planner model writes commands, and a small decision model answers short questions at four moments around it.">
</picture>

## MiniSkydive

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="mini-dark.svg">
  <img src="mini-light.svg" width="1080" alt="MiniSkydive: one model acts without reasoning, then reasons over the new screen and writes a plan into the shared context.">
</picture>

## FlashCUA

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="flash-dark.svg">
  <img src="flash-light.svg" width="1080" alt="FlashCUA: one turn of about 100 milliseconds split into five stages, each linked to the techniques that shorten it.">
</picture>

## Doppio

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="doppio-dark.svg">
  <img src="doppio-light.svg" width="1080" alt="Doppio: work starts at a pause and is kept only if the user has finished. A decision model picks a control or passes the work to a reasoning model.">
</picture>

## OpenSkydive (Mars-CRM-Agent)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="mars-dark.svg">
  <img src="mars-light.svg" width="1080" alt="OpenSkydive: an agent sends a whole plan in one call. Each step runs in a background window and is checked locally.">
</picture>

## SkyDuplex

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="duplex-dark.svg">
  <img src="duplex-light.svg" width="1080" alt="SkyDuplex: one token stream interleaves screen patches, thinking, actions and receipts. New patches can arrive mid-thought.">
</picture>

## OpenSkydive-9B

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="motor-dark.svg">
  <img src="motor-light.svg" width="1080" alt="OpenSkydive-9B: a motor model repeats a loop about every 300 milliseconds while a separate planner runs on a slower clock.">
</picture>

## AmphionLive Desktop

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="amphion-dark.svg">
  <img src="amphion-light.svg" width="1080" alt="AmphionLive Desktop: a voice model hears raw audio and writes a tool call before its reply. Tasks that need the screen go to a vision model.">
</picture>

## Coco

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="coco-dark.svg">
  <img src="coco-light.svg" width="1080" alt="Coco: an on-device observer decides whether help is useful, wakes an execution agent, and learns from the user's reactions while the computer is idle.">
</picture>

## Memory for Skydive

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="memory-dark.svg">
  <img src="memory-light.svg" width="1080" alt="Memory for Skydive: a router searches stored records before a task and passes them to the agent as a hint. After the task, a vision model writes new records in the background.">
</picture>
