"""Surface scenes and a cut through a developing Myxococcus fruiting body.

Only the lower section has a scale. Its envelope uses the reported approximate
dimensions. The upper bound on diameter is rounded to one significant digit.
No count or spatial frequency is encoded. See data/ch6_myxococcus.csv.
"""
import csv
from pathlib import Path
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import PathPatch, Ellipse
import figstyle as fs
from figstyle import INK, SOFT, LOSS, label, mix

TEAL, SEA, RIM = '#115355', '#56A093', '#65401D'
OCHRE, PREY = '#CA8537', '#767394'
TAU = np.pi*2


def stroke(ax, x, y, c, w, z):
    ax.plot(x, y, lw=w, c=c, solid_capstyle='round', zorder=z)


def shape(ax, p, c, e='none', w=0, z=2):
    item = PathPatch(fs.smooth(p, closed=True), fc=c, ec=e, lw=w, zorder=z)
    ax.add_patch(item)
    return item


def lens(ax,x,y,w,h,c,z,angle=0):
    ax.add_patch(Ellipse((x,y), w,h, angle=np.degrees(angle), fc=c,lw=0,zorder=z))


def hunter(ax,x,y,a,length,width,z=8,curve=.22,tone=.15):
    p = fs.rod(x,y,length,width,a,curve)
    shape(ax,p,mix(SEA,TEAL,tone),TEAL,.43,z)
    u = np.linspace(-1,1,24)
    arc = np.c_[u*(length-width)*.47,width*(curve*(.5-u*u)+.18)]
    xy = fs._place(arc,x,y,a)
    stroke(ax,*xy.T,mix(SEA,amount=.52),width*.2,z+.1)


def stone(ax, rng, x,y,w,h,z):
    t = np.linspace(0, TAU, 9, endpoint=False)
    r = rng.uniform(.72,1.12,len(t))
    p = np.c_[x+w*r*np.cos(t), y+h*r*np.sin(t)]
    c = mix('#9D7046','#F2D8A5',rng.uniform(.26,.87))
    shape(ax,p,c,mix(c,RIM,.36),.36,z)
    shape(ax,(p-(x,y))*.72+(x-w*.12,y+h*.14),mix(c,amount=.28),z=z+.1)
    lens(ax,x-w*.26,y+h*.42,w*.58,h*.20,mix(c,amount=.56),z+.2,.23)


def soil(ax,rng):
    # A thin film over granular ground, seen obliquely.
    y0,y1 = 176,298
    yy,xx = np.mgrid[0:1:480j,0:1:1400j]
    f = .27+.33*np.sin(xx*7+yy*4)**2+.4*yy
    rgb = np.array(to_rgb('#E2C89F'))+f[:,:,None]*np.array([.112,.176,.24])
    ax.imshow(rgb, extent=(0,350,y0,y1), origin='lower', aspect='auto',zorder=0)
    ax.scatter(rng.uniform(0,350,4600),rng.uniform(y0,y1,4600),
               s=rng.uniform(.04,1.4,4600),color='#AC7E4B',lw=0,alpha=.27,zorder=1)
    for i in range(114):
        x = rng.uniform(0,350)
        y = rng.choice([178,296])+rng.normal(0,5)
        stone(ax,rng,x,y,rng.uniform(2,9),rng.uniform(1,4.6),2)
    for x,y,w,h in [(0,282,29,11),(22,294,19,10),(93,182,28,12),
                    (170,292,30,11),(335,296,29,14),(344,180,25,11)]:
        stone(ax,rng,x,y,w,h,2.4)
    for y in [174,300]:
        ax.fill_between([0,350],y-14 if y<200 else y-2,y+2 if y<200 else y+14,
                        lw=0,color='white',zorder=3)


def stream(ax,rng,knots,n,spacing,length,width,z):
    """Align neighbouring rods along lanes of a smooth gliding trail."""
    path = fs._sample(knots,60)
    steps = np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
    a = np.unwrap(np.arctan2(np.gradient(path[:,1]),np.gradient(path[:,0])))
    for j in range(n):
        d = (j-(n-1)/2)*spacing
        cx,cy = path[:,0]-np.sin(a)*d,path[:,1]+np.cos(a)*d
        stroke(ax,cx,cy,'#FFF8E6',spacing*.93,z-.3)
        s = rng.uniform(0,length*.87)
        while s<steps[-1]-length*.14:
            i = np.searchsorted(steps,s)
            size = length*rng.uniform(.8,1.05)
            hunter(ax,cx[i],cy[i],a[i]+rng.normal(0,.055),size,width,z,
                   rng.uniform(-.24,.24),rng.uniform(0,.55))
            s += size*rng.uniform(1.05,1.38)


