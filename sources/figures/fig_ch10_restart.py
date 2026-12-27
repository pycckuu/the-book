"""One outlet and three samples of sediment. See data/ch10_restart.csv.
The packed bed has the reported aspect ratio. The fittings, particles and
magnified pore are illustrative. No rod counts represent abundances.
"""
import csv
from pathlib import Path

import numpy as np
from matplotlib.collections import PolyCollection
from matplotlib.patches import Circle, Rectangle, PathPatch

import figstyle as fs
from figstyle import INK, SOFT, label, mix

NAME = 'ch10_restart'
with (Path(__file__).parent / 'data' / (NAME + '.csv')).open(encoding='utf-8') as f:
    DATA = {r['id']: r['value'] for r in csv.DictReader(s for s in f if not s.startswith('#'))}

TEAL, IRON, WATER = '#10635F', '#475A62', '#215C81'
CX, LOW, HIGH = 131, 57, 183
R = (HIGH - LOW) * float(DATA['diameter']) / float(DATA['length']) / 2


def stroke(ax, p, color, lw, z=5, **kw):
    ax.plot(*np.array(p).T, lw=lw, color=color, solid_capstyle='round', zorder=z, **kw)


def cylinder(ax, x, y, w, h, color, z):
    # Curved highlights, milled metal and a narrow rim.
    t = np.linspace(0, 1, 200)
    f = np.interp(t, [0, .05, .13, .22, .32, .63, .85, .96, 1],
                  [.28, .52, .68, .94, .72, .46, .22, .43, .23])
    base = np.array(mix(color, amount=0))
    rgb = base + (1 - base) * f[None, :, None]
    ax.imshow(rgb, extent=(x-w/2, x+w/2, y, y+h), aspect='auto', zorder=z)
    ax.add_patch(Rectangle((x-w/2, y), w, h, fc='none', ec=IRON, lw=.5, zorder=z+.1))


def packed_bed(ax, rng):
    bed = Rectangle((CX-R, LOW), 2*R, HIGH-LOW, fc='#9D856A', ec=IRON, lw=.6)
    ax.add_patch(bed)
    stones, colors, lights, shadows = [], [], [], []
    for layer in range(2):
        for j, y in enumerate(np.arange(LOW-1, HIGH+4, 3.1)):
            for x in np.arange(CX-R-3+1.9*(j%2), CX+R+4, 3.8):
                t = np.arange(9)*np.pi*2/9 + rng.uniform(-.17, .17, 9)
                rad = rng.uniform(.78, 1.17, 9) * (2.65 if not layer else rng.uniform(1.25, 2.3))
                p = (x, y) + rng.uniform(-.75, .75, 2) + rad[:, None]*np.c_[np.cos(t), .9*np.sin(t)]
                c = mix('#986240', '#FFEFCA', rng.uniform(.22, 1))
                if rng.random() < .22:
                    c = mix(c, '#7C8580', .46)
                stones.append(p)
                colors.append(c)
                lights.append(p[[1, 2, 3, 4]]*.78+p.mean(axis=0)*.22)
                shadows.append(p[[5, 6, 7, 8, 0]])
        for paths, col, edge, z in [(stones, colors, '#856548', 2), (lights, '#FFFFFF60', 'none', 2.1),
                                     (shadows, '#39241030', 'none', 2.2)]:
            pc = PolyCollection(paths, fc=col, ec=edge, lw=.21, zorder=z+layer)
            ax.add_collection(pc)
            pc.set_clip_path(bed)
        stones, colors, lights, shadows = [], [], [], []
    # Glass wall and reflections.
    for sign in (-1, 1):
        x = CX+sign*R
        cylinder(ax, x+sign*2.7, LOW, 5.4, HIGH-LOW, '#66818C', 4)
    t = np.linspace(0, 1, 500)
    glass = np.zeros((1, len(t), 4))
    glass[0, :, :3] = [.10, .20, .22]
    glass[0, :, 3] = .45 * (2*t-1)**6
    ax.imshow(glass, extent=(CX-R, CX+R, LOW, HIGH), aspect='auto', zorder=4)
    for x, w, alpha in [(86, 1.4, .7), (91, 4, .46), (100, 1, .53), (178, 2, .35)]:
        ax.add_patch(Rectangle((x, LOW), w, HIGH-LOW, fc='white', alpha=alpha, lw=0, zorder=5))
    for y in (LOW+42, HIGH-42):
        stroke(ax, [(CX-R,y),(CX+R,y)], 'white', 2)
        stroke(ax, [(CX-R,y),(CX+R,y)], IRON, .75, 6, ls=(0, (4,3)))


def fittings(ax):
    for y, sign in ((HIGH, 1), (LOW, -1)):
        pts = [(CX,y), (CX,y+sign*32), (CX+sign*5,y+sign*41),
               (CX+sign*16,y+sign*44), (CX+sign*54,y+sign*44)]
        for col, w in [(IRON,10),('#DEEFF5',9),('#96C9DC',5),('#BCE5F0',3)]:
            ax.add_patch(PathPatch(fs.smooth(pts), fill=False, lw=w, ec=col, zorder=4))
        fs.arrow(ax, (CX+sign*36.5-11.5,y+sign*44), (CX+sign*36.5+11.5,y+sign*44), WATER, head=5)
        for offset, width, h, c in [(0,113,3,'#354950'),(3,123,9,'#49616C'),
                                    (12,54,3,IRON),(15,24,7,IRON),(22,18,4,INK)]:
            a = y+sign*offset-(h if sign<0 else 0)
            cylinder(ax, CX, a, width, h, c, 6)
            if h in (9,7):
                for x in np.arange(CX-width*.49, CX+width*.49, 2.4):
                    stroke(ax, [(x,a+1),(x,a+h-1)], INK, .45, 7, alpha=.42)


