"""One SHE scale. Molecules and cells are illustrative, heights are linear in mV."""
from pathlib import Path
import csv
import numpy as np
from matplotlib.patches import Circle, Ellipse, Polygon, PathPatch
from matplotlib.colors import to_rgb
from matplotlib.collections import LineCollection

HERE = Path(__file__).resolve().parent
import figstyle as fs
from figstyle import INK, SOFT, FILL, TEXT, mix, chem, label


def records(name):
    with (HERE / 'data' / (name + '.csv')).open(encoding='utf-8') as f:
        yield from csv.DictReader(line for line in f if not line.startswith('#'))


NAME = 'ch5_volts'
V = {r['id']: (float(r['low_mV']), float(r['high_mV'])) for r in records('ch5_volts')}
A = 127
Y = lambda v: 87 + .174*v
mv = lambda v: f'{v:+g}'.replace('-', '−')


def line(ax, p, c, w=.6, z=5, **kw):
    ax.plot(*np.array(p).T, color=c, lw=w, zorder=z, solid_capstyle='round', **kw)


def orb(ax, x, y, r, c, z=7):
    for k, (f, dx, dy, shade) in enumerate([(1,0,0,0),(.74,-.12,.15,.23),(.25,-.28,.37,.87)]):
        ax.add_patch(Circle((x+dx*r, y+dy*r), r*f, fc=mix(c,amount=shade),
                            ec=mix(c,INK,.65) if not k else 'none', lw=.43, zorder=z+k*.1))


def molecule(ax, y, key):
    h, o = '#E8EDF2', FILL['o2']
    if key == 'hydrogen':
        for x in (11,17): orb(ax,x,y,3.55,h)
    elif key == 'iron':
        for x,dy,r in [(8,-2,3.3),(14,3,4.2),(20,-1,3.6),(14,-3,3.3)]:
            orb(ax,x,y+dy,r,FILL['fe'])
    else:
        side,core,r = {'water':(h,o,4.8), 'nitrite':(o,FILL['no3'],4.45),
                       'sulfur':(h,FILL['h2s'],4.7)}[key]
        for x in (8,20): orb(ax,x,y-2.3,3.8 if key=='nitrite' else 2.85,side)
        orb(ax,14,y+1.6,r,core,8)


def microbe(ax, x, key, hue, seed):
    """Green chlorosomes, purple vesicles, peripheral cyanobacterial thylakoids."""
    rng = np.random.default_rng(seed)
    y = 39
    edge = mix(hue, INK, .52)
    if key=='green':
        body=fs.rod(x,y,52,24,.19,.25)
    else:
        a=np.linspace(0,2*np.pi,75,endpoint=False)
        body=np.c_[24*np.cos(a), (17 if key=='purple' else 19)*np.sin(a)]
        body=fs._place(body,x,y,-.15)
    for k,pale in [(1,.58),(.94,.21),(.87,.75)]:
        path=fs.smooth((body-(x,y))*k+(x,y),True)
        rim=PathPatch(path,fc=mix(hue,amount=pale),ec=edge,lw=.6,zorder=8)
        ax.add_patch(rim)
    dots=rng.uniform([-24,-20],[24,20],(240,2))+(x,y)
    dots=dots[path.contains_points(dots)]
    ax.scatter(*dots.T,s=rng.uniform(.15,1.3,len(dots)),color=edge,alpha=.4,lw=0,zorder=9)
    t=np.linspace(0,2*np.pi,65)
    line(ax,np.c_[x+7*np.sin(t)+2*np.cos(5*t),y+3*np.cos(3*t)+1.2*np.sin(7*t)],edge,.48,10)
    if key=='purple':
        for a,b in fs.scatter_points(rng,(x-21,x+21,y-14,y+14),4.6,
                lambda u,v:path.contains_point((u,v),radius=-5) and
                ((u-x)**2/80+(v-y)**2/20)>1,tries=500):
            if np.hypot((a-x)/18,(b-y)/11)<1.07:
                orb(ax,a,b,rng.uniform(1.7,2.4),hue,11)
    elif key=='green':
        for s in (-1,1):
            for d in (-14,-5,4,13):
                k=d/19
                outline=fs.rod(x+d,y+s*6.7+3.6*k-4.1*k*k+1.65,8.4,3.8,.18-.42*k)
                fs.cell(ax,outline,hue,z=11)
                line(ax,outline[2:10]-(0,.9),mix(hue,amount=.83),.54,12)
    else:
        for i in range(4):
            q=fs._place(np.c_[(19-i*1.65)*np.cos(t),(14-i*1.67)*np.sin(t)],x,y,-.15)
            line(ax,q,edge,1.16,11)
            line(ax,q,mix(hue,amount=.17),.52,12)
        for u,v in [(11,1),(-9,2),(-5,5)]: orb(ax,x+u,y+v,1.85,'#C89E46',13)


