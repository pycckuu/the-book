"""Four field views and sections, drawn from primitives at print resolution.

Positions are local points, measured down from the top of each habitat.
Only the lengths keyed in the CSV calibrate the drawings. The sections are
interpretations, not counts, reconstructions of specific individuals or
measurements from photographs. No external images or fonts are loaded here.
"""
import csv
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree

import figstyle as fs

fs.DPI = 360                  # full-color plate: 360 dpi keeps the file light
S = 9                         # samples per point before print rendering
H, GAP, CX, R = 90, 5, 192, 42
HEIGHT = H * 4 + GAP * 3
BACTERIUM, PLASTID = 5.4, 12.0  # drawn profile diameters in points
PAPER = '#fffdf2'
DARK = '#172d32'
rng = np.random.default_rng(719)
u = rng.uniform


def rgb(c):
    if isinstance(c, str):
        return tuple(bytes.fromhex(c[1:]))
    return tuple(map(int, c))


def mix(c, d, t):
    return tuple(int(a+(b-a)*t) for a,b in zip(rgb(c), rgb(d)))


def curve(points, closed=False, n=10):
    p = np.array(points, float)
    if closed:
        p = np.vstack((p, p[0]))
    x = np.arange(len(p))
    return CubicSpline(x, p, bc_type='periodic' if closed else 'natural')(
        np.linspace(0, x[-1], int(x[-1]*n)+1))


def ramp(a, b, weight):
    t = np.clip(weight, 0, 1)[...,None]
    return np.array(rgb(a), 'f')*(1-t) + np.array(rgb(b), 'f')*t


def grid(w, h):
    return (np.arange(w*S, dtype='f')[None,:]/S,
            np.arange(h*S, dtype='f')[:,None]/S)


def noise(w, h, dx, dy=None):
    """Continuous wash, with independent horizontal and vertical grain."""
    values = rng.normal(size=(max(2,round(h/(dy or dx))), max(2,round(w/dx))))
    return np.asarray(Image.fromarray(values.astype('f')).resize((w*S,h*S), 3))


def raster(values):
    return Image.fromarray(np.uint8(np.clip(values, 0, 255)))


class Drawing:
    def __init__(self, w=211, h=H, ground=PAPER):
        self.w, self.h = w,h
        self.x, self.y = grid(w,h)
        self.im = Image.new('RGB',(w*S,h*S),rgb(ground))
        self.pen = ImageDraw.Draw(self.im,'RGBA')

    def line(self, p, col, width=.4, a=1, smooth=False):
        if smooth:
            p = curve(p)
        pts = np.rint(np.asarray(p)*S).astype(int).ravel().tolist()
        self.pen.line(pts, rgb(col)+(round(a*255),), max(1, round(width*S)), joint='curve')

    def arc(self, p, col, width=.4, a=1):
        self.line(p, col, width, a, True)

    def poly(self, p, col, a=1, edge=None, width=.4):
        pts = np.rint(np.asarray(p)*S).astype(int).ravel().tolist()
        self.pen.polygon(pts, rgb(col)+(round(a*255),))
        if edge:
            self.line(np.vstack((p, p[0])),edge,width)

    def oval(self,x,y,r,col,ry=None,a=1,edge=None,width=.35):
        h = ry if ry is not None else r
        box = [round(v*S) for v in (x-r,y-h,x+r,y+h)]
        self.pen.ellipse(box, rgb(col)+(round(a*255),),
                         outline=rgb(edge) if edge else None, width=round(S*width))

    def paint(self, colors, mask=None):
        self.im.paste(raster(colors), (0,0), mask)

    def mask(self,p):
        mask = Image.new('L',self.im.size,0)
        ImageDraw.Draw(mask).polygon(np.rint(p*S).astype(int).ravel().tolist(),255)
        return mask

    def shade(self,p,col,blur,opacity=1,offset=(0,0)):
        m = self.mask(p+offset).filter(ImageFilter.GaussianBlur(blur*S))
        self.im.paste(rgb(col),(0,0,*self.im.size),m.point(lambda t:t*opacity))

    def scatter(self,count,c,box=None,r=(.05,.26),alpha=(.1,.55)):
        x0,y0,x1,y1 = box or (0,0,self.w,self.h)
        for x,y,s,a in u([x0,y0,*r[:1],alpha[0]],[x1,y1,r[1],alpha[1]],(count,4)):
            self.oval(x,y,s,c,a=a)

    def finish(self,grain=3):
        data = np.asarray(self.im).astype('f')
        data += (grain*rng.normal(size=data.shape[:2]))[...,None]
        return raster(data)


def stone(d,x,y,w,h,tone):
    # Fracture planes, a mineral rim and inclusions on dark basalt.
    points = np.array([(-.55,.55),(-.49,-.05),(-.27,-.28),(-.18,-.46),
                       (.15,-.5),(.38,-.27),(.51,.21),(.49,.6)])
    p = (points+u(-.09,.09,points.shape))*(w,h)+(x,y)
    mid = [x+u(-.19,.25)*w,y+u(-.26,.1)*h]
    d.poly(p,'#080f16')
    for i,light in enumerate([.09,.38,.72,1,.48,.18,.08]):
        color = mix('#061019',tone,light*u(.48,1))
        d.poly([p[i],p[i+1],mid],color)
        if i in (1,2,3,4):
            d.line(p[i:i+2],mix(tone,'#efe0ad',.34),u(.12,.42),u(.2,.8))
    for _ in range(int(w*1.6)):
        a,b = p[rng.integers(1,6)],np.array(mid)
        m = a+(b-a)*u(.06,1)
        d.oval(*m,u(.06,.45),rng.choice(['#060911','#e3cda4',tone]),a=u(.18,.64))


