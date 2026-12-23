# Benchmark results

[README](README.md) · [System notes](SYSTEMS.md) · [Visual background study](diagrams/skydive-background.html)

Scores reported by the authors of each paper. The [benchmark table](README.md#benchmarks) in the README describes the benchmarks. Settings differ between papers, so compare numbers within one row.

| Benchmark | Reported result |
|:--|:--|
| Skydive-Arena, average score ([MiniSkydive](https://arxiv.org/abs/2612.35593)) | Skydive 814.7, MiniSkydive 453.0, baseline computer-use agent 342.8, Open-Skydive (Valen Team) 226.8, Freefall 200.4 |
| [DuplexCUA-Bench](https://arxiv.org/abs/2612.32416) | GPT-Realtime 2.1 and GPT-Live 1.1 (Astra) stop talking at similar speed (0.61 s and 0.63 s) but honor 86.7% and 13.3% of stop requests |
| [DuplexGUI](https://arxiv.org/abs/2612.26760) | Of the updates that collaborative frontends understood, 18.18–34.48% were executed successfully |
| [Realtime-Bench](https://arxiv.org/abs/2610.22155) | Best success rate under the wall clock: 44% |
| OSWorld-Verified ([MiniSkydive](https://arxiv.org/abs/2612.35593)) | MiniSkydive 47.5%, baseline computer-use agent 47.2% |
| OSWorld-Persona, macro F1 ([Coco](https://arxiv.org/abs/2611.13457)) | Rises from 0.12–0.19 to 0.35–0.48 after adaptation |

## Coverage gap

No benchmark in the list is described as scoring realtime control, approval of risky actions, cross-session memory and learned proactivity together.
