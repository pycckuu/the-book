"""Gas exchange across three habitats at Stordalen Mire (data/ch10_stordalen.csv).
An imagined summer section, not one surveyed transect or a time series.
The ice-rich core under the palsa continues deeper beneath the moss bog.
Signed annual means on one linear carbon scale. SD printed beside each mean.
"""
import csv
from pathlib import Path

import numpy as np
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.colors import to_rgb
from matplotlib.patches import Rectangle, Ellipse, Polygon

import figstyle as fs
from figstyle import INK, SOFT, FILL, TEXT, label, mix

NAME = 'ch10_stordalen'
with (Path(__file__).parent / 'data' / (NAME + '.csv')).open(encoding='utf-8') as f:
    DATA = list(csv.DictReader(row for row in f if not row.startswith('#')))

CARBON = '#27675E'
ICE = '#96BCCB'
GROUND = 155


def gradient(ax,lo,hi,a,b,z=0):
    image = np.linspace(to_rgb(a),to_rgb(b),480)[:,None,:]
    ax.imshow(image,extent=(0,350,lo,hi),origin='lower',aspect='auto',zorder=z)


def strokes(ax,paths,colors,width,z):
    ax.add_collection(LineCollection(paths,colors=colors,linewidths=width,
                                     capstyle='round',zorder=z))


def rough(rng,x,amount=1):
    return sum(a*amount*np.interp(x,np.linspace(0,350,n),rng.normal(size=n))
               for n,a in [(26,1),(82,.58),(241,.33),(680,.18),(1500,.1)])


def mountain(ax,rng,x):
    gradient(ax,220,305,'#FFF1C9','#ACCFDD')
    # Ragged summer snowfields, successive shoulders of the distant hills.
    for j,(color,heights) in enumerate([
            ('#879CAD',[271,276,280,277,281,284,294,299,296,287,282,285,286,279,280,288]),
            ('#758F93',[285,278,277,272,264,262,266,272,269,266,269,262,259,260,271,275]),
            ('#537775',[273,268,255,255,252,247,247,244,251,250,242,242,253,253,256,269])]):
        ridge = np.interp(x,np.linspace(0,350,len(heights)),heights)+rough(rng,x,1.3)
        ax.fill_between(x,218,ridge,fc=color,lw=0,zorder=1+j)
        if j==0:
            snow = np.maximum(0,(ridge-283)*.41+rough(rng,x,2.1)-1.2)
            ax.fill_between(x,ridge-snow,ridge,fc='#F4F7F1',lw=0,zorder=1.1)
            faces = []
            for a in rng.uniform(0,350,200):
                y = np.interp(a,x,ridge)
                w = rng.uniform(2,14)
                faces.append([(a,y),(a-.75*w,y-w),(a+.1*w,y-2.1*w),(a+.4*w,y-w)])
            ax.add_collection(PolyCollection(faces,lw=0,fc='#647E930F',zorder=1.2))
    # A distant birch belt. Small light gaps between trunks.
    for j,color in enumerate(['#768957','#48695A','#315B51']):
        trees,cs = [],[]
        y = 237-5*j+5*np.sin(x/47+j)+rough(rng,x,1.45)
        ax.fill_between(x,205,y,fc=color,lw=0,zorder=4+j*.2)
        for a in rng.uniform(0,350,420):
            b = np.interp(a,x,y)
            h = rng.uniform(1,6)
            c = mix(color,'#D6C773',rng.uniform(0,.35))
            t = np.linspace(0,2*np.pi,16)
            r = rng.uniform(.72,1.25,16)
            trees.append(np.c_[a+.49*h*r*np.cos(t),b+.39*h+.67*h*r*np.sin(t)])
            cs.append(c)
        ax.add_collection(PolyCollection(trees,fc=cs,lw=0,zorder=4.1+j*.2))
    gradient(ax,192,218,'#B2CECA','#769C9D',5)
    for j in range(2):
        paths=[]
        for a,b in rng.uniform([0,202],[350,218],(450,2)):
            paths.append([(a,b),(a+rng.uniform(.25,7),b+rng.normal(0,.1))])
        strokes(ax,paths,['#DAF3EB9C','#516E623E'][j],rng.uniform(.1,.55,len(paths)),5.2)


