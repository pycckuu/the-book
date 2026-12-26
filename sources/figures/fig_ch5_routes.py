"""Three illustrative transfers in cyanobacterial thylakoids. See data/ch5_routes.csv.
Rows register homologous steps, not physical coordinates or stoichiometry.
The third row selects the aa3 branch. The first is for sulfide users only.
"""
import csv
from pathlib import Path
import numpy as np
from matplotlib.patches import Circle, Polygon, PathPatch

HERE = Path(__file__).resolve().parent
import figstyle as fs
from figstyle import mix, label, chem, arrow, INK, SOFT, FILL, TEXT, GREEN

GOLD = '#BD780C'
TEAL = '#327F83'
LIPID = '#A99172'
HEATHER = '#866494'
WATER = '#35556A'


def blob(ax, points, color, z, width=.48, pale=.25):
    ax.add_patch(PathPatch(fs.smooth(points, True), fc=mix(color,amount=pale),
                          ec=mix(color,INK,.36), lw=width,zorder=z))


def line(ax,pts,c,w,z):
    ax.plot(*np.array(pts).T,color=c,lw=w,solid_capstyle='round',zorder=z)


def bead(ax,x,y,r,c,z):
    ax.add_patch(Circle((x,y),r,facecolor=c,ec=mix(c,INK,.54),lw=.36,zorder=z))
    ax.add_patch(Circle((x-.3*r,y+.32*r),r*.35,fc=mix(c,amount=.72),ec='none',zorder=z+.1))


def layer(ax,y):
    # Two opposed leaflets, with kinked acyl chains and a pale hydrophobic core.
    rng=np.random.default_rng(42)
    xs=np.arange(52,296,4.35)
    ax.fill_between([50,xs[-1]+1.9],y-10,y+10,color='#F4ECDB',lw=0,zorder=1)
    for s in (-1,1):
        for x in xs:
            h=y+s*(9.6+.47*np.sin(.18*x)+rng.uniform(-.45,.45))
            for side in (-1,1):
                a=x+side*.88
                q=rng.uniform(-.65,.65)
                line(ax,[(a,h),(a,h-4*s),(a+q-.55,h-5.3*s),
                         (a+q+.25,h-7*s),(a+q+.3,y+.55*s)],mix(LIPID,amount=.25),.61,2)
            bead(ax,x,h,1.88,'#E6D4B7',3)


def bundle(ax,x,y,n,hue,seed,skew,top,base):
    # Lobes, ribbon loops and differently tilted helical subunits stand for
    # a protein complex. Identical seeds keep the common pieces registered.
    rng=np.random.default_rng(seed)
    xx=np.linspace(-n*2,n*2,n+1)
    for side,extent in [(1,top),(-1,base)]:
        pts=[(x+a,y+side*(extent+rng.uniform(-2.2,1.6))) for a in xx*.82]
        pts += [(x+a,y+side*7) for a in xx[::-1]*.83]
        blob(ax,pts,hue,4,pale=.35)
    for i,dx in enumerate(xx):
        h=rng.uniform(23,29)
        tilt=skew+rng.uniform(-.18,.18)
        c=mix(hue,INK,rng.uniform(0,.14))
        path=fs.rod(x+dx,y+rng.uniform(-.9,.9),h,5.15,np.pi/2+tilt)
        blob(ax,path,c,5+i*.1,pale=rng.uniform(.14,.46))
        for t in np.arange(-9,11,3.8):
            line(ax,[(x+dx-1.42-tilt*t,y+t-.68),(x+dx+1.35-tilt*t,y+t+.76)],
                 mix(c,amount=.68),.58,6.1+i*.1)
    for side in (-1,1):
        if seed==6 and side==1: continue
        for dx in xx[::2]*.74:
            arc=np.array([(dx-2,side*12),(dx-2.6,side*14),
                          (dx+1.7,side*14.75),(dx+2.6,side*11)])+(x,y)
            ax.add_patch(PathPatch(fs.smooth(arc),lw=.68,ec=mix(hue,INK,.24),
                                   fc='none',zorder=8))


