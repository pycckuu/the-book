"""Hydrogen as product and reactant. Positive ordinate means energy released.
One mole of propionate gives three moles H2. One mole of methane takes four.
Pressure range is a plotting domain. No biological threshold is imposed.
"""
import csv
from pathlib import Path
import numpy as np
from scipy.constants import R, atmosphere, zero_Celsius
from matplotlib.patches import PathPatch, Circle, Rectangle
import figstyle as fs
from figstyle import INK, SOFT, mix, label

with Path(__file__).with_name('data').joinpath('ch7_hydrogen.csv').open(encoding='utf-8') as f:
    DATA = {r['id']: float(r['value']) for r in csv.DictReader(s for s in f if not s.startswith('#'))}

B, M, BOTH = '#8B4818', fs.TEXT['ch4'], '#125D54'
X0, X1, FLOOR, CEIL = 25, 337, 38, 218


def energies(p_pa, d):
    """Return -ΔG in kJ/mol of each reaction as written, and both roots (Pa).
    Q1 = a(acetate)/a(propionate) * c * h**3
    Q2 = m/(c * h**4), with c, h and m the three gases' p/p0.
    """
    rt = R * (zero_Celsius+d['temperature']) / 1000
    standard = atmosphere*d['p0']
    c, m = d['carbon_dioxide']/d['p0'], d['methane']/d['p0']
    h = p_pa/standard
    a = d['dg_prop'] + rt*np.log(c*d['acetate']/d['propionate'])
    b = d['dg_methane'] + rt*np.log(m/c)
    return (-a - 3*rt*np.log(h), -b + 4*rt*np.log(h),
            standard*np.exp(b/(4*rt)), standard*np.exp(-a/(3*rt)))


def x(p):
    return X0 + (np.log10(p)+2)*(X1-X0)/5


def y(e):
    return FLOOR + (e+45)*(CEIL-FLOOR)/125


def curve(ax,xx,yy,gas):
    ax.plot(xx,yy,c=M if gas else B,lw=1.85,linestyle=(0,(4,2)) if gas else '-',
            solid_capstyle='butt',zorder=8)


def partners(ax,ru):
    # Symbols for the two guilds use the Chapter 4 mat colours.
    rng = np.random.default_rng(1977)
    for length,w,c in [(62,24,B),(60.3,22,'#CE8947'),(57,18,'#FFE6B8')]:
        p = fs.rod(79,280,length,w,-.16,.19)
        ax.add_patch(PathPatch(fs.smooth(p,closed=True),fc=c,ec='none',zorder=3))
    q = rng.uniform(p.min(0),p.max(0),(490,2))
    q = q[fs.MPath(p).contains_points(q)]
    ax.scatter(*q.T,s=rng.uniform(.09,.77,len(q)),color=B,alpha=.64,lw=0,zorder=4)
    t = np.linspace(-19,19,480)
    u = 4*np.sin(t)+2*np.sin(t*.52)+3-t*.14-.01*t*t
    ax.plot(79+t+3*np.cos(t),280+u,c=B,lw=.6,zorder=5)
    for a,b in [(269,289),(258,275),(278,272)]:
        for r,c in [(11,M),(10.2,'#84868B'),(8.7,'#C6CAD1')]:
            ax.add_patch(Circle((a,b),r,fc=c,lw=0,zorder=6))
        d = rng.uniform(0,2*np.pi,75)
        rad = 8.4*np.sqrt(rng.uniform(0,1,75))
        ax.scatter(a+rad*np.cos(d),b+rad*np.sin(d),color=M,s=.49,lw=0,zorder=6,alpha=.55)
        t = np.linspace(0,2*np.pi,125)
        r = 4.4+1.6*np.cos(8*t+a)
        ax.plot(a+r*np.cos(t),b+r*np.sin(t),c=M,lw=.48,zorder=6)
    fs.arrow(ax,(119,275),(237,275),color=SOFT,width=.85,head=5)
    for i,angle in enumerate([.31,-.42,.14]):
        for s in [-1,1]:
            q = (176+30*(i-1)+s*2.7*np.cos(angle),284+s*2.7*np.sin(angle))
            ax.add_patch(Circle(q,2.7,fc='#EDF0F4',ec=SOFT,lw=.55,zorder=5))
    label(ax,176,296,fs.chem('H_2'),10,ha='center')
    for xx,gas,word in [(79,False,'Бактерия' if ru else 'Bacterium'),
                        (269,True,'Метаноген' if ru else 'Methanogen')]:
        curve(ax,[xx-37,xx-17],[252,252],gas)
        label(ax,xx-11,252,word,9,color=M if gas else B,weight='bold')


def draw(lang):
    ru = lang=='ru'
    fig,ax = fs.canvas(306)
    partners(ax,ru)
    p = np.logspace(-2,3,420)
    prop,meth,lo,hi = energies(p,DATA)
    left,right = x(lo),x(hi)
    # The window is bounded by the two zero crossings, not the intersection.
    ax.add_patch(Rectangle((left,y(0)),right-left,CEIL-y(0),fc='#CCE6DC',lw=0))
    for u in (left,right):
        ax.plot([u,u],[y(0),CEIL],color=BOTH,lw=.65)
    ax.plot([X0,X0,X1],[CEIL,FLOOR,FLOOR],color=SOFT,lw=.58)
    for e in range(-40,81,20):
        ax.plot([X0,X1],[y(e)]*2,color=INK if not e else '#AFB9BC',lw=.8 if not e else .35)
        label(ax,X0-5,y(e),str(e).replace('-','−'),8,ha='right',color=INK if not e else SOFT)
    for k in range(-2,4):
        pos = x(10.**k)
        ax.plot([pos,pos],[FLOOR,FLOOR-3],color=SOFT,lw=.63)
        label(ax,pos,FLOOR-10,f'{10.**k:g}',8,ha='center')
        if k<3:
            for j in range(2,10):
                u = x(10.**k*j)
                ax.plot([u,u],[FLOOR,FLOOR-1.6],color=SOFT,lw=.39)
    curve(ax,x(p),y(prop),False)
    curve(ax,x(p),y(meth),True)
    for u,value in [(left,lo),(right,hi)]:
        ax.add_patch(Circle((u,y(0)),2.6,fc='white',ec=INK,lw=1.05,zorder=12))
        label(ax,u,y(0)-13,f'{value:.2f} Pa' if value<1 else f'{value:.1f} Pa',
              9,ha='center',weight='bold')
    label(ax,(left+right)/2,y(71),'Обе реакции' if ru else 'Both release',9,
          color=BOTH,weight='bold',ha='center')
    label(ax,(left+right)/2,y(71)-10,'дают энергию' if ru else 'energy',9,
          color=BOTH,weight='bold',ha='center')
    label(ax,X0,233,'−ΔG, kJ/mol',9,weight='bold')
    label(ax,X1,233,f"{DATA['temperature']:g} °C     pH {DATA['pH']:g}",8,ha='right',color=SOFT)
    words = ('Парциальное давление водорода, Pa (логарифмическая шкала)' if ru
             else 'Hydrogen partial pressure, Pa (log scale)')
    label(ax,(X0+X1)/2,10,words,9,ha='center')
    fs.save(fig, 'ch7_hydrogen', lang)


if __name__ == '__main__':
    for language in ('en','ru'):
        draw(language)
