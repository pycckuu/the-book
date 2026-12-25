"""Chapter 3: three proposed settings, original diagrams from the experiments in the notes.
Ice: doi:10.1038/nchem.1781. Vent: doi:10.1073/pnas.2002659117.
Pond: doi:10.1007/s11084-007-9113-2. Symbols and dimensions are qualitative.
"""
from ch3_plate import *

def ice(ax):
    wash(ax,0,158,112,242,["#225271","#5087A4","#D8EDF8"])
    # Faceted grains leave a continuous dark channel.
    for p in [[(0,242),(31,242),(43,223),(33,203),(0,195)],
              [(39,242),(98,242),(94,223),(75,211),(52,221)],
              [(112,242),(112,189),(93,178),(80,204),(100,220),(105,242)],
              [(0,189),(32,197),(47,176),(36,158),(0,158)],
              [(48,158),(55,171),(84,174),(91,158)],
              [(112,182),(112,158),(96,158),(94,172)]]:
        p=np.array(p)
        shape(ax,p,"#D1E6F3","#F7FEFF",.85)
        c=p.mean(axis=0)
        for i in range(len(p)):
            shape(ax,[p[i-1],p[i],c+.76*(p[i]-c),c+.76*(p[i-1]-c)],
                  ["#E3F3FC","#B3D0E3","#F4FBFF","#C3DAE6","#A8CCDF"][i%5],z=6)
    for x,y in [(38,201),(43,203),(47,212),(53,206),(52,197),(54,184),(61,178),(64,206),
                (73,194),(79,182),(89,176),(29,199),(45,190),(15,195),(38,231),(100,228)]:
        dot(ax,x,y,1.35,"#FAD488",z=8)
    pts=[(55,191),(61,192),(63,198),(59,201),(58,197),(66,192),(72,185),(68,181),(63,186),(61,183),(58,180)]
    curve(ax,pts,BLUE,3.8,8)
    curve(ax,pts,"#A5E1DA",2.0,9)

def vents(ax):
    wash(ax,119,158,231,242,["#32667C","#A6D0DF","#E4F2F9"])
    for x,y,s in [(150,192,1),(203,198,.8),(175,219,1.2)]:
        for i in range(3):
            u=np.linspace(0,242-y,45)
            curve(ax,list(zip(x+1.5*(i-1)+np.sin(u/5+i)*u*.13,y+u)),"white",1.3,1,alpha=.55)
        # Pale carbonate chimneys with interior conduits and terraces.
        p=np.array([(-24,-62),(-16,-28),(-10,-24),(-9,-12),(-6,-8),(-5,0),
                    (4,0),(7,-9),(6,-13),(10,-17),(12,-23),(18,-28),(26,-62)])
        def rock(pts,color,z):
            a=np.array(pts)*s+[x,y]
            a[:,1]=np.maximum(a[:,1],158)
            shape(ax,a,color,z=z)
        rock(p,"#E2C49F",4)
        rock([(-20,-60),(-7,-24),(-6,-14),(-3,-8),(-2,0),(3,0),(5,-18),(9,-28),(14,-60)],"#926F58",5)
        rock([(4,0),(7,-9),(6,-13),(10,-17),(12,-23),(18,-28),(26,-62),(18,-62),(7,-22),(4,-11)],"#B69279",6)
        for d in [6,14,21,30]:
            if y-d*s>159:
                w=s*(5+d*.25)
                for k in (-1,1):
                    line(ax,[(x+k*4,y-d*s),(x+k*w,y-d*s+1.5)],"#FBE7C9",1.25,z=7)
        u=np.linspace(161,y,60)
        line(ax,np.c_[x+np.sin((y-u)*.3),u],"#C7EBEE",2.35,z=7)
    for x,y in [(137,197),(156,211),(194,217),(214,203),(183,231),(163,224),(188,206),(161,188)]:
        dot(ax,x,y,1.45,"#EBFCFE",BLUE,.4)
        dot(ax,x+2,y+1,1.45,"#EBFCFE",BLUE,.4)
    shape(ax,[(119,158),(119,166),(141,171),(159,164),(182,166),(196,169),(214,165),(231,171),(231,158)],"#8B6B55",z=8)
    shape(ax,[(119,158),(119,162),(145,166),(164,158),(180,158),(208,164),(231,162),(231,158)],"#BC9471",z=9)

