"""Chapter 3: orthographic projections of the same PDB model at two scales.
C-alpha traces are smoothed. The white rim lifts metal centres through the
foreground. Arrows below are a functional interpretation, not atom trajectories.
"""
from ch3_plate import *
from scipy.interpolate import CubicSpline
from matplotlib.collections import LineCollection

colors={"FE":fs.FILL["fe"],"S":fs.FILL["so4"],"NI":TEAL}
rows=table("ch3_hydrogenase_1frv")
assert [r['atom'] for r in rows[-2:]]==['NI','FE']
xyz=np.array([[float(r[j]) for j in "xyz"] for r in rows])
assert all(r["atom"]=="CA" for r in rows[:-25])
metals=xyz[-25:]
els=np.array([r['atom'].rstrip('1234') for r in rows[-25:]])
groups=[np.arange(i,j) for i,j in [(23,25),(15,23),(8,15),(0,8)]]
origin=metals[groups[0]].mean(axis=0)
def norm(v): return v/np.linalg.norm(v)
ex=norm(metals[groups[-1]].mean(axis=0)-origin)
ez=norm(np.cross(ex,metals[groups[1]].mean(axis=0)-origin))
ey=np.cross(ez,ex)
a,b=-.10,.08
n=ez*np.cos(a)-ey*np.sin(a)
proj=(xyz-origin)@np.column_stack([ex*np.cos(b)+n*np.sin(b),ey*np.cos(a)+ez*np.sin(a),n*np.cos(b)-ex*np.sin(b)])
def atom(ax,x,y,el,r,z):
    co=colors[el]
    dot(ax,x,y,r,co,mix(co,"black",.51),.52,z)
    dot(ax,x-.14*r,y+.14*r,.74*r,mix(co,amount=.18),z=z+.02)
    dot(ax,x-.28*r,y+.32*r,.32*r,mix(co,amount=.72),z=z+.03)

    if el=="NI": dot(ax,x,y,r*.44,"white",z=z+.06)

def trace(ax,coords):
    # Interpolate only contiguous stretches of each subunit. Depth-sort small segments.
    seg=[]
    for ch,col in [("A",WATER),("B","#A87D59")]:
        p=coords[[i for i,r in enumerate(rows) if r["chain"]==ch and r["atom"]=="CA"]]
        for v in np.split(p,np.flatnonzero(np.linalg.norm(np.diff(p,axis=0),axis=1)>4.4*2.15)+1):
            if len(v)<2:continue
            u=CubicSpline(np.arange(len(v)),v)(np.linspace(0,len(v)-1,(len(v)-1)*6+1))
            for i,j in zip(u[:-1],u[1:]):
                seg.append((i[2],np.stack([i[:2],j[:2]]),col))
    seg.sort(key=lambda t:t[0])
    for k in range(24):
        part=seg[k*len(seg)//24:(k+1)*len(seg)//24]
        ps=np.array([s[1] for s in part])
        for offset,w,bright in [(0,2.7,.67),(.19,1.9,.76),(.65,.53,.98)]:
            cols=[mix(s[2],amount=bright-k*.013) for s in part]
            ax.add_collection(LineCollection(ps+[0,offset],colors=cols,linewidths=w,capstyle='round',zorder=3+k*.1+offset*.05))

def centers(ax,pts,small=False):
    for g in groups:
        for i in g:
            x,y,z=pts[i]
            if small: dot(ax,x,y,2.6,"white",z=8)
            for j in g[g<i]:
                if {els[i],els[j]}=={"FE","S"} and np.linalg.norm(metals[i]-metals[j])<2.6:
                    line(ax,pts[[i,j],:2],SOFT,1.1 if small else 2.8,z=9)
    for k,i in enumerate(pts[:,2].argsort()):
        atom(ax,*pts[i,:2],els[i],1.7 if small else (5.8 if els[i]=="NI" else 4.4),10+.13*k)

def draw(ru):
    fig,ax=fs.canvas(280)
    p=proj*2.15+[79,205,0]
    trace(ax,p)
    centers(ax,p[-25:],True)
    # Outline of the detail, no solid lines through the protein.
    ax.add_patch(FancyBboxPatch((69,195),86,40,boxstyle="round,pad=0,rounding_size=8",ec=INK,facecolor="none",lw=.8,ls=(0,(3,2)),zorder=14))
    for x,end in [(69,11),(155,338)]:
        line(ax,[(x,195),(end,124)],SOFT,.65,style=(0,(2,2)),z=6)
    center(ax,261,258,"Гидрогеназа бактерии" if ru else "Hydrogenase from",HEAD,INK,True)
    center(ax,261,246,"Desulfovibrio gigas",10,INK,style="italic")
    for j,(el,t) in enumerate(zip(("NI","FE","S"),["никель","железо","сера"] if ru else ["nickel","iron","sulfur"])):
        x=202+j*45
        atom(ax,x,223,el,4,10)
        label(ax,x+8,223,t,BODY)
    center(ax,267,191,"Внизу те же атомы\nв том же ракурсе,\nбез белковых цепей" if ru else "The same atoms below,\nseen from the same angle,\nwithout the protein chains",BODY,SOFT)
    q=proj[-25:]*9.15+[26,33,0]
    centers(ax,q)
    mids=np.array([q[g,:2].mean(0) for g in groups])
    for j,(v,w) in enumerate(zip(mids,mids[1:])):
        d=norm(w-v)
        arrow(ax,v+d*(20 if j==0 else 24),w-d*23,INK,width=1.15,head=5)
    label(ax,3,77,"Здесь реагирует\nводород" if ru else "Hydrogen\nreacts here",HEAD,TEAL,weight="bold")
    line(ax,[(25,63),(25,52)],TEAL)
    center(ax,205,109,"Путь электронов" if ru else "Electron transfer",HEAD,INK,True)
    center(ax,32,7,"Активный центр" if ru else "Active site",BODY,INK,True)
    center(ax,191,7,"Три железосерные группы" if ru else "Three iron–sulfur groups",HEAD,INK,True)
    return fig
if __name__=="__main__":
    render("ch3_hydrogenase", draw)