def membrane_protein(ax,x,y,kind):
    if kind=='SQR':
        # A quinone reductase at the membrane, no PSII.
        p=np.array([(-15,0),(-13,10),(-9,13),(-6,18),(3,17),(8,15),(13,14),
                    (16,8),(13,2),(10,-3),(5,-1),(-1,-5),(-8,-2)])+(x,y)
        blob(ax,p,FILL['h2s'],5)
        for i in range(-1,2):
            blob(ax,fs.rod(x+8*i,y+7,14,6,1.3-.26*i,curve=.25),
                 FILL['h2s'],6,pale=.43+i*.1)
    elif kind=='SDH':
        bundle(ax,x,y,4,'#BA8864',6,-.13,15,12)
        for dx,dy,l,w,k in [(2,13,22,14,-.2),(-7,20,19,15,.53),(4,21,15,10,-.3)]:
            blob(ax,fs.rod(x+dx,y+dy,l,w,k,.12),FILL['organic'],7,pale=.44)
    elif kind=='PSII':
        bundle(ax,x,y,8,GREEN,22,-.04,15,17)
        blob(ax,fs.rod(x-1,y-17,26,12,-.1,.14),GREEN,7,pale=.57)
        for dx,dy in [(-6,-18),(-2.5,-18.5),(-4,-15.7),(1,-17.5)]:
            bead(ax,x+dx,y+dy,1.72,FILL['mn'],9)
        bead(ax,x-.5,y-14.4,1.68,'#F9E8AC',9)
    elif kind=='PSI':
        bundle(ax,x,y,8,'#42866B',79,.08,17,14)
        for dx,dy in [(1,17),(-6,14),(6,13)]:
            blob(ax,fs.rod(x+dx,y+dy,13,8,-dx*.12,.21),'#468669',8,pale=.39)
    elif kind=='b6f':
        bundle(ax,x,y,6,HEATHER,32,.02,15,16)
        blob(ax,fs.rod(x+4,y-15,16,10,.46,.12),HEATHER,8,pale=.38)
        for dx,dy in [(-5,5),(0,-5),(6,-13)]:
            bead(ax,x+dx,y+dy,2.4,FILL['fe'],9)
    elif kind=='COX':
        bundle(ax,x,y,7,'#64849A',88,-.08,14,17)
        blob(ax,fs.rod(x-5,y-15,15,10,-.87,.2),'#64849A',8,pale=.39)
        for dx,dy in [(-5,-12),(-3,-7),(3,-3)]:
            bead(ax,x+dx,y+dy,2.25,FILL['fe'],9)


def carriers(ax,y):
    # Ring with an isoprenoid tail for the pool, a soluble carrier below.
    line(ax,[(132,y),(129,y-2),(126,y+1),(123,y-1),(120,y+1)],'#846029',1.45,8)
    angles=np.arange(6)*np.pi/3
    ax.add_patch(Polygon(np.c_[136+5*np.cos(angles),y+5*np.sin(angles)],
                         fc='#F0C45B',ec='#73512A',lw=.8,zorder=9))
    line(ax,[(134,y+2.8),(138,y+2.8)],'#8E6119',.64,10)
    bead(ax,140.9,y+1,1.3,'#AE633B',10)
    x=223
    shape=[(-7,0),(-4,5),(0,5),(4,6),(8,2),(6,-3),(2,-5),(-3,-5)]
    blob(ax,np.array(shape)+(x,y-19),TEAL,8,pale=.45)
    bead(ax,x-1,y-18,2,TEAL,9)


def photon(ax,x,y,ru):
    y+=2
    t=np.linspace(0,1,100)
    line(ax,np.c_[x+2.4*np.sin(4*np.pi*t), y+43-17*t],GOLD,1.38,11)
    ax.add_patch(Polygon([(x-2.6,y+27),(x+2.6,y+27),(x,y+21.5)],fc=GOLD,lw=0,zorder=12))
    label(ax,x+7,y+37,'свет' if ru else 'light',8,'#865000')


