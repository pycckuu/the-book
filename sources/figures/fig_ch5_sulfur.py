"""The Claire release in its own coordinates below an interpretive landscape.
No points digitized, displaced, binned by time, downsampled or trimmed.
"""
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


NAME = 'ch5_sulfur'
LEFT, RIGHT = 27, 342
X = lambda age: RIGHT - (RIGHT-LEFT)*age/4.1
Y = lambda d: 68 + 7.24*d
GUIDES = {r['id']:(float(r['low']),float(r['high'])) for r in records('ch5_sulfur_windows')}
START, END = sorted(map(X,GUIDES['transition']))
PAPER = '#F9F4E9'
UV = '#65388A'


def line(ax, pts, ink, lw=.5, z=5, **kw):
    ax.plot(*np.array(pts).T,color=ink,lw=lw,solid_capstyle='round',zorder=z,**kw)


def gradient(ax, box, picture, z):
    ax.imshow(picture,extent=box,origin='lower',aspect='auto',zorder=z,interpolation='bilinear')


def rough(rng, n, size):
    return sum(a*np.interp(np.linspace(0,1,n),np.linspace(0,1,k),rng.normal(size=k))
               for k,a in [(18,.48),(48,.32),(140,.22),(400,.11),(840,.065)])*size


def plume(ax,rng,x,y,k):
    # Backlit, overlapping lobes carried out over the sea.
    for i in range(84):
        t=i/83
        s=k*(1+6.6*np.sqrt(t))
        h=y+k*(2+22*np.sqrt(t)+4*np.sin(3*t))
        u=x+k*(38*t*t-4*np.sin(6*t))
        for j in range(3):
            r=rng.uniform(.36,1.05)*s
            a=rng.uniform(-1,1)*s+u
            b=h+s*rng.uniform(-1,1)
            c=mix('#684F48','#F8E3B7',.23+.46*t+.16*(b-h)/s)
            ax.add_patch(Ellipse((a,b),2.6*r,2*r,fc=c,ec='none',alpha=.38,zorder=6))
            if j==2:
                p=np.linspace(.56,2.4,16)
                line(ax,np.c_[a+1.3*r*np.cos(p),b+r*np.sin(p)],'#FFF0C8',.36,6.1,alpha=.33)


def cone(ax,rng,x,y,w,h,near):
    summit=y+h
    col='#61463D' if near else '#526679'
    for s in (-1,1):
        t=np.linspace(0,1,290)
        a=x+s*(w*.1+w*.9*t)
        b=summit-h*(1-(1-t)**1.44)+rough(rng,len(t),1.22)*np.sin(np.pi*t)**.4
        ax.fill_between(a,y-1,b,color=col if s<0 else mix(col,'#ECD6BB',.31),lw=0,zorder=8)
        for i in range(55):
            tx=rng.uniform(.015,.96)
            xx=np.interp(tx,t,a)
            yy=np.interp(tx,t,b)
            q=np.linspace(0,1,46)
            xq=xx+s*(tx*w*.7+2)*q+rough(rng,len(q),.9)*np.sin(q*np.pi)
            yq=yy-(yy-y)*q
            c=rng.choice([col,'#EBC59B','#3B3439','#403C42'])
            ax.fill_betweenx(yq,xq,xq-s*rng.uniform(.5,5)*np.sin(q*np.pi),
                             color=c,lw=0,alpha=.14 if s<0 else .28,zorder=8.2)
    ax.fill_between([x-w*.1,x+w*.1],y-1,summit,color=col,zorder=8,lw=0)
    # Break the near face into tapering gullies and lava ridges.
    for i in range(-12,13):
        t=np.linspace(0,1,55)
        a=x+w*i*(.006+.012*t**1.5)+rough(rng,len(t),.51)*t
        b=summit-1-(h-1)*t
        c=mix(col,'#FFE2B8',rng.uniform(.06,.32)) if i>0 else mix(col,INK,rng.uniform(.09,.45))
        ax.fill_betweenx(b,a,a-.3-rng.uniform(.5,2.4)*t,color=c,lw=0,alpha=.72,zorder=8.5)
    ax.add_patch(Ellipse((x,summit),.21*w,1.65,fc='#40353A',ec='#C28051',lw=.6,zorder=9))
    if near:
        for j in range(6):
            p=np.linspace(0,1,90)
            u=x+(j-2.6)*(1.37+3*p**1.5)+rough(rng,len(p),.6)*p
            v=summit-.6-h*p*rng.uniform(.52,1)
            line(ax,np.c_[u,v],'#AD4124',1.17,9)
            line(ax,np.c_[u,v],'#FFAE51',.44,9.1)
        ax.add_patch(Ellipse((x,summit),.19*w,1.25,fc='#FFCA68',ec='none',zorder=10))
        ax.scatter(x+rng.normal(0,4,50),summit+np.abs(rng.normal(2,3,50)),s=rng.uniform(.12,.95,50),
                   c='#F6AB50',lw=0,zorder=9)


