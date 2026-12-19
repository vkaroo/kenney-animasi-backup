#!/usr/bin/env python3
"""Stok background bergaya Kenney Mini buatan sendiri:
langit (pagi/siang/sore/senja/malam/mendung/hujan/pelangi), awan, benda langit
(matahari/bulan/bintang/pelangi), burung, pohon aneka bentuk+ukuran,
alam (bukit/gunung/jurang/lembah/tebing/gua/air terjun),
jalan (aspal/tanah/setapak/jembatan/trotoar/zebra cross/lampu jalan),
sawah (berair/hijau/menguning/pematang/irigasi/saung).
Low-poly chunky, flat color. Pohon/alam/jalan/sawah di atas tile diorama,
langit berupa panel backdrop, awan/benda/burung origin di tengah (melayang)."""
import os, sys, math, random, json, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'houses'))
from generate_houses import Mesh, write_glb

ROOT = os.path.dirname(os.path.abspath(__file__))
WHITE='#ffffff'; GRASS='#7fb069'; GRASS2='#5a9367'; WOOD='#9c6644'; WOOD2='#7f4f24'
DARK='#343a40'; ROCK='#8d99ae'; ROCK2='#6c757d'; WATER='#4cc9f0'; WATER2='#4361ee'

# ---------- helper geometri ----------
def beam(m,color,a,b,w,d=None):
    """Balok dari titik a ke b, penampang w x d."""
    d = w if d is None else d
    u=[b[i]-a[i] for i in range(3)]; L=math.sqrt(sum(x*x for x in u)) or 1
    u=[x/L for x in u]
    ref=[0,0,1] if abs(u[2])<0.9 else [0,1,0]
    v=[u[1]*ref[2]-u[2]*ref[1], u[2]*ref[0]-u[0]*ref[2], u[0]*ref[1]-u[1]*ref[0]]
    lv=math.sqrt(sum(x*x for x in v)) or 1; v=[x/lv for x in v]
    t=[v[1]*u[2]-v[2]*u[1], v[2]*u[0]-v[0]*u[2], v[0]*u[1]-v[1]*u[0]]
    cs=[]
    for p in (a,b):
        for sv,st in ((1,1),(1,-1),(-1,-1),(-1,1)):
            cs.append(tuple(p[i]+v[i]*sv*w/2+t[i]*st*d/2 for i in range(3)))
    for i in range(4):
        j=(i+1)%4; m.quad(color,cs[i],cs[j],cs[j+4],cs[i+4])
    m.quad(color,cs[3],cs[2],cs[1],cs[0]); m.quad(color,cs[4],cs[5],cs[6],cs[7])

def disc(m,color,cx,cy,cz,r,depth=0.22,seg=14,a0=0.0,a1=2*math.pi):
    """Prisma cakram menghadap +z (matahari/bulan)."""
    pts=[(cx+r*math.cos(a0+(a1-a0)*i/seg), cy+r*math.sin(a0+(a1-a0)*i/seg)) for i in range(seg+1)]
    z0,z1=cz-depth/2,cz+depth/2
    for i in range(seg):
        (x1,y1),(x2,y2)=pts[i],pts[i+1]
        m.tri(color,(cx,cy,z1),(x1,y1,z1),(x2,y2,z1))
        m.tri(color,(cx,cy,z0),(x2,y2,z0),(x1,y1,z0))
        m.quad(color,(x1,y1,z0),(x2,y2,z0),(x2,y2,z1),(x1,y1,z1))
    if a1-a0 < 2*math.pi-0.01:  # tutup sisi potong
        (x1,y1),(x2,y2)=pts[0],pts[-1]
        m.quad(color,(x1,y1,z0),(x2,y2,z0),(x2,y2,z1),(x1,y1,z1))

def star(m,color,cx,cy,cz,s=0.3,depth=0.16):
    m.box(color,cx,cy,cz,s*0.34,s,depth); m.box(color,cx,cy,cz,s,s*0.34,depth)
    m.box(color,cx,cy,cz,s*0.42,s*0.42,depth+0.02)

def cloud(m,cx,cy,cz,s=1.0,main=WHITE,shade='#dbe9f4'):
    m.box(shade,cx,cy-0.22*s,cz,2.5*s,0.42*s,0.85*s)
    m.box(main,cx-0.75*s,cy,cz,1.15*s,0.62*s,0.95*s)
    m.box(main,cx+0.15*s,cy+0.22*s,cz,1.35*s,0.85*s,1.0*s)
    m.box(main,cx+0.95*s,cy-0.02*s,cz,1.05*s,0.58*s,0.9*s)
    m.box(main,cx-0.1*s,cy+0.52*s,cz,0.85*s,0.5*s,0.85*s)

def sun(m,cx,cy,cz,r=0.85,core='#ffd94d',ray='#ffb703',rays=True):
    if rays:
        for i in range(8):
            a=i*math.pi/4
            beam(m,ray,(cx+math.cos(a)*r*1.12,cy+math.sin(a)*r*1.12,cz),
                      (cx+math.cos(a)*r*1.55,cy+math.sin(a)*r*1.55,cz),r*0.22)
    disc(m,ray,cx,cy,cz,r*1.06,0.2); disc(m,core,cx,cy,cz+0.03,r,0.22)
    m.box('#fff3b0',cx-r*0.3,cy+r*0.32,cz+0.16,r*0.34,r*0.2,0.05)

def crescent(m,cx,cy,cz,r=0.85,color='#ffe9a3'):
    cell=r/6
    for ix in range(-6,7):
        for iy in range(-6,7):
            x,y=ix*cell,iy*cell
            if x*x+y*y<=r*r and (x-r*0.48)**2+(y-r*0.18)**2>(r*0.82)**2:
                m.box(color,cx+x,cy+y,cz,cell*1.02,cell*1.02,0.2)

def fullmoon(m,cx,cy,cz,r=0.85):
    disc(m,'#e9e4d8',cx,cy,cz,r*1.05,0.2); disc(m,'#fff8e1',cx,cy,cz+0.03,r,0.22)
    for dx,dy,s in ((-0.3,0.25,0.22),(0.28,-0.1,0.3),(0.05,0.45,0.16),(-0.15,-0.42,0.18)):
        disc(m,'#ddd3b8',cx+dx*r,cy+dy*r,cz+0.15,s*r,0.05,10)

def rainbow(m,cx,cy,cz,R=3.2):
    cols=['#e63946','#f4842c','#ffd94d','#57cc5e','#4cc9f0','#4361ee','#7b5ea7']
    band=R*0.085
    for k,c in enumerate(cols):
        r=R-k*band; seg=16
        for i in range(seg):
            a1=math.pi*i/seg; a2=math.pi*(i+1)/seg
            beam(m,c,(cx+math.cos(a1)*r,cy+math.sin(a1)*r,cz),
                     (cx+math.cos(a2)*r,cy+math.sin(a2)*r,cz),band*1.05,0.22)

def bird_front(m,cx,cy,cz,s=1.0,color='#3d5a80',belly=WHITE,up=True):
    m.box(color,cx,cy,cz,0.34*s,0.42*s,0.3*s)
    m.box(belly,cx,cy-0.05*s,cz+0.14*s,0.22*s,0.3*s,0.08*s)
    m.box(color,cx,cy+0.32*s,cz,0.3*s,0.28*s,0.28*s)          # kepala
    m.box('#f4842c',cx,cy+0.28*s,cz+0.22*s,0.12*s,0.1*s,0.18*s) # paruh
    m.box(DARK,cx-0.08*s,cy+0.38*s,cz+0.15*s,0.06*s,0.06*s,0.04*s)
    m.box(DARK,cx+0.08*s,cy+0.38*s,cz+0.15*s,0.06*s,0.06*s,0.04*s)
    dy=0.55*s if up else -0.4*s
    beam(m,color,(cx-0.15*s,cy+0.1*s,cz),(cx-0.95*s,cy+dy,cz),0.13*s,0.3*s)
    beam(m,color,(cx+0.15*s,cy+0.1*s,cz),(cx+0.95*s,cy+dy,cz),0.13*s,0.3*s)
    m.box(color,cx,cy-0.32*s,cz-0.08*s,0.3*s,0.24*s,0.1*s)     # ekor

def tile(m,w=3.4,d=3.2,color=GRASS):
    m.box(color,0,0.06,0,w,0.12,d)

def mini_tree(m,x,z,s=1.0,c='#40916c',y0=0.12):
    m.box(WOOD2,x,y0+0.3*s,z,0.16*s,0.6*s,0.16*s)
    m.box(c,x,y0+0.95*s,z,0.8*s,0.7*s,0.8*s)
    m.box(c,x,y0+1.4*s,z,0.55*s,0.45*s,0.55*s)

