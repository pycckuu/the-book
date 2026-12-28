"""One endospore, and what a returning meal does (hours in data/ch6_spore.csv).

Sections, with membranes, cortex and protein layers exaggerated. The lower
pair is symbolic: Parker et al. 1996 and Dworkin and Losick 2005 found that
cells can go back to growth before the uneven division and not soon after it.
"""
import csv
from pathlib import Path
import numpy as np
from matplotlib.patches import PathPatch, Ellipse, Polygon
import figstyle as fs
from figstyle import INK, SOFT, mix, label

WALL, POOL, DNA = '#19585F', '#C6E2D9', '#317573'
CORE, GOLD, EDGE = '#F9DDA1', '#CA8733', '#73421E'
TAU = np.pi*2


def stroke(ax, x, y, color, w=.6, z=8, **kw):
    ax.plot(x, y, color=color, solid_capstyle='round', lw=w, zorder=z, **kw)


def shape(ax, p, c, e, w, z):
    patch = PathPatch(fs.smooth(p, closed=True), fc=c, ec=e, lw=w, zorder=z)
    ax.add_patch(patch)
    return patch


def oval(ax, x, y, a, b, c, edge, w, z):
    ax.add_patch(Ellipse((x,y),2*a,2*b,fc=c,ec=edge,lw=w,zorder=z))


def grain(ax, rng, clip, c, n, z, s=1):
    bounds = clip.get_path().get_extents()
    pts = rng.uniform(bounds.p0,bounds.p1,(n,2))
    dots = ax.scatter(*pts.T, s=rng.uniform(.08,1.3,n)*s, lw=0, c=[c], alpha=.52, zorder=z)
    dots.set_clip_path(clip)


def chromatin(ax, x, y, a, b, c, z):
    t = np.linspace(0, TAU, 480)
    for i in [0,1]:
        u = .61*np.cos(t*3+i*.3) + .36*np.sin(10*t)
        v = .73*np.sin(t*2) + .24*np.cos(13*t+i*.38)
        stroke(ax,x+a*u,y+b*v,mix(c,amount=.27*i),.57,z+i*.1)


def rod(ax, rng, x, y, h, w, angle):
    for i, (c,e,lw) in enumerate([('#75AF9C', WALL, .88),('#EDF3DB', WALL,.44),
                                   (POOL,WALL,.87)]):
        t = np.linspace(-np.pi/2,np.pi/2,36)
        a,b = (h-w)/2, w/2-1.5*i
        cap = np.c_[a+b*np.cos(t),b*np.sin(t)]
        straight = np.c_[np.linspace(a,-a,28)[1:-1], np.full(26,b)]
        p = fs._place(np.vstack([cap,straight,-cap,-straight]), x,y,angle)
        clip = shape(ax, p, c, e, lw, 3+i*.3)
    grain(ax, rng, clip, DNA, int(w*h*.10), 4)


def spore(ax, x, y, k=1):
    # The cortex lies between the two membranes. The ridged coat is outside.
    t = np.linspace(0,TAU,104,endpoint=False)
    r = 1+.017*np.sin(t*19)+.011*np.sin(t*29)
    p = np.c_[x+18*k*r*np.cos(t),y+23*k*r*np.sin(t)]
    shape(ax,p,'#AE672E',EDGE,.85,10)
    for i, (a,b,c,e,w) in enumerate([(16.6,21.6,'#ECAD5B',EDGE,.48),
                                     (14.8,19.7,'#FFE5B4',EDGE,.6),
                                     (13.7,18.5,'#FCF2D8',WALL,.74),
                                     (10.4,14.7,'#FDD492',WALL,.83),
                                     (9.1,13.4,CORE,EDGE,.3)]):
        oval(ax,x,y,a*k,b*k,c,e,w,11+i*.2)
    for a,b,n,c in [(15.65,20.65,59,EDGE),(12,16.6,37,'#C79852')]:
        u = np.arange(n)*TAU/n
        for t in u:
            r = np.array([-.65,.65])
            stroke(ax,x+(a+r)*k*np.cos(t),y+(b+r)*k*np.sin(t),c,.43,13)
    chromatin(ax,x,y,k*7,k*10,EDGE,14)


