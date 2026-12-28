"""Chapter 3: the inferred age of LUCA beside the dated minerals and rocks of Chapter 2.
LUCA: Moody et al. 2024, doi:10.1038/s41559-024-02461-1, abstract. Zircons: data/ch2_zircon_oxygen.csv.
Isua: Rosing 1999, doi:10.1126/science.283.5402.674. Reef: Allwood et al. 2006, doi:10.1038/nature04764."""
from ch3_plate import *
from fig_ch2_timeline import x,folded_rock,reef
AGES={"old":(4.404,4.404),"water":(4.299,4.299),"isua":(3.8,3.7),"reef":(3.43,3.43),"luca":(4.33,4.09)}

def draw(ru):
    fig,ax=fs.canvas(197)
    data=AGES
    y=93
    line(ax,[(x(4.55),y),(x(3.4),y)],INK,1)
    for n in range(34,46):
        u=x(n/10)
        line(ax,[(u,y-2),(u,y-6)],SOFT)
        center(ax,u,y-13,f"{n/10:.1f}",BODY,SOFT)
    label(ax,344,63,"млрд лет назад" if ru else "billion years ago",BODY,SOFT,ha="right")
    for k,c,h in [('old',24,164),('water',98,128),('isua',211,159),('reef',309,139)]:
        u,v=map(x,data[k])
        a=(u+v)/2
        if v>u:
            line(ax,[(u,y),(v,y)],BLUE,4)
        line(ax,[(a,y+2),(a,105),(c,120 if k=="isua" else 115),(c,120 if k=="isua" else h)],SOFT,.65,z=2)
        for t in {u,v}:dot(ax,t,y,2.7,BLUE,"white",.6)
        if k=="old":
            crystal(ax,c,h,11,-.26)
            label(ax,42,170,"Циркон" if ru else "Zircon",HEAD,INK,weight="bold")
            label(ax,42,158,"4.404",BODY,SOFT)
        if k=="water":
            crystal(ax,c,h,9,.34)
            drop(ax,c+8,h+5,1.96)
            label(ax,116,132,"След воды" if ru else "Trace of water",BODY,BLUE,weight="bold")
            label(ax,116,121,"≈ 4.3",BODY,BLUE)
        if k=="isua":
            line(ax,[(c,139),(c,151)],SOFT,.65,z=2)
            folded_rock(ax,c,h)
            center(ax,c,188,"Исуа, породы с графитом" if ru else "Isua, rocks with graphite",HEAD,INK,True)
            center(ax,c,130,"3.8-3.7" if ru else "3.8–3.7",BODY,SOFT)
        if k=="reef":
            reef(ax,c,h)
            center(ax,c,180,"Стрелли-Пул" if ru else "Strelley Pool",HEAD,INK,True)
            center(ax,c,168,"Риф, 3.43" if ru else "Reef, 3.43",BODY,SOFT)
    l,r=map(x,data["luca"])
    for u in (l,r):
        line(ax,[(u,y-20),(u,42)],RUST,.6,style=(0,(1,2)))
        line(ax,[(u,42),(u,32)],RUST,1.2)
    line(ax,[(l,37),(r,37)],RUST,2.2,style=(0,(2.3,1.6)))
    center(ax,(l+r)/2,52,"LUCA",10,RUST,True)
    center(ax,(l+r)/2,23,"4.33-4.09" if ru else "4.33–4.09",HEAD,RUST,True)
    label(ax,170,34,"Возраст общего предка по различиям\nв генах современных организмов\nи геологическим датировкам" if ru else "Age of the common ancestor inferred\nfrom differences in living organisms’ genes\nand dates from the geological record",BODY,INK)
    return fig
if __name__=="__main__":
    render("ch3_luca", draw)