def rock(m,x,y,z,s=1.0,c=ROCK):
    m.box(c,x,y+0.22*s,z,0.7*s,0.45*s,0.6*s)
    m.box(c,x+0.1*s,y+0.5*s,z,0.45*s,0.3*s,0.42*s)

# ---------- LANGIT (panel backdrop 14 x 8) ----------
def sky_panel(bands,decor):
    m=Mesh(); W,H=14.0,8.0; n=len(bands)
    for i,c in enumerate(bands):  # bands[0]=bawah
        m.box(c,0,(i+0.5)*H/n,-0.35,W,H/n+0.02,0.3)
    decor(m)
    return m

def stars_field(m,count,seed,ymax=7.6,ymin=3.2):
    rnd=random.Random(seed)
    for _ in range(count):
        x=rnd.uniform(-6.6,6.6); y=rnd.uniform(ymin,ymax); s=rnd.uniform(0.14,0.34)
        star(m,rnd.choice(['#ffffff','#ffe9a3','#cfe8ff']),x,y,-0.05,s,0.1)

def birds_row(m,pts,color='#264653',s=0.55):
    for x,y in pts: bird_front(m,x,y,0.1,s,color,WHITE,True)

def langit_pagi():
    def d(m):
        sun(m,4.6,2.2,0,1.0,'#ffe29a','#ffb703')
        cloud(m,-4.2,5.6,0,1.15,'#fff1e6','#f6c9b8'); cloud(m,0.6,6.5,0,0.85,'#ffffff','#f2d5c4')
        cloud(m,-1.8,3.6,0,0.7,'#ffe9dd','#f6c9b8')
        birds_row(m,[(-3.4,4.4),(-2.4,4.9),(-1.5,4.35)])
    return sky_panel(['#ffd9a0','#ffc9a3','#ffb8b8','#f6c9d8','#c9d8f2','#a8cdea','#8fc7ec','#7ab8e8'],d)

def langit_siang():
    def d(m):
        sun(m,-4.8,6.3,0,0.95)
        cloud(m,1.8,6.2,0,1.25); cloud(m,5.2,4.6,0,0.9); cloud(m,-2.6,4.9,0,0.75)
        cloud(m,3.6,2.9,0,0.6)
        birds_row(m,[(3.2,5.5),(4.2,5.95),(5.1,5.45)],'#3d5a80')
    return sky_panel(['#cdeffd','#b5e6fb','#9fd8f7','#87c9f2','#6fb8ec','#57a8e6','#4599de','#3d8bd4'],d)

def langit_sore():
    def d(m):
        sun(m,-3.6,1.9,0,1.25,'#ffd166','#f4842c')
        cloud(m,2.6,5.4,0,1.2,'#ffd9b8','#f2a65a'); cloud(m,5.4,3.6,0,0.85,'#ffc9a3','#e88ca0')
        cloud(m,-0.6,6.6,0,0.8,'#ffe3c2','#f6b8a0')
        birds_row(m,[(1.4,4.2),(2.4,4.65),(3.3,4.15)],'#5f4127')
    return sky_panel(['#ff9e5e','#ffa26b','#f4842c','#e88ca0','#d97bb5','#a86bb8','#7b5ea7','#5a4a8a'],d)

def langit_senja():
    def d(m):
        disc(m,'#ff8fa3',0,0.1,0,1.5,0.2,16,0,math.pi)       # matahari separuh di horizon
        disc(m,'#ffb3c1',0,0.1,0.03,1.25,0.22,16,0,math.pi)
        cloud(m,-4.4,4.4,0,1.1,'#cdb4db','#7b5ea7'); cloud(m,4.6,5.6,0,0.95,'#b8a9d9','#6a5a9e')
        stars_field(m,14,7,7.6,5.6)
        birds_row(m,[(-2.8,3.2),(-1.9,3.6)],'#2b2d5c',0.5)
    return sky_panel(['#ff8fa3','#f2789f','#d95f8e','#a86bb8','#7b5ea7','#554a8a','#3d3a6e','#2b2d5c'],d)

def langit_malam():
    def d(m):
        crescent(m,4.7,6.1,0,0.95)
        stars_field(m,46,11)
        cloud(m,-3.8,5.2,0,1.05,'#3d4a7a','#2b3560'); cloud(m,1.2,3.4,0,0.75,'#35406e','#28325a')
        birds_row(m,[(-4.6,6.6),(-3.7,7.0)],'#141a33',0.5)
    return sky_panel(['#2b3560','#27305a','#232b52','#1f2649','#1b2142','#171c3a','#131733','#0f1229'],d)

def langit_malam_purnama():
    def d(m):
        fullmoon(m,-4.6,5.9,0,1.05)
        stars_field(m,38,23)
        cloud(m,3.4,4.6,0,1.15,'#46538c','#323e6e'); cloud(m,5.6,6.7,0,0.7,'#3d4a7a','#2b3560')
    return sky_panel(['#323e6e','#2e3864','#2a325c','#262c54','#21264c','#1c2044','#171a3a','#12142f'],d)

def langit_mendung():
    def d(m):
        cloud(m,-3.6,6.0,0,1.5,'#adb5bd','#868e96'); cloud(m,2.4,6.5,0,1.35,'#b8bfc7','#8d99ae')
        cloud(m,0.2,4.7,0,1.1,'#9aa5b1','#767f8a'); cloud(m,5.4,4.9,0,0.9,'#a7b0ba','#7d8791')
    return sky_panel(['#c3ccd4','#bcc5cf','#b2bcc7','#a7b2bf','#9ca8b6','#919ead','#8694a4','#7d8b9b'],d)

def langit_hujan():
    def d(m):
        cloud(m,-3.4,6.3,0,1.5,'#8d99ae','#6c7a8a'); cloud(m,2.8,6.7,0,1.35,'#97a5b5','#72808f')
        rnd=random.Random(5)
        for _ in range(42):
            x=rnd.uniform(-6.6,6.6); y=rnd.uniform(0.5,5.2)
            beam(m,'#cfe8ff',(x,y,0),(x-0.22,y-0.85,0),0.05)
    return sky_panel(['#a7b6c4','#9fb0c0','#94a6b8','#889cb0','#7d92a8','#7288a0','#687e96','#5f748c'],d)

def langit_pelangi():
    def d(m):
        rainbow(m,0,0.6,-0.02,5.6)
        sun(m,5.5,6.6,0,0.8)
        cloud(m,-5.6,0.9,0.15,1.0); cloud(m,5.6,0.9,0.15,1.0); cloud(m,-3.2,6.7,0,0.8)
        birds_row(m,[(-1.6,5.9),(-0.6,6.3)],'#3d5a80',0.5)
    return sky_panel(['#d8f3ff','#c4ecfd','#aee3fa','#97d9f6','#80cdf1','#6ac2ec','#57b6e6','#45aadb'],d)

# ---------- AWAN / BENDA LANGIT / BURUNG (melayang) ----------
def awan(main,shade,s=1.0,rain=False):
    m=Mesh(); cloud(m,0,0,0,s,main,shade)
    if rain:
        rnd=random.Random(3)
        for _ in range(14):
            x=rnd.uniform(-1.1,1.1)*s
            beam(m,'#a8d8f0',(x,-0.55*s,0),(x-0.16,-1.35*s,0),0.045)
    return m

def benda(kind):
    m=Mesh()
    if kind=='matahari': sun(m,0,0,0,1.0)
    elif kind=='matahari-terbit':
        disc(m,'#f4842c',0,-0.5,0,1.25,0.2,16,0,math.pi)
        disc(m,'#ffd166',0,-0.5,0.03,1.0,0.22,16,0,math.pi)
        for i in range(5):
            a=math.pi*(0.12+0.19*i)
            beam(m,'#ffb703',(math.cos(a)*1.45,-0.5+math.sin(a)*1.45,0),
                             (math.cos(a)*1.95,-0.5+math.sin(a)*1.95,0),0.2)
    elif kind=='bulan-sabit': crescent(m,0,0,0,1.0); star(m,WHITE,0.85,0.55,0,0.42)
    elif kind=='bulan-purnama': fullmoon(m,0,0,0,1.05)
    elif kind=='bintang': star(m,'#ffd94d',0,0,0,1.5,0.3); star(m,WHITE,0,0,0.14,0.8,0.14)
    elif kind=='bintang-cluster':
        for x,y,s,c in ((-1.1,0.5,0.7,'#ffffff'),(0,0.95,1.0,'#ffd94d'),(1.15,0.45,0.65,'#cfe8ff'),
                        (-0.6,-0.55,0.55,'#ffe9a3'),(0.65,-0.6,0.8,'#ffffff'),(1.5,-0.35,0.45,'#ffd94d')):
            star(m,c,x,y,0,s,0.18)
    elif kind=='bintang-jatuh':
        star(m,'#ffd94d',0.9,0.7,0,0.95,0.26)
        for i,(dx,dy,w) in enumerate(((0.55,0.42,0.3),(1.05,0.8,0.22),(1.5,1.15,0.15),(1.9,1.45,0.09))):
            beam(m,'#ffe9a3' if i%2==0 else '#fff3b0',(0.9-dx,0.7-dy,0),(0.75-dx,0.6-dy,0),w)
    elif kind=='pelangi':
        rainbow(m,0,-1.6,0,3.4); cloud(m,-3.4,-1.5,0.12,0.95); cloud(m,3.4,-1.5,0.12,0.95)
    return m

