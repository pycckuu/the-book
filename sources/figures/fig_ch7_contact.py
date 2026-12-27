"""Measured diameters above. Below, alternative mechanisms of entry, unscaled.
All paths are original. No ancient cell or membrane topology is reconstructed.
"""
import csv
from pathlib import Path
import numpy as np
from matplotlib.patches import PathPatch, Circle
from matplotlib.collections import LineCollection
import figstyle as fs
from figstyle import INK, SOFT, mix, label

with Path(__file__).with_name('data').joinpath('ch7_contact.csv').open(encoding='utf-8') as f:
    DATA = {r['feature']: r for r in csv.DictReader(s for s in f if not s.startswith('#'))}

EDGE, BODY, LIGHT = '#184D51', '#68ACA2', '#D6EBCE'
AMBER, RUST = '#EDAD5C', '#863E20'
TAU = np.pi*2


def stroke(ax,p,c,w,z,**kw):
    ax.plot(*np.asarray(p).T,color=c,lw=w,solid_capstyle='round',zorder=z,**kw)


def ring(x,y,r):
    a = np.linspace(0,TAU,100,endpoint=False)
    return (x,y)+r*np.c_[np.cos(a),np.sin(a)]


def shell(ax,p,fc,ec,w,z):
    obj = PathPatch(fs.smooth(p,closed=True),facecolor=fc,edgecolor=ec,lw=w,zorder=z)
    ax.add_patch(obj)
    return obj


def dots(ax,rng,p,n,c,size,z):
    q = rng.uniform(p.min(0),p.max(0),(n,2))
    q = q[fs.MPath(p).contains_points(q)]
    ax.scatter(*q.T,s=rng.uniform(.05,size,len(q)),color=c,lw=0,alpha=.52,zorder=z)


def vesicle(ax,x,y,r):
    for k,c in [(1,EDGE),(.86,BODY),(.66,LIGHT),(.27,'#F9FCF4')]:
        u = .44*r*(1-k)
        ax.add_patch(Circle((x-u,y+u),r*k,fc=c,lw=0,zorder=6))


def branches(ax,rng,paths,width,z):
    # Lay down all outlines before filling so the junctions remain continuous.
    routes = [fs._sample(path,42) for path in paths]
    layers = [(1,EDGE),(.84,BODY),(.62,'#AAD1B7'),(.4,LIGHT)]
    for k,c in layers:
        ax.add_collection(LineCollection(routes,colors=c,linewidths=k*width,
                                         capstyle='round',joinstyle='round',zorder=z))
    for p in routes:
        q = p[::3]
        normal = np.gradient(q,axis=0)[:,::-1]*(-1,1)
        normal /= np.linalg.norm(normal,axis=1)[:,None]
        d = q+normal*width*rng.uniform(-.31,.31,(len(q),1))
        ax.scatter(*d.T,s=rng.uniform(.05,.46,len(d)),c=EDGE,alpha=.48,lw=0,zorder=z+.1)
        stroke(ax,q+width*normal*.26,'#FFFDE7',.38,z+.1,alpha=.85)


def archaeon(ax,rng,x,y,r,z=5,p=None):
    if p is None:
        p = ring(x,y,r)
        for k,c in [(1,EDGE),(.966,BODY),(.923,EDGE),(.901,'#94C5B2'),
                    (.858,'#B2D3BA'),(.81,LIGHT)]:
            q = (x,y)+(p-(x,y))*k
            shell(ax,q,c,'none',0,z)
    else:
        # Keep a continuous membrane around the concave cup.
        q = p
        for w,c in [(4.6,EDGE),(3.1,BODY),(1.4,EDGE)]:
            shell(ax,p,LIGHT,c,w,z)
    dots(ax,rng,q,round(r*18),EDGE,.63,z+.1)
    dots(ax,rng,q,round(r*7),'white',2,z+.1)
    for i in range(10):
        a,b,c = rng.uniform(0,TAU,3)
        t = np.linspace(0,1.18,130)+a
        h = (.34+.18*np.sin(7*t+b)+.08*np.cos(18*t+c))*r
        u = t+.37*np.cos(7*t+b)+.19*np.sin(18*t+c)
        loop = np.c_[h*np.cos(u),h*np.sin(u)] + (x,y)
        stroke(ax,loop,EDGE,.48,z+.2,alpha=.60)
    if r>30:
        for i in range(112):
            a = i*TAU/112
            h = np.array([np.cos(a),np.sin(a)])
            v = np.array([-h[1],h[0]])
            u = (x,y)+.947*r*h
            stroke(ax,[u-.018*r*h-.37*v,u+.017*r*h+.37*v],LIGHT,.61,z+.3)


def bacterium(ax,rng,x,y,a):
    for length,w,c in [(39,17,RUST),(37.4,15.4,AMBER),(34,12.5,RUST),(32.8,11.3,'#FFE9B4')]:
        p = fs.rod(x,y,length,w,a)
        shell(ax,p,c,'none',0,8)
    dots(ax,rng,p,205,RUST,.53,8.2)
    u = np.linspace(-11,11,190)
    p = fs._place(np.c_[u+1.6*np.cos(1.7*u),2.3*np.sin(1.7*u)+np.sin(.71*u)],x,y,a)
    stroke(ax,p,RUST,.55,8.3)