def septum(ax,x,y):
    # The new cross-wall is close to one pole.
    a = np.linspace(0,np.pi,35)
    p = [(x-20,y-8),(x-20,y+1), *zip(x+20*np.cos(a[::-1]),y+1+20*np.sin(a[::-1])),
         (x+20,y-8),(x+18,y-11),(x+4,y-11),(x-14,y-11)]
    stroke(ax,[x-19.8,x+19.8],[y-12.5]*2,'#F2FBED',3.3,6)
    shape(ax,p,CORE,WALL,1,7)
    chromatin(ax,x,y+3,15,10,EDGE,9)
    stroke(ax,[x-20,x+20],[y-14,y-14],WALL,1)


def wrap(ax, x, y):
    # Mother membrane folds in from both flanks, partially surrounds forespore.
    # The unengulfed pole still meets the old wall.
    t = np.linspace(.80, np.pi-.80, 28)
    cap = np.c_[x+20.4*np.cos(t), y+4.5+20.4*np.sin(t)]
    shape(ax, np.vstack([cap,[x-17,y+14],[x-12,y+7],[x+12,y+7],[x+17,y+14]]),
          '#F2FBED','none',0,5.5)
    u = np.linspace(2.42,TAU+.72,64)
    p = np.c_[x+15.2*np.cos(u),y+17.4*np.sin(u)]
    t = np.linspace(.12, np.pi-.12, 38)
    top = np.c_[x+11.7*np.cos(t),y+10.9+13*np.sin(t)]
    shape(ax,np.vstack([p,top]),CORE,WALL,.93,6)
    chromatin(ax,x,y+2,11.4,15,EDGE,7)
    u = np.linspace(np.pi*.82, np.pi*2.18, 110)
    xx, yy = 17.45*np.cos(u), 19.7*np.sin(u)
    xx = np.r_[-20.2,-18.7,xx,18.7,20.2]
    yy = np.r_[14,10.5,yy,10.5,14]
    for c,w in [('#F2FBED', 2.8), (WALL,1.13)]:
        stroke(ax,x+xx,y+yy,c,w,8)
    u = np.linspace(1.22*np.pi,1.78*np.pi,80)
    stroke(ax,x+19*np.cos(u),y+22*np.sin(u),GOLD,2.2,9)
    for a in u[::4]:
        oval(ax,x+19*np.cos(a),y+22*np.sin(a),.68,.64,CORE,EDGE,.32,10)


def release(ax, rng, x, y):
    # Collapse and fragments of the empty mother wall.
    for sign in (-1,1):
        p = np.array([(19,7),(15,0),(9,-8),(12,-19),(6,-30),(10,-41),
                      (4,-50),(-2,-54),(-4,-59),(7,-57),(15,-46),
                      (14,-32),(19,-23),(16,-9),(23,3)])
        p = p*np.array([sign,1]) + (x, y+sign*3)
        clip = shape(ax,p,mix(fs.LOSS,amount=.84),fs.LOSS,.64,6)
        grain(ax,rng,clip,fs.LOSS,85,7)
    for i in range(60):
        a,b = rng.uniform(-27,27), rng.uniform(-56,35)
        if (a-3)**2/23**2 + (b-32)**2/29**2 < 1:
            continue
        if i%4:
            oval(ax,x+a,y+b,.63,.54,'#C6867D','none',0,7)
        else:
            p = rng.normal(0,1.3,(3,2))+(x+a,y+b)
            ax.add_patch(Polygon(p,fc='#DDA69C',ec=fs.LOSS,lw=.38,zorder=8))
    spore(ax,x+3,y+32,1.04)