def wave(ax,x,y,ru):
    t=np.linspace(0,1,160)
    h=325-y
    pts=np.c_[x+2.1*np.sin(2*np.pi*t*round(h/9)),325-(h-4)*t]
    line(ax,pts,'#FFFDF0',2.94,15)
    line(ax,pts,UV,1.35,16)
    fs.arrow(ax,(x,y+4.4),(x,y),UV,head=4.7,width=1,z=16)
    label(ax,x+6,319,'УФ' if ru else 'UV',8.4,UV,weight='bold')


def landscape(ax,ru):
    rng=np.random.default_rng(411)
    # The colour crossfade follows the interval, without implying a sharp ozone date.
    x,y=np.meshgrid(np.linspace(0,350,1200),np.linspace(213,328,420))
    fade=.5+.5*np.tanh((x-(START+END)/2)/21)
    f=np.clip((y-224)/104,0,1)**1.4
    warm=np.array(mix('#FCE7BA','#D39D75',f[...,None]))
    cool=np.array(mix('#FFFBE6','#94C4E1',f[...,None]))
    rgb=warm+(cool-warm)*fade[...,None]
    for u,v in [(47,289),(226,277)]:
        a=np.exp(-((x-u)**2+(y-v)**2)/1250)
        rgb=rgb+(to_rgb('#FFF5CE')-rgb)*.58*a[...,None]
    layer=300-3.7*((x-238)/100)**2
    ozone=np.exp(-((y-layer)/5.5)**2)*fade
    rgb+=(to_rgb('#438DB8')-rgb)*ozone[...,None]*.57
    gradient(ax,[0,350,213,328],rgb,0)
    u=np.linspace(0,350,1800)
    # Cloud banks and veils of ash.
    for i in range(28):
        x0=rng.uniform(0,350)
        v=rng.uniform(242,274 if x0>155 else 265)
        w=rng.uniform(8,38)
        a=np.linspace(x0-w,x0+w,250)
        b=np.sin(np.linspace(0,np.pi,len(a)))**.6
        ax.fill_between(a,v-b*.78,v+(rng.uniform(.5,3)+rough(rng,len(a),1.1))*b,
                        color='#FFFAE3',lw=0,alpha=rng.uniform(.18,.48),zorder=1)
    for i,c in enumerate(['#ABA99E','#8E9996','#72888C','#5E7277']):
        ht=(23-4*i)*(1-.82*np.exp(-((u-165)/72)**2))
        v=220+ht*(.8+.28*np.sin(u*.064+i)+.1*np.sin(u*.193))+rough(rng,len(u),3.7)
        ax.fill_between(u,211,v,color=c,lw=0,zorder=2+i*.2,alpha=.67)
    plume(ax,rng,60,258,1)
    plume(ax,rng,316,252,.63)
    cone(ax,rng,13,220,43,27,False)
    cone(ax,rng,316,220,51,32,False)
    cone(ax,rng,60,220,55,38,True)
    # Reflective shallows between two rocky coasts.
    xx,yy=np.meshgrid(np.linspace(0,350,980),np.linspace(203,222,140))
    water=np.array(mix('#407880','#A6C8C5',((yy-203)/19)[...,None]))
    reflect=np.exp(-((xx-115)/24)**2)*.48+np.exp(-((xx-226)/19)**2)*.35
    gradient(ax,[0,350,203,222],water+(to_rgb('#FFDB9E')-water)*reflect[...,None],10)
    strokes=[]; colors=[]
    for j in range(1150):
        a,b=rng.uniform(0,350),rng.uniform(203,221.9)
        strokes.append([(a,b),(a+rng.exponential(2),b+.09)])
        colors.append(rng.choice(['#DDF4EE','#FFF3BB','#396B77','#649597']))
    ax.add_collection(LineCollection(strokes,linewidths=rng.uniform(.12,.55,len(strokes)),
                                     colors=colors,alpha=.55,zorder=10.4))
    for side in (-1,1):
        a=np.linspace(0,1,420)
        xx=(1-a)*(-119 if side<0 else 90)+(119 if side<0 else 260)
        top=216+12*(1-a)**1.6+rough(rng,len(a),2.3)*(1-a)
        edge=208+8*a+rough(rng,len(a),1.9)*(1-a)
        ax.fill_between(xx,edge,top,fc='#4F4B48' if side<0 else '#495B60',lw=0,zorder=11)
        for i in range(160):
            j=rng.integers(0,405)
            x0=xx[j]
            y0=rng.uniform(edge[j],top[j])
            w=rng.uniform(.4,4)*(1-a[j])+.3
            ax.add_patch(Polygon([(x0-w,y0),(x0-.4*w,y0+w*.48),(x0+w,y0+.3*w),(x0+w,y0)],
                                color=rng.choice(['#373C3F','#C39976','#998675','#A48971']),
                                lw=0,zorder=11.2,alpha=.62))
    # Sulfur fallout continues through the water into the sediment.
    for j in range(122):
        t=rng.random()
        a=106+26*t+rng.normal(0,4+10*t)
        b=272-66*t
        ax.add_patch(Circle((a,b),rng.uniform(.27,.98),fc='#FFD75E',ec='#8A5E19',
                            lw=.24,zorder=12,alpha=.82))
    for i in range(8):
        v=207-2.2*i+.68*np.sin(u/16+i*.18)+.24*np.sin(u/4)+rough(rng,len(u),.44)
        ax.fill_between(u,191,np.maximum(191,v),fc=['#CCAD82','#9A795F','#DDC396','#795C4D',
                            '#AD8668','#CAB08E','#836352','#513F36'][i],lw=0,zorder=12.3+i*.1)
    ax.scatter(rng.uniform(0,350,970),rng.uniform(191.2,206,970),s=rng.uniform(.05,.81,970),
               color=rng.choice(['#FCECB6','#5E463D','#A57D68'],970),alpha=.55,lw=0,zorder=13.2)
    for a in rng.uniform(91,150,29):
        ax.add_patch(Polygon([(a,0),(a+.9,.45),(a+.7,1.4),(a-.2,1)]+np.array([0,rng.uniform(197,205)]),
                        fc='#F0C448',ec='#765627',lw=.2,zorder=14))
    label(ax,14,312,'Без озона' if ru else 'No ozone',9,'#583A2B',weight='bold')
    line(ax,[(113,283),(123,285),(126,285)],'#79563C',.63,16)
    label(ax,139,285,chem('SO_2'),10,'#60401F',ha='center')
    label(ax,193,300,'Озоновый слой' if ru else 'Ozone layer',9,'#193F5D',weight='bold')
    wave(ax,105,279,ru)
    wave(ax,285,300,ru)


