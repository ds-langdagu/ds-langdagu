"""Recolour the snake images in Go blue and draw each contribution cell as a skull."""

import re
import sys

LIGHT = {"cs": "#005366", "ce": "#ebedf0", "c0": "#ebedf0", "c1": "#9adcee", "c2": "#4cc4e3", "c3": "#00add8", "c4": "#00758f"}
DARK = {"cs": "#e0f7fc", "ce": "#161b22", "c0": "#161b22", "c1": "#0b4a5c", "c2": "#00758f", "c3": "#00add8", "c4": "#7fd6ea"}
CELL = re.compile(r'<rect class="c (c\w+)" x="([\d.]+)" y="([\d.]+)"([^>]*)/>')


# Outline with teeth, then two eyes and a nose cut out by the evenodd rule.
SKULL = (
    "M-3,5.8V3C-4.8,2.4-5.6,.8-5.6-.8C-5.6-4-3-6,0-6S5.6-4,5.6-.8C5.6,.8,4.8,2.4,3,3V5.8H1.5V4.2H.6V5.8H-.6V4.2H-1.5V5.8Z"
    "M-4,-.4a1.6,1.6 0 1,0 3.2,0a1.6,1.6 0 1,0-3.2,0ZM.8,-.4a1.6,1.6 0 1,0 3.2,0a1.6,1.6 0 1,0-3.2,0ZM0,1L-.8,2.6H.8Z"
)


def skull(match):
    name, x, y, rest = match.groups()
    place = f"translate({float(x) + 6:g} {float(y) + 6:g})"
    # The empty square stays underneath, so an eaten skull fades into it.
    return f'<rect class="c" x="{x}" y="{y}"{rest}/><path class="c {name}" style="stroke:none;fill-rule:evenodd" transform="{place}" d="{SKULL}"/>'


for path in sys.argv[1:]:
    with open(path) as f:
        svg = f.read()
    for var, colour in (DARK if "dark" in path else LIGHT).items():
        svg = re.sub(rf"--{var}:[^;}}]+", f"--{var}:{colour}", svg)
    svg, count = CELL.subn(skull, svg)
    if not count:
        sys.exit(f"{path}: no contribution cells found")
    with open(path, "w") as f:
        f.write(svg)
    print(f"{path}: {count} skulls")