def vent():
    d = Drawing()
    x,y = d.x,d.y
    light = np.exp(-((x-42)/80)**2-y/63)
    sea = ramp('#030912','#245061',light)
    sea += (noise(d.w,H,7,17)*3+noise(d.w,H,1)*1.5)[...,None]
    d.paint(sea)
    for i in range(75):
        m = u(-9,181)
        stone(d,m,55+.14*m+u(-8,8),u(6,23),u(8,26),'#415b66')
    # Refractive streaks over a fissure, no smoke or bubbles.
    z = 55-y
    dx = x-16-2.7*np.sin(z/9)-1.4*np.sin(z/3.3)-noise(d.w,H,8,7)*1.65
    strength = np.exp(-(dx/(4+.21*np.maximum(z,0)))**2)*np.clip(z/4,0,1)
    ripple = .48+.26*np.sin(1.7*dx+noise(d.w,H,3,5)*1.4)+.19*noise(d.w,H,1.3,3)
    d.paint(np.asarray(d.im)+(strength*ripple*(87+42*np.cos(.24*z)))[...,None]*
            np.array([.78,1,1.03],'f'))
    for i in range(27):
        t = u(0,49)
        a = u(-.22,.22)
        pts = [(16+a*(k+13)+2.7*np.sin(k/9)+1.4*np.sin(k/3.3)+u(-1,1),55-k)
               for k in np.arange(t,t+u(8,21),2)]
        d.arc(pts,'#c7fcfa',u(.14,.55),u(.08,.38))
    d.scatter(355,'#dafafa',r=(.06,.36),alpha=(.09,.7))
    for i in range(95):
        stone(d,u(-10,185),u(61,95),u(6,25),u(9,27),'#839494')
    # The long axis is the full valve, from anterior to posterior.
    shell = curve([(28,57),(32,43),(48,32),(60,23),(71,20),(98,21),
                   (122,22),(138,29),(144,42),(140,54),(124,64),
                   (93,68),(70,71),(49,73),(34,69)],True,24)
    d.shade(shell,'#000207',2,.98,(0,4))
    d.poly(shell,'#4e3023',edge='#0e1e21',width=.85)
    umbo = np.array([65,22])
    inside = shell*.963+umbo*.037
    mask = d.mask(inside)
    glow = ((x-75)/62)**2+((y-32)/36)**2
    field = np.clip(glow*.69+.024*noise(d.w,H,4,3)+.012*noise(d.w,H,1),0,1)
    ivory = ramp('#fffef3','#c1b399',field)
    ivory += (np.exp(-((y-30)/7)**2)*13)[...,None]
    d.paint(ivory,mask)
    # Nested growth increments become more crowded near the lip.
    for k in np.sort(1-u(.006,.98,126)**1.39):
        edge = umbo+(inside-umbo)*k
        edge[:,0] -= 18*k*(1-k)
        edge[:,1] += .32*np.sin(edge[:,0]*.36+6*k)
        edge += rng.normal(0,.085,edge.shape)
        d.line(edge,'#6c4a31',u(.12,.54),.035+.16*k**2)
        d.line(edge-(0,.32),'#fffef1',.19,.32)
    d.line(inside,'#fff9de',.72)
    d.arc([(51,32),(59,24),(63,21.5),(68,21.8)],'#fffefa',1.25)
    for i in range(180):
        t = u(0,1)
        p = shell[int(t*(len(shell)-1))]
        d.line([p,p+(umbo-p)*u(.006,.048)],'#f1c47b',u(.11,.7),u(.15,.55))
    # Cut the near valve away locally, exposing the pleated gill.
    cut = curve([(59,54),(69,45),(95,36),(118,35),(130,40),
                 (128,51),(112,58),(85,63),(68,62)],True)
    d.shade(cut,'#75503e',2,.7)
    d.poly(cut,'#651d23',edge='#fff7da',width=2.2)
    d.line(cut,'#774b30',.44)
    gill = curve([(61,56),(72,48),(94,40),(117,38),(128,42),
                  (124,51),(105,57),(78,61),(66,60)],True)
    d.poly(gill,'#ae4240',edge='#5c1820')
    before = d.im.copy()
    for i,t in enumerate(np.linspace(-4.4,1,57)):
        a,b = 122+15*t,35.6-2.35*t+.58*t*t
        p = curve([(a,b),(a+1.8,b+7),(a+2,b+15),(a-.3,b+25)])
        d.line(p,'#76212b',1.28)
        d.line(p+(.42,0),'#ef7f65',.86)
        d.line(p+(.19,0),'#ffd595',.26,.95)
    before.paste(d.im,mask=d.mask(gill))
    d.im.paste(before)
    d.arc([(62,55),(85,43),(109,37.4),(122,38),(128,41)],'#f69b78',1.2)
    d.arc([(68,60),(88,60),(109,56),(124,51)],'#661e26',.86)
    for i in range(90):
        t = u(-8,184)
        stone(d,t,82+6*np.sin((t-21)/26)+u(-4,12),u(3,19),u(6,23),
              rng.choice(['#84745e','#738993','#a89b77']))
    return d, np.ptp(shell[:,0])


def limb(d,joints,widths,base,lit,edge=DARK):
    """Tapered jointed limb, with a reflected edge."""
    for i,(p,q) in enumerate(zip(joints,joints[1:])):
        p,q = np.array(p),np.array(q)
        n = (q-p)[::-1]*[1,-1]
        n = n/np.linalg.norm(n)
        r,s = widths[i]/2,widths[i+1]/2
        d.poly([p+n*r,p-n*r,q-n*s,q+n*s],base,edge=edge,width=.48)
        d.oval(*p,r+.2,base,edge=edge,width=.37)
        d.line([p+.45*n*r,q+.45*n*s],lit,max(.18,min(r,s)*.55),.88)
        d.oval(*(p+n*r*.36),max(.15,r*.34),lit,a=.77)