def closeup(ax, rng):
    """A pore between two grains, with attached cells enlarged."""
    x0, y0, r = 43, 119, 41
    end = (105, 78)
    for start in [(33,81), (78,140)]:
        stroke(ax, [start,end], 'white', 2.3, 7)
        stroke(ax, [start,end], IRON, .6, 8)
    for radius, color, w in [(4,'white',2.4),(4,IRON,.7)]:
        ax.add_patch(Circle(end, radius, fc='none', ec=color, lw=w, zorder=8))
    rim = Circle((x0,y0), r, fc='#E0F2F4', ec='white', lw=4, zorder=9)
    ax.add_patch(rim)
    for pts in [[(-2,131),(15,135),(32,145),(45,141),(53,131),(74,121),(93,128),(89,168),(0,168)],
                [(-4,115),(13,101),(35,101),(53,108),(61,104),(69,93),(94,93),(90,72),(-3,72)]]:
        for j,c in enumerate(('#A88459','#E2C599','#F2DDB1')):
            p = np.array(pts)+[0,(1 if pts[0][1]>y0 else -1)*[0,1.1,4.5][j]]
            grain = PathPatch(fs.smooth(p,closed=True), fc=c, lw=0, zorder=10+j*.1)
            ax.add_patch(grain)
            grain.set_clip_path(rim)
        for x,y in rng.uniform((2,78),(84,160),(500,2)):
            if np.hypot(x-x0,y-y0)>r-1 or not grain.get_path().contains_point((x,y)):
                continue
            ax.add_patch(Circle((x,y), rng.uniform(.1,.86), fc=rng.choice(['#D0A370','#FFFFEE','#C1986D']),
                                ec='none', zorder=11, alpha=.74))
    for x,y,a in [(16,132,.48),(30,141,.30),(43,137,-.7),(55,126,-.54),
                  (70,118,-.23),(18,103,-.18),(33,104,.16),(46,109,.38),(60,109,-.63),(69,101,-.8)]:
        p = fs.rod(x,y,13.3,5.2,a,.08)
        fs.cell(ax,p,'#4CA79A',12,edge=TEAL)
        fs.cell(ax, (p-(x,y))*.79+(x,y),'#B0E0CC',12.1,edge=TEAL)
        u = np.linspace(-3.6,3.6,24)
        v = .85*np.sin(3*u+rng.uniform(-1,1))
        points = np.c_[u,v]@np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])
        stroke(ax, points+(x,y), TEAL, .34, 13)
    ax.add_patch(Circle((x0,y0),r,fc='none',ec=IRON,lw=.9,zorder=14))


def draw(lang):
    def say(en, ru):
        return ru if lang=='ru' else en

    fig,ax = fs.canvas(244)
    rng = np.random.default_rng(7551)
    packed_bed(ax,rng)
    fittings(ax)
    closeup(ax,rng)
    label(ax,39,174,say('Attached cells','Клетки на песке'),9,TEAL,weight='bold',ha='center')
    label(ax,39,62,'P. putida F1',9,TEAL,style='italic',ha='center')
    label(ax,71,13,say('Inlet','Вход'),9,WATER,ha='right',weight='bold')
    label(ax,193,227,say('Outlet','Выход'),9,WATER,weight='bold')

    h = 24*float(DATA['recovery'])
    label(ax,228,234,say('Previous rate restored', 'Прежняя скорость очистки'),9,INK,weight='bold')
    label(ax,228,220,say(f'within {h:g} h',f'не позже чем через {h:g} h'),10,TEAL,weight='bold')
    stroke(ax,[(204,209),(345,209)],fs.HAIR,.6)
    for lo,hi in [(LOW,HIGH-84),(LOW+42,HIGH)]:
        stroke(ax,[(193,lo+1),(199,lo+1),(199,hi-1),(193,hi-1)],IRON,1)
    x = 209
    label(ax,x,176,say('Middle and top','Середина и верх'),10,INK,weight='bold')
    a,b = DATA['drop_low'],DATA['drop_high']
    label(ax,x,158,say('Attached cells','Снижение численности'),9)
    label(ax,x,144,say(f'about {a} to {b}% fewer', f'примерно от {a} до {b}%'),10,TEAL,weight='bold')
    label(ax,x,121,say('Model gives a slight rise', 'По модели численность\nслегка растёт'),9,SOFT)
    label(ax,x,87,say('Bottom, by the inlet','Внизу, у входа'),10,INK,weight='bold')
    label(ax,x,72,say('Counts held steady','Число клеток не изменилось'),10,TEAL,weight='bold')
    label(ax,x,57,say('The model agrees here', 'Модель даёт тот же результат'),9,SOFT)
    label(ax,x,198,say(f"During {DATA['pause']} days without toluene",f"За {DATA['pause']} дней без толуола"),9,INK,weight='bold')
    label(ax,154,25,say('Water with oxygen kept flowing','Вода с кислородом поступала непрерывно'),9,WATER)
    fs.save(fig, NAME, lang)


if __name__ == '__main__':
    for language in ('en','ru'):
        draw(language)
