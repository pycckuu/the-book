"""Dark cycle in cultured Braarudosphaera. Draw only the selected states in the CSV.
Counts and precedence are from tomography. Artificial colours, arbitrary magnification.
"""
import csv
from pathlib import Path
import numpy as np
from matplotlib.patches import PathPatch, Circle
from matplotlib.colors import to_rgb
import figstyle as fs
from figstyle import INK, SOFT, mix, label

with Path(__file__).with_name('data').joinpath('ch7_nitroplast.csv').open(encoding='utf-8') as f:
    STATES = list(csv.DictReader(s for s in f if not s.startswith('#')))

NIT, BLUE, NU = '#103957', '#147A93', '#624A72'
PLAST, LEAF, BOUND = '#6C6327', '#B5B864', '#326C6C'
TAU = np.pi*2


def blob(ax,p,c,edge,width,z):
    ax.add_patch(PathPatch(fs.smooth(p,closed=True),fc=c,ec=edge,lw=width,zorder=z))


def line(ax,p,c,w,z,alpha=1):
    ax.plot(*np.asarray(p).T,color=c,lw=w,zorder=z,alpha=alpha,solid_capstyle='round')


def grain(ax,rng,p,n,c,size,z,alpha=.5):
    q = rng.uniform(p.min(0),p.max(0),(n,2))
    q = q[fs.MPath(p).contains_points(q)]
    ax.scatter(*q.T,s=rng.uniform(.035,size,len(q)),color=c,alpha=alpha,zorder=z,lw=0)


def circle(ax,x,y,r,c,edge,z,lw=.5):
    ax.add_patch(Circle((x,y),r,fc=c,ec=edge,zorder=z,lw=lw))


def vesicle(ax,x,y,r,c):
    circle(ax,x,y,r,mix(c,amount=.57),c,5,.38)
    circle(ax,x-.14*r,y+.13*r,r*.64,mix(c,amount=.83),'none',5.1)
    circle(ax,x-.29*r,y+.3*r,r*.23,'white','none',5.2)


def nucleus(ax,rng,x,y,r):
    for k,c,edge in [(1,'#C29FB5',NU),(.91,'#F1E1EC',NU)]:
        circle(ax,x,y,r*k,c,edge,8,.64)
    t = np.linspace(0,TAU,55)
    p = (x,y)+r*.87*np.c_[np.cos(t),np.sin(t)]
    grain(ax,rng,p,300,NU,.82,8.2,.46)
    for i in range(13):
        t = rng.uniform(0,TAU)+np.linspace(0,.92,35)
        h = r*(.62+.17*np.sin(21*t+i))
        q = (x,y)+h[:,None]*np.c_[np.cos(t),np.sin(t)]
        line(ax,q,NU,.5,8.3,.55)
    circle(ax,x+.11*r,y+.05*r,.32*r,'#92698C',NU,8.4)
    for i in range(12):
        t = i*TAU/12
        circle(ax,x+.95*r*np.cos(t),y+.95*r*np.sin(t),.51,'#FFFAFA',NU,8.5,.25)


def nitroplast(ax,rng,x,y,r):
    for k,c,w in [(1,'#E8F7F9',.8),(.88,NIT,.45),(.74,BLUE,0)]:
        circle(ax,x,y,r*k,c,NIT,10,w)
    a = np.linspace(0,TAU,61)
    q = np.c_[np.cos(a),np.sin(a)]
    grain(ax,rng,(x,y)+r*.84*q,310,'#80DCE0',.65,10.2,.8)
    for j in range(5):
        h = r*(.49+.12*np.sin(5*a+j)+.086*np.cos(12*a+j))
        line(ax,(x,y)+q*h[:,None],'#91DEE0',.36,10.4,.74)
    for i in range(12):
        t = i*2.4
        d = r*.76*np.sqrt(i/12)
        u,v = x+d*np.cos(t),y+d*np.sin(t)
        circle(ax,u,v,r*rng.uniform(.04,.11),'#9BDCDC',NIT,10.6,.33)