def psyllid():
    d = Drawing()
    x,y = d.x,d.y
    haze = noise(d.w,H,20,19)
    d.paint(ramp('#708e56','#fff8cd',.75-x/365+.13*haze+.06*noise(d.w,H,10)))
    for _ in range(50):
        d.oval(u(0,200),u(0,74),u(1,11),'#fffce9',a=u(.06,.32))
    d.im.paste(d.im.filter(ImageFilter.GaussianBlur(1.05*S)))
    # Hackberry leaf and the raised vein used by the feeding insect.
    crest = 53+.15*x+.001*(x-70)**2
    border = crest+1.6*np.sin(x/8)
    d.paint(ramp('#205139','#aace58',.88-(y-crest)/48+.07*noise(d.w,H,5,2)),
            raster(255.*(y>border)))
    for i in range(-1,15):
        a = i*14+u(-3,4)
        b = 57+.15*a+.001*(a-70)**2
        vein = [(a,b),(a+7,b+9),(a+26,b+15),(a+38,b+26)]
        for t in (4,9,13,17,21):
            d.arc([(a+t,b+4+.55*t),(a+t+2,b+11+.6*t),(a+t+9,b+20+.6*t)],
                  '#dce574',.49,.62)
        d.arc(vein,'#315827',2,.4)
        d.arc(vein,'#cfde6a',1.25)
    for a,b in u((0,60),(170,90),(1900,2)):
        if b>56+.15*a+.001*(a-70)**2:
            d.oval(a,b,u(.06,.33),'#f2ffae',a=u(.08,.35))
    vein = np.c_[x.ravel(),crest.ravel()+3]
    for width,col in [(7.6,'#477328'),(6.6,'#9bba44'),(4.5,'#c6da57'),(2,'#e1e97a')]:
        d.line(vein-(0,(7.6-width)*.43),col,width)
    d.line(vein-(0,3.55),'#ffffbe',.67)
    for t,b in vein[::13]:
        d.arc([(t,b-3),(t+1,b-u(3.2,5)),(t+1.8,b-u(4,6))],'#fffee0',.18,.78)
    d.shade(curve([(30,58),(51,59),(116,69),(148,80),(63,70)],True),
            '#173522',2.2,.72)
    brown,amber,light = '#422b22','#b36a2d','#ffe99a'
    # Three pairs of legs. The far pair of wings and far legs are in shadow.
    for leg in [[(52,46),(42,50),(26,61),(21,62)],
                [(63,43),(70,53),(64,65),(58,65)],
                [(75,43),(88,47),(111,74),(118,76)]]:
        limb(d,leg,[3.2,2.4,1.1,.55],brown,'#d7ad5f')
    d.poly(curve([(65,27),(97,21),(131,23),(140,28),(118,35),(86,40)],True),
           '#6a5341',edge=brown)
    # Segmented rostrum, entering the leaf behind the head.
    limb(d,[(39,48),(42,54),(46.5,59),(47.6,62.2)],[3.3,2.1,1.2,.5],brown,light)
    d.oval(47.6,62.2,.9,brown,.44)
    for org in [[(35,38),(31,28),(22,18),(14,14),(12,11)],
                [(34,39),(23,34),(11,24),(5,23)]]:
        p = curve(org)
        d.line(p,brown,.85)
        d.line(p-(0,.32),light,.28)
        for t,j in enumerate(np.linspace(0,len(p)-1,10,dtype=int)):
            d.oval(*p[j],max(.24,.91-t*.085),brown)
            d.oval(*(p[j]-(0,.2)),max(.1,.45-t*.045),light)
    # A partial cut through the abdominal wall below the translucent forewing.
    body = curve([(65,35),(82,27),(98,31),(109,40),(114,42),(109,45),
                  (101,47),(89,53),(77,54),(65,47)],True)
    d.poly(body,'#483225',edge=DARK,width=.85)
    for a in range(73,107,6):
        b = 52.3-.0135*(a-81)**2
        d.arc([(a-6,32),(a+1,40),(a,b)],'#da9345',1.45)
        d.arc([(a-4,32),(a+2,40),(a+1,b-.5)],'#181a1a',.6)
    d.arc([(71,52),(83,53),(100,47),(111,44)],'#f1b85c',1)
    for a,b in [(94,40),(97,37.5),(91,42),(87,42),(99,41),(101.5,39)]:
        d.oval(a,b,3.1,'#eeb75a',2.25,edge='#8b4926')
        d.oval(a-1,b-.7,1.2,'#fff6b0',.61)
    # Head, prothorax and vaulted thorax.
    for outline,focus in [
            ([(45,41),(49,29),(61,20),(76,20),(87,28),(80,44),(68,53),(53,50)],(63,25)),
            ([(32,40),(36,33),(46,32),(53,40),(51,47),(43,52),(34,48)],(40,36)),
            ([(43,32),(50,26),(58,27),(55,38),(61,48),(56,51),(49,46)],(50,30))]:
        p = curve(outline,True)
        d.poly(p,'#241e1b',edge=DARK,width=1)
        d.paint(ramp('#946036','#221b1d',np.hypot(x-focus[0],y-focus[1])/15),d.mask(p))
        d.line(p,'#211b1b',.65)
    for col,w in [(amber,4.7),(light,1.15)]:
        for path in [[(55,26),(63,22),(75,22),(82,27)],
                     [(60,33),(67,29),(76,29)],
                     [(61,44),(69,43),(75,39)],
                     [(45,33),(48,30),(52,29)]]:
            d.arc(path,col,w)
    d.arc([(60,24),(62,31),(60,38),(65,44)],'#f9db95',.56)
    d.arc([(36,48),(41,47),(45,49),(49,46)],'#e08f3d',1.25)
    d.poly(curve([(32,42),(37,44),(39,50),(35,52),(33,49)],True),amber,edge=brown)
    for _ in range(150):
        a,b = u(49,74),u(27,44)
        d.oval(a,b,u(.08,.42),rng.choice([brown,light]),a=u(.1,.6))
    for k in range(30):
        a = u(35,74)
        b = np.interp(a,[35,42,50,59,68,74],[35,33,27,23,20,20])
        d.line([(a,b),(a-1,b-u(.5,2.7))],brown,.16,.67)
    for r,c in [(6.7,'#e5a545'),(6.1,'#2d1c17'),(5.3,'#813925'),(4.6,'#241c1c')]:
        d.oval(40,39,r,c,r*.93)
    for i in range(-6,7):
        for j in range(-6,7):
            if np.hypot(i,j)<5.9:
                d.oval(40+.82*i,39+.79*j+.35*(i%2),.34,'#fa9d50',a=.21)
    d.oval(38.2,36.6,1.5,'#fffeda',1.24)
    d.oval(41,36,.57,PAPER)
    for leg,width in [
            ([(52,46),(54,54),(51,63),(48,65),(47,64)],[4.4,3.5,1.4,.85,.25]),
            ([(61,46),(65,56),(60,67),(56,69),(54,68)],[5,3.6,1.6,.95,.25]),
            ([(75,45),(86,55),(80,69),(86,71),(88,70)],[7,4.2,1.5,1,.25])]:
        limb(d,leg,width,amber,light,brown)
        p,q = map(np.array,leg[1:3])
        for t in np.arange(.3,1,.135):
            a = p+(q-p)*t
            d.line([a,a+(2,.1)],brown,.24)
    # Membranous tegmen with forked veins, a milky border and dark maculae.
    wing = curve([(70,33),(80,22),(101,18),(124,20),(139,26),(142,34),
                  (135,41),(116,45),(92,44),(76,42)],True)
    before = d.im.copy()
    d.poly(wing,'#f8f2d9',.38)
    d.line(wing,'#493c32',.88)
    d.arc([(71,32),(85,21),(103,19),(123,21),(136,26)],'#fffde7',2.1,.95)
    paths = [[(70,32),(85,28),(100,27),(113,29),(126,27),(134,23)],
             [(73,34),(92,36),(105,35),(116,32),(127,27)],
             [(107,28),(118,25),(127,21)],[(116,32),(132,30),(142,34)],
             [(104,35),(119,38),(134,41)],[(119,38),(130,36),(142,37)],
             [(92,36),(105,41),(116,45)],[(72,36),(86,41),(104,41)]]
    for path in paths:
        d.arc(path,'#55483b',.85)
        d.arc(np.array(path)-(0,.54),'#fff9de',.52)
    for a,b,r in [(82,23,2.8),(98,19,1.4),(108,19,1.8),(114,28,2.6),(113,44,2),
                  (122,43,3.2),(132,25,5.3),(139,34,4.9),(132,39,3.7),(80,37,2.1)]:
        for _ in range(42):
            dx,dy = rng.normal(0,r*.57,2)
            d.oval(a+dx,b+dy,u(.11,.54)*r,'#272120',a=u(.3,.88))
    for _ in range(425):
        d.oval(u(74,142),u(20,46),u(.06,.32),brown,a=.33)
    d.arc([(87,24),(104,21),(120,23)],'#fffffe',1.4,.75)
    # Let the pale organ beneath show through the lower wing membrane.
    t = np.clip((6.-np.hypot((x-95)*.71,y-40))/2,0,.91)[...,None]
    d.paint(t*np.asarray(before)+(1-t)*np.asarray(d.im))
    before.paste(d.im,mask=d.mask(wing))
    d.im.paste(before)
    return d, wing[:,0].max()-32