def burung(kind):
    m=Mesh()
    if kind=='terbang': bird_front(m,0,0,0,1.15,'#3d5a80')
    elif kind=='terbang-turun': bird_front(m,0,0.25,0,1.15,'#e07a5f',WHITE,False)
    elif kind=='kawanan':
        for x,y,s in ((0,0.7,0.8),(-1.1,0.25,0.7),(1.1,0.25,0.7),(-2.1,-0.25,0.6),(2.1,-0.25,0.6),
                      (-3.0,-0.8,0.5),(3.0,-0.8,0.5)):
            bird_front(m,x,y,0,s,'#264653')
    elif kind in ('hinggap','merpati','gagak','hantu','camar'):
        cols={'hinggap':('#57cc5e','#d8f3dc'),'merpati':('#adb5bd','#f1faee'),
              'gagak':('#2b2d42','#45486b'),'hantu':('#9c6644','#e8dcc3'),
              'camar':('#f1faee','#dbe9f4')}[kind]
        beam(m,WOOD,(-1.5,-0.85,0),(1.5,-0.55,0),0.2)          # dahan
        m.box('#40916c',-1.25,-0.55,0,0.5,0.34,0.4); m.box('#40916c',1.3,-0.3,0,0.45,0.3,0.38)
        if kind=='hantu':
            m.box(cols[0],0,0.05,0,0.85,1.15,0.7); m.box(cols[1],0,-0.05,0.32,0.6,0.85,0.12)
            m.box(cols[0],-0.32,0.72,0,0.2,0.32,0.3); m.box(cols[0],0.32,0.72,0,0.2,0.32,0.3)
            for sx in (-0.2,0.2):
                disc(m,WHITE,sx,0.38,0.38,0.17,0.06,10); disc(m,DARK,sx,0.38,0.43,0.08,0.05,8)
            m.box('#f4842c',0,0.14,0.4,0.14,0.12,0.1)
            beam(m,cols[0],(-0.45,0.3,0),(-0.62,-0.4,0),0.2,0.5)
            beam(m,cols[0],(0.45,0.3,0),(0.62,-0.4,0),0.2,0.5)
        else:
            beam(m,cols[0],(-0.55,-0.45,0),(0.35,0.25,0),0.55,0.5)   # badan miring
            m.box(cols[1],0.05,-0.18,0.2,0.55,0.4,0.18)              # dada
            m.box(cols[0],0.55,0.5,0,0.42,0.4,0.4)                   # kepala
            beak='#e63946' if kind=='merpati' else '#f4842c'
            beam(m,beak,(0.78,0.48,0),(1.1,0.42,0),0.13)
            m.box(DARK,0.62,0.6,0.21,0.07,0.07,0.04)
            beam(m,cols[0],(-0.5,-0.4,0),(-1.15,-0.85,0),0.16,0.34)  # ekor
            beam(m,cols[0],(-0.1,0.05,0.24),(-0.55,-0.45,0.24),0.14,0.4)  # sayap
            if kind=='camar': m.box('#e63946',0.55,0.72,0,0.3,0.12,0.3)
        m.box('#f4842c',-0.12,-0.62,0.1,0.08,0.22,0.08); m.box('#f4842c',0.14,-0.6,-0.1,0.08,0.22,0.08)
    return m

# ---------- POHON ----------
def canopy(m,x,y,z,s,cols,seed=1):
    rnd=random.Random(seed)
    m.box(cols[0],x,y,z,1.5*s,1.05*s,1.4*s)
    m.box(cols[1],x-0.55*s,y+0.42*s,z+0.15*s,0.95*s,0.8*s,0.95*s)
    m.box(cols[0],x+0.6*s,y+0.35*s,z-0.1*s,0.9*s,0.75*s,0.9*s)
    m.box(cols[2],x+0.05*s,y+0.85*s,z,0.95*s,0.65*s,0.9*s)
    for _ in range(7):
        m.box(rnd.choice(cols),x+rnd.uniform(-0.85,0.85)*s,y+rnd.uniform(-0.3,0.95)*s,
              z+rnd.uniform(-0.7,0.7)*s,0.34*s,0.3*s,0.34*s)

def trunk(m,x,z,h,w,c=WOOD2,y0=0.12,lean=0.0):
    beam(m,c,(x,y0,z),(x+lean,y0+h,z),w)
    m.box(c,x,y0+0.08,z,w*1.7,0.18,w*1.7)  # akar pangkal

