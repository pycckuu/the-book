"""Chapter 3: one RNA unit and two paired strands. Symbols, with an illustrative sequence.
The lower chain runs antiparallel. No activation chemistry or terminal groups implied.
Source: Alberts et al. Molecular Biology of the Cell, ch. 6, https://www.ncbi.nlm.nih.gov/books/NBK26887/
"""
from ch3_plate import *
# The same four tints as fig_ch3_rna_world.py. Here the letters also identify them.
BASE=dict(A="#E0A458",U="#C97B84",G="#8C93C4",C="#5FA08F")
P="#E9B153"

def phosphate(ax,x,y,r):
    dot(ax,x,y,r,mix(P,amount=.1),GOLD,.8,8)
    dot(ax,x-r*.28,y+r*.3,r*.38,mix(P,amount=.64),z=9)

def unit(ax,x,y,b,s=1,d=-1):
    theta=np.arange(5)*np.pi*.4+np.pi/2
    pts=np.c_[np.cos(theta),np.sin(theta)*d]*s*9+(x,y)
    line(ax,[(x,y),(x,y+d*21*s)],TEAL,1.8*s)
    shape(ax,pts,mix(SEA,amount=.28),TEAL,.9,7)
    line(ax,[(x-5*s,y-d*4.8*s),(x+3.8*s,y-d*4.8*s)],"#EBFAF7",s,z=9)
    # Tabs are symbols, not chemical ring structures.
    v=y+d*24*s
    w=10*s
    ax.add_patch(FancyBboxPatch((x-w,v-8*s),w*2,16*s,boxstyle=f"round,pad=0,rounding_size={s*4}",
        facecolor=mix(BASE[b],amount=.68),edgecolor=mix(BASE[b],"#000000",.34),lw=.8,zorder=8))
    center(ax,x,v,b,10*s,INK,True)

def draw(ru):
    fig,ax=fs.canvas(172)
    # One unit enlarged. Its left-hand phosphate sits between two sugars in the strand.
    wash(ax,0,0,112,172,["#FFF","#EFF6F5","#FFF"])
    center(ax,56,162,"Один нуклеотид" if ru else "One nucleotide",HEAD,INK,True)
    center(ax,235,162,"Две цепочки РНК" if ru else "Two RNA strands",HEAD,INK,True)
    line(ax,[(22,107),(76,107)],TEAL,3.2)
    unit(ax,76,107,"A",1.65)
    phosphate(ax,22,107,9)
    for x,t in [(23,"фосфат" if ru else "phosphate"),(76,"рибоза" if ru else "ribose")]:
        center(ax,x,140,t,8,INK,True)
        line(ax,[(x,133),(x,124)],SOFT)
    line(ax,[(76,50),(76,41),(57,41),(57,35)])
    center(ax,56,22,"аденин\n(основание)" if ru else "adenine\n(a base)",BODY,INK,True)
    # Display a bridge linking two adjacent sugars, and the opposing strand.
    center(ax,236,141,"Фосфат соединяет два сахара" if ru else "Phosphate joins two sugars",BODY,TEAL,True)
    xs=[158,210,262,314]
    for d,y,seq in [(-1,116,"ACUG"),(1,38,"UGAC")]:
        line(ax,[(127,y),(345,y)],TEAL,2.4)
        for x,b in zip(xs,seq):
            unit(ax,x,y,b,d=d)
            phosphate(ax,x+d*26,y,5.5)
    line(ax,[(210,127),(210,132),(262,132),(262,127)],TEAL)
    line(ax,[(236,132),(236,124)],TEAL)
    for x in xs:
        line(ax,[(x,74),(x,80)],SOFT,.9,style=(0,(1,1)))
    center(ax,236,12,"A образует пару с U, C с G" if ru else "A pairs with U, C with G",HEAD,INK,True)
    return fig

if __name__=="__main__":
    render("ch3_rna_links", draw)
