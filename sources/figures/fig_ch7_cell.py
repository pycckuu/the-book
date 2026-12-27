"""One set of boundaries, four local pH readings from separate HeLa experiments.
The anatomy is a composite. Organelles and membrane widths are enlarged.
"""
import csv
from pathlib import Path
import numpy as np
from matplotlib.patches import Circle, PathPatch
from matplotlib.collections import LineCollection
from matplotlib import patheffects as pe
import figstyle as fs
from figstyle import INK, mix, label

with Path(__file__).with_name('data').joinpath('ch7_cell.csv').open(encoding='utf-8') as f:
    PH = {r['id']: r['pH'] for r in csv.DictReader(s for s in f if not s.startswith('#'))}

MEM, ER, NU = '#226361', '#345E7C', '#624A72'
MIT, LY, GO = '#92421F', '#933552', '#146655'
TAU = np.pi * 2


def stroke(ax, p, color, w, z, **kw):
    ax.plot(*np.asarray(p).T, lw=w, c=color, solid_capstyle='round',
            solid_joinstyle='round', zorder=z, **kw)


def outline(ax, p, fill, edge, w, z):
    obj = PathPatch(fs.smooth(p, closed=True), fc=fill, ec=edge, lw=w, zorder=z)
    ax.add_patch(obj)
    return obj


def disc(ax, x, y, r, color, z, edge='none', w=.4):
    ax.add_patch(Circle((x, y), r, fc=color, ec=edge, lw=w, zorder=z))


def stipple(ax, rng, p, n, color, z, size, alpha=.5):
    q = rng.uniform(p.min(0), p.max(0), (n, 2))
    q = q[fs.MPath(p).contains_points(q)]
    ax.scatter(*q.T, s=rng.uniform(.035, size, len(q)), alpha=alpha,
               c=color, lw=0, zorder=z)


def bead(ax, x, y, r, c, z):
    disc(ax, x, y, r, mix(c, amount=.52), z, c, min(.5, r*.24))
    disc(ax, x-.19*r, y+.22*r, r*.61, mix(c, amount=.77), z+.01)
    disc(ax, x-.31*r, y+.35*r, r*.22, 'white', z+.02)


def compartment(ax, rng, center, r, c, z, nucleus=False):
    x, y = center
    t = np.linspace(0, TAU, 96, endpoint=False)
    k = 1+.028*np.cos(5*t)+.014*np.cos(8*t+2)
    p = np.c_[k*np.cos(t), k*np.sin(t)]*r
    for s, a, w in [(1,.4,.85),(.95,.88,.55),(.90,.77,0),(.84,.84,0)]:
        outline(ax, center+p*s, mix(c, amount=a), c, w, z)
    stipple(ax, rng, center+.93*p, 1700 if nucleus else 290, c, z+.1, .65)
    if nucleus:
        # Loops of chromatin, densest at the nuclear envelope.
        for j in range(63):
            u = rng.uniform(0, TAU)
            a = u + np.linspace(0, .4, 55)
            b = rng.uniform(.12,.83) + .038*np.sin(47*a+j) + .038*np.sin(75*a)
            a = a+.05*np.cos(47*a+j)
            q = center + np.c_[np.cos(a), np.sin(a)] * (r*b[:, None])
            stroke(ax, q, c, rng.uniform(.25,.9), z+.2, alpha=.35)
        for i in range(0,len(p),4):
            bead(ax, *(center+.974*p[i]), 1.16, c, z+.45)
        u = .315*p+(x-5,y+5)
        outline(ax, u, mix(c,amount=.27), c, .7, z+.6)
        stipple(ax, rng, u, 480, 'white', z+.7, .85, .56)
        for j in range(8):
            a = j*TAU/8
            bead(ax,x-5+8*np.sin(a),y+5+7*np.cos(a),rng.uniform(1,2.4),c,z+.8)
    else:
        for i in range(12):
            a = i*2.4
            d = r*.75*np.sqrt(i/12)
            u, v = x+d*np.cos(a), y+d*np.sin(a)
            if i%3:
                bead(ax,u,v,r*rng.uniform(.086,.172),c,z+.3)
            else:
                q = fs.rod(u,v,.42*r,.17*r,a,.32)
                outline(ax,q,mix(c,amount=.34),c,.38,z+.25)


def mitochondrion(ax, rng, x, y, length, width, angle, bend):
    # Local normal coordinates keep the two membranes apart on curved bodies.
    gold, pale = '#E6954B', '#FFE9AB'
    half = (length-width)/2

    def place(u, v):
        slope = -2*bend*width*u/half**2
        h = v/np.hypot(1,slope)
        return fs._place(np.c_[u-slope*h, h+bend*width*(.5-(u/half)**2)],x,y,angle)

    p = fs.rod(x,y,length,width,angle,bend,n=36)
    outline(ax,p,gold,MIT,.8,11)
    inner = fs.rod(x,y,length-.19*width,width*.81,angle,bend/.81,n=36)
    outline(ax,inner,pale,MIT,.65,11.1)
    stipple(ax,rng,inner,410,MIT,11.2,.37,.45)
    # Cristae open into the intermembrane space. Alternate their lengths.
    for i, u in enumerate(np.linspace(-half,half,round(length/width*2.2))):
        s = (-1)**i
        d = width*rng.uniform(.46,.69)
        a = rng.uniform(-.056,.056)*width
        q = fs._sample([(u,s*width*.397),(u-a,s*width*.22),
                        (u+a*.48,s*(.397*width-d))],24)
        q = place(*q.T)
        for c, lw, z in [(MIT,.145,11.35),(gold,.092,11.4),('#FFD897',.031,11.5)]:
            stroke(ax,q,c,lw*width,z)
        stroke(ax,q[:5],gold,.093*width,11.6)


