"""Recolour the snake images in Go blue and draw each contribution cell as a flower."""

import math
import re
import sys

LIGHT = {"cs": "#005366", "ce": "#ebedf0", "c0": "#ebedf0", "c1": "#9adcee", "c2": "#4cc4e3", "c3": "#00add8", "c4": "#00758f"}
DARK = {"cs": "#e0f7fc", "ce": "#161b22", "c0": "#161b22", "c1": "#0b4a5c", "c2": "#00758f", "c3": "#00add8", "c4": "#7fd6ea"}
CELL = re.compile(r'<rect class="c (c\w+)" x="([\d.]+)" y="([\d.]+)"([^>]*)/>')


def circle(x, y, r):
    return f"M{x - r:.2f},{y:.2f}a{r},{r} 0 1,0 {2 * r},0a{r},{r} 0 1,0 {-2 * r},0z"


def flower(match):
    name, x, y, rest = match.groups()
    cx, cy = float(x) + 6, float(y) + 6
    angles = (math.radians(-90 + 72 * i) for i in range(5))
    petals = "".join(circle(cx + 3.3 * math.cos(a), cy + 3.3 * math.sin(a), 2.7) for a in angles)
    # The empty square stays underneath, so an eaten flower fades into it.
    return f'<rect class="c" x="{x}" y="{y}"{rest}/><path class="c {name}" style="stroke:none" d="{petals}"/>'


for path in sys.argv[1:]:
    with open(path) as f:
        svg = f.read()
    for var, colour in (DARK if "dark" in path else LIGHT).items():
        svg = re.sub(rf"--{var}:[^;}}]+", f"--{var}:{colour}", svg)
    svg, count = CELL.subn(flower, svg)
    if not count:
        sys.exit(f"{path}: no contribution cells found")
    with open(path, "w") as f:
        f.write(svg)
    print(f"{path}: {count} flowers")
