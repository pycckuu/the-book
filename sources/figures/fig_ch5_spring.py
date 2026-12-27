"""Mushroom Spring, September 2005. Two peaks on one clock, with site context.
Only printed observations from Steunou et al. 2008 (see data/ch5_spring.csv).
The panorama interprets the described shadow. It is not a map, photograph,
solar-position reconstruction or light curve. No other campaign is spliced in.
"""
from pathlib import Path
import csv
import numpy as np
from matplotlib.patches import Polygon, Rectangle, Circle
from matplotlib.collections import PolyCollection, LineCollection
from matplotlib.colors import to_rgb
from scipy.interpolate import CubicSpline
HERE=Path(__file__).resolve().parent
import figstyle as fs
from figstyle import INK, SOFT, TEXT, label, mix

PINE='#284D49'
TEAL='#19665F'
STONE='#998678'


def trees(ax,rng,xs,ys,heights,color,z):
    polys,colors=[],[]
    for x,y,h in zip(xs,ys,heights):
        c=mix(color,INK,rng.uniform(0,.19))
        dx=rng.normal(0,.029)
        w=h*rng.uniform(.09,.18)
        polys.append([(x-.055*w,y),(x+.055*w,y),(x+dx*h,y+.95*h)])
        colors.append(mix(c,INK,.23))
        for j in range(6):
            by=y+h*(.12+.128*j)
            cx=x+(by-y)*dx
            r=w*(1-.132*j)
            dy=h*(.25-.014*j)
            p=[(cx+dx*dy,by+dy)]
            for s in [-1,1]:
                half=[(cx+s*r*xx,by+dy*yy) for xx,yy in
                      [(0.38,.54),(.37,.45),(.73,.32),(.59,.27),(1,.06),
                       (.89,.08),(1,-.03),(.51,.04),(.3,.02),(0,.12)]]
                p.extend(half if s<0 else half[::-1])
            polys.append(p)
            colors.append(mix(c,'#DED7AB',rng.uniform(0,.095)))
    ax.add_collection(PolyCollection(polys,fc=colors,ec='none',zorder=z))