def pohon(kind):
    m=Mesh()
    if kind=='besar':
        tile(m,4.2,3.8); trunk(m,0,0,1.7,0.55)
        beam(m,WOOD2,(0,1.5,0),(-1.0,2.4,0.2),0.3); beam(m,WOOD2,(0,1.6,0),(1.05,2.5,-0.15),0.3)
        canopy(m,0,3.1,0,1.55,['#2d6a4f','#40916c','#52b788'],3)
        m.box('#e63946',-1.2,2.2,0.75,0.16,0.16,0.16); m.box('#e63946',1.15,2.6,0.7,0.16,0.16,0.16)
    elif kind=='sedang':
        tile(m,3.2,3.0); trunk(m,0,0,1.15,0.36)
        canopy(m,0,2.15,0,1.05,['#40916c','#52b788','#74c69d'],5)
    elif kind=='kecil':
        tile(m,2.4,2.2); trunk(m,0,0,0.7,0.24)
        canopy(m,0,1.35,0,0.68,['#52b788','#74c69d','#95d5b2'],7)
    elif kind=='cemara':
        tile(m,3.0,2.8); trunk(m,0,0,0.55,0.3)
        for i,(w,y,h) in enumerate(((2.0,0.55,1.15),(1.55,1.35,1.05),(1.1,2.1,0.95),(0.62,2.8,0.85))):
            m.pyramid_roof(['#1b4332','#2d6a4f','#2d6a4f','#40916c'][i],0,y,0,w,h,w)
        m.box('#ffd94d',0,3.75,0,0.16,0.22,0.16)
    elif kind=='cemara-kecil':
        tile(m,2.2,2.0); trunk(m,0,0,0.4,0.22)
        for i,(w,y,h) in enumerate(((1.35,0.4,0.85),(0.95,1.0,0.75),(0.55,1.55,0.65))):
            m.pyramid_roof(['#2d6a4f','#40916c','#52b788'][i],0,y,0,w,h,w)
    elif kind=='pinus-tinggi':
        tile(m,2.8,2.6); trunk(m,0,0,2.2,0.3)
        for i,(w,y,h) in enumerate(((1.7,2.0,0.9),(1.3,2.7,0.85),(0.85,3.35,0.8))):
            m.pyramid_roof(['#1b4332','#2d6a4f','#40916c'][i],0,y,0,w,h,w)
    elif kind in ('palem','palem-miring'):
        tile(m,3.4,3.0,'#f2cc8f'); lean=0.85 if kind=='palem-miring' else 0.3
        pts=[(lean*(i/4)**2,0.12+3.1*i/4,0) for i in range(5)]
        for i in range(4): beam(m,'#bc8a5f',pts[i],pts[i+1],0.34-0.03*i)
        for i in range(4): m.box('#9c6644',pts[i+1][0],pts[i+1][1],0,0.4-0.03*i,0.12,0.4-0.03*i)
        tx,ty=pts[-1][0],pts[-1][1]
        for i in range(7):
            a=i*2*math.pi/7
            ex,ez=tx+math.cos(a)*1.55,math.sin(a)*1.55
            beam(m,'#40916c',(tx,ty,0),((tx+ex)/2,ty+0.55,ez/2),0.2,0.34)
            beam(m,'#52b788',((tx+ex)/2,ty+0.55,ez/2),(ex,ty-0.25,ez),0.15,0.3)
        m.box('#7f4f24',tx-0.2,ty-0.25,0.15,0.3,0.3,0.3); m.box('#7f4f24',tx+0.22,ty-0.28,-0.1,0.28,0.28,0.28)
    elif kind=='beringin':
        tile(m,5.0,4.2); trunk(m,0,0,1.5,0.8)
        for sx in (-1.5,-0.8,0.85,1.55):
            beam(m,WOOD2,(0,1.45,0),(sx,2.25,0.25 if sx<0 else -0.2),0.3)
            beam(m,'#5f4127',(sx,2.2,0.2 if sx<0 else -0.2),(sx*1.02,0.12,0.35 if sx<0 else -0.3),0.13)  # akar gantung
        canopy(m,0,3.0,0,1.9,['#1b4332','#2d6a4f','#40916c'],9)
        for sx in (-1.9,-1.2,1.25,1.95):
            beam(m,'#40916c',(sx,2.75,0.5),(sx,1.7,0.5),0.09)
    elif kind=='bambu-rumpun':
        tile(m,3.4,3.0,'#a7c49a')
        rnd=random.Random(13)
        for i in range(9):
            x=rnd.uniform(-1.15,1.15); z=rnd.uniform(-0.95,0.95); h=rnd.uniform(2.6,4.1)
            beam(m,rnd.choice(['#74c69d','#52b788','#95d5b2']),(x,0.12,z),(x+rnd.uniform(-0.25,0.25),0.12+h,z),0.15)
            for k in range(1,5): m.box('#40916c',x,0.12+h*k/5,z,0.2,0.07,0.2)
            for k in range(3):
                ly=0.12+h*rnd.uniform(0.55,0.98)
                beam(m,'#40916c',(x,ly,z),(x+rnd.choice((-0.65,0.65)),ly+0.3,z+rnd.uniform(-0.3,0.3)),0.07,0.2)
    elif kind in ('berbunga-pink','sakura','flamboyan'):
        cols={'berbunga-pink':['#ff8fab','#ffb3c6','#ffc8dd'],
              'sakura':['#ffc8dd','#ffdfeb','#fff0f5'],
              'flamboyan':['#d62828','#e63946','#f4842c']}[kind]
        tile(m,3.6,3.2); trunk(m,0,0,1.3,0.4,lean=0.18)
        beam(m,WOOD2,(0.1,1.25,0),(-0.8,2.0,0.15),0.24); beam(m,WOOD2,(0.15,1.3,0),(0.9,2.05,-0.1),0.24)
        canopy(m,0.1,2.65,0,1.25,cols,15)
        rnd=random.Random(17)
        for _ in range(10):
            m.box(cols[2],rnd.uniform(-1.5,1.7),rnd.uniform(0.16,0.3),rnd.uniform(-1.2,1.3),0.16,0.05,0.16)
    elif kind=='kering':
        tile(m,3.4,3.0,'#d9c7a7'); trunk(m,0,0,1.9,0.5,'#6b705c')
        def branch(a,b,w,depth):
            beam(m,'#6b705c',a,b,w)
            if depth==0: return
            for s in (-1,1):
                nb=(b[0]+s*(0.55-0.1*depth)+random.Random(depth*7+s).uniform(-0.1,0.1),
                    b[1]+0.62-0.08*depth, b[2]+s*0.18)
                branch(b,nb,w*0.62,depth-1)
        branch((0,1.95,0),(-0.85,2.75,0.15),0.3,2)
        branch((0,2.0,0),(0.9,2.85,-0.1),0.3,2)
        branch((0,2.02,0),(0.1,3.15,0.3),0.26,2)
        rock(m,-1.1,0.12,0.9,0.8); rock(m,1.15,0.12,-0.7,0.6)
    elif kind in ('buah-apel','buah-jeruk'):
        fruit='#e63946' if kind=='buah-apel' else '#f4842c'
        tile(m,3.2,3.0); trunk(m,0,0,1.05,0.38)
        canopy(m,0,2.0,0,1.1,['#2d6a4f','#40916c','#52b788'],19)
        rnd=random.Random(21)
        for _ in range(16):
            a=rnd.uniform(0,2*math.pi); yy=rnd.uniform(1.45,2.6); rr=rnd.uniform(0.75,1.05)
            m.box(fruit,math.cos(a)*rr,yy,math.sin(a)*rr*0.85,0.19,0.19,0.19)
        m.box('#c68b4e',1.05,0.32,1.0,0.55,0.4,0.55)  # keranjang panen
        m.box(fruit,0.92,0.58,0.92,0.18,0.18,0.18); m.box(fruit,1.18,0.58,1.08,0.18,0.18,0.18)
    elif kind=='musim-gugur':
        tile(m,3.4,3.0,'#e8dcc3'); trunk(m,0,0,1.25,0.4)
        canopy(m,0,2.45,0,1.2,['#e07a5f','#f2a65a','#ffd166'],23)
        rnd=random.Random(25)
        for _ in range(12):
            m.box(rnd.choice(['#e07a5f','#f2a65a','#ffd166']),
                  rnd.uniform(-1.5,1.5),0.16,rnd.uniform(-1.2,1.2),0.2,0.05,0.2)
    elif kind=='semak-bunga':
        tile(m,2.6,2.2)
        for x,z,s,c in ((-0.65,0.2,0.85,'#40916c'),(0.55,-0.15,1.0,'#2d6a4f'),(0.1,0.65,0.7,'#52b788')):
            m.box(c,x,0.12+0.42*s,z,1.15*s,0.85*s,1.0*s); m.box(c,x,0.12+0.85*s,z,0.8*s,0.45*s,0.75*s)
        rnd=random.Random(27)
        for _ in range(18):
            m.box(rnd.choice(['#ef476f','#ffd166','#ffffff','#ff8fab']),
                  rnd.uniform(-1.1,1.1),rnd.uniform(0.55,1.15),rnd.uniform(-0.55,0.95),0.13,0.13,0.13)
    elif kind=='bonsai':
        tile(m,2.2,2.0,'#e8dcc3')
        m.box('#457b9d',0,0.35,0,1.25,0.45,0.9); m.box('#3d6a8a',0,0.6,0,1.35,0.12,1.0)
        m.box('#5f4127',0,0.68,0,1.15,0.08,0.8)
        beam(m,WOOD2,(-0.25,0.7,0),(0.15,1.45,0),0.3); beam(m,WOOD2,(0.15,1.45,0),(-0.35,1.95,0.1),0.2)
        canopy(m,-0.4,2.25,0.1,0.62,['#2d6a4f','#40916c','#52b788'],29)
        canopy(m,0.55,1.75,-0.15,0.45,['#40916c','#52b788','#74c69d'],31)
        rock(m,0.42,0.7,0.25,0.45)
    return m

# ---------- ALAM: bukit/gunung/jurang/lembah/tebing/gua/air terjun ----------
def hill(m,cx,cz,r,h,c1=GRASS,c2=GRASS2,y0=0.12):
    steps=5
    for i in range(steps):
        t=i/steps; rr=r*(1-t*0.78)
        m.box(c1 if i%2==0 else c2,cx,y0+h*(t+0.5/steps),cz,rr*2,h/steps+0.02,rr*1.7)