def swarm(ax,rng):
    for x,y,r in [(96,246,1),(107,247,.8),(118,232,.94),(111,222,.95),
                  (101,218,1),(108,260,1),(118,253,.85),(126,242,1),
                  (97,270,.9),(124,267,.9),(130,221,.74),(106,273,.8)]:
        a = rng.uniform(-1.6,1.6)
        fs.cell(ax,fs.rod(x,y,r*12,r*6,a),PREY,z=5)
        lens(ax,x-.5,y+.65,6*r,2*r,'#DCDAEB',5.1,a)
    for x,y in [(87,232),(99,236),(91,215)]:
        for i in range(18):
            dx,dy = rng.normal(0,4.8,2)
            lens(ax,x+dx,y+dy,1.5,1.45,fs.FILL['organic'],5)
        p = fs.rod(x,y,12,6,rng.uniform(-1,1))
        stroke(ax,*p[5:-6].T,PREY,1,5.1)
    for path,n in [([(-6,188),(30,197),(60,211),(81,221)],3),
                   ([(-6,226),(32,222),(58,231),(81,241)],4),
                   ([(-4,256),(36,254),(60,266),(91,261)],3)]:
        stream(ax,rng,path,n,5.7,23,3.8,6)
    for x,y,a in [(49,281,-.1),(20,273,.25),(68,203,.52),(22,247,.08)]:
        hunter(ax,x,y,a,21,3.4,7)
    fs.arrow(ax,(4,239),(26,243),TEAL,head=4.5,width=.94,bend=-.046)


def aggregation(ax,rng):
    # Trails curl around the rising mound. Far lanes are foreshortened.
    for path,n in [([(175,277),(202,268),(224,265),(253,258)],3),
                   ([(177,185),(217,200),(231,221),(249,229)],4),
                   ([(339,191),(300,199),(280,220)],3),
                   ([(349,269),(318,253),(296,249)],3),
                   ([(180,237),(206,243),(244,241)],2)]:
        stream(ax,rng,path,n,4,15.2,2.36,6)
    x,y = 273,235
    lens(ax,x+3,y-2,102,40,'#B49F77',6.3)
    for j in range(19):
        h = j*1.98
        w = 46*np.sqrt(1-(h/40)**2)
        b = w*.39
        f = j/19
        lens(ax,x,y+h,2*w,2*b,mix(TEAL,'#AAC297',f),7+j)
        t = rng.uniform(-.3,0)
        while t<TAU-.24:
            dx,dy = w*np.cos(t),b*np.sin(t)
            tangent = np.arctan2(b*np.cos(t),-w*np.sin(t))
            ds = np.hypot(w*np.sin(t),b*np.cos(t))
            l = rng.uniform(11,15)*ds/w
            depth = np.clip(.46+.22*np.cos(t)-.44*f+rng.normal(0,.15),0,.81)
            hunter(ax,x+dx,y+h+dy,tangent,l,2.43,7.2+j,.22,depth)
            t += (l+rng.uniform(.5,2.2))/ds
    for j in range(4):
        for k in (-1,1):
            hunter(ax,x+7*k+j*.4,y+30+j*3,-k*.12,12,2.26,27,.16)
    # Broken rods are symbols for losses during development. Their sites
    # are illustrative. No material transfer to the mound is assumed.
    for x,y,a in [(148,205,.27),(165,218,.50),(181,201,.59),(151,249,-.4),
                  (165,252,-.67),(148,230,-.3),(184,256,.25),(153,272,.42)]:
        p = fs.rod(x,y,16,3.65,a,.24)
        item = shape(ax,p,mix(LOSS,amount=.76),LOSS,.55,9)
        item.set_hatch('///////')
        item.set_linestyle((0,(3,1.8)))
        for dx,dy in rng.normal(0,2,(8,2)):
            lens(ax,x+9*np.cos(a)+dx,y+9*np.sin(a)+dy,1,1,LOSS,9)
    fs.arrow(ax,(188,222),(214,230),TEAL,head=4,width=.92,bend=-.05)
    fs.arrow(ax,(343,208),(318,217),TEAL,head=4,width=.92,bend=.06)