def panorama(ax):
    rng=np.random.default_rng(855)
    y0=190
    sky=np.array(to_rgb('#AED0D8'))
    low=np.array(to_rgb('#FFF1D6'))
    x=np.linspace(0,350,1400)
    y=np.linspace(y0,289,396)[:,None]
    t=np.clip((y-234)/60,0,1.0)[...,None]
    scene=low+(sky-low)*t
    glow=np.exp(-((x-296)**2+(y-258)**2)/2600)[...,None]
    scene=scene+(np.array(to_rgb('#FFE3A0'))-scene)*glow
    ax.imshow(scene,origin='lower',extent=(0,350,y0,289),aspect='auto',zorder=0)
    for r,a in [(21,.14),(15,.21),(10,1)]:
        # The sun is up but still behind the ridge, so the spring lies in shade.
        ax.add_patch(Circle((296,257),r,fc='#FFFBE0',alpha=a,ec='none',zorder=1))
    # Four receding, individually broken ridgelines with trees on nearer slopes.
    profiles=[
        ([261,263,259,263,266,259,255,254,248,255,262,259,267,269],'#A1B3AD',0),
        ([253,250,247,251,249,245,242,250,256,255,261,265,261,264],'#799689',4),
        ([259,252,250,242,240,239,235,237,240,249,254,253,259,256],'#53776C',7),
        ([243,244,237,234,232,231,230,229,232,233,238,240,247,253],'#395E56',12)]
    for i,(p,c,h) in enumerate(profiles):
        z=2+i*2
        ridge=CubicSpline(np.linspace(0,350,len(p)),p)(x)
        for k,r in [(30,1.8),(88,.7),(365,.35)]:
            ridge+=np.interp(x,np.linspace(0,350,k),rng.uniform(-r,r,k))
        ax.fill_between(x,y0,ridge,color=c,lw=0,zorder=z)
        if h:
            xx=rng.uniform(0,350,int(2800/h))
            trees(ax,rng,xx,np.interp(xx,x,ridge)-1,rng.uniform(.4*h,h,xx.size),c,z+.2)
    # Flat siliceous apron and tussocks along the far bank.
    bank=229+2*np.sin(x/49)+np.interp(x,np.linspace(0,350,60),rng.uniform(-1.4,1.4,60))
    ax.fill_between(x,y0,bank,color='#C3B18F',zorder=11,lw=0)
    for i in range(3):
        xx=rng.uniform(0,350,750)
        yy=np.interp(xx,x,bank)+rng.uniform(-3,.5,xx.size)
        ax.add_collection(LineCollection([[(a,b),(a+rng.uniform(-1,1),b+rng.uniform(.5,3))]
                         for a,b in zip(xx,yy)],colors=['#797747','#A79656','#D9C789'][i],
                         lw=.34,zorder=11.2+i*.1))
    for lo,hi in [(0,47),(314,350)]:
        xx=rng.uniform(lo,hi,13)
        trees(ax,rng,xx,rng.uniform(222,229,13),rng.uniform(15,43,13),PINE,12)
    # View across an irregular sinter rim. All contours share one shoreline.
    X,Y=np.meshgrid(x,np.linspace(y0,224,210))
    v=(Y-212)/12
    u=(X-187)/128
    phi=np.arctan2(v,u)
    dist=np.hypot(u,v)+.045*np.sin(7*phi)+.045*np.cos(11*phi+1)+.022*np.sin(26*phi)
    dist+=.04*np.sin(X/9+.5*Y)+.018*np.cos(X/2-.6*Y)
    dist-=.9*np.exp(-((X-113+3.1*(Y-202)+8*np.sin(Y/3))/17)**2)*np.clip(-v-.35,0,1)
    dist-=.45*np.exp(-((X-226-13*np.cos(.37*Y))/30)**2)*np.clip(-v,0,1)
    palette=['#588F94','#76AAAA','#A2C2B5','#A4B489','#A59248','#C28842',
             '#DFA460','#C18C5C','#D0AF84','#E0CFAD','#DFD0B2','#C3B18F']
    radii=[0,.45,.61,.72,.81,.9,1,1.08,1.19,1.32,1.5,2]
    rgb=np.stack([np.interp(dist,radii,c) for c in np.array(list(map(to_rgb,palette))).T],axis=-1)
    rgb+=rng.normal(0,.022,X.shape)[...,None]+.025*np.sin(94*dist[...,None])
    shade=(.30/(1+np.exp(-(X-135-1.6*(Y-210)-6*np.sin(.18*Y))/7)))[...,None]
    rgb=rgb*(1-shade)+np.array(to_rgb('#314657'))*shade
    ax.imshow(np.clip(rgb,0,1),extent=(0,350,y0,224),origin='lower',aspect='auto',zorder=13)
    # Ripples, sinter and gravel, then the steam rising in front of the forest.
    for i in range(2):
        iy,ix=np.where((dist<.65) if i==0 else (dist>1.17))
        idx=rng.choice(len(iy),220 if i==0 else 590)
        p=np.c_[X[iy[idx],ix[idx]],Y[iy[idx],ix[idx]]]
        q=p+np.c_[rng.uniform(.32,5 if i==0 else 2,len(p)),rng.normal(0,.1,len(p))]
        ax.add_collection(LineCollection(list(zip(p,q)),lw=rng.uniform(.18,.72,len(p)),
                          color='white' if i==0 else STONE,alpha=.46,zorder=13.1))
    for x0,y1,w,h,ang in [(64,211,20,45,-.4),(100,212,25,36,-.3),
                           (166,217,33,48,-.32),(245,214,21,54,-.54),
                           (296,213,16,30,-.45)]:
        u,v=np.meshgrid(np.linspace(-2.2,2.2,155),np.linspace(0,1,170))
        u=u-ang*v-.18*np.sin(v*10+x0)-.12*np.cos(15*v)
        cloud=np.ones((*u.shape,4))
        cloud[...,3]=.44*np.sin(np.pi*v)**.8*np.exp(-u**2/(.07+v))*(1-v**1.5)
        ax.imshow(cloud,extent=(x0-2.2*w,x0+2.2*w,y1,y1+h),origin='lower',
                  aspect='auto',zorder=14)
    for xx in rng.uniform(0,350,65):
        yy=rng.uniform(190.8,197)
        if 117<xx<266: continue
        w=rng.uniform(1,6)
        pts=np.array([(-1,0),(-.74,.34),(.4,.42),(1,.15),(.8,-.16),(-.26,-.18)])
        pts[:,1]=np.maximum(y0,yy+w*pts[:,1])
        pts[:,0]=xx+w*pts[:,0]
        ax.add_patch(Polygon(pts,fc=mix(STONE,'#EBDDB6',rng.uniform(.1,.65)),ec='none',zorder=15))
        ax.add_patch(Polygon(pts[[1,2,3,5]],fc='#E7D7B3',alpha=.6,ec='none',zorder=15.1))