def alam(kind):
    m=Mesh()
    if kind=='bukit':
        tile(m,5.2,4.2); hill(m,-0.7,-0.4,2.1,1.7); hill(m,1.5,0.5,1.3,1.0)
        mini_tree(m,-1.2,0.35,0.95); mini_tree(m,0.35,-0.9,0.75); mini_tree(m,1.7,0.75,0.6)
        m.box('#f2cc8f',0.9,0.16,1.55,0.7,0.06,1.1)
    elif kind=='bukit-bunga':
        tile(m,5.2,4.2); hill(m,0,-0.5,2.3,1.55,'#95d5b2','#74c69d')
        rnd=random.Random(33)
        for _ in range(26):
            x=rnd.uniform(-2.2,2.2); z=rnd.uniform(-1.7,1.7)
            y=0.2+1.35*max(0,1-math.hypot(x,z+0.5)/2.3)
            m.box(rnd.choice(['#ef476f','#ffd166','#ffffff','#ff8fab']),x,y,z,0.15,0.15,0.15)
        mini_tree(m,-1.7,0.9,0.8,'#52b788'); mini_tree(m,1.85,0.7,0.65,'#40916c')
    elif kind in ('gunung','gunung-salju','gunung-berapi'):
        tile(m,5.6,4.6,'#a7c49a')
        base='#6c757d' if kind!='gunung-berapi' else '#5a4a42'
        mid='#868e96' if kind!='gunung-berapi' else '#6b5548'
        m.pyramid_roof(base,0,0.1,-0.3,4.9,3.6,4.1)
        m.pyramid_roof(mid,-1.55,0.1,0.5,2.6,2.1,2.3)
        m.pyramid_roof(mid,1.7,0.1,0.35,2.2,1.7,2.0)
        if kind=='gunung-salju':
            m.pyramid_roof(WHITE,0,2.55,-0.3,1.85,1.2,1.55)
            m.pyramid_roof(WHITE,-1.55,1.65,0.5,0.95,0.6,0.85)
        elif kind=='gunung-berapi':
            m.box('#343a40',0,3.62,-0.3,0.95,0.28,0.85)
            m.box('#e63946',0,3.8,-0.3,0.75,0.14,0.65)
            beam(m,'#f4842c',(0.25,3.7,0.05),(0.85,2.2,0.85),0.3,0.14)   # lava turun
            beam(m,'#e63946',(-0.2,3.7,0.1),(-0.7,2.5,0.8),0.24,0.13)
            cloud(m,0.35,4.55,-0.3,0.75,'#adb5bd','#868e96')
            cloud(m,0.95,5.15,-0.35,0.55,'#ced4da','#a7b0ba')
        else:
            m.pyramid_roof('#9aa5b1',0,2.7,-0.3,1.55,1.05,1.3)
            mini_tree(m,-2.15,1.25,0.8,'#2d6a4f'); mini_tree(m,2.25,1.1,0.7,'#2d6a4f')
            mini_tree(m,0.4,1.75,0.6,'#40916c')
        rock(m,-2.3,0.12,1.7,0.9); rock(m,2.4,0.12,1.6,0.7)
    elif kind=='jurang':
        tile(m,5.6,4.4,'#c9a87c')
        # dua tebing batu, celah dalam di tengah, sungai kecil di dasar
        for sx in (-1,1):
            for i in range(4):
                m.box(['#9c6644','#8a5a3b','#a9744f','#7f4f24'][i],sx*(1.85-0.12*i),
                      0.35+i*0.62,0,1.9-0.22*i,0.66,4.3-0.25*i)
            m.box(GRASS,sx*1.5,2.72,0,1.35,0.16,3.6)
        m.box(WATER,0,0.2,0,1.15,0.14,4.3)
        m.box('#a8d8f0',0,0.29,0.8,0.7,0.05,1.1); m.box('#a8d8f0',0,0.29,-1.2,0.6,0.05,0.9)
        mini_tree(m,-1.75,-1.3,0.8); mini_tree(m,1.8,1.25,0.7)
        rock(m,-0.45,0.25,1.7,0.55); rock(m,0.5,0.25,-1.8,0.5)
    elif kind=='lembah':
        tile(m,6.0,4.6)
        hill(m,-2.15,-0.7,1.75,2.3,'#5a9367','#40916c'); hill(m,2.2,-0.8,1.85,2.55,'#40916c','#2d6a4f')
        hill(m,-2.5,1.15,1.25,1.25); hill(m,2.55,1.2,1.3,1.4)
        m.box(WATER,0,0.17,0,1.25,0.12,4.6)                       # sungai lembah
        m.box('#a8d8f0',0,0.25,1.1,0.75,0.05,1.2); m.box('#a8d8f0',0,0.25,-1.3,0.7,0.05,1.0)
        m.box('#f2cc8f',-1.05,0.16,0,0.55,0.06,4.4); m.box('#f2cc8f',1.05,0.16,0,0.55,0.06,4.4)
        mini_tree(m,-1.35,1.5,0.75); mini_tree(m,1.4,-1.6,0.8); mini_tree(m,-2.2,-0.4,0.65,'#2d6a4f')
        m.box('#f6e3c5',1.55,0.5,1.55,0.85,0.65,0.75); m.gable_roof('#d95f4b',1.55,0.83,1.55,1.05,0.45,0.95)
    elif kind=='tebing':
        tile(m,5.4,4.2,'#a7c49a')
        for i in range(5):
            m.box(['#868e96','#767f8a','#8d99ae','#6c757d','#7d8791'][i],
                  -0.5+0.16*i,0.42+i*0.6,-0.75,4.3-0.3*i,0.64,2.5-0.28*i)
        m.box(GRASS,-0.05,3.32,-0.75,3.1,0.16,1.45)
        mini_tree(m,-1.15,-0.95,0.85,'#2d6a4f'); mini_tree(m,0.85,-0.6,0.65)
        rock(m,-1.9,0.12,1.25,1.0); rock(m,0.4,0.12,1.55,0.75); rock(m,1.95,0.12,1.1,0.6)
        m.box(WATER,1.15,0.17,1.65,2.6,0.1,0.85)
    elif kind=='gua':
        tile(m,5.2,4.2,'#a7c49a')
        for i in range(4):
            m.box(['#767f8a','#868e96','#6c757d','#8d99ae'][i],0,0.5+i*0.62,-0.65,
                  4.5-0.45*i,0.66,2.9-0.4*i)
        m.box(GRASS,0,2.95,-0.65,3.1,0.18,1.7)
        # mulut gua gelap + bingkai batu
        m.box('#1a1a2e',0,0.95,0.83,1.55,1.7,0.22)
        m.box('#14142a',0,1.55,0.86,1.15,0.55,0.2)
        for sx in (-0.95,0.95): rock(m,sx,0.12,0.95,1.05)
        m.box(ROCK,0,2.0,0.9,2.15,0.42,0.5)
        m.box('#ffd94d',-0.3,0.55,0.98,0.13,0.13,0.06); m.box('#ffd94d',0.32,0.72,0.98,0.13,0.13,0.06)  # mata di gelap
        m.box('#f2cc8f',0,0.16,1.6,0.85,0.06,1.15)
        mini_tree(m,-1.95,0.75,0.85,'#2d6a4f'); mini_tree(m,2.0,0.6,0.7)
        for x,z in ((-1.35,1.55),(1.4,1.5)):
            m.box('#e63946',x,0.32,z,0.34,0.22,0.34); m.box('#f6e3c5',x,0.18,z,0.14,0.18,0.14)  # jamur
    elif kind=='air-terjun':
        tile(m,5.4,4.4)
        for i in range(4):
            m.box(['#767f8a','#868e96','#6c757d','#8d99ae'][i],0,0.5+i*0.68,-1.05,
                  4.7-0.4*i,0.72,2.2-0.35*i)
        m.box(GRASS,0,3.28,-1.05,3.4,0.16,1.3)
        m.box(WATER,0,3.38,-0.95,1.15,0.1,1.15)                    # sungai atas
        for i in range(5):                                          # tirai air bertingkat
            m.box(WATER if i%2==0 else '#a8d8f0',0,2.85-i*0.56,0.12+0.05*i,1.05,0.6,0.2)
        m.box(WHITE,0,0.42,0.42,1.5,0.3,0.55)                       # buih
        m.box(WATER,0,0.18,1.35,3.3,0.13,1.9)                       # kolam bawah
        m.box('#a8d8f0',-0.7,0.26,1.5,1.1,0.05,0.7); m.box('#a8d8f0',0.85,0.26,1.15,0.9,0.05,0.6)
        cloud(m,0,0.72,0.55,0.55,WHITE,'#dbe9f4')                   # kabut percikan
        mini_tree(m,-2.05,-0.5,0.95,'#2d6a4f'); mini_tree(m,2.1,-0.4,0.85)
        rock(m,-1.55,0.12,1.35,0.85); rock(m,1.65,0.12,1.5,0.7)
        rainbow(m,0,0.5,0.75,1.9)
    return m

# ---------- JALAN ----------
def lamp_post(m,x,z,h=2.3,arm=0.55,dirx=1):
    m.box(DARK,x,0.12+h/2,z,0.13,h,0.13); m.box(DARK,x,0.2,z,0.34,0.18,0.34)
    beam(m,DARK,(x,0.12+h,z),(x+dirx*arm,0.12+h+0.12,z),0.1)
    m.box(DARK,x+dirx*(arm+0.08),0.12+h+0.05,z,0.42,0.14,0.3)
    m.box('#ffd94d',x+dirx*(arm+0.08),0.12+h-0.06,z,0.34,0.12,0.24)