def pair(ax, rng, ru):
    """What a meal does before and after the wall is there."""
    stroke(ax, [4, 346], [117, 117], fs.HAIR)
    label(ax, 175, 104, 'Пищу вернули' if ru else 'Food returns', 9, weight='bold', ha='center')
    stroke(ax, [175, 175], [8, 92], fs.HAIR)
    for x, name in [(86, 'Перегородки ещё нет' if ru else 'Before the wall'),
                    (264, 'Перегородка уже есть' if ru else 'After the wall')]:
        label(ax, x, 86, name, 8, WALL, weight='bold', ha='center')
        fs.arrow(ax, (x-10 if x < 175 else x-14, 57), (x+4, 57), SOFT, width=.85, head=5)
    rod(ax, rng, 40, 57, 66, 27, 0)
    chromatin(ax, 40, 57, 20, 7.6, DNA, 5)
    for x in (112, 150):
        rod(ax, rng, x, 57, 38, 25, 0)
        chromatin(ax, x, 57, 11, 6.6, DNA, 5)
    rod(ax, rng, 214, 57, 66, 27, 0)
    chromatin(ax, 207, 57, 16, 7.6, DNA, 5)
    t = np.linspace(-np.pi/2, np.pi/2, 30)
    tip = np.c_[233.5+10*np.cos(t), 57+10.2*np.sin(t)]
    shape(ax, np.vstack([[(232, 47)], tip, [(232, 67)]]), CORE, WALL, .8, 6)
    chromatin(ax, 237.5, 57, 4.2, 6, EDGE, 7)
    for x in (230, 232):
        stroke(ax, [x, x], [46.4, 67.6], WALL, .8, 8)
    rod(ax, rng, 305, 57, 70, 29, 0)
    chromatin(ax, 293, 57, 14, 8, DNA, 5)
    for r, c in [(10.6, '#F6F9E8'), (8.9, CORE)]:
        oval(ax, 323, 57, r, r-.4, c, WALL, .8, 8 if r > 10 else 9)
    chromatin(ax, 323, 57, 6, 5.4, EDGE, 10)
    label(ax, 86, 22, 'Клетка снова растёт\nи делится' if ru else 'The cell grows\nand divides again', ha='center')
    label(ax, 264, 22, 'Развитие споры\nпродолжается' if ru else 'The spore goes on\ndeveloping', ha='center')


def draw(lang):
    ru = lang == 'ru'
    with (Path(__file__).parent / 'data/ch6_spore.csv').open(encoding='utf-8') as f:
        a, b, c, d = [r['hours'] for r in csv.DictReader(s for s in f if not s.startswith('#'))]
    fig,ax = fs.canvas(319)
    rng = np.random.default_rng(128)
    pos = (43,131,219,307)
    for x in pos[:3]:
        rod(ax,rng,x,221,122,47,np.pi/2)
        chromatin(ax,x,190,14,21,DNA if x!=pos[2] else mix(DNA, POOL, .78),5)
    septum(ax,pos[0],257)
    wrap(ax,pos[1],254)
    spore(ax,pos[2],249)
    release(ax,rng,pos[3],221)
    for x in pos[:3]:
        fs.arrow(ax,(x+32,221),(x+55,221),SOFT,width=.85,head=5)
    for x1,x2,s in [(9,165,f'{a} h, {b} h'),(185,253,f'{c} h, {d} h'),
                    (273,341,'Позже' if ru else 'Later')]:
        stroke(ax,[x1,x1,x2,x2],[289,293,293,289],SOFT,.56)
        label(ax,(x1+x2)/2,305,s,fs.HEAD,weight='bold',ha='center')
    names = (['Неравное\nделение','Поглощение\nпредспоры','Спора\nв оболочках','Материнская клетка\nгибнет, спора выходит'] if ru else
             ['Unequal\ndivision','Mother engulfs\nforespore','Spore with\nlayered coat','Mother cell dies,\nspore escapes'])
    for x,name in zip(pos,names):
        label(ax,x,149,name,8,ha='center',va='top',weight='bold')
    pair(ax, rng, ru)
    fs.save(fig, 'ch6_spore', lang)


if __name__ == '__main__':
    for language in ('en','ru'):
        draw(language)