def pond(ax):
    wash(ax,238,158,350,242,["#F2C9A1","#FFFBEC","#F8E3B2"])
    dot(ax,321,223,10,"#F5BB43",z=2)
    for pts,col in [([(238,158),(238,198),(253,205),(266,201),(288,216),(301,202),(320,198),(339,207),(350,202),(350,158)],"#CB9B7A"),
                    ([(238,158),(238,193),(252,199),(282,190),(318,194),(350,191),(350,158)],"#E9BD89"),
                    ([(238,158),(238,188),(262,183),(309,185),(350,188),(350,158)],"#B6734C")]:
        shape(ax,pts,col,z=4)
    shape(ax,[(238,188),(350,188),(322,179),(292,172),(269,175)],"#6DA0B7",z=5)
    line(ax,[(238,188),(350,188)],"#F6FDFD",.9,z=6)
    for x,y,w in [(293,183,12),(280,185,10),(302,180,9),(278,179,8)]:
        line(ax,[(x-w/2,y),(x+w/2,y)],"#D6EFF4",.7,z=6)
    for pts in [[(247,158),(255,167),(250,174),(238,174)],[(255,167),(269,168),(276,158)],
                [(269,168),(274,172)],[(296,158),(308,165),(313,173)],[(308,165),(327,163),(331,158)],
                [(327,163),(338,173),(333,179)],[(338,173),(350,170)]]:
        line(ax,pts,"#764731",.7,z=7)
    for x in [270,289,308]:
        route(ax,[(x,191),(x+1,195),(x-1,199),(x+1,207)],BLUE,width=.85,head=4.3)
    for p in [(249,222),(258,232),(268,227)]:
        drop(ax,*p,.85)

def assays(ax):
    # Primer extension on a template
    def strand(x0,x1,y,col):
        u=np.linspace(x0,x1,40)
        line(ax,np.c_[u,y+1.8*np.sin(u*.12)],col,2.4)
    strand(23,89,85,TEAL)
    strand(23,43,98,SOFT)
    strand(43,70,98,SEA)
    for x in np.arange(25,89,6):
        y=85+1.8*np.sin(x*.12)
        line(ax,[(x,y+1),(x,y+5)],"#AF6872",2)
        if x<70: line(ax,[(x,y+8),(x,y+12)],GOLD,2)
    arrow(ax,(75,99),(89,99),TEAL,width=1,head=4)
    # Y channel with precipitate separating two inlet solutions
    for side,col in [(1,WATER),(-1,"#B77A45")]:
        curve(ax,[(139,92+side*11),(151,92+side*11),(166,92+side*3),(208,92+side*3)],mix(col,amount=.49),5.4)
        arrow(ax,(137,92+side*11),(150,92+side*11),INK,width=.75,head=3.5)
    for x in np.arange(165,195,2):
        dot(ax,x,92+np.sin(x*2)*.55,1.1,RUST)
    for x in [178,186,197,203]:
        dot(ax,x,96,1.35,INK)
    # RNA-like products inside a lipid membrane
    for x,y,r in [(289,93,15),(314,87,7),(270,100,4)]:
        dot(ax,x,y,r,"#FCF3E2",GOLD,.55)
        dot(ax,x,y,r-2,"#EFF8FA",GOLD,.55,9)
        for a in np.linspace(0,2*np.pi,int(r*2.7),endpoint=False):
            dot(ax,x+(r-1)*np.cos(a),y+(r-1)*np.sin(a),.75,"#DFAC53",z=10)
    curve(ax,[(282,94),(285,100),(292,98),(290,94),(284,88),(290,85),(296,90)],TEAL,1.65,11)

def draw(ru):
    fig,ax=fs.canvas(267)
    ice(ax);vents(ax);pond(ax);assays(ax)
    names=["1   Лёд","2   Щелочной источник","3   Мелкий водоём"] if ru else ["1   Ice","2   Alkaline vent","3   Shallow pool"]
    give=["Между кристаллами\nостаётся рассол","Два потока воды\nразной кислотности","Вода то испаряется,\nто прибывает"] if ru else ["Brine collects\nbetween ice crystals","Two streams differ\nin acidity","Water evaporates\nand returns"]
    lab=["Рибозим удлинил\nцепочку РНК","Из углекислого газа\nполучился формиат","В пузырьки попали\nцепочки, похожие на РНК"] if ru else ["A ribozyme extended\nan RNA strand","Carbon dioxide\nyielded formate","Lipid bubbles enclosed\nRNA-like chains"]
    ask=["Откуда взялся бы\nсам рибозим?","Как от формиата\nдойти до нуклеотида?","Откуда взялись бы\nготовые нуклеотиды?"] if ru else ["What would supply\nthe ribozyme?","How could formate lead\nto a nucleotide?","Where would the\nnucleotides come from?"]
    for k,c in enumerate([56,175,294]):
        center(ax,c,256,names[k],HEAD,INK,True)
        center(ax,c,142,give[k],BODY,INK)
        center(ax,c,61,lab[k],BODY,INK,True)
        center(ax,c,22,ask[k],BODY,BLUE)
        line(ax,[(c-48,43),(c+48,43)],HAIR,.6)
    for x1,x2 in [(1,130),(220,349)]: line(ax,[(x1,120),(x2,120)],HAIR)
    center(ax,175,120,"В лаборатории" if ru else "In the laboratory",HEAD,RUST,True)
    return fig

if __name__=="__main__":
    render("ch3_three_settings", draw)
