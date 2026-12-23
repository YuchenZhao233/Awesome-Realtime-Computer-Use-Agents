import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIGURES = {
    "landscape.html": ["landscape"],
    "skydive-background.html": ["timeline", "sglive", "freefall", "mini", "flash", "mars", "duplex", "amphion", "coco", "memory"],
}
PAD = 20
STYLE = """
text { font-family: "Segoe UI", system-ui, -apple-system, "Helvetica Neue", Arial, sans-serif; fill: var(--ink); }
.t { font-size: 15px; font-weight: 600; } .s { font-size: 13px; }
.h { font-size: 21px; font-weight: 700; } .q { font-size: 14px; } .p { font-size: 16px; font-weight: 600; }
.l, .loop { fill: var(--soft); paint-order: stroke; stroke: var(--page); stroke-width: 6px; stroke-linejoin: round; }
.l { font-size: 13px; }
.e { fill: none; stroke: var(--wire); stroke-width: 1.6; } .e.opt, .e.stop { stroke-dasharray: 5 5; }
.head { fill: var(--wire); } .n { stroke-width: 1.5; }
.e.stop { stroke: var(--stop); } .head.stop, .l.stop { fill: var(--stop); }
.e.fast { stroke: var(--act-s); stroke-width: 2.6; } .head.fast, .l.fast { fill: var(--act-s); }
.halo { fill: none; stroke: var(--page); stroke-width: 7; }
.c { font-family: Consolas, "SF Mono", Menlo, monospace; font-size: 13px; }
.l.h { font-size: 15px; font-weight: 600; fill: var(--ink); }
.b { fill: var(--ink); } .bn { font-size: 12px; font-weight: 700; fill: var(--page); }
"""


def dump_dom(browser, page):
    command = [browser, "--headless", "--disable-gpu", "--dump-dom", page.as_uri()]
    return subprocess.run(command, capture_output=True, check=True, timeout=60).stdout.decode("utf-8")


def themes():
    css = (HERE / "skydive-background.html").read_text(encoding="utf-8")
    light, dark = (dict(re.findall(r"--([\w-]+): (#\w+)", block)) for block in re.findall(r":root(?:\[.*?\])? \{(.*?)\}", css, re.S))
    return {"light": light, "dark": dark}


def standalone(svg, colors):
    width, height = map(int, re.search(r'viewBox="0 0 (\d+) (\d+)"', svg).groups())
    w, h = width + 2 * PAD, height + 2 * PAD
    svg = svg.replace(
        f'viewBox="0 0 {width} {height}"',
        f'xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{-PAD} {-PAD} {w} {h}"',
    )
    card = f'<rect x="{0.5 - PAD}" y="{0.5 - PAD}" width="{w - 1}" height="{h - 1}" rx="12" fill="var(--page)" stroke="var(--line)"/>'
    head_end = svg.index(">") + 1
    svg = f"{svg[:head_end]}<style>{STYLE}</style>{card}{svg[head_end:]}\n"
    return re.sub(r"var\(--([\w-]+)\)", lambda m: colors[m[1]], svg)


for page, names in FIGURES.items():
    dom = dump_dom(sys.argv[1], HERE / page)
    for name in names:
        svg = re.search(rf'id="f-{name}">(<svg.*?</svg>)', dom, re.S)[1]
        for theme, colors in themes().items():
            (HERE / f"{name}-{theme}.svg").write_text(standalone(svg, colors), encoding="utf-8")
