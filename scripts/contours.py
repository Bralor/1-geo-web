"""Generate static/img/contours.svg: light contour lines and a grid used as the fixed page background.

Our own drawing instead of the 2021 demo image, whose license is unknown. Deterministic (fixed seed).
Run: python3 scripts/contours.py
"""
import math
import random
from pathlib import Path

W, H = 1600, 1200
random.seed(7)


def loop(cx, cy, r, wobble, phase, n=72):
    """Uzavřená zvlněná křivka (vrstevnice) jako hladká cesta přes Catmull-Rom → Bézier."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + wobble * (0.55 * math.sin(3 * a + phase) + 0.3 * math.sin(5 * a - phase * 1.7) + 0.15 * math.sin(8 * a + phase * 0.6))
        pts.append((cx + r * 1.25 * k * math.cos(a), cy + r * k * math.sin(a)))
    d = [f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}")
    return "".join(d) + "Z"


paths = []
for cx, cy, rings, phase in [(380, 380, 9, 0.4), (1250, 820, 11, 2.1), (1350, 180, 5, 4.0), (250, 1050, 6, 1.2)]:
    for i in range(1, rings + 1):
        r = 26 * i + random.uniform(-4, 4)
        width = 1.4 if i % 5 == 0 else 0.8
        paths.append(f'<path d="{loop(cx, cy, r, 0.08 + 0.012 * i, phase + 0.15 * i)}" stroke-width="{width}"/>')

grid = "".join(f'<path d="M{x} 0V{H}"/>' for x in range(0, W + 1, 100)) + "".join(f'<path d="M0 {y}H{W}"/>' for y in range(0, H + 1, 100))
crosses = "".join(f'<path d="M{x - 6} {y}h12M{x} {y - 6}v12"/>' for x in range(200, W, 400) for y in range(200, H, 400))

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">
<g fill="none" stroke="#0d3a8a" stroke-opacity=".05" stroke-width=".8">{grid}</g>
<g fill="none" stroke="#0d3a8a" stroke-opacity=".16" stroke-width="1.2">{crosses}</g>
<g fill="none" stroke="#0d3a8a" stroke-opacity=".11">{"".join(paths)}</g>
</svg>
'''
out = Path(__file__).resolve().parent.parent / "static" / "img" / "contours.svg"
out.write_text(svg, encoding="utf-8")
print(out, len(svg), "B")