def bark(d):
    # Cracked bark. Vertical grain is displaced at three different scales.
    x,y = d.x,d.y
    v = x+.15*y+noise(d.w,H,7,23)*1.6+noise(d.w,H,2,6)*.62+noise(d.w,H,.5,1.3)*.2
    h = (np.sin(v*.68)*.22+np.sin(.34*v+.3)*.19+np.sin(2.4*v)*.06
         +noise(d.w,H,2,9)*.12+noise(d.w,H,.4,1.6)*.075)
    d.paint(ramp('#251f1b','#c19569',.44+h-.16*np.gradient(h,axis=1)*S))
    for k in range(500):
        a,b = u(-10,185),u(-25,85)
        w,h = u(.3,3),u(3,29)
        p = np.array([(a-i*h*.14+u(-w,w)*.6,b+i*h) for i in np.arange(0,1.1,.1)])
        d.line(p,'#1c211d',w,u(.18,.67))
        d.line(p+(w*.6,0),'#eccea5',w*.27,u(.13,.63))
    # Moss cushions on exposed furrows.
    for a,b in [(4,14),(14,7),(0,59),(26,78),(57,5),(132,77),(148,62),
                (157,21),(124,7),(86,90),(143,3),(8,73)]:
        for i in range(44):
            x0,y0 = rng.normal((a,b),(6,5))
            tip = np.array([x0+u(-3,3),y0-u(2,8)])
            d.oval(x0,y0,2.1,'#21342a',a=.8)
            d.line([(x0,y0),tip],'#898241',.34)
            for s in np.linspace(.18,1,7):
                m = np.array([x0,y0])*(1-s)+tip*s
                q = m+[u(-1.85,1.85),u(-2.2,-.8)]
                d.poly([m,q,m+(.5,-.4)],mix('#354c28','#d3c863',s*u(.3,1)))
    d.scatter(2500,'#fbebbb',alpha=(.08,.44))


def lichen():
    d = Drawing()
    bark(d)
    d.im.paste(d.im.filter(ImageFilter.GaussianBlur(.22*S)))
    # Relief of a lungwort lobe. The roughly reticulate ribs are the high
    # ground between the pits, not veins of a vascular plant.
    w,h = 78,42
    x,y = grid(w,h)
    base = np.array([(0,0),(.27,-.4),(.45,-.68),(.6,-.54),(.71,-.9),
                     (.86,-.94),(.91,-.76),(.87,-.52),(.75,-.28),(.93,-.35),
                     (.994,-.19),(.99,.1),(.91,.18),(.74,.11),(.89,.46),
                     (.92,.72),(.82,.93),(.68,.86),(.59,.48),(.46,.61),
                     (.34,.59),(.24,.26)])
    lobes = [
        (72,44,55,202,12),(69,49,44,232,13),(69,45,41,261,13),
        (77,45,38,295,13),(79,42,49,326,15),(78,45,61,352,12),
        (78,42,57,20,14),(80,44,40,52,13),(77,41,41,85,12),
        (76,42,44,126,11),(72,45,55,163,13),(78,43,65,182,14),
        (72,49,45,212,13),(84,49,35,255,12),(73,49,34,303,13),
        (74,48,48,339,12),(69,47,51,13,14),(74,41,33,63,12),
        (67,39,35,145,11)]
    contours = []
    for i,(a,b,length,angle,half) in enumerate(lobes):
        theta = np.radians(angle)
        mat = np.array([[np.cos(theta),np.sin(theta)],[-np.sin(theta),np.cos(theta)]])
        p = curve((base+u([-.035,-.106],[.035,.106],base.shape))*(length,half),True,17)
        p += rng.normal(0,.146,p.shape)
        start = np.array([a,b])
        origin = np.array([6,h/2])
        edges = p@mat+start
        contours.append(edges)
        d.shade(edges,'#101e17',1.45,.84,(1.2,2.1))
        warp = noise(w,h,3,3)
        coords = np.stack(np.broadcast_arrays(x+.7*warp, y+.7*noise(w,h,3,3)),axis=-1)
        sites = u((0,0),(w,h),(73,2))
        dist = cKDTree(sites).query(coords,2)[0].astype('f')
        ribs = np.exp(-((dist[:,:,1]-dist[:,:,0])/1.24)**2)
        relief = 1.2*ribs-.13*dist[:,:,0]+.26*warp+.093*noise(w,h,.6)
        dy,dx = np.gradient(relief)
        slope = (dx*sum(mat[0])+dy*sum(mat[1]))*S
        illumination = .28+.31*ribs-.32*dist[:,:,0]/6+.09*warp+.22*slope+.41*x/length
        part = Drawing(w,h)
        part.paint(ramp('#163f34',mix('#b4c676','#eaf0b8',u(.24,.97)),illumination))
        part.scatter(1000,'#fdffe2',alpha=(.12,.52))
        part.scatter(600,'#293c20',r=(.06,.2))
        part.im.putalpha(part.mask(p+origin))
        # Transform a small painted patch about the base of its lobe.
        size = 2*w*S
        inv = mat
        trans = (origin-inv@[w,w])*S
        patch = part.im.transform((size,size),Image.Transform.AFFINE,
                                  np.c_[inv,trans].ravel(),Image.Resampling.BICUBIC)
        d.im.paste(patch, (round((a-w)*S),round((b-w)*S)), patch)
        d.line(edges,'#263725',.68)
        d.line(edges-(.17,.23),'#f5efb7',.38,.95)
        for t in rng.integers(10,len(edges)-3,52):
            d.oval(*edges[t],u(.09,.45),'#f2eccb',a=u(.32,.85))
    # Brown surface swellings. The window passes through one of these.
    for a,b,r in [(111,50,2.12),(104,47,1.5),(99,53,1.7),(68,47,2.1),
                  (42,49,1.6),(47,53,1.1),(75,33,1.65),(71,30,.97),(82,64,1.7)]:
        d.oval(a+.4,b+.65,r*1.22,'#1e2d23',r*.87,a=.7)
        d.oval(a,b,r,'#543326',r*.82,edge='#30281e')
        d.oval(a-.2*r,b-.23*r,r*.72,'#906343',r*.48)
        for _ in range(24):
            dx,dy = u(-.75,.65,2)
            d.oval(a+r*dx,b+r*.7*dy,u(.11,.38),'#e1ddc2' if dy<0 else DARK,a=.7)
    return d, np.ptp(np.vstack(contours)[:,0])