def reach(ax, key, x, hue, seed, words):
    low,high=V[key]
    y,h=Y(low),Y(high)
    edge=mix(hue,INK,.52)
    # A shaft of light fanning out from the cell, with its point on the limit.
    t=np.linspace(0,1,360)
    w=15*(1-t)**.74
    mid=x+3*np.sin(t*5.2)*np.sin(np.pi*t)
    ht=43+(y-43)*t
    for f,alpha in [(1,.13),(.67,.14),(.37,.23)]:
        ax.fill_betweenx(ht,mid-w*f,mid+w*f,fc=hue,lw=0,alpha=alpha,zorder=1)
    for side in (-1,1):
        p=mid+side*w*(.56+.31*np.sin((ht-43)/13))
        line(ax,np.c_[p,ht],mix(hue,amount=.27),.56,2)
    line(ax,[(x,47),(x,y-5.8)],edge,1.5,4)
    fs.arrow(ax,(x,y-9),(x,y),color=edge,head=7.5,width=1.5,z=4)
    if low!=high:
        ax.fill_between([x-17,x+17],y,h,fc=mix(hue,amount=.24),lw=0,zorder=7)
    for v in set([low,high]):
        line(ax,[(x-17,Y(v)),(x+17,Y(v))],edge,1.28,7)
    val=mv(low) if low==high else mv(low)+'…'+mv(high)
    label(ax,x,h+8,val,9,edge,ha='center',weight='bold')
    microbe(ax,x,key,hue,seed)
    label(ax,x,10,words,8.4,edge,ha='center',weight='bold')


def render(lang):
    ru=lang=='ru'
    fig,ax=fs.canvas(315)
    blue='#367F94'
    line(ax,[(A,8),(A,305)],SOFT,.72)
    for v in range(-400,1250,100):
        length=5 if v%200==0 else 2.3
        line(ax,[(A,Y(v)),(A+length,Y(v))],SOFT,.65)
        if v in (0,200,600,1000,1200):
            label(ax,A+8,Y(v),mv(v) if v else '0',7.8,SOFT)
    label(ax,119,303,'Потенциал, mV' if ru else 'Potential, mV',9,ha='right',weight='bold')
    label(ax,119,291,'pH 7',8.5,SOFT,ha='right')
    # Exact donor levels. Offset the two close sulfur captions away from each other.
    for key,c,formula,word in [
        ('water',TEXT['o2'],chem('H_2O')+r' $\rightarrow$ '+chem('O_2'),'Вода' if ru else 'Water'),
        ('nitrite',TEXT['no3'],chem('NO_2^{-}')+r' $\rightarrow$ '+chem('NO_3^{-}'),'Нитрит' if ru else 'Nitrite'),
        ('sulfate',TEXT['h2s'],chem('H_2S')+r' $\rightarrow$ '+chem('SO_4^{2-}'),''),
        ('sulfur',TEXT['h2s'],chem('H_2S')+r' $\rightarrow$ '+chem('S'),''),
        ('hydrogen',SOFT,chem('H_2')+r' $\rightarrow$ '+chem('H^{+}'),'')]:
        v=V[key][0]
        y=Y(v)
        yy=y+{'sulfur':-4,'sulfate':2.5}.get(key,0)
        if word:
            label(ax,29,y+13,word,9,c,weight='bold')
            end=330 if key=='water' else 263
            line(ax,[(A,y),(end,y)],c,1.06,3,ls=(0,(4,2)))
        if key!='sulfate':
            molecule(ax,(Y(V['sulfate'][0])+y)/2 if key=='sulfur' else y,key)
        label(ax,29,yy,formula,10,c)
        label(ax,111,yy,mv(v),8.6,c,ha='right',weight='bold')
        line(ax,[(114,yy),(120,y),(A,y)],c,.85,6)
        orb(ax,A,y,2.65 if word else 2.05,c)
    c=TEXT['fe']
    lo,hi=V['iron']
    y=Y((lo+hi)/2)
    molecule(ax,y,'iron')
    label(ax,29,y+4,r'Fe(II) $\rightarrow$ Fe(III)',8.7,c,weight='bold')
    label(ax,29,y-6,'свежая ржавчина' if ru else 'fresh rust',7.6,c)
    line(ax,[(A,Y(lo)),(A,Y(hi))],FILL['fe'],2.4)
    for v in [lo,hi]:
        line(ax,[(A-4,Y(v)),(A+4,Y(v))],c,1.1,7)
    for v,dy in [(lo,0),(hi,0)]:
        label(ax,113,Y(v)+dy,mv(v),8,c,ha='right')
        line(ax,[(115,Y(v)+dy),(120,Y(v)),(123,Y(v))],c,.64)
    # Incident light and oxidation strength have distinct line conventions.
    for i,x in enumerate((176,241,310)):
        t=np.linspace(0,1,160)
        start=(59,61,62)[i]
        yy=100-(100-start)*t
        xx=x-25+13*t+1.85*np.sin(t*6*np.pi)*np.minimum(1,6*(1-t))
        line(ax,np.c_[xx,yy],'white',2.8,14)
        line(ax,np.c_[xx,yy],'#BF790F',1.22,15)
        fs.arrow(ax,(x-12,start),(x-10.4,start-5),'#BF790F',width=1.12,head=5,z=16)
        if i==0: label(ax,x-26,107,'свет' if ru else 'light',8.4,'#885400',ha='center')
    reach(ax,'green',176,fs.GREEN,10,'Зелёные серные\nбактерии' if ru else 'Green sulfur\nbacteria')
    reach(ax,'purple',241,fs.PURPLE,11,'Пурпурные\nбактерии' if ru else 'Purple\nbacteria')
    label(ax,272,307,'расчёт' if ru else 'calculated',7.9,SOFT,ha='right')
    reach(ax,'psii',310,blue,12,'Фотосистема II' if ru else 'Photosystem II')
    fs.save(fig, NAME, lang)


if __name__ == '__main__':
    for lang in ('en','ru'):
        render(lang)