def plastid(ax,rng,x,y,s,sign):
    # A peripheral curved plastid. Draw the stacks at the local tangent.
    def place(u,v):
        return (x,y)+s*np.c_[sign*(u-6.3*(v/29)**2),v]

    t = np.linspace(0,TAU,76,endpoint=False)
    for k,c,ec,w in [(1,'#F3EFBD',PLAST,.72),(.93,LEAF,PLAST,.42),
                     (.85,'#D6D37E','none',0)]:
        p = place(k*10*np.cos(t),k*31*np.sin(t))
        blob(ax,p,c,ec,w,6)
    grain(ax,rng,p,200,PLAST,.46,6.1)
    for k in range(-3,4):
        h = 25*np.sqrt(1-(k/3.5)**2)
        for i in [-.48,.48]:
            t = np.linspace(-h,h,40)
            p = place(k*2.15+.46*np.sin(t*.29+k)+i,t)
            line(ax,p,PLAST,.42*s,6.3,.85)
    vesicle(ax,x,y,4.1*s,PLAST)


def alga(ax,rng,x,y,s,record):
    n = int(record['nitroplasts_per_cell'])
    t = np.linspace(0,TAU,100,endpoint=False)
    h = 1+.013*np.cos(5*t)+.014*np.cos(7*t+2)
    p = s*h[:,None]*np.c_[(49+4*(n-1))*np.cos(t),54*np.sin(t)]
    for k,c,ec,w in [(1,'#C7DBCB',BOUND,.93),(.975,'#FDFCE6',BOUND,.44),
                     (.939,'#DDE5C8',BOUND,.37),(.886,'#F6F1D7','none',0)]:
        blob(ax,(x,y)+p*k,c,ec,w,3)
    for i in range(0,len(p),2):
        a,b = (x,y)+p[i]*.955
        circle(ax,a,b,.56*s,BOUND,'none',3.3)
    grain(ax,rng,(x,y)+p*.92,1250,'#775A32',.69,3.8,.47)
    for i in range(36):
        a = rng.uniform(0,TAU)
        d = rng.uniform(29,42)
        vesicle(ax,x+s*d*np.cos(a),y+s*d*np.sin(a),
                s*rng.uniform(.8,3.7),rng.choice([BOUND,'#B4792B']))
    for i in [-1,1]:
        plastid(ax,rng,x+i*(31+3*(n-1))*s,y-2*s,s,i)
    # Omit the mitochondria and most other organelles to keep the count unambiguous.
    for i in range(int(record['nuclei_per_cell'])):
        nucleus(ax,rng,x,y-14*s,(14.4+1.6*(n-1))*s)
    for i in range(n):
        nitroplast(ax,rng,x+(i-(n-1)*.5)*29*s,y+20*s,(17.4-4.3*(n-1))*s)


def draw(lang):
    ru = lang=='ru'
    fig,ax = fs.canvas(239)
    rng = np.random.default_rng(2024)
    # Backlight the cells against a thin wash of seawater.
    a = np.linspace(0,1,400)
    wash = (.17+.83*np.sin(np.pi*a)**2)[:,None,None]
    ax.imshow(1-wash*(1-np.array(to_rgb('#C8DEE4'))),extent=(0,350,34,214),
              aspect='auto',origin='lower',zorder=0)
    ax.scatter(rng.uniform(0,350,590),rng.uniform(34,214,590),
               s=rng.uniform(.09,2.4,590),lw=0,c='white',alpha=.71,zorder=1)
    captions = (['Один нитропласт','Уже два, ядро ещё одно','По одному в каждой'] if ru else
                ['One nitroplast','Two, still one nucleus','One in each daughter'])
    for j,(x,rec) in enumerate(zip([54,177,304],STATES)):
        count = int(rec['cells'])
        for i in range(count):
            alga(ax,rng,x,124+84*(i-(count-1)*.5),.72 if count==2 else 1,rec)
        label(ax,x,17,captions[j],9,ha='center',weight='bold')
    for x1,x2 in [(106,120),(233,250)]:
        fs.arrow(ax,(x1,124),(x2,124),width=1.1,head=5,halo='white')
    words = ['Нитропласт','Ядро','Хлоропласт'] if ru else ['Nitroplast','Nucleus','Chloroplast']
    for i,(x,name) in enumerate(zip([51,157,240],words)):
        if i==0:
            circle(ax,x,227,5,BLUE,NIT,4,.85)
            for u,v in [(-2,1),(1,-1.7),(1.6,1.3)]:
                circle(ax,x+u,227+v,.7,'#BDEDEE','none',5)
        elif i==1:
            nucleus(ax,rng,x,227,5.7)
        else:
            plastid(ax,rng,x,227,.26,1)
        label(ax,x+10,227,name,9,weight='bold')
    fs.save(fig, 'ch7_nitroplast', lang)


if __name__ == '__main__':
    for language in ('en','ru'):
        draw(language)