def algae(d):
    x,y = d.x,d.y
    caustic = noise(d.w,H,7,11)
    d.paint(ramp('#125361','#deffef',.7-y/170+.07*caustic+
                 .08*np.sin(.18*x+.13*y)+.053*noise(d.w,H,3,5)))
    for k in range(89):
        d.oval(u(0,193),u(0,90),u(.32,4),'#f4ffe3',a=u(.06,.32))
    for k in range(52):
        a,b = u(-62,190),u(-90,64)
        span = u(16,87)
        p = curve([(a,96),(a+span*.43,73),(a+span*.52,45),(a+span,b+18)])
        d.line(p,rng.choice(['#246e54','#4e8848','#9ab85e']),u(.7,4),.62)
    d.im.paste(d.im.filter(ImageFilter.GaussianBlur(1.56*S)))
    for k in range(45):
        a,b = u(-35,180),u(24,78)
        p = curve([(a,96),(a+u(-6,15),79),(a+u(8,28),58),(a+u(23,40),b)])
        w = u(1.45,3.8)
        col = mix('#337547','#b2ca4a',u(.07,.87))
        d.line(p,'#1b583a',w)
        d.line(p,col,w*.77)
        d.line(p-(.22*w,.12*w),'#d0e786',w*.15,.74)
        d.oval(*p[-1],w*.4,col)
        for t in rng.integers(1,len(p),17):
            d.oval(*p[t],w*u(.04,.18),'#204d2c',a=.4)
    d.scatter(365,'#ffffed',r=(.08,.41),alpha=(.25,.78))


def slug():
    d = Drawing()
    algae(d)
    x,y = d.x,d.y
    # Open parapodia, with their narrow unpigmented margin.
    p = curve([(22,42),(25,38),(33,36),(43,37),(49,33),(49,23),(59,15),
               (76,12),(90,13),(106,16),(122,23),(134,31),(146,36),
               (138,42),(126,51),(116,60),(97,69),(81,73),(63,74),
               (53,69),(50,59),(46,52),(37,50),(28,51),(23,49)],True,18)
    span = np.ptp(p[:,0])
    d.shade(p,'#102e22',2.4,.89,(.5,4))
    d.poly(p,'#165437',edge='#0d392f',width=1.6)
    d.line(p,'#e5e58d',1.5)
    inner = (p-(82,43))*(.97,.94)+(82,43)
    mask = d.mask(inner)
    vein = np.exp(-((y-45+.07*(x-70))/6)**2)
    d.paint(ramp('#004b34','#93d84d',.41+.13*np.sin(x*.15+y*.18)+
                 .07*noise(d.w,H,4,3)+.06*noise(d.w,H,.79)+.23*vein),mask)
    before = d.im.copy()
    # Branches of the digestive gland seen through the translucent surface.
    for sign in (-1,1):
        for i in range(11):
            a = 48+7*i+u(-2,2)
            b = 44-.054*(a-60)
            end = a+u(-12,26) if i<6 else a+u(3,27)
            path = curve([(a,b),(a+u(-5,5),b+sign*7),(end,b+sign*26),
                          (end+u(-10,10),b+sign*38)],n=12)
            for t in range(3,29,4):
                z = path[t]
                for s in (-1,1):
                    q = z+[s*u(2,7),sign*u(3,10)]
                    sub = curve([z,z*.5+q*.5+u(-2,2,2),q])
                    d.line(sub,'#15532a',u(.69,1.5),.68)
                    for j in (5,10,14,18):
                        d.line([sub[j],sub[j]+[u(-3,3),sign*u(1,4)]],'#173f21',.59,.67)
            d.line(path,'#00502a',1.76,.81)
            d.line(path,'#29672a',.6)
        d.arc([(40,44),(58,44+sign*2),(88,43+sign*2),(126,39+sign)],'#164c28',2)
    # Clear dorsal vessels overlie the green tissue.
    vessels = [[(58,42),(53,33),(54,24),(49,17)],[(59,39),(66,28),(65,19),(58,12)],
               [(61,40),(82,31),(88,23),(105,14)],[(58,47),(59,56),(54,69)],
               [(62,47),(70,56),(74,69),(84,76)],[(65,46),(90,52),(105,66)],
               [(62,42),(82,39),(106,34),(127,31)],[(60,47),(92,47),(113,43),(145,36)]]
    for v in vessels:
        a,b = np.array(v[1:3])
        d.arc(v,'#16492a',1.58,.8)
        d.arc(v,'#bde790',.93,.75)
        d.arc(np.array(v)-(.23,.24),'#f0fcce',.24,.84)
        for f in (a,b):
            sign = 1 if f[1]>43 else -1
            q = f+[u(4,17),sign*u(5,14)]
            d.arc([f,(f+q)/2+[u(-4,4),0],q],'#b4e690',.5,.9)
    for k in range(1240):
        a,b = u(22,147),u(12,75)
        d.oval(a,b,u(.08,.47),rng.choice(['#e3ffc9','#e4ffe2','#124636','#ef7843']),a=u(.4,1))
    before.paste(d.im,mask=mask)
    d.im.paste(before)
    # Pericardial prominence and tapering head appendages.
    d.oval(56,44,8,'#b7d782',5.7,edge='#285e39')
    d.oval(54.5,43.5,6.2,'#468039',4.8,edge='#1c5333')
    d.oval(53,42,3.2,'#90cb5a',2.3)
    for sign in (-1,1):
        for a,b,off,sz in [(26,44+sign*4,7,2.4),(32,44+sign*6,17,3.2)]:
            p = curve([(a,b),(a-off*.42,b+sign*2.7),(a-off*.85,b+sign*off*.51),
                       (a-off,b+sign*off*.68)])
            widths = np.linspace(sz,.24,len(p))
            normal = np.gradient(p,axis=0)
            normal = normal[:,::-1]*[1,-1]/np.linalg.norm(normal,axis=1)[:,None]
            outer = normal*widths[:,None]
            d.poly(np.vstack([p+outer,(p-outer)[::-1]]),'#368947',edge='#154e35',width=.72)
            d.oval(a,b,sz-.1,'#398b45')
            d.line(p+outer*.66,'#c7e88f',.94)
            d.line(p[-10:],'#f4f6ca',1)
        d.oval(34,44+sign*4,1.36,'#0c2118',edge='#b1cc62')
        d.oval(33.7,43.7+sign*4,.31,'#fffaef')
    d.arc([(25,43),(34,42),(41,43),(49,42)],'#95ce59',2,.82)
    for a,b in [(28,42),(39,45),(54,43),(58,46),(73,22),(82,63),(116,40),
                (96,30),(64,62),(97,58),(112,24),(129,42)]:
        for i in range(18):
            d.oval(*rng.normal((a,b),(1.6,.81)),u(.12,.52),PAPER,a=.93)
    return d, span