def soil(ax,rng,x,top):
    # Fibre-rich peat and blue-grey saturated peat. The regional water
    # table reaches the fen surface. Its elevation is not plotted as data.
    base = np.linspace(GROUND,262,610)[:,None]
    u = np.maximum(0,top-base)
    m = np.clip((u/54),0,1)[...,None]
    rgb = to_rgb('#876448')+(np.array(to_rgb('#3A3432'))-to_rgb('#876448'))*m
    wet = ((np.tanh((202-base)/4)+1)*.5*(np.tanh((x-217)/14)+1)*.5)[...,None]
    rgb = rgb*(1-.53*wet)+np.array(to_rgb('#374F52'))*.53*wet
    rgb += (.019*np.cos(u*1.14)+rng.normal(0,.036,u.shape))[...,None]
    rgba = np.dstack((np.clip(rgb,0,1),base<top))
    ax.imshow(rgba,extent=(0,350,GROUND,262),origin='lower',aspect='auto',zorder=6)
    fibers,cs,wd=[],[],[]
    for _ in range(4700):
        a = rng.uniform(0,350)
        b = rng.uniform(GROUND+1,np.interp(a,x,top)-2)
        l = rng.uniform(.6,6)
        dx = np.linspace(0,l,6)
        y = b+np.sin(.6*dx+a)*.34+rng.normal(0,.21,6)
        if np.all(y<np.interp(a+dx,x,top)):
            fibers.append(np.c_[a+dx,y])
            cs.append(rng.choice(['#D5AA7040','#ECDFB33E','#28181164','#1618274B']))
            wd.append(rng.uniform(.14,.55))
    strokes(ax,fibers,cs,wd,6.1)

    # Local ground ice. The adjacent fen is fully thawed.
    ice = np.interp(x,[0,45,86,111,135,174,197,208,218,350],
                    [206,210,198,181,173,170,164,154,144,135])+rough(rng,x,1.5)
    for dy,c in [(4,'#59656B'),(2,'#70909C'),(0,ICE)]:
        ax.fill_between(x,GROUND,np.maximum(GROUND,ice+dy),fc=c,lw=0,zorder=7+(.1-.02*dy))
    facets,shades=[],[]
    for _ in range(640):
        a = rng.uniform(0,204)
        b = rng.uniform(GROUND,212)
        if b>np.interp(a,x,ice)-3: continue
        w = rng.uniform(1,12)
        h = rng.uniform(.4,2.5)
        path=[(a-w,b),(a,b+h),(a+w,b+.4*h),(a+.25*w,b-h)]
        facets.append([(u,max(GROUND,min(v,np.interp(u,x,ice)))) for u,v in path])
        shades.append(rng.choice(['#F5FFF68C','#64839480','#35576B2F','#DAF5FF81']))
    ax.add_collection(PolyCollection(facets,fc=shades,lw=0,zorder=7.2))
    # Roots stop at frozen ground.
    paths,cs=[],[]
    for a in rng.uniform(0,350,610):
        b = np.interp(a,x,top)+1
        length = rng.exponential(6 if a<210 else 12)+1
        bottom=max(GROUND+1,np.interp(a,x,ice)+3,b-length)
        u = np.linspace(0,1,16)
        p = a+rng.normal(0,1.45)*u+np.cumsum(rng.normal(0,.34,len(u)))
        paths.append(np.c_[p,b-(b-bottom)*u])
        cs.append(rng.choice(['#D0AD73AA','#F7DC997D','#352414B5']))
    strokes(ax,paths,cs,rng.uniform(.16,.53,len(cs)),7.4)


def sedges(ax,rng,a,b,s,z,bloom):
    blades,cs=[],[]
    for _ in range(16):
        h = rng.uniform(.42,1.13)*s
        lean = rng.uniform(-.68,.78)*s
        t = np.linspace(0,1,10)
        v = a+rng.normal(0,1.2)+lean*t**1.65
        u = b+h*(t-.45*t*t*abs(lean)/s)
        w = (1-t)*s*rng.uniform(.018,.056)
        blades.append(np.c_[np.r_[v-w,v[::-1]],np.r_[u,u[::-1]]])
        cs.append(mix('#284F40','#D9C85C',rng.uniform(.02,.85)))
    ax.add_collection(PolyCollection(blades,fc=cs,lw=0,zorder=z))
    if bloom:
        p = a+rng.uniform(.05,.4)*s
        q = b+1.22*s
        strokes(ax,[[(a,b),((a+p)/2,b+.63*s),(p,q)]],'#73642C',.55,z+.1)
        for j in range(8):
            ax.add_patch(Ellipse((p+rng.normal(.22,.63),q+rng.normal(0,.6)),
                                 2.3,3.4,angle=-18,fc=rng.choice(['#E8E2BF','#FFFFF2','#F5F6ED']),
                                 alpha=.89,lw=0,zorder=z+.2))


