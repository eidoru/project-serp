"""India's line art for the Customized page (DESIGN.md → Motifs): the skyline tile and the hero's mandala ring, drawn as
SVG path data. Simplified drawings of the mock-ups' engraved monuments: India Gate, a fort, the Taj Mahal, office towers,
the Gateway of India, palms. skyline() is one seamless 1600x170 tile with its ground line at y=164; the x centres
(India Gate 150, Taj 800, Gateway 1240) are what build-page.py crops to. Written 2026-11-25."""
import math

def _n(v): return str(round(v))          # whole numbers: the art is shown at about 0.7 scale, and the page stays small
def PT(*a): return "".join(x if isinstance(x,str) else " "+_n(x) for x in a)
G=164   # ground line
def minaret(x,h,w=9):
    t=G-h; o=[PT("M",x-w/2,G,"L",x-w/2+1.2,t+16,"M",x+w/2,G,"L",x+w/2-1.2,t+16)]
    for f in (.38,.68): y=G-h*f; o.append(PT("M",x-w/2-2,y,"H",x+w/2+2,"M",x-w/2-1,y+3,"H",x+w/2+1))
    o.append(PT("M",x-w/2-2.5,t+16,"H",x+w/2+2.5,"M",x-w/2+.5,t+16,"V",t+9,"M",x+w/2-.5,t+16,"V",t+9,"M",x,t+16,"V",t+9))
    o.append(PT("M",x-w/2-1,t+9,"H",x+w/2+1,"C",x+w/2+1,t+4,x+2,t+2,x,t-1,"C",x-2,t+2,x-w/2-1,t+4,x-w/2-1,t+9,"M",x,t-1,"V",t-7))
    return "".join(o)
def dome(x,base,w,h):     # onion dome + finial
    r=w/2
    return PT("M",x-r*.86,base,"C",x-r*1.35,base-h*.42,x-r*.72,base-h*.82,x,base-h,"C",x+r*.72,base-h*.82,x+r*1.35,base-h*.42,x+r*.86,base,"Z",
             "M",x,base-h,"V",base-h-9,"M",x-r*.5,base-2,"C",x-r*.62,base-h*.5,x-r*.3,base-h*.8,x,base-h,"M",x+r*.5,base-2,"C",x+r*.62,base-h*.5,x+r*.3,base-h*.8,x,base-h)
def chhatri(x,base,w=14,h=12):
    return PT("M",x-w/2,base,"V",base-h*.7,"M",x+w/2,base,"V",base-h*.7,"M",x,base,"V",base-h*.7,"M",x-w/2-2,base-h*.7,"H",x+w/2+2)+PT("M",x-w/2,base-h*.7,"C",x-w/2,base-h*1.5,x+w/2,base-h*1.5,x+w/2,base-h*.7,"M",x,base-h*1.3,"V",base-h*1.3-5)
def arch(x,base,w,h):     # pointed arch
    r=w/2; return PT("M",x-r,base,"V",base-h*.55,"C",x-r,base-h*.82,x-r*.4,base-h*.9,x,base-h,"C",x+r*.4,base-h*.9,x+r,base-h*.82,x+r,base-h*.55,"V",base)
def box(x,w,h,base=G): return PT("M",x-w/2,base,"V",base-h,"H",x+w/2,"V",base)
def taj(x,s=1.0):
    b=G-12*s; o=[box(x,220*s,12*s)]
    o.append(PT("M",x-110*s,G-6*s,"H",x+110*s))
    o.append(box(x,116*s,46*s,b)+box(x,44*s,54*s,b)+arch(x,b,28*s,42*s)+arch(x,b,18*s,31*s))
    for sx in (-1,1):
        for d in (31,49): o.append(arch(x+sx*d*s,b,12*s,16*s)+arch(x+sx*d*s,b-23*s,12*s,15*s))
        o.append(PT("M",x+sx*40*s,b,"V",b-46*s))
        o.append(chhatri(x+sx*38*s,b-46*s,18*s,17*s))
    o.append(PT("M",x-27*s,b-54*s,"V",b-61*s,"H",x+27*s,"V",b-54*s))
    o.append(dome(x,b-61*s,50*s,42*s))
    for d,h in ((-104,100),(104,100),(-76,76),(76,76)): o.append(minaret(x+d*s,h*s+12*s,8*s))
    return "".join(o)
def gate(x,s=1.0):        # India Gate
    o=[box(x,72*s,74*s),arch(x,G,32*s,58*s),PT("M",x-42*s,G-74*s,"H",x+42*s,"V",G-81*s,"H",x-42*s,"Z"),box(x,62*s,12*s,G-81*s),
       PT("M",x-36*s,G-60*s,"H",x-16*s,"M",x+16*s,G-60*s,"H",x+36*s,"M",x-36*s,G-12*s,"H",x-16*s,"M",x+16*s,G-12*s,"H",x+36*s)]
    o.append(PT("M",x-22*s,G-93*s,"L",x-16*s,G-101*s,"H",x+16*s,"L",x+22*s,G-93*s))
    for sx in (-1,1): o.append(arch(x+sx*26*s,G-18*s,9*s,26*s))
    return "".join(o)