# The four circular microscope fields share a nuclear colour and an ink rim.
def nucleus(d,a,b,r,h,irregular=0):
    t = np.linspace(0,2*np.pi,75)
    rho = 1+.028*np.cos(5*t)+irregular*np.sin(3*t)
    p = np.c_[a+rho*r*np.cos(t),b+rho*h*np.sin(t)]
    d.poly(p,'#c7b9d1',edge='#594560',width=.85)
    d.line((p-(a,b))*.93+(a,b),'#ffefe9',.44)
    for k in range(int(r*h*2)):
        t = u(0,6.28)
        x,y = np.cos(t),np.sin(t)
        scale = (.79+irregular*np.sin(3*t))*u(0,1)**.29
        d.oval(a+r*x*scale,b+h*y*scale,u(.07,.53),'#53375b',a=u(.08,.51))
    d.oval(a+r*.11,b-h*.09,.36*h,'#82628a',edge='#6a4d76')
    d.oval(a+r*.04,b-h*.19,.12*h,'#cda5ca',a=.72)


def section(slug_cell=False):
    """Epithelial sections. The free surface faces up in both views."""
    d = Drawing(90)
    d.paint(ramp('#e0edf0','#fbf7ed',np.broadcast_to(d.y/47,(90*S,90*S))))
    d.scatter(640,'#78a3aa',(0,0,90,71),r=(.06,.29))
    dark,light = ('#975239','#ffdeb1') if slug_cell else ('#9b4c42','#f9d1bd')
    for s in (-1,1):
        a,b = (7,9) if s<0 else (81,85)
        d.poly(curve([(a-8,20),(b,16),(b+6,21),(b+6,61),
                      (b,69),(a-9,63)],True),'#f4debd',edge=dark,width=.7)
        nucleus(d,a,53,3.8,7.3)
    base = ([(77,33),(75,52),(70,66),(56,69),(33,69),(18,66),(14,52),(14,39)]
            if slug_cell else
            [(76,36),(73,50),(68,66),(54,69),(34,69),(20,66),(16,51),(14,39)])
    p = curve([(15,20),(27,17),(46,19),(66,16),(75,18)]+base,True,24)
    d.poly(p,light,edge=dark,width=1)
    d.line((p-(45,44))*.973+(45,44),'#fffce9',.66)
    for i in range(72):
        t = i/71
        v = p[round(96*t)]
        q = v+[u(-1.3,1.3),-u(2.2,4.6)]
        d.line([v,q],dark,1.02)
        d.oval(*q,.51,dark)
        d.line([v,q],light,.54)
    d.scatter(1260,dark,(14,18,75,67),(.06,.32),(.11,.47))
    d.arc([(4,68),(29,70),(47,71),(65,70),(88,68)],dark,.68)
    d.arc([(4,69),(29,71),(47,72),(65,71),(88,69)],'#efb08c',.84)
    return d


def gill():
    d = section()
    nucleus(d,44,62,10.6,6)
    # A single cross section through each vacuole. White space separates
    # the vacuolar membrane from the small bacterial profile.
    profiles = []
    for row in range(4):
        for i in range(7):
            a = 20.8+i*8.15+3.4*(row%2)+u(-.53,.53)
            b = 23.8+row*7.53+u(-.48,.48)
            if row==3 and i==5:
                a,b = 65,46.4
            if row==1 and i==5:
                a -= .51
            if a>69.8 or (a>65 and 26<b<36):
                continue
            profiles.append((a,b))
    # Follow the curve of the basal nucleus with the last profiles.
    profiles.extend([(21.1,53.8),(29.2,54.1),(36.7,53.4),(51,53.1),
                     (59.3,53.5),(66.9,54.2),(24,61.5),(58.4,61.5),(65.9,61.9)])
    for a,b in profiles:
        d.oval(a,b,3.66,'#fff6d5',3.61,edge='#a76746',width=.4)
        d.oval(a,b,BACTERIUM/2,'#cc9423',edge='#613c14',width=.57)
        d.oval(a-.26,b-.37,1.73,'#f8cc4a')
        d.oval(a-.79,b-.99,.73,'#fffccc')
        for k in range(4):
            d.oval(a+u(-1,1),b+u(-1,1),u(.12,.36),'#98641a')
    return d