def render(lang):
    with (HERE/'data/ch5_spring.csv').open() as f:
        rows={r['event']: r for r in csv.DictReader(line for line in f if not line.startswith('#'))}
    ru=lang=='ru'
    fig,ax=fs.canvas(289)
    panorama(ax)
    def clock(hm):
        h,m=map(int,hm.split(':'))
        return 37+15*(h+(24 if h<12 else 0)+m/60-14.5)
    def pos(key):return clock(rows[key]['start_hhmm'])
    def rule(x,y,u,v,c=fs.HAIR,w=.55):
        ax.plot([x,u],[y,v],c=c,lw=w,zorder=4,solid_capstyle='butt')
    def mid(x,y,txt,size=8,c=INK,**kw):
        return label(ax,x,y,txt,size,c,ha='center',**kw)
    first,last=pos('afternoon'),clock(rows['shade']['end_hhmm'])
    y0=65
    height=lambda v:y0+v*.49
    ax.add_patch(Rectangle((pos('shade'),y0),last-pos('shade'),111,fc='#FAEACA',lw=0,zorder=1))
    for v in (0,100,200):
        y=height(v)
        rule(first,y,last,y,SOFT if v==0 else '#CDD3D4')
        label(ax,30,y,str(v),8,SOFT,ha='right')
    label(ax,first,177,('Этилен, ' if ru else 'Ethylene, ')+r'$\mathrm{nmol\,cm^{-2}\,h^{-1}}$',10)
    for key in ('evening','morning'):
        x=pos(key)
        val=int(rows[key]['ethylene_nmol_cm-2_h-1'])
        y=height(val)
        ax.add_patch(Rectangle((x-3.1,y0),6.2,y-y0,fc=TEAL,ec='none',zorder=6))
        label(ax,x-4.5,y,str(val),9,TEAL,ha='right',weight='bold')
    ticks=[rows[k]['start_hhmm'] for k in ('afternoon','evening')]+['00:00',
          rows['shade']['start_hhmm'],rows['morning']['start_hhmm'],rows['shade']['end_hhmm']]
    for hm in ticks:
        x=clock(hm)
        rule(x,y0,x,y0-3,SOFT,.7)
        mid(x,y0-10,hm,7.8,INK)
    # The pale strip is exactly the approximate interval given by the authors.
    a=pos('shade')
    rule(a,176,last,176,'#98702B',.9)
    rule(a,176,a,171,'#98702B',.9)
    rule(last,176,last,171,'#98702B',.9)
    label(ax,a-5,176,'В тени холмов' if ru else 'In the shade of the hills',8,'#765522',ha='right')
    for key,dx in [('afternoon',0),('evening',41),('morning',-27)]:
        x=pos(key)
        rule(x,48,x+dx,39,TEXT['o2'],.7)
    a=rows['afternoon']
    depth='≈'+a['penetration_low_mm']+('-' if ru else '–')+a['penetration_high_mm']+' mm'
    details=[(45,'Кислород проникает\nна глубину '+depth,'Oxygen reaches\na depth of '+depth),
             (138,'Кислорода в мате\nпочти не осталось','Oxygen nearly gone\nfrom the mat'),
             (274,'Кислород расходуется быстрее,\nчем образуется','The mat uses oxygen faster\nthan it makes it')]
    for x,r,e in details:
        mid(x,25,r if ru else e,8,TEXT['o2'])
    fs.save(fig, 'ch5_spring', lang)


if __name__=='__main__':
    for lang in ('en','ru'):
        render(lang)
