"""The same shore drawn twice. Only the dashed accounting boundary moves.
The view above the bar shows the order of the waters, not compass bearings,
areas or bathymetry. The bar is the authors' water budget (data/ch10_lakes.csv).
"""
import csv
from pathlib import Path

import numpy as np
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.colors import to_rgb
from matplotlib.patches import Polygon, Rectangle, PathPatch, Ellipse

import figstyle as fs
from figstyle import label, mix, INK

NAME = 'ch10_lakes'
with (Path(__file__).parent / 'data' / (NAME + '.csv')).open(encoding='utf-8') as f:
    LOAD = {row['term']: int(row['tonnes_P_per_year'])
            for row in csv.DictReader(s for s in f if not s.startswith('#'))}

P = '#164F78'
SHORE = '#334D42'


def line(ax, pts, color, w=.5, z=5, **kw):
    ax.plot(*np.array(pts).T, lw=w, color=color, solid_joinstyle='round',
            solid_capstyle='round', zorder=z, **kw)


def field(ax, x, y, w, h, start, end, z=0):
    a = np.linspace(to_rgb(start), to_rgb(end), 300)[:,None,:]
    ax.imshow(a, extent=(x,x+w,y,y+h), origin='lower', aspect='auto', zorder=z)


def panorama(ax, say):
    # A strip of cultivated country seen obliquely. The Detroit River and
    # islands are disproportionately large to make the connection legible.
    rng = np.random.default_rng(108)
    y0 = 233
    field(ax,0,y0,350,56,'#ADC291','#E7DEBA')
    frame = Rectangle((0,y0),350,56, transform=ax.transData)
    def crop(art):
        art.set_clip_path(frame)
        return art

    t = np.linspace(0,350,1200)
    for k in range(10):
        y = y0+7*k-6
        x = -17
        while x<350:
            w = rng.uniform(4,26)
            fc = rng.choice(['#D7C681','#829D77','#BAC784','#EEE0AF','#ADB585','#91B385'])
            crop(ax.add_patch(Polygon([(x,y),(x+w,y),(x+w+5,y+7),(x+5,y+7)],
                                      fc=fc, lw=.22, ec='#F9F3CF', alpha=.64,zorder=1)))
            x += w
    for i in range(19):
        x,y = rng.uniform([0,y0],[350,289])
        path = np.c_[x+np.arange(180)*.15,y+np.cumsum(rng.normal(0,.27,180))]
        crop(ax.plot(*path.T, lw=rng.uniform(.48,2.4), color='#617F5C',alpha=.47,zorder=1.2)[0])
    # Small tributaries in an agricultural landscape.
    for x,side in [(40,1),(57,-1),(156,-1),(199,1),(235,-1),(292,-1),(315,1)]:
        u = np.linspace(0,1,80)
        path = np.c_[x+u*18+np.sin(15*u+x)*4+rng.normal(0,.4,80),
                     258+side*35*u]
        crop(ax.plot(*path.T, color='#739E9E', lw=.92, zorder=1.5)[0])

    # The long axis is unrolled in flow order, from upstream to downstream.
    river = [(0,273),(15,273),(30,261),(53,261),(70,257),(85,259),
             (99,256),(110,261),(120,257),(134,260),(153,253)]
    for w,col in [(5,'#6F916A'),(3.2,'#ECDEB7'),(2.2,'#699BAF')]:
        line(ax,[(338,276),(342,280),(341,284),(348,288)],col,w,2)
    for w,col in [(7,'#6F916A'),(5.2,'#ECDEB7'),(4.1,'#699BAF')]:
        ax.add_patch(PathPatch(fs.smooth(river),lw=w,fill=False,ec=col,zorder=2))
    west = [(20,267),(22,274),(27,272),(34,275),(41,269),(50,271),(60,266),
            (66,259),(62,253),(59,245),(47,243),(41,247),(31,248),(26,254)]
    east = [(132,255),(145,264),(159,265),(171,258),(181,262),(205,268),
            (222,267),(238,273),(267,277),(289,277),(280,272),(300,274),
            (322,273),(346,279),(328,268),(313,262),(296,260),(278,256),
            (250,250),(229,247),(208,244),(191,242),(174,246),(154,243),
            (148,247),(136,244),(140,248)]
    for pts in (west,east):
        path = fs.smooth(pts,closed=True)
        for lw,col in [(4,'#78976F'),(2,'#F9E8BF'),(.6,'#6398A5')]:
            ax.add_patch(PathPatch(path,fc='#91C5C6',ec=col,lw=lw,zorder=3))
        lake = ax.add_patch(PathPatch(path,fc='none',lw=0,zorder=3))
        for w,c in [(4,'#B7DCCD'),(2.2,'#CFDFBA'),(.9,'#7AAFA6')]:
            edge = ax.add_patch(PathPatch(path,ec=c,fc='none',lw=w,zorder=3.1))
            edge.set_clip_path(lake)
        for j in range(4):
            q = np.array(pts)
            u = (q-q.mean(0))*(.88-.07*j)+q.mean(0)+[j*2,0]
            stain = ax.add_patch(PathPatch(fs.smooth(u,closed=True),lw=0,fc='#39799A',
                                           alpha=.21,zorder=3.3))
            stain.set_clip_path(lake)
        p = rng.uniform((0,239),(350,278),(1700,2))
        lc = LineCollection(list(zip(p,p+np.c_[rng.uniform(.4,5,len(p)),rng.normal(.04,.1,len(p))])),
                            lw=.36,colors='white',alpha=.34,zorder=4)
        ax.add_collection(lc)
        lc.set_clip_path(lake)
    for x,y,w in [(28,270,4),(32,267,3),(37,271,3),(30,265,1),(140,257,2),
                  (154,254,1.8),(160,249,2.8),(163,256,1.8),(157,250,1)]:
        ax.add_patch(Ellipse((x,y),w*2,w*1.1,angle=-26,fc='#819D62',ec='#E6D7A6',lw=.6,zorder=5))
    fs.route(ax,[(73,257),(85,259),(99,256),(110,261),(119,257)],P,width=1.2,halo='white',head=6)
    for x,y,txt in [(35,277,say('Lake St. Clair','Сент-Клер')),
                    (105,266,say('Detroit River','река Детройт')),
                    (228,272,say('Lake Erie','Эри'))]:
        label(ax,x,299,txt,10,P,ha='center',weight='bold')
        line(ax,[(x,292),(x,y)],'white',1.8)
        line(ax,[(x,292),(x,y)],INK,.52,6)