def rough_er(ax):
    # Stacked sheets surround the nucleus, with ribosomes on the cytosolic faces.
    for j in range(4):
        for a,b in [(-.72+j*.16,2.25-j*.15),(2.38+j*.21,4.87-j*.25)]:
            t = np.linspace(a,b,100)
            k = 42+7.7*j+1.6*np.cos(5*t+.49*j)+1.4*np.sin(8*t)
            n = np.c_[np.cos(t),np.sin(t)]
            q = (137,172)+n*k[:,None]
            for w,c in [(4.75,ER),(3.63,'#92BCD4'),(1.43,'#EAF6FF')]:
                stroke(ax,q,c,w,8)
            for s in (-1,1):
                u = q + n*s*2.89
                for xy in u[2::max(2,round(355/((b-a)*k.mean())))]:
                    disc(ax,*xy,.72,'#203E52',8.4)


def golgi(ax, rng):
    for i in range(6):
        w = 29-abs(2-i)*2.1
        u = np.linspace(-w,w,56)
        v = (u/w)**2*(10-i*.65)+i*5.45+np.sin(.23*u+.36*i)
        q = fs._place(np.c_[u,v],123,56,-.27)
        for a,c in [(4.6,GO),(3.43,'#7DC6AE'),(1.76,'#CCF3DD')]:
            stroke(ax,q,c,a,9)
        for side in (-1,0):
            bead(ax,*q[side],rng.uniform(2.4,3.8),GO,9.3)
            u,v = q[side]
            bead(ax,u+(-1 if not side else 1)*rng.uniform(6,11),v+1,
                 rng.uniform(1.3,2.1),GO,9.4)


def cell(ax):
    rng = np.random.default_rng(704)
    p = np.array([(48,154),(54,198),(69,216),(105,242),(129,260),(165,269),
                  (194,265),(218,253),(253,247),(278,229),(295,200),(306,167),
                  (305,144),(298,121),(282,100),(275,74),(257,53),(226,45),
                  (201,31),(176,23),(145,26),(123,35),(91,45),(66,66),
                  (56,96),(43,122)])
    for k,c,w in [(1,'#82B9B0',1.05),(.978,'#CCE0D8',.8),(.954,'#F1F1E2',0)]:
        outline(ax,(p-(175,147))*k+(175,147),c,MEM,w,1)
    # Cortical filaments and microtubules.
    for j in range(15):
        q = (p-(175,147))*(.943-.005*j)+(175,147)+rng.normal(0,1.05,p.shape)
        outline(ax,q,'none',mix(MEM,amount=.63),.19,2)
    fibers = []
    for t in rng.uniform(0,TAU,55):
        u = np.array([np.cos(t),np.sin(t)])
        a = (175,147)+103*u
        fibers.append(fs._sample([a,(a+(202,130))*.5+rng.normal(0,13,2),(202,130)],24))
    ax.add_collection(LineCollection(fibers,colors='#BEB793',linewidths=.34,alpha=.72,zorder=3))
    stipple(ax,rng,p,5400,'#846341',3,.37,.33)
    stipple(ax,rng,p,800,'#304955',3,1.1,.63)
    for x,y in fs.scatter_points(rng,(55,301,37,258),10,
                                 lambda x,y: ((x-175)/119)**2+((y-147)/111)**2<1):
        if rng.random()<.54:
            bead(ax,x,y,rng.uniform(1,4.4),rng.choice([GO,ER,'#AB7953']),4)
    rough_er(ax)
    compartment(ax,rng,(137,172),36.5,NU,9,True)
    golgi(ax,rng)
    for x,y,r in [(256,96,17),(213,70,10.6),(72,142,8),(189,238,8.5)]:
        compartment(ax,rng,(x,y),r,LY,10)
    for rec in [(244,201,87,28,-.64,.27),(199,104,72,21,-.37,-.29),
                (193,49,47,14,.32,.24),(78,91,46,15,-1.23,.27),
                (277,143,50,16,1.11,-.26),(146,248,48,13,.27,.30),
                (217,150,44,13,1.29,.21)]:
        mitochondrion(ax,rng,*rec)


def key(ax, left, y, words, point, corner, color, value=None):
    x = 4 if left else 346
    ha = 'left' if left else 'right'
    label(ax,x,y,words,9,ha=ha,weight='bold')
    if value:
        label(ax,x,y-14-(5 if '\n' in words else 0),'pH '+PH[value],11,
              color=color,weight='bold',ha=ha)
    line, = ax.plot(*np.array([corner,point]).T,color=INK,lw=.72,zorder=17)
    line.set_path_effects([pe.withStroke(linewidth=2.1,foreground='white')])
    disc(ax,*point,1.65,INK,18,'white',.6)


def draw(lang):
    ru = lang=='ru'
    fig,ax = fs.canvas(289)
    cell(ax)
    key(ax,True,267,'Цитозоль' if ru else 'Cytosol',(106,226),(57,251),MEM,'cytosol')
    key(ax,False,269,'Матрикс\nмитохондрии' if ru else 'Mitochondrial\nmatrix',
        (249,202),(288,245),MIT,'matrix')
    key(ax,True,180,'Ядро' if ru else 'Nucleus',(115,171),(39,180),NU)
    key(ax,True,28,'Аппарат Гольджи' if ru else 'Golgi apparatus',
        (117,73),(74,30),GO,'golgi')
    key(ax,False,41,'Лизосома' if ru else 'Lysosome',(259,94),(299,51),LY,'lysosome')
    fs.save(fig, 'ch7_cell', lang)


if __name__ == '__main__':
    for language in ('en','ru'):
        draw(language)