def section(ax,rng,d):
    scale = 2.48
    cx,y = 175,32
    r,h = d['width_limit']*scale/2, d['height']*scale
    length,width,diam = (d[k]*scale for k in ('length','width','diameter'))
    # A mound sheltered by matrix over a textured, planar substrate.
    ax.fill_between([0,350],16,y,color='#C8AE86',lw=0)
    for j in range(4):
        t = np.linspace(0,350,110)
        v = 17+3.4*j+1.23*np.sin(t/14+2*j)+.58*np.cos(t/5+j)
        ax.fill_between(t,v,v+2,color='#DDC39C',lw=0)
    for i in range(95):
        stone(ax,rng,rng.uniform(0,350),rng.uniform(20,28),rng.uniform(1,6),rng.uniform(.8,3),3)
    stroke(ax,[0,350],[y,y],RIM,.63,4)
    def roof(u):
        s = (u-cx)/r
        return y+h*np.maximum(0,1-s**2)**.78*(1-.025*np.sin(10*s)**2-.013*np.sin(19*s)**2)
    t = np.linspace(cx-r,cx+r,251)
    top = roof(t)
    ax.fill_between(t,y,top,facecolor='#F5D79C',ec=RIM,lw=.86,zorder=5)
    for j in range(1,26):
        fold = (top-y)*(1-j*.028)
        ax.fill_between(t, y, y+fold, color=mix('#E8BE81','#FFF4D8',min(1,j/12)),lw=0,zorder=5.1)
    for j in range(30):
        z = (j+1)/32
        stroke(ax,t,y+(top-y)*(z+.024*np.sin(t/6+4*j)), '#F9E4BC', .45,5.2)
    for i in range(4):
        stroke(ax,t,top-(top-y)*i*.014,mix(RIM,OCHRE,i/3),.54,6)
    # Stagger the cells in a section through the matrix. Darker edges,
    # varied chord lengths and glints distinguish spores from long rods.
    centers = []
    for j,v in enumerate(np.arange(y+9,y+h,.98*diam)):
        for u in np.arange(cx-r+(j%2)*.53*diam,cx+r,1.1*diam):
            a,b = rng.normal(0,.39,2)+(u,v)
            if roof(a)-b>4 and rng.random()>.055:
                centers.append((a,b))
    for a,b in centers:
        size = diam*rng.uniform(.61,1)
        tone = np.clip(.38+.25*(a-cx)/r-.36*(b-y)/h+rng.normal(0,.17),0,.8)
        lens(ax,a,b,size,size,mix('#B0641A',RIM,tone),7)
        lens(ax,a-.12,b+.18,size*.73,size*.74,mix('#FFDA7D',OCHRE,tone),8)
        lens(ax,a-.4,b+.57,size*.31,size*.29,'#FFF6D6',9)
    for j in range(2):
        for u in np.arange(12+j*8,341,length+2.7):
            if j and rng.random()<.25:
                continue
            hunter(ax,u,y+1.8+j*3.4,rng.normal(0,.045),length,width,10,rng.uniform(-.18,.18))
    for a,b,c in [(14,47,.23),(32,43,-.25),(47,53,.13),(24,55,-.25),
                  (310,46,.24),(334,47,.21),(322,56,-.39),(339,58,.38)]:
        hunter(ax,a,b,c,length,width,10)
    # Scale bar below the section.
    a,b = cx-10*scale,cx+10*scale
    stroke(ax,[a,b],[7,7],INK,1.15,10)
    for u in (a,b):
        stroke(ax,[u,u],[5.3,8.7],INK,.83,10)
    label(ax,b+5,7,'20 µm')


def draw(lang):
    with (Path(__file__).parent / 'data/ch6_myxococcus.csv').open(encoding='utf-8') as f:
        d = {r['quantity']:float(r['value']) for r in csv.DictReader(s for s in f if not s.startswith('#'))}
    ru = lang == 'ru'
    fig,ax = fs.canvas(322)
    rng = np.random.default_rng(42)
    soil(ax,rng)
    swarm(ax,rng)
    aggregation(ax,rng)
    section(ax,rng,d)
    for x, name in [(64,'Охота' if ru else 'Hunting'),
                    (249,'Пища кончилась' if ru else 'Food runs out')]:
        label(ax,x,311,name,9,weight='bold',ha='center')
    for x,name in [(34,'Хищники' if ru else 'Hunters'),(106,'Добыча' if ru else 'Prey'),
                   (175,'Лизис клеток' if ru else 'Cells break open'),(278,'Холмик' if ru else 'Mound')]:
        label(ax,x,166,name,8,ha='center')
    label(ax,175,141,('Разрез плодового тела' if ru else 'Fruiting body in section')+
          f", {d['age']:g} h",9,weight='bold',ha='center')
    for x,name,c in [(43,'Палочки снаружи' if ru else 'Peripheral rods',TEAL),
                     (302,'Будущие споры' if ru else 'Developing spores',RIM)]:
        label(ax,x,109,name,8,c,ha='center',weight='bold')
    for p in [[(42,101),(42,76),(26,60)],[(301,101),(301,91),(267,73)]]:
        stroke(ax,*np.array(p).T,SOFT,.66,11)
    fs.save(fig, 'ch6_myxococcus', lang)


if __name__ == '__main__':
    for language in ('en','ru'):
        draw(language)