def specimen(ax,rng,ru):
    scale = .142
    d,w = [scale*float(DATA[k]['drawn_nm']) for k in ('body','protrusion')]
    paths = [
        [(146,243),(120,247),(97,237),(74,237),(55,247),(29,245),(14,233)],
        [(96,237),(86,255),(90,275),(80,287)],
        [(71,238),(56,223),(51,210),(28,206),(13,212)],
        [(151,223),(126,221),(109,207),(103,183),(83,173),(61,177)],
        [(110,207),(95,209),(80,199),(71,200)],
        [(202,252),(226,267),(243,286),(270,287),(287,297)],
        [(223,265),(249,263),(270,248),(292,255),(309,273),(332,273)],
        [(292,255),(302,236),(328,226),(339,231)],
        [(201,231),(224,225),(243,210),(268,216),(277,227)],
        [(241,211),(243,191),(227,171)],
        [(181,211),(187,186),(179,170),(163,167),(155,159)],
    ]
    branches(ax,rng,paths,w,4)
    archaeon(ax,rng,173,237,d/2)
    for x,y,r in [(150,272,4.3),(144,280,5.3),(132,284,3.8),(124,288,3.3),
                  (212,245,4.1),(222,244,5.4),(232,246,3.7),(240,244,2.1),
                  (146,208,3.7),(141,201,4.7),(135,196,3.4),(132,189,2.4)]:
        vesicle(ax,x,y,r)
    label(ax,3,300,'MK-D1',11,weight='bold',color=EDGE)
    label(ax,3,286,('Тело  ≈ ' if ru else 'Body  ≈ ')+DATA['body']['drawn_nm']+' nm',9)
    label(ax,345,193,'Выросты' if ru else 'Protrusions',9,ha='right',weight='bold',color=EDGE)
    rec = DATA['protrusion']
    span = f"{rec['low_nm']} to {rec['high_nm']} nm"
    if ru:
        span = f"от {rec['low_nm']} до {rec['high_nm']} nm"
    label(ax,345,181,span,9,ha='right')
    stroke(ax,[(297,198),(269,215)],'white',2.1,10)
    stroke(ax,[(297,198),(269,215)],INK,.68,11)
    ax.add_patch(Circle((269,215),1.6,fc=INK,ec='white',lw=.55,zorder=12))
    x0,x1 = 5,5+500*scale
    stroke(ax,[(x0,153),(x1,153)],INK,1.4,10)
    for x in (x0,x1):
        stroke(ax,[(x,151),(x,155)],INK,.85,10)
    label(ax,(x0+x1)/2,161,'500 nm',8,ha='center')


def alternatives(ax,rng,ru):
    stroke(ax,[(2,141),(348,141)],fs.HAIR,.65,1)
    # A broad cup extends from the host, leaving the bacterium outside for now.
    x,y = 55,55
    p = np.array([(-33,0),(-34,22),(-28,39),(-16,47),(-12,45),(-25,37),
                  (-28,25),(-19,15),(-4,12),(14,14),(26,21),(27,35),
                  (15,46),(20,47),(31,39),(36,24),(33,-3),
                  (27,-18),(13,-28),(-8,-30),(-24,-21)])+(x,y)
    archaeon(ax,rng,x,y-6,29,p=p)
    bacterium(ax,rng,x,y+28,-.06)
    for sign in (-1,1):
        fs.route(ax,[(x+sign*41,77),(x+sign*37,96),(x+sign*23,108)],EDGE,head=5)
    # The direction of entry, without specifying a pore or a motor.
    archaeon(ax,rng,175,54,30)
    bacterium(ax,rng,182,89,1.99)
    fs.arrow(ax,(161,112),(173,84),color=RUST,head=5,halo='white')
    # Fine protrusions can touch and entangle without forming a closed envelope.
    paths = [[(275,65),(259,82),(262,105),(271,114)],
             [(259,84),(249,94),(251,105)],
             [(300,66),(318,75),(328,94),(321,106)],
             [(318,75),(335,76),(344,88)],
             [(312,61),(331,55),(341,60)]]
    branches(ax,rng,paths,6.6,4)
    archaeon(ax,rng,293,51,26.5)
    bacterium(ax,rng,293,93,.19)
    branches(ax,rng,[[(276,70),(282,83),(275,96),(281,109)],
                     [(305,74),(311,87),(302,100),(304,112)]],6.6,9)
    words = (['Поглощение','Вторжение','Охват выростами'] if ru else
             ['Engulfment','Invasion','Enclosure by protrusions'])
    for x,s in zip([55,175,293],words):
        label(ax,x,10,s+'?',9,weight='bold',ha='center')
    label(ax,112,129,'Архея' if ru else 'Archaeon',9,weight='bold',color=EDGE)
    label(ax,202,129,'Бактерия' if ru else 'Bacterium',9,weight='bold',color=RUST)
    vesicle(ax,103,129,4.3)
    fs.cell(ax,fs.rod(190,129,14,7),AMBER,edge=RUST)


def draw(lang):
    fig,ax = fs.canvas(311)
    rng = np.random.default_rng(77)
    specimen(ax,rng,lang=='ru')
    alternatives(ax,rng,lang=='ru')
    fs.save(fig, 'ch7_contact', lang)


if __name__ == '__main__':
    for language in ('en','ru'):
        draw(language)
