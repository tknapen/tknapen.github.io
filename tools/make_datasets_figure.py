#!/usr/bin/env python3
"""Write _includes/fig-datasets.html: three 7T fMRI datasets by participants and hours of fMRI per participant.

The figure on the precision imaging page, as inline SVG so that it takes the page's typeface and its light
and dark colors (classes are styled under "Charts" in assets/css/site.css). Both axes are logarithmic.

The numbers, with their sources:
  HCP 7T            181 participants with complete retinotopy data (Benson et al., 2018, doi:10.1167/18.13.23);
                    about 2.5 h of 7T fMRI each: 1 h of rest and 1 h of video watching (Hedger et al., 2025,
                    doi:10.1038/s41586-025-09796-0) and 30 min of retinotopy (Benson et al., 2018)
  Natural Scenes    8 participants, 30 to 40 sessions each (Kupers et al., 2024, doi:10.1016/j.tins.2024.09.011)
  Dataset           of twelve 5-minute runs (Prince et al., 2022, doi:10.7554/eLife.77599): 30 to 40 h
  Arrow of Time     8 participants, 15 h each (this lab; see _data/lab.yml)

Usage: python3 tools/make_datasets_figure.py     (rewrites the include; commit the result)
"""
import math
from pathlib import Path

W, H = 480, 340
LEFT, RIGHT, TOP, BOTTOM = 56, 14, 16, 48
X_RANGE, Y_RANGE = (4, 400), (1, 60)
X_TICKS, Y_TICKS = (5, 10, 20, 50, 100, 200), (1, 2, 5, 10, 20, 50)


def x(participants):
    lo, hi = (math.log10(v) for v in X_RANGE)
    return LEFT + (W - LEFT - RIGHT) * (math.log10(participants) - lo) / (hi - lo)


def y(hours):
    lo, hi = (math.log10(v) for v in Y_RANGE)
    return H - BOTTOM - (H - TOP - BOTTOM) * (math.log10(hours) - lo) / (hi - lo)


def text(cls, px, py, string, anchor="start", extra=""):
    return f'<text class="{cls}" x="{px:.1f}" y="{py:.1f}" text-anchor="{anchor}"{extra}>{string}</text>'


def main():
    base, left = H - BOTTOM, LEFT
    parts = [f'<path class="chart-axis" d="M{left} {TOP}V{base}H{W - RIGHT}"/>']
    for value in X_TICKS:
        parts.append(f'<path class="chart-axis" d="M{x(value):.1f} {base}v5"/>')
        parts.append(text("chart-tick", x(value), base + 19, value, "middle"))
    for value in Y_TICKS:
        parts.append(f'<path class="chart-axis" d="M{left} {y(value):.1f}h-5"/>')
        parts.append(text("chart-tick", left - 9, y(value) + 4.5, value, "end"))
    parts.append(text("chart-title", (left + W - RIGHT) / 2, H - 6, "participants", "middle"))
    mid = (TOP + base) / 2
    parts.append(text("chart-title", 14, mid, "hours of 7T fMRI per participant", "middle", f' transform="rotate(-90 14 {mid:.1f})"'))

    # Natural Scenes Dataset: a range of 30 to 40 h at 8 participants
    parts.append(f'<path class="chart-range" d="M{x(8):.1f} {y(30):.1f}V{y(40):.1f}"/>')
    centre = (y(30) + y(40)) / 2
    parts.append(text("chart-name", x(8) + 14, centre - 1, "Natural Scenes Dataset"))
    parts.append(text("chart-note", x(8) + 14, centre + 15, "deep: 8 people, 30 to 40 h each"))
    # Arrow of Time: 8 participants, 15 h
    parts.append(f'<circle class="chart-mark chart-mark-own" cx="{x(8):.1f}" cy="{y(15):.1f}" r="6"/>')
    parts.append(text("chart-name", x(8) + 14, y(15) + 1, "Arrow of Time"))
    parts.append(text("chart-note", x(8) + 14, y(15) + 17, "deep: 8 people, 15 h each"))
    # HCP 7T: 181 participants, about 2.5 h
    parts.append(f'<circle class="chart-mark" cx="{x(181):.1f}" cy="{y(2.5):.1f}" r="6"/>')
    parts.append(text("chart-name", x(181) - 14, y(2.5) - 3, "HCP 7T", "end"))
    parts.append(text("chart-note", x(181) - 14, y(2.5) + 13, "wide: 181 people, about 2.5 h each", "end"))

    svg = "\n    ".join(parts)
    out = f"""{{%- comment -%}} Written by tools/make_datasets_figure.py; change the numbers there, not here. {{%- endcomment -%}}
<figure class="chart">
  <svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="fig-datasets-title fig-datasets-desc">
    <title id="fig-datasets-title">Three 7T fMRI datasets by participants and hours of fMRI per participant</title>
    <desc id="fig-datasets-desc">Scatter plot with logarithmic axes. The Natural Scenes Dataset (8 participants, 30 to 40 hours each) and Arrow of Time (8 participants, 15 hours each) lie at few participants and many hours. The Human Connectome Project 7T data (181 participants, about 2.5 hours each) lie at many participants and few hours.</desc>
    {svg}
  </svg>
  <figcaption>{{{{ include.caption | markdownify | remove: '<p>' | remove: '</p>' | strip }}}}</figcaption>
</figure>
"""
    target = Path(__file__).resolve().parent.parent / "_includes" / "fig-datasets.html"
    target.write_text(out)
    print(f"wrote {target.relative_to(target.parent.parent)}")


if __name__ == "__main__":
    main()
