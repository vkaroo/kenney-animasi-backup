#!/usr/bin/env python3
"""Set ruangan interior bergaya Kenney Mini buatan sendiri: ruang tamu,
kamar tidur, dapur, ruang keluarga, kamar mandi, ruang kerja.
Low-poly chunky, flat color, diorama lantai + dinding belakang/kiri.
Properti satuan Kenney asli ada di kenney-furniture/ (Furniture Kit CC0)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'houses'))
from generate_houses import Mesh, write_glb

ROOT = os.path.dirname(os.path.abspath(__file__))
WHITE='#ffffff'; WOOD='#9c6644'; DWOOD='#7f4f24'; DARK='#343a40'; GLASS='#9fd8ef'
BOOKS=['#e63946','#ffb703','#2a9d8f','#457b9d','#ef476f','#7b5ea7']

def room(m, wall, floor, accent, tile=False):
    m.box(floor,0,0.06,0,3.8,0.12,3.4)                      # lantai
    if tile:
        for i in range(6):
            for j in range(5):
                if (i+j)%2==0: m.box(WHITE,-1.58+i*0.63,0.125,-1.27+j*0.63,0.6,0.02,0.6)
    else:
        for i in range(5): m.box(DWOOD,0,0.125,-1.36+i*0.68,3.8,0.02,0.05)  # garis papan
    m.box(wall,0,1.07,-1.66,3.8,1.9,0.12)                   # dinding belakang
    m.box(wall,-1.86,1.07,0,0.12,1.9,3.4)                   # dinding kiri
    m.box(accent,0,1.98,-1.66,3.8,0.14,0.16)                # lis atas
    m.box(accent,-1.86,1.98,0,0.16,0.14,3.4)
    m.box(WHITE,0,0.19,-1.58,3.8,0.14,0.05)                 # plint
    m.box(WHITE,-1.78,0.19,0,0.05,0.14,3.4)

def window_back(m,x,y,w=0.85,h=0.95,curtain='#ef476f'):
    m.box(WHITE,x,y,-1.58,w+0.12,h+0.12,0.06); m.box(GLASS,x,y,-1.56,w,h,0.06)
    m.box(WHITE,x,y,-1.52,0.05,h,0.03); m.box(WHITE,x,y,-1.52,w,0.05,0.03)
    m.box(curtain,x-w/2-0.02,y+0.08,-1.5,0.18,h+0.25,0.07)
    m.box(curtain,x+w/2+0.02,y+0.08,-1.5,0.18,h+0.25,0.07)
    m.box(DWOOD,x,y+h/2+0.18,-1.5,w+0.45,0.06,0.06)

def painting(m,x,y,w,h,c1,c2):
    m.box(DWOOD,x,y,-1.58,w+0.1,h+0.1,0.06); m.box(c1,x,y,-1.55,w,h,0.05)
    m.box(c2,x-w*0.18,y+h*0.12,-1.52,w*0.4,h*0.4,0.03)
    m.box(WHITE,x+w*0.22,y-h*0.18,-1.52,w*0.3,h*0.22,0.03)

def clock(m,x,y):
    m.box(DARK,x,y,-1.58,0.42,0.42,0.06); m.box(WHITE,x,y,-1.55,0.34,0.34,0.05)
    m.box(DARK,x,y+0.07,-1.52,0.045,0.16,0.03); m.box(DARK,x+0.06,y,-1.52,0.14,0.045,0.03)

def rug(m,x,z,w,d,c1,c2):
    m.box(c1,x,0.135,z,w,0.03,d); m.box(c2,x,0.15,z,w-0.35,0.03,d-0.35)

def sofa(m,x,z,c,w=1.7,facing=1):
    """facing=1 hadap kamera(+z), -1 membelakangi kamera."""
    m.box(c,x,0.34,z,w,0.42,0.72)                           # dudukan
    m.box(c,x,0.72,z-facing*0.3,w,0.75,0.2)                 # sandaran
    for sx in (-1,1): m.box(c,x+sx*(w/2-0.11),0.55,z,0.22,0.62,0.72)  # lengan
    for i in range(2):
        cx=x+(i-0.5)*(w-0.5)/1.0*0.52
        m.box(WHITE,cx,0.58,z+facing*0.08,0.34,0.3,0.14)    # bantal
    for sx in (-1,1):
        for sz in (-1,1): m.box(DWOOD,x+sx*(w/2-0.18),0.16,z+sz*0.26,0.09,0.14,0.09)

def armchair(m,x,z,c,facing=1):
    sofa(m,x,z,c,0.85,facing)

def table(m,x,z,w=1.0,d=0.55,h=0.42,c=WOOD):
    m.box(c,x,h,z,w,0.08,d)
    for sx in (-1,1):
        for sz in (-1,1): m.box(DWOOD,x+sx*(w/2-0.08),h/2+0.06,z+sz*(d/2-0.08),0.08,h-0.02,0.08)

def chair(m,x,z,c,facing=1):
    m.box(c,x,0.42,z,0.45,0.08,0.45)
    m.box(c,x,0.78,z-facing*0.2,0.45,0.7,0.09)
    for sx in (-1,1):
        for sz in (-1,1): m.box(DWOOD,x+sx*0.17,0.24,z+sz*0.17,0.07,0.34,0.07)

def tv(m,x,y,z,w=1.25,screen='#4361ee'):
    m.box(DARK,x,y,z,w,0.72,0.08); m.box(screen,x,y,z+0.05,w-0.14,0.58,0.04)
    m.box(WHITE,x-w*0.22,y+0.1,z+0.08,0.3,0.2,0.02); m.box('#ffd166',x+w*0.25,y-0.12,z+0.08,0.24,0.16,0.02)

def shelf(m,x,z,w=0.95,h=1.45,c=WOOD,books=True):
    for sx in (-1,1): m.box(c,x+sx*(w/2-0.05),0.12+h/2,z,0.1,h,0.34)
    for i in range(4):
        y=0.18+i*(h-0.15)/3
        m.box(c,x,y,z,w,0.07,0.34)
        if books and i<3:
            for j in range(5):
                m.box(BOOKS[(i*2+j)%6],x-w/2+0.2+j*0.15,y+0.19,z,0.11,0.3,0.22)

def lamp_floor(m,x,z,c='#ffd166'):
    m.box(DARK,x,0.16,z,0.34,0.08,0.34); m.box(DARK,x,0.75,z,0.07,1.15,0.07)
    m.box(c,x,1.48,z,0.44,0.4,0.44)

def lamp_table(m,x,y,z,c='#ffd166'):
    m.box(DARK,x,y+0.03,z,0.2,0.06,0.2); m.box(DARK,x,y+0.2,z,0.05,0.3,0.05)
    m.box(c,x,y+0.45,z,0.32,0.28,0.32)

def plant(m,x,z,s=1.0):
    m.box('#c1666b',x,0.12+0.17*s,z,0.36*s,0.34*s,0.36*s)
    m.box('#40916c',x,0.12+0.62*s,z,0.55*s,0.55*s,0.55*s)
    m.box('#52b788',x,0.12+1.0*s,z,0.38*s,0.4*s,0.38*s)

def bed(m,x,z,c,w=1.5):
    m.box(DWOOD,x,0.3,z,w+0.15,0.35,2.0)                    # rangka
    m.box(WHITE,x,0.52,z,w,0.18,1.9)                        # kasur
    m.box(c,x,0.6,z+0.32,w,0.14,1.25)                       # selimut
    m.box(DWOOD,x,0.78,z-0.95,w+0.15,1.15,0.14)             # kepala ranjang
    for sx in (-1,1): m.box(WHITE,x+sx*w*0.24,0.66,z-0.68,w*0.38,0.14,0.42)

def wardrobe(m,x,z,c,w=1.1,h=1.75):
    m.box(c,x,0.12+h/2,z,w,h,0.5)
    m.box(DWOOD,x,0.12+h+0.05,z,w+0.1,0.1,0.56)
    m.box(WHITE,x,0.12+h/2,z+0.26,0.04,h-0.2,0.03)
    for sx in (-1,1): m.box('#ffd94d',x+sx*0.09,1.0,z+0.28,0.05,0.16,0.04)

def counter(m,x,z,w,cab='#40916c',top=WHITE):
    m.box(cab,x,0.52,z,w,0.8,0.62); m.box(top,x,0.96,z,w+0.06,0.08,0.68)
    n=max(1,int(w/0.55))
    for i in range(n):
        cx=x-w/2+(i+0.5)*w/n
        m.box(DARK,cx,0.82,z+0.33,0.22,0.04,0.03)

def stove(m,x,z):
    m.box('#495057',x,0.52,z,0.72,0.8,0.62); m.box(DARK,x,0.95,z,0.72,0.06,0.62)
    for sx in (-0.18,0.18):
        for sz in (-0.15,0.15): m.box('#868e96',x+sx,1.0,z+sz,0.2,0.04,0.2)
    m.box('#212529',x,0.5,z+0.32,0.52,0.42,0.04); m.box('#adb5bd',x,0.78,z+0.34,0.56,0.05,0.04)
    m.box('#adb5bd',x-0.12,1.18,z-0.05,0.3,0.34,0.3)        # panci
    m.box(DARK,x-0.12,1.38,z-0.05,0.34,0.06,0.34)

def fridge(m,x,z,c='#ced4da',h=1.7):
    m.box(c,x,0.12+h/2,z,0.75,h,0.68)
    m.box(DARK,x,0.12+h*0.68,z+0.35,0.75,0.04,0.03)
    m.box('#868e96',x+0.26,0.12+h*0.8,z+0.37,0.05,0.3,0.04)
    m.box('#868e96',x+0.26,0.12+h*0.5,z+0.37,0.05,0.42,0.04)
    m.box('#e63946',x-0.15,0.12+h*0.85,z+0.36,0.1,0.1,0.03)

def sink_unit(m,x,z,cab='#457b9d'):
    counter(m,x,z,0.95,cab)
    m.box('#adb5bd',x,0.98,z,0.62,0.07,0.44); m.box('#6c757d',x,0.99,z,0.5,0.05,0.34)
    m.box('#868e96',x,1.18,z-0.24,0.07,0.36,0.07); m.box('#868e96',x,1.34,z-0.1,0.07,0.06,0.32)

def desk(m,x,z,c=WOOD):
    table(m,x,z,1.5,0.65,0.72,c)
    m.box(c,x-0.52,0.42,z,0.42,0.58,0.55)                   # laci
    for i in range(3): m.box(DARK,x-0.52,0.28+i*0.18,z+0.29,0.2,0.04,0.03)

def computer(m,x,y,z):
    m.box(DARK,x,y+0.32,z,0.72,0.48,0.06); m.box('#4cc9f0',x,y+0.32,z+0.04,0.62,0.38,0.03)
    m.box(DARK,x,y+0.04,z,0.3,0.07,0.2)
    m.box(WHITE,x,y+0.02,z+0.3,0.62,0.04,0.22)              # keyboard
    m.box(DARK,x+0.45,y+0.03,z+0.3,0.11,0.05,0.16)          # mouse

def toilet(m,x,z,square=False):
    m.box(WHITE,x,0.72,z-0.28,0.52,0.62,0.2)                # tangki
    m.box(WHITE,x,0.38,z+0.05,0.5 if square else 0.46,0.5,0.62)
    m.box('#dee2e6',x,0.66,z+0.05,0.54,0.07,0.66)

# ---------- RUANG TAMU ----------
def ruang_tamu(v):
    m=Mesh()
    if v==1:
        room(m,'#f6e3c5','#c68b4e','#d95f4b')
        window_back(m,-1.15,1.3,curtain='#e63946')
        painting(m,0.75,1.42,0.85,0.6,'#90e0d0','#e63946'); clock(m,1.55,1.45)
        rug(m,0,0.35,2.3,1.5,'#e63946','#f6e3c5')
        sofa(m,-0.35,0.15,'#2a9d8f',1.9,1); armchair(m,1.25,0.25,'#ffb703',1)
        table(m,-0.3,0.95,1.05,0.5,0.4)
        m.box('#e63946',-0.55,0.5,0.95,0.3,0.09,0.22); m.box(WHITE,0.05,0.52,0.95,0.16,0.16,0.16)
        lamp_floor(m,-1.5,-0.55); plant(m,1.55,-0.9)
        shelf(m,1.45,-1.28,0.7,1.3)
    else:
        room(m,'#dbe7f3','#bc8a5f','#457b9d')
        tv(m,0.1,1.35,-1.52,1.45,'#3a0ca3')
        m.box(WOOD,0.1,0.42,-1.3,1.7,0.55,0.42)             # bufet TV
        for sx in (-0.42,0.42): m.box(DARK,0.1+sx,0.42,-1.08,0.6,0.34,0.03)
        window_back(m,-1.35,1.35,0.65,0.9,'#457b9d')
        rug(m,0.05,0.15,2.4,1.7,'#457b9d','#a8cdea')
        sofa(m,0.05,0.75,'#7b5ea7',2.0,-1)
        table(m,0.05,-0.15,1.0,0.5,0.38)
        armchair(m,-1.35,0.1,'#ef476f',1)
        lamp_floor(m,1.55,0.55,'#a8cdea'); plant(m,1.55,-1.05,0.85)
        m.box(DARK,1.25,0.55,-1.3,0.3,0.85,0.34)            # speaker
        m.box('#ffd166',1.25,0.72,-1.12,0.18,0.18,0.03)
    return m

# ---------- KAMAR TIDUR ----------
def kamar_tidur(v):
    m=Mesh()
    if v==1:
        room(m,'#e8dff5','#c68b4e','#7b5ea7')
        window_back(m,1.2,1.35,curtain='#7b5ea7')
        painting(m,-0.35,1.5,0.7,0.5,'#ffc8dd','#7b5ea7')
        rug(m,-0.45,0.55,2.0,1.4,'#cdb4db','#ffffff')
        bed(m,-0.55,-0.35,'#7b5ea7',1.55)
        wardrobe(m,1.25,-1.28,'#9c6644',1.05)
        table(m,-1.5,-1.15,0.45,0.42,0.5); lamp_table(m,-1.5,0.54,-1.15,'#ffc8dd')
        plant(m,1.6,0.65,0.8)
    else:  # kamar anak
        room(m,'#fff3d6','#e8c39e','#ffb703')
        window_back(m,-1.2,1.35,0.75,0.9,'#ffb703')
        rug(m,0.25,0.6,1.7,1.2,'#4cc9f0','#ffffff')
        bed(m,-1.05,-0.35,'#e63946',1.05)
        # boneka beruang mini di kasur
        m.box('#bc8a5f',-1.05,0.82,-0.75,0.3,0.34,0.24); m.box('#bc8a5f',-1.05,1.12,-0.75,0.26,0.26,0.24)
        for sx in (-0.13,0.13): m.box('#bc8a5f',-1.05+sx,1.3,-0.75,0.11,0.11,0.1)
        desk(m,0.85,-1.15); chair(m,0.85,-0.55,'#2a9d8f',-1)
        m.box(WHITE,0.7,0.8,-1.15,0.42,0.05,0.3); lamp_table(m,1.35,0.76,-1.25,'#4cc9f0')
        shelf(m,1.55,-0.2,0.62,1.25,'#e07a5f')
        for i,c in enumerate(['#e63946','#ffd166','#2a9d8f']):
            m.box(c,-0.15+i*0.34,0.3,1.15,0.3,0.3,0.3)      # balok mainan
    return m

# ---------- DAPUR ----------
def dapur(v):
    m=Mesh()
    if v==1:
        room(m,'#e6f4ea','#d9d9d9','#40916c',tile=True)
        window_back(m,0.35,1.42,0.8,0.8,'#40916c')
        counter(m,-1.05,-1.28,1.25,'#40916c')
        stove(m,0.05,-1.28); sink_unit(m,0.95,-1.28,'#40916c')
        fridge(m,1.62,-1.15,'#ced4da')
        for x in (-1.25,-0.55):                              # kabinet atas
            m.box('#74c69d',x,1.62,-1.4,0.62,0.55,0.36)
        m.box(DARK,-0.9,0.72,-1.28,0.34,0.42,0.4)            # microwave di counter
        m.box(GLASS,-0.9,0.72,-1.06,0.24,0.28,0.03)
        table(m,-0.55,0.75,1.25,0.75,0.68)                   # meja makan
        chair(m,-1.15,0.75,'#e07a5f',1); chair(m,0.05,0.75,'#e07a5f',1)
        chair(m,-0.55,0.05,'#ffb703',1)
        for sx in (-0.85,-0.25): m.box(WHITE,sx,0.76,0.75,0.3,0.04,0.3)
        plant(m,1.55,0.85,0.9)
    else:
        room(m,'#fdeeda','#c68b4e','#e07a5f')
        counter(m,-0.85,-1.28,1.9,'#e07a5f','#343a40')
        sink_unit(m,-1.35,-1.28,'#e07a5f'); stove(m,0.35,-1.28)
        fridge(m,1.25,-1.18,'#e63946',1.55)
        m.box('#868e96',0.35,1.72,-1.45,0.8,0.35,0.4)        # cooker hood
        shelf(m,-1.55,-0.35,0.6,1.35,'#9c6644')              # rak bumbu/piring
        # island dapur + stool bar
        counter(m,0.15,0.45,1.7,'#343a40',WOOD)
        for sx in (-0.45,0.15,0.75):
            m.box('#ffb703',sx,0.68,1.12,0.4,0.09,0.4)
            m.box(DARK,sx,0.38,1.12,0.09,0.55,0.09); m.box(DARK,sx,0.15,1.12,0.34,0.06,0.34)
        m.box('#e63946',-0.3,1.1,0.45,0.34,0.2,0.34)         # mangkuk buah
        for dx,c in [(-0.08,'#ffb703'),(0.1,'#e63946'),(0,'#8ac926')]:
            m.box(c,-0.3+dx,1.26,0.45,0.13,0.13,0.13)
        clock(m,1.55,1.6)
    return m

# ---------- RUANG KELUARGA ----------
def ruang_keluarga(v):
    m=Mesh()
    if v==1:
        room(m,'#f6e3c5','#bc8a5f','#e07a5f')
        tv(m,-0.25,1.32,-1.52,1.7,'#2a9d8f')
        m.box(DWOOD,-0.25,0.38,-1.3,2.0,0.5,0.42)
        shelf(m,1.4,-1.28,0.75,1.5)
        rug(m,-0.25,0.3,2.6,1.8,'#e07a5f','#f6e3c5')
        sofa(m,-0.65,0.85,'#e63946',1.9,-1)
        armchair(m,1.05,0.55,'#ffb703',-1)
        table(m,-0.35,-0.05,1.1,0.55,0.38)
        m.box(DARK,-0.35,0.46,-0.05,0.34,0.05,0.24)          # remote/joystick
        lamp_floor(m,-1.55,0.75); plant(m,1.6,0.9)
    else:  # lesehan santai
        room(m,'#e6f4ea','#c68b4e','#40916c')
        window_back(m,1.15,1.35,curtain='#40916c')
        painting(m,-0.75,1.45,0.9,0.62,'#a7d46a','#e63946'); clock(m,0.25,1.55)
        rug(m,0,0.35,2.9,2.0,'#40916c','#b7e4c7')
        sofa(m,-1.05,-0.85,'#2a9d8f',1.55,1)
        for i,c in enumerate(['#ffb703','#ef476f','#4cc9f0','#e63946']):
            m.box(c,-0.75+i*0.55,0.28,0.85,0.46,0.24,0.46)   # bantal duduk lesehan
        table(m,0.15,0.05,1.25,0.65,0.34,DWOOD)
        m.box(WHITE,-0.15,0.42,0.05,0.34,0.05,0.26); m.box('#e63946',0.45,0.45,0.05,0.18,0.14,0.18)
        shelf(m,1.5,-1.28,0.7,1.4); lamp_floor(m,-1.55,0.7,'#b7e4c7')
        plant(m,1.6,0.75,1.05)
    return m

# ---------- KAMAR MANDI ----------
def kamar_mandi(v):
    m=Mesh()
    if v==1:
        room(m,'#d8f0f5','#ffffff','#4cc9f0',tile=True)
        window_back(m,1.3,1.55,0.6,0.6,'#4cc9f0')
        # bathtub
        m.box(WHITE,-0.85,0.42,-1.05,1.85,0.6,0.85)
        m.box('#90e0ef',-0.85,0.7,-1.05,1.62,0.1,0.64)
        m.box('#868e96',-1.62,0.95,-1.05,0.08,0.5,0.08); m.box('#868e96',-1.45,1.18,-1.05,0.4,0.07,0.08)
        m.box('#ffd166',-0.35,0.82,-1.05,0.2,0.14,0.16)      # bebek karet
        toilet(m,0.75,-1.15)
        # wastafel + cermin
        m.box('#457b9d',1.5,0.5,-1.28,0.68,0.76,0.52)
        m.box(WHITE,1.5,0.92,-1.28,0.62,0.09,0.46); m.box('#adb5bd',1.5,0.95,-1.28,0.44,0.05,0.32)
        m.box(WHITE,1.5,1.5,-1.58,0.6,0.75,0.06); m.box(GLASS,1.5,1.5,-1.55,0.5,0.65,0.05)
        rug(m,-0.5,0.35,1.6,0.8,'#4cc9f0','#ffffff')
        m.box('#ef476f',-1.72,1.25,-0.1,0.06,0.75,0.5)       # handuk di dinding kiri
        plant(m,1.6,0.7,0.7)
    else:
        room(m,'#e8f6f0','#ffffff','#2a9d8f',tile=True)
        # shower kaca pojok kiri
        m.box('#adb5bd',-1.25,0.18,-1.05,1.05,0.12,1.05)
        m.box(GLASS,-0.72,1.05,-1.05,0.05,1.65,1.05); m.box(GLASS,-1.25,1.05,-0.52,1.05,1.65,0.05)
        m.box('#868e96',-1.55,1.78,-1.35,0.08,0.35,0.08); m.box('#868e96',-1.3,1.92,-1.2,0.34,0.07,0.34)
        toilet(m,-0.05,-1.15,square=True)
        m.box('#2a9d8f',0.72,0.5,-1.28,0.68,0.76,0.52)       # kabinet wastafel
        m.box(WHITE,0.72,0.92,-1.28,0.62,0.09,0.46)
        m.box(WHITE,0.72,1.52,-1.58,0.62,0.72,0.06); m.box(GLASS,0.72,1.52,-1.55,0.52,0.62,0.05)
        # mesin cuci
        m.box(WHITE,1.48,0.62,-1.15,0.78,1.0,0.7)
        m.box(DARK,1.48,0.58,-0.79,0.52,0.52,0.04); m.box(GLASS,1.48,0.58,-0.76,0.4,0.4,0.03)
        m.box('#adb5bd',1.48,1.02,-0.79,0.6,0.1,0.03)
        rug(m,0.35,0.3,1.8,0.85,'#2a9d8f','#ffffff')
        m.box('#ffb703',-1.72,1.3,0.55,0.06,0.7,0.48)        # handuk
        m.box('#495057',1.6,0.38,0.55,0.4,0.52,0.4)          # keranjang cucian
        m.box(WHITE,1.6,0.68,0.55,0.34,0.14,0.34)
    return m

# ---------- RUANG KERJA ----------
def ruang_kerja(v):
    m=Mesh()
    if v==1:
        room(m,'#e9e4d8','#bc8a5f','#9c6644')
        window_back(m,1.25,1.38,0.8,0.95,'#9c6644')
        clock(m,-1.45,1.6)
        desk(m,-0.45,-1.12); computer(m,-0.45,0.76,-1.28)
        chair(m,-0.45,-0.42,'#343a40',-1)
        shelf(m,-1.5,-0.55,0.62,1.5)
        lamp_table(m,0.12,0.76,-1.28,'#ffd166')
        rug(m,-0.3,0.35,2.2,1.5,'#9c6644','#e9e4d8')
        armchair(m,1.25,0.45,'#2a9d8f',1); plant(m,1.6,-0.85,0.9)
        painting(m,-0.45,1.62,0.75,0.42,'#457b9d','#ffd166')
    else:
        room(m,'#dbe7f3','#c68b4e','#343a40')
        # papan tulis / corkboard
        m.box(DWOOD,-0.55,1.42,-1.58,1.5,0.85,0.06); m.box('#f6e3c5',-0.55,1.42,-1.55,1.38,0.73,0.05)
        for i,c in enumerate(BOOKS):
            m.box(c,-1.05+(i%3)*0.48,1.58-(i//3)*0.34,-1.51,0.3,0.24,0.03)
        desk(m,0.75,-1.12,'#343a40')
        m.box(DARK,0.75,0.84,-1.18,0.55,0.36,0.05); m.box('#4cc9f0',0.75,0.84,-1.15,0.47,0.28,0.03)  # laptop
        m.box('#adb5bd',0.75,0.78,-0.95,0.55,0.04,0.34)
        chair(m,0.75,-0.42,'#e63946',-1)
        shelf(m,1.55,-1.28,0.62,1.55,'#343a40')
        sofa(m,-1.0,0.55,'#457b9d',1.45,1)
        table(m,-1.0,1.25,0.9,0.45,0.36)
        lamp_floor(m,-1.62,-0.75,'#a8cdea'); plant(m,1.6,0.8,0.85)
        rug(m,0.2,0.5,2.5,1.6,'#343a40','#a8cdea')
    return m

ASSETS = {
 'ruang-tamu': [
   ('tamu-01-sofa-lukisan', lambda: ruang_tamu(1)),
   ('tamu-02-tv-bufet',     lambda: ruang_tamu(2)),
 ],
 'kamar-tidur': [
   ('tidur-01-ranjang-besar', lambda: kamar_tidur(1)),
   ('tidur-02-kamar-anak',    lambda: kamar_tidur(2)),
 ],
 'dapur': [
   ('dapur-01-meja-makan', lambda: dapur(1)),
   ('dapur-02-island-bar', lambda: dapur(2)),
 ],
 'ruang-keluarga': [
   ('keluarga-01-tv-besar', lambda: ruang_keluarga(1)),
   ('keluarga-02-lesehan',  lambda: ruang_keluarga(2)),
 ],
 'kamar-mandi': [
   ('mandi-01-bathtub',       lambda: kamar_mandi(1)),
   ('mandi-02-shower-cuci',   lambda: kamar_mandi(2)),
 ],
 'ruang-kerja': [
   ('kerja-01-meja-komputer', lambda: ruang_kerja(1)),
   ('kerja-02-papan-laptop',  lambda: ruang_kerja(2)),
 ],
}

if __name__ == '__main__':
    total = 0
    for cat, items in ASSETS.items():
        os.makedirs(os.path.join(ROOT, cat), exist_ok=True)
        for name, fn in items:
            p = os.path.join(ROOT, cat, name + '.glb')
            write_glb(fn(), p, name)
            print(cat, name, os.path.getsize(p)); total += 1
    print('TOTAL', total)