def render(lang):
    ru=lang=='ru'
    fig,ax=fs.canvas(301)
    with (HERE/'data/ch5_routes.csv').open() as f:
        rows=list(csv.DictReader(row for row in f if not row.startswith('#')))
    names=['Сероводород','Вода','Дыхание'] if ru else ['Sulfide','Water','Respiration']
    for i,row in enumerate(rows):
        y=250-98*i
        layer(ax,y)
        label(ax,3,y+37,str(i+1)+'   '+names[i],9,weight='bold')
        for x,k in [(85,'entry'),(179,'bridge'),(264,'exit')]:
            membrane_protein(ax,x,y,row[k])
            if row[k].startswith('PS'): photon(ax,x,y,ru)
        carriers(ax,y)
        def path(p):
            fs.route(ax,[(x,y+v) for x,v in p],INK,width=1.38,head=5,halo='white')
        path([(105,3 if i==0 else 0),(116,3),(129,2)])
        path([(143,0),(152,0),(162,0)])
        path([(192,-7),(203,-15),(213,-19)])
        path([(233,-19),(242,-16),(249,-10)])
        if row['donor']=='H2S':
            label(ax,25,y+7,chem('H_2S'),10,TEXT['h2s'],ha='center')
            path([(39,7),(54,7),(68,7)])
        elif row['donor']=='H2O':
            label(ax,23,y-13,chem('H_2O'),10,WATER,ha='center')
            path([(37,-13),(51,-17),(69,-18)])
            fs.arrow(ax,(76,y-24),(61,y-32),TEXT['o2'],head=4.5,dashed=True)
            label(ax,48,y-33,chem('O_2'),10,TEXT['o2'],ha='center')
            for x in [30,36.3]: bead(ax,x,y-33,3.15,FILL['o2'],12)
        else:
            label(ax,23,y+18,'сукцинат' if ru else 'succinate',8,TEXT['organic'],ha='center',weight='bold')
            path([(43,18),(53,18),(65,19)])
        if row['end']=='NADPH':
            path([(277,14),(291,20),(307,21)])
            label(ax,328,y+21,'NADPH',9,ha='center',weight='bold')
        else:
            path([(284,0),(293,0),(305,0)])
            for x in [311,317.3]: bead(ax,x,y,3.15,FILL['o2'],12)
            label(ax,333,y,chem('O_2'),10,TEXT['o2'],ha='center')
            fs.arrow(ax,(319,y-7),(319,y-20),WATER,head=4.5,dashed=True)
            label(ax,319,y-29,chem('H_2O'),10,WATER,ha='center')
            label(ax,264,y+26,'оксидаза' if ru else 'oxidase',8,ha='center',weight='bold')
        if i==0:
            label(ax,85,y-26,'фермент' if ru else 'enzyme',8,ha='center')
        elif i==1:
            label(ax,85,y-34,'PSII',9,ha='center',weight='bold')
        else:
            label(ax,85,y-26,'фермент' if ru else 'enzyme',8,ha='center')
        if i<2: label(ax,264,y-29,'PSI',9,ha='center',weight='bold')
        label(ax,136,y+23,row['pool'],8,ha='center',weight='bold')
        label(ax,179,y+24,chem('b_6f'),10,ha='center')
        if i==0:
            label(ax,222,y-33,'переносчик' if ru else 'carrier',7.6,ha='center',color=SOFT)
        if i<2:
            line(ax,[(3,y-45),(347,y-45)],fs.HAIR,.5,1)
    fs.arrow(ax,(60,10),(84,10),width=1.38,head=5)
    label(ax,90,10,'перенос электронов' if ru else 'electron transfer',8)
    fs.arrow(ax,(200,10),(219,10),TEXT['o2'],head=4.5,dashed=True)
    label(ax,225,10,'продукт реакции' if ru else 'reaction product',8)
    fs.save(fig, 'ch5_routes', lang)


if __name__=='__main__':
    for lang in ('en','ru'):
        render(lang)