def bacteriocyte():
    d = Drawing(90,ground='#f9ebd4')
    d.scatter(1100,'#956f52')
    for path in [[(3,24),(12,26),(17,26)],[(70,21),(76,17),(86,12)],
                 [(11,63),(20,63),(22,74)],[(65,70),(79,69),(87,75)]]:
        d.arc(path,'#a16e51',.72)
    p = curve([(7,39),(18,18),(43,7),(61,11),(77,24),(81,46),
               (74,61),(56,78),(42,80),(18,68),(8,56)],True)
    d.shade(p,'#774234',1.8,.56,(0,1))
    d.poly(p,'#f8ddbc',edge='#80553d',width=.88)
    d.line((p-(45,45))*.968+(45,45),'#fffce2',.85)
    d.scatter(1080,'#955b37',(12,12,78,78),(.06,.36),(.12,.53))
    nucleus(d,43,42,12,11.5)
    # A few long, winding tubes. Each is one continuous line.
    paths = [
        [(14,43),(16,30),(25,20),(22,31),(28,29),(31,17),(44,12),(55,15),
         (43,18),(36,24),(50,22),(59,24),(61,17),(68,23),(59,31),
         (51,27),(35,27),(27,37),(24,49),(18,47),(21,38),(16,37)],
        [(12,49),(16,57),(24,54),(27,40),(31,50),(35,55),(28,58),
         (24,63),(36,68),(43,65),(37,60),(47,57),(55,51),(58,41),
         (54,34),(63,36),(65,31),(72,28)],
        [(74,37),(69,42),(74,48),(73,54),(66,50),(63,40),(60,53),
         (51,61),(48,69),(37,72),(50,74),(57,70),(55,64),(62,57),
         (68,61),(62,65)]]
    for path in paths:
        t = curve(path,n=15)
        for width,c,offset in [(4.25,'#61334f',0),(3.1,fs.PURPLE,0),
                               (1.42,'#e79fb2',-.39),(.5,'#fff3dc',-.73)]:
            p = t+offset
            d.line(p,c,width)
            for q in (p[0],p[-1]):
                d.oval(*q,width/2,c)
        for q in t[::4]:
            d.oval(*q,u(.13,.41),'#682555',a=.7)
    return d


def thallus():
    d = Drawing(90,ground='#eef3eb')
    d.scatter(270,'#8eae99')
    # A maturing inferior cephalodium surrounded by hyphae below the
    # algal layer. At the summit of the swelling that layer is interrupted.
    def top(x):
        return 21-9*np.exp(-((x-40)/16)**2)+1.2*np.sin(x/11)
    def bottom(x):
        return 64+13*np.exp(-((x-41)/22)**2)+1.7*np.sin(x/9)
    xx = np.linspace(-3,93,136)
    d.poly(np.vstack([np.c_[xx,top(xx)],np.c_[xx,bottom(xx)][::-1]]),'#efe1be')
    for i in range(129):
        a = u(-4,88)
        b = u(33,59)
        p = [(a,b),(a+4,b+u(-9,9)),(a+11,b+u(-8,8)),(a+16,b+u(-10,6))]
        d.arc(p,'#805f3d',1.49,.72)
        d.arc(p,'#fff7dd',.84)
    ceph = curve([(21,54),(26,35),(35,21),(47,20),(58,27),(62,43),
                  (59,61),(48,68),(32,64)],True)
    d.poly(ceph,'#b7bda0',edge='#856538',width=1)
    d.line((ceph-(43,44))*.94+(43,44),'#fff8e0',.87)
    for _ in range(40):
        a,b = u(31,53),u(30,57)
        d.arc([(a-6,b),(a,b+u(-5,5)),(a+6,b+1)],'#f1dcb7',1.23)
    for a,b in [(37,31),(47,28),(52,38),(43,42),(31,45),(34,56),(45,60),(54,51)]:
        t = np.arange(10)*.67
        coords = np.c_[a+4.2*np.cos(t),b+4.2*np.sin(t)]+u(-.51,.51,(10,2))
        for x,y in np.vstack((coords, [[a-1,b],[a+1,b+1.6],[a,b-2]])):
            d.oval(x,y,1.73,'#218789',edge='#102f39',width=.5)
            d.oval(x-.4,y-.6,.75,'#80c8b3')
    for a in [1,9,17,25,57,65,73,81,89,5,14,22,63,71,79,87]:
        b = top(a)+(11 if a%8==1 else 18)+u(-.39,.39)
        if a==57:
            a,b = 58.6,26.8
        if a==25:
            a -= .8
        d.oval(a,b,4.08,'#d7e89d',edge='#3e612c',width=.64)
        d.oval(a+.18,b+.21,3.27,fs.GREEN)
        d.oval(a-.58,b-.69,1.75,'#bdd97e')
        d.oval(a-1.6,b-1.85,.85,PAPER)
    for edge,sgn in [(top,1),(bottom,-1)]:
        for i in range(2):
            for a in np.arange(-3,94,4.3):
                x = a+i*2+u(-.55,.55)
                y = edge(x)+sgn*(1.1+i*3)
                d.oval(x,y,2.92,mix('#b59660','#fff3c9',u(.27,.97)),2.29,
                       edge='#735433',width=.46)
        d.line(np.c_[xx,edge(xx)-sgn*.96],'#5e422c',1)
        d.line(np.c_[xx,edge(xx)-sgn*1.72],'#fff4bf',.48)
    return d


def gland():
    d = section(True)
    nucleus(d,36,31,9.3,8.7,.135)
    for a,b,r in [(24,34,2),(42,44,2.8),(65,33,1.9),(32,62,2.8),(58,61,2.7),
                  (47,23,2.5),(70,43,1.7),(27,22,2.34),(22,50,1.9)]:
        d.oval(a,b,r,'#fff2ce',edge='#b58550',width=.43)
        d.oval(a-.44,b-.44,r*.41,PAPER)
    # Parallel lamellae inside round plastid profiles.
    for a,b,angle in [(21,26,-32),(22,42,24),(23,59,-18),(35,49,-35),
                      (50,31,16),(50,47,51),(41,61,10),(65,25,-25),
                      (61,39,-6),(65,54,-38),(54,60,39)]:
        d.oval(a,b,PLASTID/2,'#bad572',edge='#19502e',width=.72)
        d.oval(a,b,5.12,'#6b9b42',edge='#397136',width=.34)
        t = np.deg2rad(angle)
        mat = np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])
        for z in np.arange(-3.6,4,1.53):
            w = np.sqrt(19-z*z)
            p = curve([(-w,z),(0,z+.73),(w,z)])@mat+(a,b)
            d.line(p,'#22542d',.94)
            d.line(p+(.12,-.33),'#d0e37e',.44)
        d.arc([(a-5,b-.3),(a-4,b-3),(a-1,b-4.9)],'#ffffbe',.67,.9)
    return d