def dots(ax):
    # Deposit a small translucent dot centred on every coordinate. Add optical
    # densities before tone mapping, so even exact duplicates contribute. No
    # marker can occlude another. Render at print resolution, not on age bins.
    data=np.array([(float(r['age_mean'])/1000,float(r['D33S'])) for r in records(NAME)])
    px=fs.DPI/72
    x0,x1,y0,y1=24,346,26,180
    nx,ny=round(px*(x1-x0)),round(px*(y1-y0))
    ink=np.zeros((ny,nx))
    gx=(X(data[:,0])-x0)*nx/(x1-x0)-.5
    gy=(Y(data[:,1])-y0)*ny/(y1-y0)-.5
    r=np.arange(-6,7)
    for a,b in zip(gx,gy):
        ix,iy=round(a)+r,round(b)+r
        d=np.hypot(ix-a,(iy-b)[:,None])/px
        ink[np.ix_(iy,ix)]+=np.clip((.87-d)*3.1,0,1)
    d=np.log1p(ink)
    scale=(1-np.exp(-.6*d))[...,None]
    rgb=to_rgb('#C16823')+(np.array(to_rgb('#251934'))-to_rgb('#C16823'))*scale
    gradient(ax,[x0,x1,y0,y1],np.dstack((rgb,1-np.exp(-1.6*d))),6)


def render(lang):
    fig,ax=fs.canvas(328)
    ru=lang=='ru'
    landscape(ax,ru)
    label(ax,31,183,r'$\mathrm{\Delta^{33}S}$, ‰',10)
    ax.fill_between([START,END],28,191,fc='#F5E0BA',lw=0,zorder=1)
    for t in [-5,0,5,10,15]:
        y=Y(t)
        line(ax,[(LEFT-3,y),(RIGHT,y)],'#CDD3D4',.47,2)
        label(ax,LEFT-6,y,str(t).replace('-','−'),8,SOFT,ha='right')
    lo,hi=GUIDES['ordinary']
    ax.fill_between([LEFT,RIGHT],Y(lo),Y(hi),color='#87BFCB',lw=0,zorder=3)
    line(ax,[(LEFT,177),(LEFT,27),(RIGHT,27)],SOFT,.65,4)
    for t in np.arange(0,4.1,.5):
        x=X(t)
        line(ax,[(x,27),(x,24)],SOFT)
        label(ax,x,18,f'{t:g}',8,ha='center')
    label(ax,185,6,'Миллиардов лет назад' if ru else 'Billion years ago',8.7,ha='center')
    dots(ax)
    line(ax,[(START,177),(START,182),(END,182),(END,177)],'#8E5917',.88,8)
    a,b=GUIDES['transition']
    label(ax,END+7,182,f"≈ {b}{'-' if ru else '–'}{a} Ga",8.7,'#824B0A',weight='bold')
    label(ax,END+7,168,'Сильные отклонения исчезают' if ru else 'Large anomalies disappear',8.5)
    x=249
    line(ax,[(x,72),(x,84),(x+8,84)],'#21667B',.8,7)
    label(ax,x+12,84,'±'+str(hi)+'‰',8.6,'#1A5767',weight='bold')
    label(ax,x-18,96,'Обычная сортировка по весу' if ru else 'Sorting by weight alone',8.4,'#1A5767')
    fs.save(fig, NAME, lang)


if __name__ == '__main__':
    for lang in ('en','ru'):
        render(lang)