def budget(ax,say):
    x = 5+340*LOAD['external']/LOAD['combined']
    for a,b,col in [(5,x,'#BAD7E4'),(x,345,P)]:
        ax.add_patch(Rectangle((a,212), b-a, 6, fc=col, ec=P, lw=.55))
    label(ax,175,225,say('Annual phosphorus input to the water, t','Сколько фосфора поступает в воду за год, t'),9,INK,ha='center')
    for key,u,txt in [('external',(5+x)/2, say('External load','Извне')),
                      ('in_lake',(345+x)/2,say('In-lake estimate','В озёрах, по балансу'))]:
        val = format(LOAD[key],',').replace(',',say(',',' '))
        label(ax,u,202,val,11,P,ha='center',weight='bold')
        label(ax,u,190,txt,8,INK,ha='center')


def section(ax, x0, deep, say):
    rng = np.random.default_rng(2405)
    w = 170
    def poly(pts,c,z):
        ax.add_patch(Polygon(np.array(pts)+(x0,0), fc=c, lw=0,zorder=z))
    def stroke(pts,c,lw,z=5,**kwargs):
        line(ax,np.array(pts)+(x0,0),c,lw,z,**kwargs)

    # Horizon, a hazy headland, gulls, glints on the water.
    field(ax,x0,117,w,49,'#FFF2D3','#BBDCEB')
    x = np.linspace(0,w,780)
    for i,col in enumerate(['#ABC1AC','#829D89','#577E70']):
        y = 124+np.interp(x,[0,45,75,120,170],[21-2*i,14-3*i,8-3*i,4-3*i,5-4*i])
        y += 1.5*np.sin(x/12+i)+rng.normal(0,.45,len(x))
        ax.fill_between(x+x0,117,y,fc=col,lw=0,zorder=1+i*.1)
    field(ax,x0,19,w,106,'#528998','#DBEEF0',1.6)
    for i in range(145):
        a,b = rng.uniform([39,116],[161,125])
        stroke([(a,b),(a+rng.uniform(1,8),b)],rng.choice(['white','#85A6A1']),rng.uniform(.12,.65),2,alpha=.72)
    for a,b,s in [(77,152,.78),(90,146,1.13),(106,154,.61)]:
        points = np.array([(-6,2),(-2,1.6),(0,0),(2,2),(5,3)])*s+(x0+a,b)
        ax.add_patch(PathPatch(fs.smooth(points),fill=False,ec=SHORE,lw=.84*s,zorder=3))

    # Bluffs of banded till; slumps break away at the wave-cut toe.
    bed = np.interp(x,[0,39,48,57,79,107,148,170],[91,89,82,72,61,55,51,50])
    bed += .7*np.sin(x*.29)+rng.normal(0,.45,len(x))
    for j,c in enumerate(['#A78A65','#B69A73','#A98A64','#9B7B5B','#896B54','#715D4E','#5D5045']):
        y = bed-1.6*j-j**1.5*2.7+np.sin(x/8+j)*1.1
        ax.fill_between(x0+x,19,np.maximum(19,y),fc=c,lw=0,zorder=3+j*.08)
    for k in range(34):
        a = rng.uniform(0,155)
        xx = a+np.linspace(0,14,28)
        yy = np.interp(xx,x,bed)-rng.uniform(4,33)+np.sin(xx/5)
        stroke(np.c_[xx,np.maximum(19,yy)],'#E5C78F',rng.uniform(.18,.65),4,alpha=.46)
    profile = [(0,144),(24,144),(33,141),(38,135),(35,126),(32,119),(38,106),
               (47,96),(55,78),(79,59),(83,50),(0,56)]
    poly(profile,'#B78960',4)
    for pts,c in [([(0,141),(31,139),(37,131),(35,128),(0,134)],'#CEA87B'),
                  ([(0,128),(33,122),(32,119),(0,123)],'#EBCDA0'),
                  ([(0,113),(35,112),(40,102),(0,108)],'#D8B88A'),
                  ([(0,143),(33,141),(34,137),(0,138)],'#75644A'),
                  ([(35,113),(45,108),(51,96),(47,92),(40,99)],'#C39F74'),
                  ([(0,91),(39,90),(63,70),(0,84)],'#8E694D')]:
        poly(pts,c,4.2)
    for a,b in rng.uniform((1,20),(168,144),(2700,2)):
        if not (b<np.interp(a,x,bed) or a<31):
            continue
        r = rng.uniform(.14,.81)
        ax.add_patch(Ellipse((a+x0,b),2*r,r,angle=rng.normal(0,18),fc=rng.choice(
            ['#E6C390','#392D25','#F9E4C0']),alpha=.42,lw=0,zorder=4.5))

    # Fine roots protrude from the cut face. A wind-shaped tree anchors the bank.
    for a in range(3,34,2):
        u = np.linspace(0,1,13)
        stroke(np.c_[a+np.cumsum(rng.normal(.22,.6,13)),144-u*rng.uniform(4,16)],'#62533C',.4,5)
    for a in np.linspace(.2,32,115):
        stroke([(a,143),(a+rng.uniform(0,3),rng.uniform(144,149))],rng.choice(
            ['#688246','#978C42','#365E48']),rng.uniform(.28,.65),5)
    poly([(10,143),(13,151),(12,158),(15,150),(13,143)],'#594534',6)
    for a,b in [(9,156),(14,160),(20,157),(25,154),(32,152)]:
        stroke([(13,149),(a,b)],'#544935',.93,6)
        for i in range(75):
            dx,dy = rng.uniform(-1,1,2)
            if dx*dx+dy*dy>1: continue
            c = mix('#184D44','#B3BE5F',.26+.26*dy+.22*rng.random())
            ax.add_patch(Ellipse((x0+a+7*dx,b+dy*4),rng.uniform(2,5),rng.uniform(1.4,3.8),
                                 angle=10,fc=c,lw=0,zorder=7))
    # A trail of suspended particles at each proposed entry point.
    for a,b,size in [(50,97,9),(61,92,8),(74,87,5),(106,56,14),(113,65,10),(124,73,6)]:
        for i in range(74):
            u,v = rng.normal(0,.69,2)
            r = rng.uniform(.17,1.25)
            ax.add_patch(Ellipse((a+x0+u*size,b+v*size),2.6*r,1.8*r,angle=28,
                                 fc=rng.choice(['#F9E6B4','#8D744A','#716548']),lw=0,
                                 alpha=.55,zorder=8))

    # Dashed polygon encloses either the water or the water and active bed.
    border = [(40,115),(43,105),(53,92),(61,78),(79,65),(108,59),(134,56),(163,55)]
    if deep:
        border = [(40,115),(43,105),(53,92),(61,78),(65,43),(83,32),(132,27),(163,27)]
    border += [(163,115),border[0]]
    stroke(border,'white',3.3,9)
    stroke(border,INK,1.5,10,ls=(0,(3,2)))
    for pts in [[(14,108),(39,101),(62,98),(86,90)],[(97,42),(113,54),(119,76),(135,85)]]:
        fs.route(ax,np.array(pts)+(x0,0),P,head=8,width=2.1,halo='white')
    label(ax,x0+85,175,say('Water and mud','Вода и ил') if deep else say('Water alone','Только вода'),
          10,INK,ha='center',weight='bold')
    result = (say('Only the shore path crosses','Только поток с берега') if deep else
              say('Both paths cross the line','Границу пересекают оба потока'))
    label(ax,x0+85,9,result,9,P,ha='center',weight='bold')


def draw(lang):
    def say(en,ru):
        return ru if lang=='ru' else en
    fig,ax = fs.canvas(308)
    panorama(ax,say)
    budget(ax,say)
    line(ax,[(5,183),(345,183)],fs.HAIR,.5)
    section(ax,0,False,say)
    section(ax,180,True,say)
    fs.save(fig,NAME,lang)


if __name__ == '__main__':
    for language in ('en','ru'):
        draw(language)