def jalan(kind):
    m=Mesh()
    if kind in ('aspal','aspal-belok','aspal-pertigaan'):
        tile(m,5.6,4.6)
        if kind=='aspal':
            m.box('#454a52',0,0.16,0,2.5,0.1,4.6)
            for i in range(4): m.box(WHITE,0,0.225,-1.75+i*1.15,0.16,0.03,0.62)
            for sx in (-1.18,1.18): m.box(WHITE,sx,0.225,0,0.1,0.03,4.6)
            lamp_post(m,-1.75,-1.5,dirx=1); lamp_post(m,1.75,1.4,dirx=-1)
            mini_tree(m,2.15,-1.7,0.8); mini_tree(m,-2.2,1.7,0.7)
        elif kind=='aspal-belok':
            m.box('#454a52',-1.15,0.16,-0.9,2.5,0.1,2.8)
            m.box('#454a52',0.55,0.16,1.05,4.5,0.1,2.5)
            for i in range(2): m.box(WHITE,-1.15,0.225,-1.8+i*1.1,0.16,0.03,0.6)
            for i in range(3): m.box(WHITE,0.2+i*1.15,0.225,1.05,0.62,0.03,0.16)
            m.box(WHITE,-2.32,0.225,-0.9,0.1,0.03,2.8); m.box(WHITE,0.55,0.225,2.22,4.5,0.03,0.1)
            lamp_post(m,0.55,-0.15,dirx=1); mini_tree(m,-2.2,1.75,0.85); mini_tree(m,2.3,-1.75,0.75)
        else:
            m.box('#454a52',0,0.16,-0.55,2.5,0.1,3.5)
            m.box('#454a52',0,0.16,1.55,5.6,0.1,2.2)
            for i in range(3): m.box(WHITE,0,0.225,-1.9+i*1.1,0.16,0.03,0.6)
            for i in range(4): m.box(WHITE,-2.05+i*1.35,0.225,1.55,0.65,0.03,0.16)
            lamp_post(m,-1.75,0.35,dirx=1); lamp_post(m,1.75,0.35,dirx=-1)
            mini_tree(m,-2.25,-1.8,0.75); mini_tree(m,2.3,-1.75,0.85)
    elif kind=='tanah':
        tile(m,5.4,4.4,'#a7c49a')
        m.box('#c68b4e',0,0.16,0,2.1,0.1,4.4)
        m.box('#b07a42',-0.55,0.215,0,0.42,0.03,4.4); m.box('#b07a42',0.55,0.215,0,0.42,0.03,4.4)
        rnd=random.Random(37)
        for _ in range(12):
            rock(m,rnd.choice((-1.45,1.45))+rnd.uniform(-0.25,0.25),0.12,rnd.uniform(-2,2),rnd.uniform(0.3,0.55))
        mini_tree(m,-2.1,-1.6,0.95); mini_tree(m,2.15,1.5,0.85); mini_tree(m,2.2,-1.8,0.65)
        for z in (-1.4,0,1.4):  # pagar kayu
            m.box(WOOD,-1.6,0.5,z,0.12,0.75,0.12)
        beam(m,WOOD,(-1.6,0.72,-1.7),(-1.6,0.72,1.7),0.09)
    elif kind=='setapak':
        tile(m,5.2,4.4)
        pts=[(-0.7,-2.0),(-0.25,-1.15),(0.35,-0.35),(0.15,0.5),(-0.3,1.3),(0.1,2.05)]
        for x,z in pts:
            m.box('#d9c7a7',x,0.16,z,0.95,0.09,0.8)
            m.box('#c9b48f',x+0.12,0.215,z-0.08,0.6,0.03,0.5)
        for x,z,c in ((-1.8,-1.5,'#ef476f'),(1.7,-0.9,'#ffd166'),(-1.9,0.8,'#ffffff'),(1.85,1.5,'#ff8fab')):
            m.box('#40916c',x,0.32,z,0.55,0.42,0.55); m.box(c,x,0.62,z,0.2,0.16,0.2)
        mini_tree(m,-2.05,-1.75,0.9); mini_tree(m,2.1,1.8,0.8)
        lamp_post(m,1.35,0.35,h=1.7,arm=0.4,dirx=-1)
    elif kind in ('jembatan-kayu','jembatan-batu','jembatan-gantung'):
        tile(m,6.0,4.4)
        m.box(WATER,0,0.17,0,1.9,0.12,4.4)
        m.box('#a8d8f0',0,0.25,1.2,1.1,0.05,1.0); m.box('#a8d8f0',0,0.25,-1.4,1.0,0.05,0.9)
        if kind=='jembatan-kayu':
            for i in range(7):  # papan melengkung
                x=-2.1+i*0.7; y=0.62+0.34*(1-(x/2.4)**2)
                m.box('#bc8a5f' if i%2==0 else '#a9744f',x,y,0,0.68,0.12,1.5)
            for sz in (-0.68,0.68):
                for x in (-2.1,-1.05,0,1.05,2.1):
                    y=0.62+0.34*(1-(x/2.4)**2)
                    m.box(WOOD,x,y+0.3,sz,0.11,0.62,0.11)
                beam(m,WOOD,(-2.2,1.05,sz),(0,1.5,sz),0.09); beam(m,WOOD,(0,1.5,sz),(2.2,1.05,sz),0.09)
            for sx in (-0.8,0.8): m.box(WOOD2,sx,0.35,0,0.3,0.7,1.3)
        elif kind=='jembatan-batu':
            for i in range(7):
                x=-2.1+i*0.7; y=0.66+0.4*(1-(x/2.4)**2)
                m.box('#9aa5b1' if i%2==0 else '#8d99ae',x,y,0,0.7,0.2,1.7)
                for sz in (-0.78,0.78): m.box('#767f8a',x,y+0.32,sz,0.68,0.45,0.16)
            for sx in (-1.15,1.15): m.box('#6c757d',sx,0.35,0,0.55,0.75,1.6)
            lamp_post(m,-2.35,1.05,h=1.8,arm=0.35,dirx=1); lamp_post(m,2.35,-1.05,h=1.8,arm=0.35,dirx=-1)
        else:
            for sx in (-2.55,2.55):
                for sz in (-0.75,0.75): m.box(WOOD2,sx,1.05,sz,0.24,1.9,0.24)
                m.box(WOOD,sx,2.02,0,0.3,0.18,1.8)
            for i in range(9):  # papan menggantung melengkung ke bawah
                x=-2.4+i*0.6; y=0.95-0.42*(1-(x/2.6)**2)
                m.box('#bc8a5f' if i%2==0 else '#a9744f',x,y,0,0.56,0.1,1.35)
            for sz in (-0.68,0.68):
                prev=None
                for i in range(11):
                    x=-2.55+i*0.51; y=1.95-0.75*(1-(x/2.7)**2)
                    if prev: beam(m,'#5f4127',prev,(x,y,sz),0.07)
                    prev=(x,y,sz)
                    if i%2==0: beam(m,'#5f4127',(x,y,sz),(x,0.98-0.42*(1-(x/2.6)**2),sz),0.05)
        mini_tree(m,-2.55,-1.7,0.8); mini_tree(m,2.6,1.65,0.75)
    elif kind=='trotoar':
        tile(m,5.8,4.2)
        m.box('#454a52',0,0.16,1.35,5.8,0.1,1.9)                    # aspal depan
        for i in range(4): m.box(WHITE,-2.1+i*1.4,0.225,1.35,0.7,0.03,0.15)
        m.box('#ced4da',0,0.24,-0.55,5.8,0.26,1.95)                 # trotoar
        for i in range(6): m.box('#adb5bd',-2.45+i*0.98,0.385,-0.55,0.06,0.03,1.95)
        m.box('#868e96',0,0.3,0.48,5.8,0.38,0.16)                   # kerb
        m.box(WHITE,0,0.42,0.48,5.8,0.1,0.17)
        lamp_post(m,-1.9,-0.9,dirx=1); lamp_post(m,1.9,-0.9,dirx=-1)
        mini_tree(m,0,-1.05,0.9)
        m.box('#40916c',-0.95,0.55,-1.05,0.8,0.5,0.7); m.box('#40916c',1.0,0.55,-1.05,0.8,0.5,0.7)
        m.box(WOOD,2.45,0.55,-0.35,0.95,0.1,0.42)                   # bangku
        m.box(WOOD,2.45,0.9,-0.58,0.95,0.42,0.09)
        m.box(DARK,2.1,0.35,-0.35,0.1,0.42,0.38); m.box(DARK,2.8,0.35,-0.35,0.1,0.42,0.38)
    elif kind=='zebra-cross':
        tile(m,5.8,4.6)
        m.box('#454a52',0,0.16,0,3.0,0.1,4.6)
        for i in range(5): m.box(WHITE,-1.05+i*0.53,0.225,0,0.34,0.03,1.9)  # zebra
        for z in (-1.65,1.65): m.box(WHITE,0,0.225,z,0.16,0.03,0.85)
        for sx in (-1.42,1.42): m.box(WHITE,sx,0.225,0,0.1,0.03,4.6)
        for sx in (-2.15,2.15):
            m.box('#ced4da',sx,0.24,0,1.25,0.26,4.6)
            m.box('#868e96',sx-0.55 if sx<0 else sx+0.55,0.3,0,0.14,0.38,4.6)
        # lampu lalu lintas
        m.box(DARK,-2.15,1.35,-1.5,0.13,2.5,0.13)
        m.box(DARK,-2.15,2.55,-1.5,0.42,1.05,0.34)
        for i,c in enumerate(('#e63946','#ffd94d','#57cc5e')):
            disc(m,c,-2.15,2.88-i*0.33,-1.31,0.11,0.06,10)
        lamp_post(m,2.15,1.6,dirx=-1)
        mini_tree(m,-2.25,1.75,0.7); mini_tree(m,2.3,-1.8,0.75)
    elif kind=='lampu-jalan':
        tile(m,3.6,3.0,'#b8b2a7')
        m.box('#454a52',0,0.16,1.0,3.6,0.1,1.0)
        lamp_post(m,-0.85,-0.15,h=2.9,arm=0.85,dirx=1)
        lamp_post(m,1.15,-0.15,h=2.9,arm=0.85,dirx=-1)
        m.box('#40916c',0.15,0.4,-0.95,1.15,0.55,0.8)
        mini_tree(m,-1.45,-1.0,0.7)
    elif kind=='lampu-taman':
        tile(m,3.4,3.0)
        m.box('#f2cc8f',0,0.16,0.75,3.4,0.08,1.1)
        for x in (-1.05,1.05):
            m.box(DARK,x,0.95,-0.25,0.12,1.7,0.12); m.box(DARK,x,0.2,-0.25,0.32,0.18,0.32)
            m.box('#ffd94d',x,1.95,-0.25,0.4,0.45,0.4)
            m.pyramid_roof(DARK,x,2.18,-0.25,0.62,0.35,0.62)
        m.box('#40916c',0,0.42,-0.95,1.3,0.6,0.75)
        m.box('#ef476f',-0.35,0.78,-0.8,0.15,0.15,0.15); m.box('#ffd166',0.4,0.8,-1.05,0.15,0.15,0.15)
    return m