def portrait(scene,section,spot):
    d,span = scene()
    # Reserve a dark, quiet foreground for the scale and let the sky,
    # foliage or water dissolve behind the lens.
    end = 67 if scene is vent else 48
    t = np.clip((d.y-69)/8,0,1)*np.clip((end+16-d.x)/16,0,1)
    d.paint(np.asarray(d.im)*(1-t[...,None])+t[...,None]*np.array([6,18,18]))
    d.paint(255-(255-np.asarray(d.im))*np.clip((201-d.x[...,None])/47,0,1))
    row = Drawing(238,ground='#ffffff')
    row.im.paste(d.finish(),(0,0))
    a,b = spot
    for col,w in [(DARK,2.1),('#ffffff',1.04)]:
        row.line([(a+4.4,b),(CX,45)],col,w)
    row.oval(a,b,5.6,DARK,a=0,edge=DARK,width=2.2)
    row.oval(a,b,5.05,DARK,a=0,edge=PAPER,width=1.07)
    row.oval(CX,45,R+2.3,'#ffffff')
    row.oval(CX,45,R+.66,DARK)
    field = section().finish(2.4)
    mask = Image.new('L',field.size)
    ImageDraw.Draw(mask).ellipse(((45-R)*S,(45-R)*S,(45+R)*S,(45+R)*S),255)
    row.im.paste(field,((CX-45)*S,0),mask)
    return row.im, span


def bar(ax,y0,row,span,window=False):
    width = float(row['bar'])*span/float(row['value'])
    color = fs.INK if window else 'white'
    y = y0-(77.4 if window else 82)
    x = CX-width/2-9 if window else 7
    ax.plot([x,x+width],[y,y],color=color,lw=1.42,solid_capstyle='butt')
    for t in (x,x+width):
        ax.plot([t,t],[y-1.6,y+1.6],color=color,lw=.93)
    fs.label(ax,x+width+3.1,y,f"{row['bar']} {row['unit']}",8.2 if window else 8.8,
             color,weight='bold')


def key(ax,y0,pos,words,color):
    """Align the label to its pointer. Only the focal detail gets a dot."""
    a,b,y = pos
    xx = [CX-45+a,237,242]
    yy = [y0-b,y0-y,y0-y]
    for c,lw,ms in [('white',1.89,3.59),(fs.INK,.75,2.17)]:
        ax.plot(xx,yy,color=c,lw=lw,solid_capstyle='round',zorder=8)
        ax.plot(xx[0],yy[0],'o',ms=ms,mec='none',mfc=c,zorder=9)
    title,description = words
    fs.label(ax,245,y0-y,title,9.1 if len(title)>22 else 9.55,color,
             weight='bold',style='italic' if title in ('Ruthia','Carsonella') else 'normal')
    if description:
        fs.label(ax,245,y0-y-6.7,description,9.25,linespacing=1.1,va='top')


EN = [
    ('Vent clam',('Gill filament cell',''),('Ruthia','uses energy from sulfide\nto make food')),
    ('Psyllid',('Bacteriome cell\nin the abdomen',''),('Carsonella','helps make amino acids')),
    ('Three-way lichen',('Green alga','feeds the fungus'),('Cyanobacteria','fix nitrogen')),
    ('Sea slug',('Digestive gland cell',''),('Algal chloroplasts','still photosynthesize'))]

RU = [
    ('Моллюск у источника',('Клетка жаберной нити',''),('Ruthia','окисляет сероводород\nи кормит моллюска')),
    ('Листоблошка',('Клетка бактериома\nв брюшке',''),('Carsonella','помогает синтезировать\nаминокислоты')),
    ('Лишайник',('Зелёная водоросль','питает гриб'),('Цианобактерии','связывают азот')),
    ('Морской слизень',('Клетка пищеварительной\nжелезы',''),
     ('Хлоропласты водоросли','продолжают фотосинтез'))]


def draw(views,data,lang):
    fig,ax = fs.canvas(HEIGHT)
    anchors = [((70,31,32),(65,46.4,54)),((75,32,32),(66,50,56)),
               ((73,32,31),(54,51,62)),((70,35,32),(65,54,56))]
    tones = [('#864035','#844815'),('#77442b','#812b58'),
             ('#355d2d','#0b6266'),('#884321','#22592e')]
    for i,(name,loc,activity) in enumerate(EN if lang=='en' else RU):
        y0 = HEIGHT-i*(H+GAP)
        im,span = views[i]
        ax.imshow(im,extent=(0,238,y0-H,y0),aspect='auto',interpolation='lanczos')
        bar(ax,y0,data[('clam','psyllid','lichen','slug')[i]],span)
        if i==0:
            bar(ax,y0,data['bacterium'],BACTERIUM,True)
        if i==3:
            bar(ax,y0,data['plastid'],PLASTID,True)
        fs.label(ax,245,y0-13,name,10.8,weight='bold')
        key(ax,y0,anchors[i][0],loc,tones[i][0])
        key(ax,y0,anchors[i][1],activity,tones[i][1])
    fs.save(fig,'ch7_partners',lang)
    out = fs.BOOK[lang]/'ch7_partners.png'
    Image.open(out).convert('RGB').save(out,optimize=True,dpi=(fs.DPI,fs.DPI))


if __name__ == '__main__':
    source = Path(__file__).with_name('data')/'ch7_partners.csv'
    with source.open(encoding='utf-8') as f:
        data = {r['view']:r for r in csv.DictReader(s for s in f if not s.startswith('#'))}
    views = [portrait(vent,gill,(113,47)),portrait(psyllid,bacteriocyte,(95,40)),
             portrait(lichen,thallus,(111,50)),portrait(slug,gland,(106,50))]
    for lang in ('en','ru'):
        draw(views,data,lang)
