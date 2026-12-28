"""Chapter 3: a thought experiment. Follow sulfur in three versions of the same vessel.
H2 and light are external drivers in the open pair. Half-reactions, detailed
stoichiometry, water and carbon are omitted. See Holkenbrink et al. 2011,
doi:10.1099/mic.0.044669-0 and Jorgensen 1982, doi:10.1038/296643a0.
"""
from ch3_plate import *
SULF=SULFUR
DARK=fs.TEXT['h2s']
def ion(ax,x,y,sulfate):
    if sulfate:
        shape(ax,[(x,y+3.4),(x+3.4,y),(x,y-3.4),(x-3.4,y)],SULF,GOLD,.65,13)
    else:
        dot(ax,x,y,2.7,"#FCFDF6",DARK,1.35,13)

def bug(ax,c,y,light=False):
    col=fs.GREEN if light else WATER
    ang=.13 if light else -.11
    fs.cell(ax,fs.rod(c,y,24,11,ang,curve=.12),col)
    for dx,dy in [(-7,1),(-4,-2),(5,2),(7,-1),(3,-1),(-2,2)]:
        dot(ax,c+dx,y+dy+ang*dx,.83,mix(col,"black",.13),z=9)
    curve(ax,[(c-4,y),(c-2,y-2),(c+1,y+1),(c+2,y+2),(c+4,y-.3)],"white",.85,z=9)
def jar(ax,c,k,ru):
    outline=np.array([(-22,170),(-22,157),(-36,146),(-39,139),(-39,58),(-35,52),(-31,51),(31,51),(35,52),(39,58),(39,139),(36,146),(22,157),(22,170)])+[c,0]
    shape(ax,outline,"#F5F9FA",z=1)
    wash(ax,c-39,58,c+39,139,["#DCECF0","#F0F7FA"],2)
    shape(ax,[(c-39,59),(c-35,52),(c-31,51),(c+31,51),(c+35,52),(c+39,59)],"#DCECF0",z=2)
    line(ax,[(c-39,139),(c+39,139)],"#92BCC9",.8)
    line(ax,outline,BLUE,1.05)
    line(ax,[(c-25,170),(c+25,170)],BLUE,1.1)
    for side in (-1,1):
        line(ax,[(c+side*35,65),(c+side*35,131)],"white",1.3,z=3)
    if k==0:
        shape(ax,[(c-19,164),(c+19,164),(c+22,178),(c-22,178)],"#B9885B","#704B2E",.8,5)
        for dx in [-16,2,12]:
            line(ax,[(c+dx,174),(c+dx+3,174)],"#8D5B3F",.85,z=6)
    if k==2:
        for i in [-1,0,1]:
            u=np.linspace(184,128,40)
            route(ax,list(zip(c+1.15*np.sin(u*.39)+i*7,u)),LIGHT,width=1,head=4.2)
        bug(ax,c,118,True)
        route(ax,[(c+14,75),(c+24,86),(c+24,108),(c+14,117)],DARK,width=1.1,head=5,z=10)
        route(ax,[(c-14,117),(c-24,108),(c-24,86),(c-14,75)],GOLD,width=1.1,head=5,z=10)
        ion(ax,c-25,97,True);ion(ax,c+25,97,False)
        center(ax,c,192,"свет" if ru else "light",BODY,GOLD,True)
    else:
        for dx,y in [(-20,122),(-12,115),(-24,109)]:ion(ax,c+dx,y,True)
        for dx,y in [(15,119),(24,112),(12,107)]:ion(ax,c+dx,y,False)
        route(ax,[(c-21,102),(c-22,88),(c-14,76)],GOLD,width=1.1,head=5,z=10)
        route(ax,[(c+14,76),(c+22,88),(c+21,100)],DARK,width=1.1,head=5,z=10)
    bug(ax,c,73)
    if k:
        # Flow through side ports. Icons are on the streams, never text.
        for dx,dy,side in [(-39,118.1,-1),(39,118.1,1),(-39,69,-1)]:
            x=c+dx
            for y in [dy-4,dy+4]:line(ax,[(x-11,y),(x+11,y)],BLUE,.6,z=8)
            line(ax,[(x-11,dy),(x+11,dy)],"#E1EFF4",7,z=7)
            arrow(ax,(x-13,dy),(x+13,dy),INK,width=.8,head=4,z=9)
            if dy>100:ion(ax,x-side*3,dy,side<0)
    else:
        for dx in [-28,-18]:hydrogen(ax,c+dx,66)
        arrow(ax,(c-13,66),(c-5,69),INK,width=.8,head=3.5)
    if k:hydrogen(ax,c-41,69)
def draw(ru):
    fig,ax=fs.canvas(229)
    names=["Закрытый сосуд","Проток","Проток и возврат серы"] if ru else ["Sealed vessel","Throughflow","Flow and recycling"]
    comments=["Запас сульфата\nограничен","Вода приносит сульфат\nи уносит сероводород","Вторая клетка возвращает\nчасть серы в виде сульфата"] if ru else ["A finite supply\nof sulfate","Water brings sulfate\nand removes sulfide","A second cell returns\nsome sulfur as sulfate"]
    for k,c in enumerate([56,175,294]):
        center(ax,c,219,names[k],HEAD,INK,True)
        jar(ax,c,k,ru)
        center(ax,c,35,comments[k],BODY)
    line(ax,[(7,19),(343,19)],HAIR)
    ion(ax,26,8,True);label(ax,34,8,"сульфат" if ru else "sulfate",BODY)
    ion(ax,129,8,False);label(ax,137,8,"сероводород" if ru else "sulfide",BODY)
    hydrogen(ax,252,8);label(ax,260,8,"водород" if ru else "hydrogen",BODY)
    return fig
if __name__=="__main__":
    render("ch3_recycling", draw)