def gateway(x,s=1.0):     # Gateway of India
    o=[box(x,130*s,52*s),box(x,56*s,68*s),arch(x,G,30*s,50*s),PT("M",x-65*s,G-44*s,"H",x-28*s,"M",x+28*s,G-44*s,"H",x+65*s,"M",x-28*s,G-60*s,"H",x+28*s)]
    for sx in (-1,1):
        o.append(arch(x+sx*46*s,G,16*s,30*s)); o.append(chhatri(x+sx*58*s,G-52*s,10*s,10*s))
        o.append(box(x+sx*28*s,10*s,80*s)+chhatri(x+sx*28*s,G-80*s,12*s,13*s))
        o.append(arch(x+sx*65*s+sx*20*s,G,22*s,20*s)+box(x+sx*85*s,40*s,32*s))
    o.append(dome(x,G-68*s,34*s,20*s)); return "".join(o)
def palm(x,h,lean=4):
    t=G-h; o=[PT("M",x,G,"Q",x-lean,G-h*.5,x+lean,t)]
    for dx,dy in ((-17,7),(17,7),(-15,-3),(15,-3),(-8,-11),(8,-11),(-11,14),(11,14)):
        o.append(PT("M",x+lean,t,"Q",x+lean+dx*.55,t+dy*.1-5,x+lean+dx,t+dy))
    return "".join(o)
def tree(x,h,w=20):
    t=G-h; r=w/2
    return PT("M",x,G,"V",t+h*.35,"M",x,G-h*.3,"L",x-r*.45,G-h*.46,"M",x,G-h*.36,"L",x+r*.45,G-h*.52)+PT("M",x-r*.5,G-h*.22,"C",x-r*1.4,G-h*.25,x-r*1.3,G-h*.6,x-r*.75,G-h*.66,"C",x-r*.9,G-h*.95,x-r*.2,t,x+r*.1,t+1,"C",x+r*.9,t+1,x+r,G-h*.75,x+r*.8,G-h*.64,"C",x+r*1.4,G-h*.55,x+r*1.2,G-h*.2,x+r*.45,G-h*.22)
def towers(x):            # modern office towers
    o=[]
    for dx,w,h in ((0,22,66),(26,18,88),(48,24,54)):
        o.append(box(x+dx,w,h))
        for k in range(1,int(h//11)): o.append(PT("M",x+dx-w/2+4,G-k*11,"H",x+dx+w/2-4))
    return "".join(o)
def fort(x):
    o=[box(x,110,30)]; 
    for k in range(11): o.append(PT("M",x-55+k*10,G-30,"v-4 h5 v4"))
    o.append(arch(x,G,22,24)+box(x,38,42)+chhatri(x-14,G-42,11,11)+chhatri(x+14,G-42,11,11))
    for sx in (-1,1): o.append(box(x+sx*55,18,38)+dome(x+sx*55,G-38,17,14))
    for k in (-36,36): o.append(arch(x+k,G,12,14))
    return "".join(o)
def bird(x,y,s=1): return PT("M",x-7*s,y-2*s,"Q",x-3*s,y-5*s,x,y,"Q",x+3*s,y-5*s,x+7*s,y-2*s)
def skyline():
    o=[PT("M",0,G,"H",1600,"M",0,G+3.5,"H",1600)]
    o+=[tree(22,46,24),palm(58,70),gate(150),tree(208,40,22),tree(232,54,24),palm(262,62,-4),fort(350),tree(436,44,22),palm(466,78),towers(500),tree(580,38,20),
        taj(800,1.12),tree(640,46,24),tree(962,50,24),palm(992,66,-4),towers(1030),tree(1106,42,22),gateway(1240),palm(1366,74),tree(1396,48,24),
        minaret(1440,104,11),box(1474,44,36),dome(1474,G-36,30,22),arch(1474,G,14,20),tree(1522,40,22),palm(1556,60,-4),tree(1580,36,18)]
    o+=[bird(300,40),bird(322,52,.8),bird(620,34),bird(1000,46,.9),bird(1022,36),bird(1330,44,.9)]
    return "".join(o)
def mandala():
    o=[]
    def petal(n,r1,r2,w):
        for k in range(n):
            a=2*math.pi*k/n
            f=lambda r,da:(200+r*math.cos(a+da),200+r*math.sin(a+da))
            x0,y0=f(r1,0); x1,y1=f(r2,0); m=(r1+r2)/2
            c1=f(m,w); c2=f(m,-w)
            o.append(PT("M",x0,y0,"Q",*c1,x1,y1,"Q",*c2,x0,y0))
    petal(8,12,60,.42); petal(16,44,100,.22); petal(16,84,146,.2); petal(32,132,190,.1)
    for r in (12,66,150,192): o.append(f"M{200-r} 200a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0")
    return "".join(o)