def plants(ax,rng,x,top):
    # Low shrubs, lichen and a red-gold Sphagnum carpet, then cotton grass.
    for a in rng.uniform(110,344,60):
        b = np.interp(a,x,top)
        sedges(ax,rng,a,b,rng.uniform(3,10) if a<225 else rng.uniform(8,29),
               8,a>240 and rng.random()<.29)
    clumps,cs=[],[]
    t = np.linspace(0,np.pi*2,11)
    for a in rng.uniform(0,350,1850):
        if a>226 and np.interp(a,x,top)<201: continue
        b = np.interp(a,x,top)+rng.uniform(-1.5,2)
        color = rng.choice(['#92984D','#C7C49A','#CCD1AD','#465F40','#87926E'] if a<108
                     else ['#A45229','#B4732A','#D5A843','#A5943A','#EBC46B'] if a<218
                     else ['#316346','#697539','#AA9F39'])
        r = rng.uniform(.6,2.4)*rng.uniform(.66,1.29,len(t))
        clumps.append(np.c_[a+r*np.cos(t),b+.76*r*np.sin(t)])
        cs.append(color)
    ax.add_collection(PolyCollection(clumps,fc=cs,ec='#362B1440',lw=.14,zorder=9))
    stems,leaves,colors=[],[],[]
    for a in rng.uniform(1,107,21):
        b = np.interp(a,x,top)
        for j in range(6):
            dx = rng.uniform(-6,7)
            h = rng.uniform(4,17)
            stems.append([(a,b),(a+dx*.6,b+.38*h),(a+dx,b+h)])
            for f in np.linspace(.4,1,6):
                d = rng.choice([-1,1])
                p = (a+dx*f,b+h*f)
                leaves.append(np.array([p,p,p,p])+[(0,0),(.72*d,1.4),(2.2*d,1.4),(1.6*d,.24)])
                colors.append(mix('#224536','#ACA138',rng.uniform(0,.9)))
    strokes(ax,stems,'#6B4632',.46,10)
    ax.add_collection(PolyCollection(leaves,fc=colors,ec='#324332',lw=.12,zorder=11))
    for a in [229,244,272,281,313,339]:
        sedges(ax,rng,a,np.interp(a,x,top),rng.uniform(17,34),11,True)
    # Fen pools.
    ax.fill_between(x,top,np.maximum(top,202),where=top<202,fc='#85C5CF',alpha=.86,lw=0,zorder=12)
    ax.plot(x,np.where(top<202,202,np.nan),lw=.68,color='#D8FFF5',zorder=12.1)


def plot(ax,say):
    baseline,scale = 101,.80
    for x,row,en,ru in zip([56,171,287],DATA,['Palsa','Moss bog','Sedge fen'],
                           ['Мёрзлый бугор','Моховое болото','Осоковое болото']):
        label(ax,x,315,say(en,ru),11,INK,weight='bold',ha='center')
        a = x-29
        for gas,col,edge in [('co2','#94BDB3',CARBON),('ch4',FILL['ch4'],TEXT['ch4'])]:
            value,sd = [float(row[gas+'_'+k+'_gC_m2_yr']) for k in ('mean','sd')]
            height = scale*value
            ax.add_patch(Rectangle((a-6,baseline),12,height,fc=col,lw=0))
            y = baseline+height
            line_y = max(y,baseline+9) if value>0 else min(y,baseline-10)
            label(ax,a+12,line_y,f'{value:+.1f} ± {sd:.1f}'.replace('-','−'),9,edge,weight='bold')
        for start,end in ((a-17,a-7),(a+7,a+74)):
            ax.plot([start,end],[baseline,baseline],color=SOFT,lw=.46,zorder=.8)
    label(ax,3,baseline,'0',8,SOFT)
    fs.arrow(ax,(8,135),(8,146),TEXT['ch4'],head=5)
    fs.arrow(ax,(104,146),(104,135),CARBON,head=5)
    label(ax,16,140,fs.chem('CH_4'),10,TEXT['ch4'])
    label(ax,37,140,say('to air','в воздух'),9,TEXT['ch4'])
    label(ax,112,140,fs.chem('CO_2'),10,CARBON)
    label(ax,134,140,say('from air','из воздуха'),9,CARBON)
    label(ax,345,140,say('g C per m$^2$ per year','g C на m$^2$ в год'),10,INK,ha='right')


def draw(lang):
    def say(en,ru):
        return ru if lang=='ru' else en
    fig,ax = fs.canvas(325)
    rng = np.random.default_rng(515)
    x = np.linspace(0,350,1750)
    top = np.interp(x,[0,32,70,89,102,114,136,157,184,199,218,234,258,276,300,326,350],
                    [235,242,240,234,220,216,218,213,216,215,209,204,198,204,197,203,202])
    top += rough(rng,x,1.28)
    mountain(ax,rng,x)
    soil(ax,rng,x,top)
    plants(ax,rng,x,top)
    plot(ax,say)
    fs.save(fig,NAME,lang)


if __name__ == '__main__':
    for language in ('en','ru'):
        draw(language)
