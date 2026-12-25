"""
Chapter 3: laboratory ribozymes that copy RNA, and how much they copied.

All strands are drawn to one scale. Lengths are quoted in the papers:
2001, about 200 letters, adds up to 14: Johnston et al., doi:10.1126/science.1060786,
      length of this ribozyme (R18) from the introduction of Attwater et al. 2013;
2013, 202 letters, copies up to 206 on a favourable template: Attwater et al., doi:10.1038/nchem.1781;
2026, 45 letters, makes its complement (the "negative") and itself: Gianni et al., doi:10.1126/science.adt2760.
"""

import numpy as np

import figstyle as fs
from ch3_plate import GOLD, TEAL, line, render
from figstyle import BODY, HAIR, HEAD, INK, SOFT, label

START, STEP = 55, 1.4


def strand(ax, y, n, color):
    s = np.arange(0, n + 1)
    line(ax, np.c_[START + s * STEP, y + 1.5 * np.sin(s / 6)], color, 2.2, z=6)
    return START + n * STEP


def draw(ru):
    fig, ax = fs.canvas(206)
    say = (lambda en, r: r) if ru else (lambda en, r: en)
    rows = [
        (184, "2001", 200, say("the copier, about 200 letters", "копировальщик, около 200 букв"),
         [(14, say("added up to 14 letters", "добавлял до 14 букв"))]),
        (125, "2013", 202, say("the copier, 202 letters", "копировальщик, 202 буквы"),
         [(206, say("copied up to 206 letters of an easy strand", "скопировал до 206 букв с удобного образца"))]),
        (66, "2026", 45, say("the copier, QT45, 45 letters", "копировальщик QT45, 45 букв"),
         [(45, say("its negative, all 45", "свой негатив, все 45")),
          (45, say("itself, all 45, in a second experiment", "себя, все 45, в другом опыте"))]),
    ]
    for y, year, size, name, copies in rows:
        label(ax, 4, y, year, 10, INK, weight="bold")
        end = strand(ax, y, size, TEAL)
        if size > 100:
            label(ax, START, y + 12, name, BODY, TEAL, weight="bold")
        else:
            label(ax, end + 7, y, name, BODY, TEAL, weight="bold")
        for k, (n, text) in enumerate(copies):
            yy = y - (15 if size > 100 else 17) * (k + 1)
            end = strand(ax, yy, n, "#D08A2C")
            if n > 100:
                label(ax, START, yy - 11, text, BODY, GOLD, weight="bold")
            else:
                label(ax, end + 7, yy, text, BODY, GOLD, weight="bold")
    for y in (152, 87):
        line(ax, [(4, y), (346, y)], HAIR, 0.6)
    line(ax, [(START, 8), (START + 50 * STEP, 8)], SOFT, 1.2)
    label(ax, START + 50 * STEP + 7, 8, say("50 letters", "50 букв"), BODY, SOFT)
    return fig


if __name__ == "__main__":
    render("ch3_copiers", draw)
