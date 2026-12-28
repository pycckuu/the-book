"""Outer scale bars apply to the filament and cut nodule only.
The infected plant cell below is an enlargement. Molecular traffic and
nitrogenase symbols are schematic throughout, not a count of molecules.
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


NAME = 'ch5_shelters'
DIM = {r['id']:r for r in records('ch5_shelters')}
OXY = TEXT['o2']
GAS, FIX, ENZ = '#364A84', '#096558', '#704283'
SUGAR = TEXT['organic']
LB = '#A5394D'
WALL = '#896336'
VEG = '#24655C'
ROOT = '#94613E'
RHIZ = '#7A354F'
TAU = np.pi*2


def stroke(ax,p,c,w=.6,z=10,**kw):
    ax.plot(*np.array(p).T,color=c,lw=w,solid_capstyle='round',zorder=z,**kw)


def shape(ax,p,c,edge,width=.6,z=5):
    patch=PathPatch(fs.smooth(p,closed=True),fc=c,ec=edge,lw=width,zorder=z)
    ax.add_patch(patch)
    return patch


def oval(ax,x,y,w,h,c,edge='none',lw=.5,z=7,a=0):
    ax.add_patch(Ellipse((x,y),w,h,angle=a*180/np.pi,fc=c,ec=edge,lw=lw,zorder=z))


def loop(x,y,w,h,n=64,exp=1,tilt=0):
    t=np.linspace(0,TAU,n,endpoint=False)
    u,v=np.cos(t),np.sin(t)
    return fs._place(np.c_[np.sign(u)*np.abs(u)**exp*w,np.sign(v)*np.abs(v)**exp*h],x,y,tilt)


def flecks(ax,rng,p,n,c,z,area=(.08,1.3)):
    dots=rng.uniform(p.min(axis=0),p.max(axis=0),(n,2))
    dots=dots[fs.MPath(p).contains_points(dots)]
    ax.scatter(*dots.T,s=rng.uniform(*area,len(dots)),color=c,lw=0,alpha=.46,zorder=z)


def ball(ax,x,y,r,c,z):
    oval(ax,x,y,2*r,2*r,c,mix(c,INK,.46),.42,z)
    oval(ax,x-.14*r,y+.13*r,1.5*r,1.5*r,mix(c,amount=.23),z=z+.1)
    oval(ax,x-.29*r,y+.32*r,.62*r,.51*r,mix(c,amount=.93),z=z+.2,a=.63)


def oxygen(ax,x,y,r=2.8,z=16):
    for side in (-1,1):
        ball(ax,x+side*r*.93,y+side*r*.22,r,FILL['o2'],z)


def scale(ax,x,y,diameter,key,size):
    rec=DIM[key]
    w=diameter*size/float(rec['width'])
    stroke(ax,[(x,y),(x+w,y)],INK,1.45,18)
    for u in (x,x+w):
        stroke(ax,[(u,y-1.6),(u,y+1.6)],INK,.85,18)
    label(ax,x+w/2,y+7,f"{size} {rec['unit']}",8,ha='center')


def reaction(ax,x,y,ru):
    # The same two-lobed, gold-centred enzyme symbol inside both compartments.
    for s in (-1,1):
        for i in (-1,1):
            a=x+s*4
            b=y+i*2.7
            t=np.linspace(0,TAU,24,endpoint=False)
            k=1+.09*np.sin(5*t+i)+.085*np.sin(3*t+s)
            p=np.c_[a+5.25*k*np.cos(t),b+4.4*k*np.sin(t)]
            shape(ax,p,mix(ENZ,amount=.36+.14*i),ENZ,.65,13)
            for m in (-1,0,1):
                stroke(ax,[(a+m*1.6-1,b-1.6),(a+m*1.6+.5,b+1.8)],'#F5DCEF',.65,14)
    for d in (-3,3): ball(ax,x+d,y,1.85,'#F3C050',15)
    label(ax,x,y+14,'нитрогеназа' if ru else 'nitrogenase',8.5,ENZ,ha='center',weight='bold')
    label(ax,x-26.5,y,chem('N_2'),10,GAS,ha='center')
    label(ax,x+27.6,y,chem('NH_3'),10,FIX,ha='center')
    fs.arrow(ax,(x-19.5,y),(x-10,y),GAS,head=4.4,width=1.05)
    fs.arrow(ax,(x+10,y),(x+18.4,y),FIX,head=4.4,width=1.05)


def vegetative(ax,rng,x,y,tilt):
    # A cross-section with paired thylakoid contours and a tangled nucleoid.
    def local(q):
        return fs._place(q,x,y,tilt)
    for i,(w,h,fc,ec) in enumerate([(29,36,'#BDD8B7',VEG),(27,34.4,'#598F78',VEG),
                                    (25.5,32.8,'#94C39E','#EBF7BC'),(23.7,31.4,'#D6E8BD',VEG)]):
        p=loop(x,y,w,h,exp=.79,tilt=tilt)
        shape(ax,p,fc,ec,.65,3+i*.2)
    flecks(ax,rng,p,390,VEG,4)
    for d in (-1,1):
        for j in range(5):
            t=np.linspace(-1,1,65)
            a=d*((22.8-j*2.08)*(1-.29*t**4)+.48*np.sin(t*7+j*.55))
            b=(26-j*1.6)*t
            coords=local(np.c_[a,b])
            stroke(ax,coords,VEG,1.74,5)
            stroke(ax,coords,'#A0C379',.72,5.1)
            for q in rng.choice(coords,size=7,replace=False):
                oval(ax,*q,1.5,.87,'#216251',z=5.2)
    t=np.linspace(0,TAU,155)
    for i in range(3):
        q=local(np.c_[7*np.cos(2*t+i*.35)*np.sin(5*t),14*np.sin(t)+2*np.cos(8*t+i)])
        stroke(ax,q,'#5B927C',.46,6)
    for u,v,r in [(-6,-18,2.4),(4,16,2.7),(1,-13,1.75),(-7,10,1.52),(7,-5,2.1)]:
        a,b=local(np.array([[u,v]]))[0]
        ball(ax,a,b,r,'#A6B25A',6)
    t=np.linspace(.25,1.5,40)
    stroke(ax,local(np.c_[-27.6*np.cos(t),34.9*np.sin(t)]),'#F0F6CB',1,6)


def filament(ax,ru,rng):
    x,y=79,164
    for cx,cy,k in [(70,321,.19),(77,251,.056),(81,77,.105),(91,7,.21)]:
        vegetative(ax,rng,cx,cy,k)
    for a,b in [(73,286),(86,42)]:
        oval(ax,a,b,19,3.8,'#82A576',VEG,z=6)
        stroke(ax,[(a-7,b),(a+7,b)],'#365649',.63,7)
    for w,h,fc,ec in [(48,51,'#ECD8A6',WALL),(46,49,'#F5EAC2','#B48D56'),
                      (41,45,'#BD945B',WALL),(39.5,43.5,'#FFEBC8',WALL),
                      (37.5,41,'#FFF9E6','#A57D42')]:
        shape(ax,loop(x,y,w,h),fc,ec,.65,7)
    for t in np.linspace(.035,TAU,176):
        a,b=np.cos(t),np.sin(t)
        stroke(ax,[(x+42*a,y+45.8*b),(x+45*a-.45*b,y+48.2*b+.5*a)],'#D8B87A',.46,8)
    for d in (-1,1):
        for j in range(4):
            t=np.linspace(.36+j*.07,1.2,38)
            for s in (-1,1):
                q=np.c_[x+s*(37-2*j)*np.cos(t),y+d*(40-2*j)*np.sin(t)]
                stroke(ax,q,'#939967',1.22,8)
                stroke(ax,q,'#ECE2AA',.49,8.1)
        for k in range(54):
            u,v=rng.uniform(-21,21),rng.uniform(24,41)
            if np.hypot(u/37,v/39)<.97:
                oval(ax,x+u,y+d*v,rng.uniform(.36,1.23),.8,'#B6A770',z=8)
        # Neck between the cells. Arrows run inside the paired necks.
        for u,w,c in [(0,18,WALL),(0,16,'#E7BF7E'),(0,13,'#FCEDC8')]:
            stroke(ax,[(x+u,y+d*40),(x+u,y+d*56)],c,w,9)
        for v in (48,51,54):
            stroke(ax,[(x-8,y+d*v),(x+8,y+d*v)],WALL,.77,10)
        for s,c in [(-1,SUGAR),(1,FIX)]:
            q=[(x+s*4,y+d*30),(x+s*4,y+d*72)]
            if s==-1:q.reverse()
            fs.arrow(ax,*q,c,width=1.45,head=5,halo='#FFFDF5')
    reaction(ax,x,y+1,ru)
    label(ax,x,y-16,'без PSII' if ru else 'no PSII',8.1,SOFT,ha='center')
    label(ax,5,222,'Сахара' if ru else 'Sugars',8.6,SUGAR,weight='bold')
    stroke(ax,[(36,222),(46,222),(64,215)],SUGAR,.68,16)
    label(ax,111,225,'Связанный\nазот' if ru else 'Fixed\nnitrogen',8.3,FIX,weight='bold')
    stroke(ax,[(107,222),(103,222),(94,215)],FIX,.68,16)
    label(ax,5,103,'Плотная\nоболочка' if ru else 'Thick\nenvelope',8.1,'#735122')
    stroke(ax,[(37,108),(39,116),(47,128)],WALL,.62)
    label(ax,115,107,'Гетероциста' if ru else 'Heterocyst',8.4,'#735122',weight='bold')
    stroke(ax,[(113,113),(108,121),(99,132)],WALL,.63)
    for u,v,d in [(77,251,1),(81,77,-1)]:
        for s in (-1,1):
            fs.arrow(ax,(u+s*25,v+d*2),(u+s*40,v+d*13),OXY,head=4.6,width=1.1)
            oxygen(ax,u+s*48,v+d*15)
            label(ax,u+s*48,v+d*26,chem('O_2'),9.6,OXY,ha='center')
            for dx,dy in [(36,21),(40,35),(53,39)]:
                oxygen(ax,u+s*dx,v+d*dy,1.55)
    scale(ax,11,9,96,'heterocyst',2)


def rootlet(ax,rng,knots,w0,w1,z):
    p=fs._sample(knots,35)
    d=np.gradient(p,axis=0)
    d/=np.linalg.norm(d,axis=1)[:,None]
    n=np.c_[d[:,1],-d[:,0]]
    t=np.linspace(0,1,len(p))
    w=(w0*(1-t)+w1*t)*(1+.08*np.sin(t*23))*.5
    def track(v):
        return p+n*(w*v)[:,None]
    for i,c in enumerate(['#946446','#C69B67','#DFBE8F','#F4D6A6']):
        left=-1+i*.11
        right=1-i*.22
        ax.add_patch(Polygon(np.vstack([track(left),track(right)[::-1]]),closed=True,
                             fc=c,ec='none',zorder=z+i*.05))
    for j in np.linspace(-.91,.91,9):
        stroke(ax,track(j+.054*np.sin(t*38+j*7)),rng.choice(['#79503C','#FFF3D1']),
               .33,z+.3,alpha=.61)
    if w0>6:
        for i in rng.integers(0,len(p),75):
            k=rng.choice([-1,1])
            v=track(k)[i]
            end=v+n[i]*k*rng.uniform(4,11)+d[i]*rng.uniform(1,9)
            if end[1]>311 and end[0]>209: continue
            ax.add_patch(PathPatch(fs.smooth([v,(v+end)*.5+rng.normal(0,1,2),end]),
                                   ec='#B2895A',fc='none',lw=.32,zorder=z-.2))


def bud(ax,rng,x,y,r):
    a=rng.uniform(-.6,.6)
    p=loop(0,0,r,.96*r,30,tilt=a)*rng.uniform(.968,1.036,(30,1))+(x,y)
    for k,c in enumerate(['#B47A51','#CF976B','#DEAB7D','#EFC595','#F3CF9A','#F7DDAA']):
        f=1-k*.13
        shape(ax,(p-(x,y))*f+(x-.056*k*r,y+.062*k*r),c,ROOT if k==0 else 'none',.54,4+k*.08)
    flecks(ax,rng,p,int(1.6*r*r),'#A4674A',5,(.03,.73))
    for j in range(4):
        t=np.linspace(-1,1,42)
        q=np.c_[r*(.5-.3*j)*np.cos(t*1.35),r*.84*t]
        stroke(ax,fs._place(q,x,y,a),'#9C5C45',.49,5,alpha=.34)


def cut(ax,rng,x,y,r):
    p=loop(x,y,r,r,50)
    for f,fc,ec in [(1,'#C78F60',ROOT),(.955,'#FFE5B5','#A36847'),(.79,'#F9D8A8','#CD8A68'),
                    (.71,'#D88789','#AA6064'),(.674,'#F1A2A0','#FBDBB8')]:
        shape(ax,(p-(x,y))*f+(x,y),fc,ec,.64,6)
    flecks(ax,rng,p,2200,'#AE6744',7,(.04,.45))
    for k in range(2):
        for t in np.arange(0,TAU,.085):
            a,b=(43.9-4*k)*np.array([np.cos(t),np.sin(t)])+(x,y)
            oval(ax,a,b,3.8,3.05,'#FFE5B7','#CD996E',.28,7,t)
    for t in np.linspace(0,TAU,13,endpoint=False):
        a,b=39*np.array([np.cos(t),np.sin(t)])+(x,y)
        oval(ax,a,b,6,3.9,'#DC9570','#A76549',.42,8,t+np.pi/2)
        for k in (-1,1):
            oval(ax,a+k*1.1*np.sin(t),b-k*1.1*np.cos(t),1.85,1.85,'#FEE6AC',ROOT,.35,9)
    # A mosaic of infected and smaller pale cells.
    for j in range(-9,10):
        for i in range(-8,9):
            u,v=(i+j%2*.5)*4.1,j*3.64
            if np.hypot(u,v)>31.5:continue
            a,b=rng.uniform(-.3,.3,2)+(x+u,y+v)
            pale=rng.random()<.14
            f=rng.uniform(1.67,2.2)*(.76 if pale else 1)
            p=loop(a,b,f,f,6,tilt=.48)
            ax.add_patch(Polygon(p,fc='#FFE0B4' if pale else rng.choice(['#CC6A74','#EE9D98','#DB7D87']),
                                 ec='#FDC7A6',lw=.24,zorder=8))
            if not pale:
                for m in (-1,0,1):
                    oval(ax,a+m*.91,b+rng.uniform(-.78,.78),1.48,.57,RHIZ,z=9,a=rng.uniform(0,TAU))
    # One marked field expands below the root.
    a,b=x+2,y-14
    oval(ax,a,b,10,10,'none','#FFFCED',2.4,11)
    oval(ax,a,b,10,10,'none',RHIZ,.81,12)
    for s in (-1,1):
        p=[(a+s*4.8,b-1.6),(265+s*57,123)]
        stroke(ax,p,'#FFF7E9',2.25,10)
        stroke(ax,p,'#805852',.68,11)


def carrier(ax,x,y):
    # Bound oxygen is outside the bacterium in the plant cell cytoplasm.
    t=np.linspace(0,TAU,38,endpoint=False)
    r=7.6+1.12*np.sin(5*t)+.64*np.sin(8*t)
    shape(ax,np.c_[x+r*np.cos(t),y+r*np.sin(t)],'#CE6877',LB,.58,14)
    for i in range(-2,3):
        q=fs.rod(x+i*2.35,y,8.5,2.13,1.21+.34*np.sin(2*i),.3)
        shape(ax,q,'#F4A8A2','#9F3849',.36,14.2)
    oxygen(ax,x+1,y+3.1,2.47)


def magnify(ax,ru,rng):
    x,y=265,82
    # Infected plant cell. The opened bacterium has a second inner membrane.
    t=np.linspace(0,TAU,50,endpoint=False)
    p=np.c_[np.cos(t),np.sin(t)]*(68+2*np.sin(t*5)+np.sin(t*7))[:,None]+(x,y)
    for f,c,e in [(1,'#F0C3A8','#925841'),(.954,'#F7D0C0','#B9666A'),(.91,'#F3B3B2','#FEE7BD')]:
        shape(ax,(p-(x,y))*f+(x,y),c,e,.83,12)
    flecks(ax,rng,(p-(x,y))*.9+(x,y),1600,'#BB4E63',12.15,(.05,.72))
    for t in np.linspace(0,TAU,20,endpoint=False):
        u=54*np.cos(t)
        v=54*np.sin(t)
        if abs(u)<44 and v<-26:continue
        if abs(u)<19 and v>30:continue
        q=fs.rod(x+u,y+v,14.85,6.6,t+1.55+rng.uniform(-.56,.56),rng.uniform(-.35,.35))
        shape(ax,q,'#F7CDC1',RHIZ,.47,12.3)
        shape(ax,(q-(x+u,y+v))*.83+(x+u,y+v),'#B85D73',RHIZ,.44,12.4)
        stroke(ax,q[3:9]*.6+np.array((x+u,y+v))*.4,'#FAC8BA',.64,12.5)
    for u,v,a in [(-27,35,.76),(27,35,-.61),(-37,25,.89),(36,24,-.63),(-23,-47,-.41),
                  (27,-46,.42),(6,-55,.09),(-10,-54,.25),(38,-36,.98)]:
        q=fs.rod(x+u,y+v,14,6.7,a,.32)
        shape(ax,q,'#C4727B',RHIZ,.64,12.5)
        stroke(ax,q[3:9]*.6+np.array((x+u,y+v))*.4,'#FAC8BA',.78,12.6)
    for length,w,c,e in [(100,49,'#FAD4BB',RHIZ),(95,44,'#D68F84',RHIZ),
                          (91,40,'#FFF4DB','#A15557')]:
        shape(ax,fs.rod(x,y-2,length,w,curve=.04),c,e,.76,12.8)
    reaction(ax,x,y-6,ru)
    carrier(ax,x-4,y+41)
    fs.arrow(ax,(x-3,y+32),(x-2,y+23),OXY,head=4.2,width=1.1)
    oval(ax,x,y-36,43,13,'#F3B3B2',z=14)
    label(ax,x,y-36,'бактерия' if ru else 'bacterium',8.4,RHIZ,weight='bold',ha='center')
    # Malate, made in the nodule from sugar, goes in and fixed nitrogen comes out.
    fs.arrow(ax,(179,76),(205,76),SUGAR,width=1.45,head=5,halo='#FFFDF5')
    fs.arrow(ax,(212,37),(186,37),FIX,width=1.45,head=5,halo='#FFFDF5')
    label(ax,176,76,'Малат' if ru else 'Malate',8.6,SUGAR,weight='bold',ha='right')
    label(ax,183,37,'Связанный\nазот' if ru else 'Fixed\nnitrogen',8.3,FIX,weight='bold',ha='right')


def nodule(ax,ru,rng):
    rootlet(ax,rng,[(188,303),(224,301),(252,306),(285,300),(322,309),(348,306)],8,.4,2)
    rootlet(ax,rng,[(288,302),(316,292),(325,270),(344,253)],4,.32,2)
    rootlet(ax,rng,[(182,212),(194,191),(186,163),(175,154)],5.5,.4,2)
    rootlet(ax,rng,[(200,338),(192,306),(195,274),(184,240),(180,204),(171,184),(171,156)],26,3.4,3)
    rootlet(ax,rng,[(188,235),(209,228),(232,238)],16,7,3)
    for u,v,r in [(219,282,13),(241,289,9),(311,293,11),(332,299,7),(176,261,10),
                  (196,206,15),(205,183,11),(182,167,8)]:
        bud(ax,rng,u,v,r)
    cut(ax,rng,265,233,49)
    label(ax,268,320,'Клубеньки на корне сои' if ru else 'Soybean root nodules',
          9,'#74452A',weight='bold',ha='center')
    scale(ax,313,190,98,'nodule',1)
    magnify(ax,ru,rng)
    label(ax,183,138,'Леггемоглобин' if ru else 'Leghemoglobin',8.1,LB,weight='bold',ha='center')
    stroke(ax,[(198,132),(225,132),(253,124)],'#FFF9F2',2.4,16)
    stroke(ax,[(198,132),(225,132),(253,124)],LB,.7,17)
    label(ax,327,148,chem('O_2'),10,OXY,ha='center')
    stroke(ax,[(317,147),(295,147),(269,128)],'#FFF9F2',2.1,16)
    stroke(ax,[(317,147),(295,147),(269,128)],OXY,.74,17)
    label(ax,265,6,'Клетка клубенька с бактериями' if ru else 'Nodule cell filled with bacteria',
          8.5,ha='center',weight='bold')


def render(lang):
    fig,ax=fs.canvas(328)
    ru=lang=='ru'
    rng=np.random.default_rng(59)
    filament(ax,ru,rng)
    nodule(ax,ru,rng)
    fs.save(fig, NAME, lang)


if __name__ == '__main__':
    for lang in ('en','ru'):
        render(lang)
