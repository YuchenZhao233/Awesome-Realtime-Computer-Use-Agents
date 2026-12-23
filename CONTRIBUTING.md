# Contributing

## What belongs here

A resource qualifies when it does at least one of these:

- Perceives a live stream (screen, camera or audio) and acts on it while the stream continues.
- Handles user speech, corrections or interruptions while work is in progress.
- Supplies a part that such agents depend on: a duplex model, a serving runtime, a desktop driver or a memory layer.
- Evaluates agents where time keeps running while the agent thinks.
- Decides when to help without being asked, using live desktop or sensor context.

Turn-based computer-use agents belong here only when a realtime project builds on them or compares against them.

## Adding an entry

1. Open the primary source: the paper, the code or the official documentation.
2. Add the entry to the matching table in [README.md](README.md). State the core idea in one short line that says how it works. Longer descriptions go in [SYSTEMS.md](SYSTEMS.md). For a system, link the code and every technical blog, paper and weight release you can find. Avoid marketing claims. In a table with topic rows, add the entry under the topic it fits.
3. If you add a system to [SYSTEMS.md](SYSTEMS.md), link the file or page that supports each cell and record the commit or version you read.
4. Write "not documented" when the source is silent. Use "partial" only with a short reason.
5. Label numbers reported by a project's own authors as such.

## Changing a diagram

The SVG files in `diagrams/` are generated. Edit the figure in `diagrams/landscape.html` or `diagrams/skydive-background.html`, then export the light and dark versions with Chrome or Edge:

```sh
python diagrams/export_figures.py path/to/browser
```

## Commit messages

Use one topic per commit, for example `Add SkyDuplex to native duplex models`.