# ---------- SAWAH ----------
def rice_clumps(m,x0,x1,z0,z1,y,color,seed,count=42,h=0.34):
    rnd=random.Random(seed)
    for _ in range(count):
        x=rnd.uniform(x0,x1); z=rnd.uniform(z0,z1)
        beam(m,color,(x,y,z),(x+rnd.uniform(-0.09,0.09),y+h,z+rnd.uniform(-0.09,0.09)),0.07,0.13)

def sawah(kind):
    m=Mesh()
    if kind in ('berair','hijau','menguning'):
        tile(m,6.0,4.8,'#8a6b48')
        plots=[(-1.55,-1.2),(1.55,-1.2),(-1.55,1.2),(1.55,1.2)]
        for idx,(cx,cz) in enumerate(plots):
            if kind=='berair':
                m.box('#7ec8e3',cx,0.2,cz,2.75,0.12,2.05)
                m.box('#cdeffd',cx-0.5,0.27,cz-0.35,1.1,0.03,0.55)
                rice_clumps(m,cx-1.2,cx+1.2,cz-0.85,cz+0.85,0.24,'#74c69d',40+idx,26,0.3)
            elif kind=='hijau':
                m.box('#57cc5e' if idx%2==0 else '#40916c',cx,0.2,cz,2.75,0.14,2.05)
                rice_clumps(m,cx-1.25,cx+1.25,cz-0.9,cz+0.9,0.26,'#74c69d' if idx%2==0 else '#95d5b2',50+idx,48,0.42)
            else:
                m.box('#f2c94c' if idx%2==0 else '#e8b93e',cx,0.2,cz,2.75,0.14,2.05)
                rice_clumps(m,cx-1.25,cx+1.25,cz-0.9,cz+0.9,0.26,'#ffd166',60+idx,48,0.45)
                rnd=random.Random(70+idx)
                for _ in range(14):  # bulir padi merunduk
                    x=cx+rnd.uniform(-1.2,1.2); z=cz+rnd.uniform(-0.85,0.85)
                    m.box('#e8a33d',x,0.72,z,0.13,0.2,0.13)
        # pematang keliling + tengah
        m.box('#a9744f',0,0.3,0,6.0,0.3,0.34); m.box('#a9744f',0,0.3,0,0.34,0.3,4.8)
        for sx in (-2.95,2.95): m.box('#a9744f',sx,0.3,0,0.3,0.3,4.8)
        for sz in (-2.35,2.35): m.box('#a9744f',0,0.3,sz,6.0,0.3,0.3)
        mini_tree(m,-2.75,-2.1,0.62,'#40916c')
    elif kind=='pematang':
        tile(m,6.0,4.4,'#57cc5e')
        m.box('#7ec8e3',-1.7,0.18,-0.9,2.6,0.1,2.4); m.box('#40916c',1.75,0.18,-0.9,2.5,0.12,2.4)
        m.box('#f2c94c',-1.7,0.18,1.45,2.6,0.12,1.3); m.box('#7ec8e3',1.75,0.18,1.45,2.5,0.1,1.3)
        # pematang utama jalan tanah di tengah + cabang
        m.box('#c68b4e',0,0.34,0,0.85,0.42,4.4); m.box('#d9a05f',0,0.57,0,0.7,0.08,4.4)
        m.box('#c68b4e',0,0.32,0.55,6.0,0.38,0.6); m.box('#d9a05f',0,0.53,0.55,6.0,0.07,0.48)
        rice_clumps(m,-2.9,-0.6,-1.95,0.15,0.22,'#74c69d',81,24,0.3)
        rice_clumps(m,0.6,2.9,-1.95,0.15,0.24,'#95d5b2',82,36,0.4)
        rice_clumps(m,-2.9,-0.6,0.95,2.0,0.24,'#ffd166',83,30,0.42)
        mini_tree(m,0.15,-1.95,0.72,'#40916c')
        m.box(WOOD,-0.55,0.75,1.75,0.1,0.85,0.1); m.box('#e63946',-0.3,1.05,1.75,0.45,0.28,0.04)  # bendera sawah
    elif kind=='irigasi':
        tile(m,6.0,4.6,'#57cc5e')
        m.box('#40916c',-1.85,0.18,0,2.1,0.12,4.6); m.box('#f2c94c',1.9,0.18,0,2.0,0.12,4.6)
        rice_clumps(m,-2.8,-0.95,-2.1,2.1,0.24,'#95d5b2',91,52,0.42)
        rice_clumps(m,1.0,2.8,-2.1,2.1,0.24,'#ffd166',92,52,0.45)
        # saluran irigasi beton tengah + air mengalir
        for sx in (-0.62,0.62): m.box('#adb5bd',sx,0.38,0,0.26,0.55,4.6)
        m.box(WATER,0,0.42,0,0.95,0.14,4.6)
        for i in range(4): m.box('#a8d8f0',0,0.5,-1.8+i*1.2,0.6,0.04,0.55)
        # pintu air
        m.box('#868e96',0,0.75,-1.55,1.5,0.28,0.3)
        m.box('#e63946',0,1.05,-1.55,0.16,0.5,0.16); disc(m,'#e63946',0,1.35,-1.55,0.24,0.1,10)
        # jembatan kecil menyeberang saluran
        for i in range(3): m.box('#bc8a5f',-0.55+i*0.55,0.72,1.35,0.52,0.1,0.85)
        mini_tree(m,-2.65,-2.0,0.68,'#40916c'); mini_tree(m,2.7,2.0,0.62)
    elif kind=='saung':
        tile(m,6.0,4.8,'#f2c94c')
        rice_clumps(m,-2.85,2.85,-2.2,2.2,0.14,'#ffd166',95,70,0.45)
        m.box('#a9744f',0,0.28,2.25,6.0,0.3,0.32); m.box('#a9744f',0,0.28,-2.25,6.0,0.3,0.32)
        # saung panggung bambu beratap jerami
        for sx in (-0.85,0.85):
            for sz in (-0.65,0.65): m.box(WOOD2,sx,0.65,sz-0.2,0.16,1.1,0.16)
        m.box('#c68b4e',0,1.25,-0.2,2.15,0.14,1.7)                    # lantai panggung
        for sx in (-0.95,0.95):
            for sz in (-0.85,0.45): m.box(WOOD,sx,1.95,sz,0.13,1.35,0.13)
        m.gable_roof('#d9a05f',0,2.62,-0.2,2.7,0.85,2.25)             # atap jerami
        m.gable_roof('#c68b4e',0,2.6,-0.2,2.78,0.3,2.33)
        m.box('#bc8a5f',0,1.72,-0.95,1.95,0.85,0.1)                   # dinding belakang anyaman
        m.box('#a9744f',-1.0,1.72,-0.2,0.1,0.85,1.6)
        m.box('#e8dcc3',0.35,1.42,0.1,0.95,0.08,0.75)                 # tikar
        m.box('#e63946',-0.55,1.52,-0.55,0.4,0.28,0.4)                # bekal/rantang
        beam(m,WOOD2,(1.15,0.15,0.75),(0.95,1.3,0.55),0.09)           # tangga
        beam(m,WOOD2,(1.15,0.15,0.15),(0.95,1.3,-0.05),0.09)
        for i in range(4):
            t=i/3; m.box(WOOD,1.15-0.2*t,0.35+0.85*t,0.45,0.1,0.07,0.65)
        # orang-orangan sawah
        m.box(WOOD2,-2.15,0.85,1.25,0.11,1.5,0.11)
        beam(m,WOOD2,(-2.7,1.3,1.25),(-1.6,1.3,1.25),0.09)
        m.box('#457b9d',-2.15,1.12,1.25,0.55,0.62,0.3)
        m.box('#f2cc8f',-2.15,1.68,1.25,0.36,0.36,0.36)
        m.pyramid_roof('#d9a05f',-2.15,1.86,1.25,0.72,0.32,0.72)      # caping
        mini_tree(m,2.65,-1.9,0.75,'#40916c')
    return m

ASSETS = {
 'langit': [
   ('langit-01-pagi', langit_pagi), ('langit-02-siang', langit_siang),
   ('langit-03-sore', langit_sore), ('langit-04-senja', langit_senja),
   ('langit-05-malam', langit_malam), ('langit-06-malam-purnama', langit_malam_purnama),
   ('langit-07-mendung', langit_mendung), ('langit-08-hujan', langit_hujan),
   ('langit-09-pelangi', langit_pelangi),
 ],
 'awan': [
   ('awan-01-kecil', lambda: awan(WHITE,'#dbe9f4',0.75)),
   ('awan-02-besar', lambda: awan(WHITE,'#dbe9f4',1.45)),
   ('awan-03-panjang', lambda: awan('#f8fbff','#cfe0ef',1.15)),
   ('awan-04-mendung', lambda: awan('#adb5bd','#868e96',1.3)),
   ('awan-05-senja', lambda: awan('#ffd9b8','#f2a65a',1.1)),
   ('awan-06-malam', lambda: awan('#3d4a7a','#2b3560',1.1)),
   ('awan-07-hujan', lambda: awan('#8d99ae','#6c7a8a',1.25,rain=True)),
 ],
 'benda-langit': [
   ('matahari', lambda: benda('matahari')),
   ('matahari-terbit', lambda: benda('matahari-terbit')),
   ('bulan-sabit', lambda: benda('bulan-sabit')),
   ('bulan-purnama', lambda: benda('bulan-purnama')),
   ('bintang', lambda: benda('bintang')),
   ('bintang-cluster', lambda: benda('bintang-cluster')),
   ('bintang-jatuh', lambda: benda('bintang-jatuh')),
   ('pelangi', lambda: benda('pelangi')),
 ],
 'burung': [
   ('burung-terbang', lambda: burung('terbang')),
   ('burung-terbang-turun', lambda: burung('terbang-turun')),
   ('kawanan-burung', lambda: burung('kawanan')),
   ('burung-hinggap', lambda: burung('hinggap')),
   ('merpati', lambda: burung('merpati')),
   ('gagak', lambda: burung('gagak')),
   ('burung-hantu', lambda: burung('hantu')),
   ('burung-camar', lambda: burung('camar')),
 ],
 'pohon': [
   ('pohon-besar', lambda: pohon('besar')), ('pohon-sedang', lambda: pohon('sedang')),
   ('pohon-kecil', lambda: pohon('kecil')), ('cemara', lambda: pohon('cemara')),
   ('cemara-kecil', lambda: pohon('cemara-kecil')), ('pinus-tinggi', lambda: pohon('pinus-tinggi')),
   ('palem', lambda: pohon('palem')), ('palem-miring', lambda: pohon('palem-miring')),
   ('beringin', lambda: pohon('beringin')), ('bambu-rumpun', lambda: pohon('bambu-rumpun')),
   ('pohon-berbunga-pink', lambda: pohon('berbunga-pink')), ('sakura', lambda: pohon('sakura')),
   ('flamboyan', lambda: pohon('flamboyan')), ('pohon-kering', lambda: pohon('kering')),
   ('pohon-buah-apel', lambda: pohon('buah-apel')), ('pohon-buah-jeruk', lambda: pohon('buah-jeruk')),
   ('pohon-musim-gugur', lambda: pohon('musim-gugur')), ('semak-bunga', lambda: pohon('semak-bunga')),
   ('bonsai', lambda: pohon('bonsai')),
 ],
 'alam': [
   ('bukit', lambda: alam('bukit')), ('bukit-bunga', lambda: alam('bukit-bunga')),
   ('gunung', lambda: alam('gunung')), ('gunung-salju', lambda: alam('gunung-salju')),
   ('gunung-berapi', lambda: alam('gunung-berapi')), ('jurang', lambda: alam('jurang')),
   ('lembah', lambda: alam('lembah')), ('tebing', lambda: alam('tebing')),
   ('gua', lambda: alam('gua')), ('air-terjun-alam', lambda: alam('air-terjun')),
 ],
 'jalan': [
   ('jalan-aspal', lambda: jalan('aspal')), ('jalan-aspal-belok', lambda: jalan('aspal-belok')),
   ('jalan-aspal-pertigaan', lambda: jalan('aspal-pertigaan')),
   ('jalan-tanah', lambda: jalan('tanah')), ('jalan-setapak', lambda: jalan('setapak')),
   ('jembatan-kayu', lambda: jalan('jembatan-kayu')), ('jembatan-batu', lambda: jalan('jembatan-batu')),
   ('jembatan-gantung', lambda: jalan('jembatan-gantung')),
   ('trotoar', lambda: jalan('trotoar')), ('zebra-cross', lambda: jalan('zebra-cross')),
   ('lampu-jalan', lambda: jalan('lampu-jalan')), ('lampu-taman', lambda: jalan('lampu-taman')),
 ],
 'sawah': [
   ('sawah-berair', lambda: sawah('berair')), ('sawah-hijau', lambda: sawah('hijau')),
   ('sawah-menguning', lambda: sawah('menguning')), ('sawah-pematang', lambda: sawah('pematang')),
   ('sawah-irigasi', lambda: sawah('irigasi')), ('saung-sawah', lambda: sawah('saung')),
 ],
}

KENNEY_TREES = ['tree_oak','tree_oak_fall','tree_oak_dark','tree_palm','tree_palmBend',
  'tree_pineTallA','tree_pineRoundA','tree_cone','tree_fat','tree_tall','tree_small',
  'tree_blocks','tree_detailed','tree_plateau','plant_bushLarge','plant_bush',
  'flower_redA','mushroom_redGroup','stump_round','log','cactus_tall','rock_largeA']

if __name__ == '__main__':
    total = 0; items = []
    for cat, lst in ASSETS.items():
        os.makedirs(os.path.join(ROOT, cat), exist_ok=True)
        for name, fn in lst:
            p = os.path.join(ROOT, cat, name + '.glb')
            write_glb(fn(), p, name)
            items.append({'n': name, 'cat': cat, 'url': f'{cat}/{name}.glb', 'label': name})
            print(cat, name, os.path.getsize(p)); total += 1
    # pendamping Kenney Nature Kit asli CC0 (pohon/batu/jamur)
    src = os.path.expanduser('~/workspace/asset-packs-background/kenney-nature/Models/GLTF format')
    dst = os.path.join(ROOT, 'kenney-nature'); os.makedirs(dst, exist_ok=True)
    for name in KENNEY_TREES:
        s = os.path.join(src, name + '.glb')
        if os.path.exists(s):
            shutil.copyfile(s, os.path.join(dst, name + '.glb'))
            items.append({'n': name, 'cat': 'kenney-nature',
                          'url': f'kenney-nature/{name}.glb', 'label': name})
            print('kenney-nature', name); total += 1
        else:
            print('MISSING', name)
    json.dump(items, open(os.path.join(ROOT, 'items.json'), 'w'), indent=1)
    print('TOTAL', total)
