#!/usr/bin/env python3
"""Stok aset bergaya Kenney Mini buatan sendiri: toko, ruko, gedung,
sungai/alam, jalan/kota, desa/sawah. Low-poly chunky, flat color, tile diorama."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'houses'))
from generate_houses import Mesh, write_glb, window, door

ROOT = os.path.dirname(os.path.abspath(__file__))
WHITE='#ffffff'; GLASS='#9fd8ef'; GRASS='#7fb069'; WOOD='#9c6644'; DARK='#343a40'

def tile(m,w=3.4,d=3.2,color=GRASS):
    m.box(color,0,0.06,0,w,0.12,d)
def sign(m,x,y,z,w,color):
    m.box(WHITE,x,y,z,w+0.1,0.42,0.08); m.box(color,x,y,z+0.03,w,0.34,0.08)
    for i in range(4): m.box(WHITE,x-w/2+0.28+i*(w-0.5)/3,y,z+0.09,0.16,0.07,0.03)
def awning(m,x,y,z,w,c1,c2='#ffffff'):
    n=6
    for i in range(n):
        m.box(c1 if i%2==0 else c2, x-w/2+(i+0.5)*w/n, y, z, w/n+0.01, 0.07, 0.62)
def glassfront(m,x,y,z,w,h):
    m.box(WHITE,x,y,z,w+0.1,h+0.1,0.06); m.box(GLASS,x,y,z+0.02,w,h,0.06)
    for i in range(1,4): m.box(WHITE,x-w/2+i*w/4,y,z+0.06,0.04,h,0.03)
def crate(m,x,y,z,c='#c68b4e'):
    m.box(c,x,y,z,0.42,0.42,0.42); m.box('#8a5a3b',x,y+0.22,z,0.46,0.05,0.46)
def tree(m,x,z,s=1.0,c='#40916c'):
    m.box('#7f4f24',x,0.12+0.35*s,z,0.18*s,0.7*s,0.18*s)
    m.box(c,x,0.12+1.05*s,z,0.85*s,0.75*s,0.85*s)
    m.box(c,x,0.12+1.5*s,z,0.6*s,0.5*s,0.6*s)
def lamp(m,x,z):
    m.box(DARK,x,0.85,z,0.09,1.5,0.09); m.box('#ffd94d',x,1.68,z,0.24,0.24,0.24)
    m.box(DARK,x,1.85,z,0.34,0.08,0.34)

# ---------- TOKO ----------
def toko(wall,roof,signc,awn,extra=''):
    m=Mesh(); tile(m)
    m.box('#d9d9d9',0,0.13,1.15,3.4,0.03,0.9)  # trotoar
    m.box(wall,0,0.12+0.75,-0.25,2.5,1.5,1.9)
    m.box(WHITE,0,0.19,-0.25,2.58,0.14,1.98)
    m.gable_roof(roof,0,1.62,-0.25,2.9,0.62,2.3)
    sign(m,0,1.42,0.74,1.9,signc)
    glassfront(m,-0.55,0.72,0.71,1.25,0.95)
    door(m,0.78,0.12,0.71,signc,0.44,1.05)
    awning(m,-0.55,1.3,0.98,1.45,awn)
    crate(m,1.35,0.33,0.95); crate(m,1.35,0.75,0.95,'#e07a5f')
    if extra=='meja':  # warung: meja + bangku depan
        m.box(WOOD,-0.7,0.5,1.25,1.1,0.08,0.5)
        for sx in (-1.15,-0.25): m.box(WOOD,sx,0.3,1.25,0.09,0.36,0.42)
        m.box('#e63946',-0.85,0.6,1.25,0.16,0.12,0.16); m.box('#ffd166',-0.5,0.6,1.25,0.16,0.12,0.16)
    if extra=='ban':   # bengkel: tumpukan ban
        for i in range(3): m.box(DARK,-1.35,0.28+i*0.3,0.95,0.5,0.28,0.5)
    if extra=='payung': # kafe
        m.box(WHITE,1.15,0.75,1.25,0.07,1.25,0.07)
        m.pyramid_roof(awn,1.15,1.35,1.25,1.15,0.4,1.15)
        m.box(WHITE,1.15,0.48,1.25,0.55,0.06,0.55)
    return m

# ---------- RUKO ----------
def ruko(wall,accent,signc,floors=2):
    m=Mesh(); tile(m,3.2,3.2,'#b8b2a7')
    m.box('#8d99ae',0,0.13,1.2,3.2,0.03,0.8)
    h=floors*1.05
    m.box(wall,0,0.12+h/2,-0.3,2.3,h,1.9)
    m.box(accent,0,0.12+h+0.09,-0.3,2.55,0.18,2.15)      # parapet
    sign(m,0,1.32,0.69,2.0,signc)
    # rolling door
    m.box('#adb5bd',-0.5,0.62,0.67,1.15,1.0,0.06)
    for i in range(5): m.box('#868e96',-0.5,0.25+i*0.19,0.71,1.15,0.045,0.03)
    door(m,0.72,0.12,0.66,accent,0.4,1.0)
    for f in range(1,floors):
        y=0.12+f*1.05+0.55
        window(m,-0.62,y,0.66,0.42,0.5); window(m,0.55,y,0.66,0.42,0.5)
        m.box(WHITE,0,0.12+f*1.05+0.08,0.78,2.0,0.07,0.3)  # balkon slab
        m.box('#ced4da',1.0,y-0.1,0.4,0.34,0.3,0.24)       # AC
    awning(m,-0.5,1.08,0.92,1.35,accent)
    return m

# ---------- GEDUNG ----------
def gedung(wall,accent,floors,cols,kind='kantor'):
    m=Mesh(); tile(m,3.6,3.4,'#a7c49a')
    m.box('#d9d9d9',0,0.13,1.25,3.6,0.03,0.85)
    h=floors*0.78; w=2.5
    m.box(wall,0,0.12+h/2,-0.3,w,h,1.9)
    m.box(accent,0,0.12+h+0.1,-0.3,w+0.3,0.2,2.2)
    for f in range(floors):
        y=0.12+f*0.78+0.44
        for c in range(cols):
            x=-w/2+(c+0.5)*w/cols
            if f==0 and abs(x)<0.45: continue
            m.box(WHITE,x,y,0.66,0.4,0.5,0.05); m.box(GLASS,x,y,0.69,0.32,0.42,0.05)
    door(m,0,0.12,0.66,accent,0.55,0.85)
    m.box(accent,0,1.12,0.85,1.3,0.09,0.55)  # kanopi lobi
    for sx in (-0.58,0.58): m.box(WHITE,sx,0.62,1.05,0.09,1.0,0.09)
    if kind=='rs':   # palang merah
        m.box(WHITE,0,0.12+h-0.35,0.7,0.62,0.62,0.07)
        m.box('#e63946',0,0.12+h-0.35,0.75,0.42,0.14,0.05)
        m.box('#e63946',0,0.12+h-0.35,0.75,0.14,0.42,0.05)
    if kind=='sekolah':
        sign(m,0,0.12+h-0.3,0.69,1.7,accent)
        m.box(WHITE,1.45,1.0,1.0,0.07,1.8,0.07); m.box('#e63946',1.68,1.72,1.0,0.42,0.26,0.03)
    if kind=='bank':
        for sx in (-1.0,-0.35,0.35,1.0): m.box(WHITE,sx,0.12+h/2,0.78,0.18,h,0.18)
        m.pyramid_roof(accent,0,0.12+h+0.18,-0.3,3.0,0.55,2.4)
    if kind=='hotel':
        sign(m,0,0.12+h-0.32,0.69,1.5,'#ffd166')
        for sx in (-1.35,1.35): tree(m,sx,1.1,0.8)
    tree(m,-1.5,0.9,0.85); lamp(m,1.55,1.25)
    return m

# ---------- SUNGAI & ALAM ----------
def sungai(kind):
    m=Mesh()
    if kind=='lurus':
        tile(m,3.6,3.6)
        m.box('#4cc9f0',0,0.14,0,1.5,0.06,3.6)
        m.box('#90e0ef',-0.3,0.18,-0.9,0.5,0.03,0.9); m.box('#90e0ef',0.35,0.18,0.8,0.45,0.03,0.8)
        for x,z in [(-1.15,-1.2),(1.2,0.4),(-1.25,1.1)]: m.box('#adb5bd',x,0.24,z,0.42,0.24,0.42)
        tree(m,-1.35,-1.35,0.9); tree(m,1.4,1.35,0.75,'#2a9d8f')
    elif kind=='belok':
        tile(m,3.6,3.6)
        m.box('#4cc9f0',-0.7,0.14,-0.7,1.5,0.06,2.2)
        m.box('#4cc9f0',0.55,0.14,0.75,2.5,0.06,1.5)
        m.box('#90e0ef',-0.7,0.18,-1.1,0.5,0.03,0.8); m.box('#90e0ef',0.9,0.18,0.75,0.8,0.03,0.45)
        tree(m,1.35,-1.35,0.9); tree(m,-1.4,1.4,0.7)
        m.box('#adb5bd',0.1,0.24,-0.15,0.45,0.24,0.45)
    elif kind=='jembatan-kayu':
        tile(m,3.8,3.4)
        m.box('#4cc9f0',0,0.14,0,3.8,0.06,1.5)
        for i in range(7): m.box('#c68b4e',-1.5+i*0.5,0.42,0,0.44,0.09,1.15)
        for sz in (-0.52,0.52):
            m.box(WOOD,0,0.78,sz,3.4,0.09,0.09)
            for sx in (-1.5,-0.5,0.5,1.5): m.box(WOOD,sx,0.6,sz,0.09,0.42,0.09)
        tree(m,-1.55,1.25,0.8); tree(m,1.55,-1.25,0.8)
    elif kind=='jembatan-batu':
        tile(m,3.8,3.4)
        m.box('#4cc9f0',0,0.14,0,3.8,0.06,1.5)
        m.box('#b8b2a7',0,0.45,0,3.4,0.22,1.25)
        for sz in (-0.58,0.58): m.box('#9a938a',0,0.72,sz,3.4,0.32,0.14)
        lamp(m,-1.55,0.95); lamp(m,1.55,-0.95)
    elif kind=='danau':
        tile(m,3.8,3.8)
        m.box('#4cc9f0',0,0.14,0.1,2.7,0.06,2.4)
        m.box('#90e0ef',-0.6,0.18,-0.4,0.9,0.03,0.5); m.box('#90e0ef',0.7,0.18,0.7,0.7,0.03,0.4)
        m.box('#e8dcc3',0,0.13,1.55,3.0,0.04,0.55)  # tepi pasir
        tree(m,-1.55,-1.45,0.95); tree(m,1.6,-1.3,0.75,'#2a9d8f')
        m.box('#ef476f',0.9,0.24,0.2,0.2,0.12,0.2)   # teratai
    elif kind=='air-terjun':
        tile(m,3.6,3.6)
        m.box('#8d99ae',0,0.85,-1.25,3.0,1.5,0.9)     # tebing
        m.box('#6c757d',-1.1,0.5,-1.0,0.8,0.8,0.7); m.box('#6c757d',1.15,0.42,-1.05,0.7,0.65,0.65)
        m.box('#4cc9f0',0,0.95,-0.72,0.95,1.55,0.14)  # jatuh air
        m.box('#caf0f8',0,0.2,-0.55,1.3,0.1,0.5)      # buih
        m.box('#4cc9f0',0,0.14,0.75,1.6,0.06,2.1)
        tree(m,-1.45,1.3,0.85); tree(m,1.5,1.2,0.7)
    elif kind=='dermaga-perahu':
        tile(m,3.8,3.6,'#e8dcc3')
        m.box('#4cc9f0',0,0.14,0.85,3.8,0.06,1.9)
        for i in range(5): m.box('#c68b4e',-0.25,0.34,-0.5+i*0.42,0.95,0.08,0.36)
        for sx,sz in [(-0.65,1.1),(0.15,1.1)]: m.box(WOOD,sx,0.2,sz,0.11,0.4,0.11)
        # perahu
        m.box('#e07a5f',1.05,0.32,0.95,0.62,0.3,1.5)
        m.box('#f2cc8f',1.05,0.5,0.95,0.5,0.08,1.3)
        m.box(WOOD,1.05,0.95,0.8,0.08,0.95,0.08)
        m.box(WHITE,1.05,1.05,1.12,0.04,0.75,0.6)     # layar
        crate(m,-1.3,0.33,-1.1); crate(m,-0.8,0.33,-1.15,'#2a9d8f')
    elif kind=='kolam-ikan':
        tile(m,3.6,3.4)
        m.box('#4cc9f0',0,0.16,0,2.6,0.1,2.0)
        m.box('#8a5a3b',0,0.14,1.12,2.85,0.16,0.24); m.box('#8a5a3b',0,0.14,-1.12,2.85,0.16,0.24)
        m.box('#8a5a3b',-1.42,0.14,0,0.24,0.16,2.0); m.box('#8a5a3b',1.42,0.14,0,0.24,0.16,2.0)
        for x,z in [(-0.7,0.3),(0.4,-0.4),(0.85,0.45)]: m.box('#ff9f1c',x,0.24,z,0.3,0.07,0.14)
        tree(m,-1.5,-1.35,0.8)
    return m

# ---------- JALAN & KOTA ----------
def jalan(kind):
    m=Mesh()
    if kind=='lurus':
        tile(m,3.6,3.6,'#a7c49a')
        m.box('#6b6f78',0,0.13,0,1.9,0.05,3.6)
        for i in range(4): m.box('#ffd94d',0,0.17,-1.5+i*1.0,0.13,0.03,0.5)
        lamp(m,-1.35,-1.2); lamp(m,1.35,1.2); tree(m,1.4,-1.35,0.75)
    elif kind=='pertigaan':
        tile(m,3.8,3.8,'#a7c49a')
        m.box('#6b6f78',0,0.13,-0.55,1.9,0.05,2.7)
        m.box('#6b6f78',0,0.135,1.05,3.8,0.05,1.7)
        for i in range(3): m.box('#ffd94d',0,0.17,-1.6+i*0.9,0.13,0.03,0.45)
        for i in range(4): m.box('#ffd94d',-1.55+i*1.05,0.175,1.05,0.5,0.03,0.13)
        lamp(m,-1.5,-0.1); tree(m,1.55,-1.4,0.85)
    elif kind=='halte':
        tile(m,3.6,3.2,'#b8b2a7')
        m.box('#6b6f78',0,0.13,1.15,3.6,0.05,0.95)
        for sx in (-1.15,1.15): m.box('#457b9d',sx,0.85,-0.35,0.11,1.45,0.11)
        m.box('#457b9d',0,1.62,-0.35,2.75,0.12,1.05)
        m.box(GLASS,0,0.95,-0.78,2.4,1.05,0.05)
        m.box(WOOD,0,0.55,-0.5,2.1,0.09,0.42)
        sign(m,0,1.95,-0.35,1.1,'#457b9d')
        tree(m,1.55,0.35,0.7)
    elif kind=='taman-kota':
        tile(m,3.8,3.8)
        m.box('#e8dcc3',0,0.13,0,0.8,0.04,3.8); m.box('#e8dcc3',0,0.135,0,3.8,0.04,0.8)
        m.box('#adb5bd',0,0.35,0,1.05,0.45,1.05)       # air mancur
        m.box('#4cc9f0',0,0.6,0,0.9,0.08,0.9)
        m.box('#adb5bd',0,0.85,0,0.22,0.55,0.22); m.box('#90e0ef',0,1.2,0,0.45,0.22,0.45)
        for x,z in [(-1.4,-1.4),(1.4,-1.4),(-1.4,1.4),(1.4,1.4)]: tree(m,x,z,0.8)
        lamp(m,-0.75,1.5); lamp(m,0.75,-1.5)
    elif kind=='pasar-tenda':
        tile(m,3.8,3.4,'#d9c7a7')
        for i,(x,c) in enumerate([(-1.15,'#e63946'),(0,'#2a9d8f'),(1.15,'#ffb703')]):
            for sx in (-0.5,0.5): m.box(WOOD,x+sx,0.6,-0.3,0.09,0.95,0.09)
            m.pyramid_roof(c,x,1.12,-0.3,1.35,0.5,1.35)
            m.box(WOOD,x,0.5,-0.1,1.1,0.09,0.75)
            crate(m,x-0.28,0.75,-0.1,'#ef476f'); crate(m,x+0.3,0.75,-0.1,'#ffd166')
        lamp(m,1.65,1.25)
    elif kind=='lapangan':
        tile(m,3.8,3.4,'#5da85f')
        m.box(WHITE,0,0.14,0,3.3,0.03,0.09); m.box(WHITE,-1.65,0.14,0,0.09,0.03,2.9); m.box(WHITE,1.65,0.14,0,0.09,0.03,2.9)
        m.box(WHITE,0,0.14,0,0.75,0.035,0.75)
        for sx in (-1.55,1.55):
            m.box(WHITE,sx,0.55,0,0.08,0.85,1.1); m.box(WHITE,sx,0.98,0,0.08,0.08,1.1)
        tree(m,-1.6,-1.45,0.75); tree(m,1.6,1.45,0.75)
    return m

# ---------- DESA & SAWAH ----------
def desa(kind):
    m=Mesh()
    if kind=='sawah':
        tile(m,3.8,3.6,'#8ac926')
        for i in range(3):
            z=-1.15+i*1.15
            m.box('#a7d46a' if i%2==0 else '#6a994e',0,0.16,z,3.5,0.09,0.95)
            for j in range(7): m.box('#386641',-1.5+j*0.5,0.3,z,0.1,0.22,0.1)
        m.box('#4cc9f0',0,0.14,1.68,3.8,0.05,0.28)  # saluran air
    elif kind=='saung':
        tile(m,3.4,3.2)
        for sx,sz in [(-0.85,-0.7),(0.85,-0.7),(-0.85,0.7),(0.85,0.7)]:
            m.box(WOOD,sx,0.62,sz,0.13,1.0,0.13)
        m.box('#c68b4e',0,0.32,0,2.0,0.12,1.7)       # panggung bambu
        m.pyramid_roof('#d9a441',0,1.15,0,2.5,0.75,2.2)  # atap jerami
        m.box('#e07a5f',-0.4,0.48,0.2,0.5,0.22,0.5)
        tree(m,1.4,-1.2,0.85); tree(m,-1.45,1.2,0.65,'#2a9d8f')
    elif kind=='lumbung':
        tile(m,3.4,3.2)
        for sx,sz in [(-0.7,-0.55),(0.7,-0.55),(-0.7,0.55),(0.7,0.55)]:
            m.box(WOOD,sx,0.35,sz,0.15,0.45,0.15)
        m.box('#bc8a5f',0,1.05,0,1.9,1.0,1.5)
        m.gable_roof('#5f4127',0,1.55,0,2.35,0.7,1.9)
        door(m,0,0.55,0.76,'#3e2a18',0.45,0.8)
        crate(m,1.25,0.33,0.9); crate(m,-1.25,0.33,0.9,'#ffd166')
    elif kind=='kandang':
        tile(m,3.6,3.4,'#c9b18c')
        m.box('#bc8a5f',-0.75,0.75,-0.55,1.7,1.25,1.5)
        m.gable_roof('#8a5a3b',-0.75,1.38,-0.55,2.05,0.55,1.85)
        m.box(DARK,-0.75,0.62,0.22,0.85,0.95,0.06)   # lubang kandang
        for i in range(6):  # pagar
            m.box(WOOD,-0.2+i*0.38,0.42,1.15,0.1,0.62,0.1)
        m.box(WOOD,0.75,0.62,1.15,2.1,0.09,0.07); m.box(WOOD,0.75,0.35,1.15,2.1,0.09,0.07)
        m.box('#f1faee',0.75,0.42,0.45,0.75,0.5,0.45)  # sapi mini
        m.box('#f1faee',1.25,0.62,0.45,0.34,0.36,0.36)
        m.box('#e8b4b8',1.25,0.5,0.45,0.36,0.18,0.3)
    elif kind=='sumur':
        tile(m,3.2,3.2)
        m.box('#adb5bd',0,0.42,0,1.05,0.62,1.05)
        m.box('#4cc9f0',0,0.72,0,0.82,0.06,0.82)
        for sx in (-0.55,0.55): m.box(WOOD,sx,1.0,0,0.12,1.15,0.12)
        m.gable_roof('#d95f4b',0,1.58,0,1.6,0.5,1.35)
        m.box(WOOD,0,1.35,0,1.15,0.13,0.13)          # gulungan
        m.box(DARK,0,1.02,0,0.045,0.6,0.045)
        m.box('#457b9d',0,0.82,0,0.3,0.28,0.3)       # ember
        tree(m,1.3,-1.2,0.85)
    elif kind=='kebun':
        tile(m,3.8,3.6,'#6a994e')
        for i,(x,z,c) in enumerate([(-1.3,-1.1,'#e63946'),(0,-1.2,'#ffb703'),(1.3,-1.1,'#ef476f'),
                                     (-1.3,0.9,'#ff9f1c'),(1.3,0.9,'#e63946')]):
            tree(m,x,z,0.95,'#40916c')
            for dx,dz in [(-0.3,0.35),(0.32,0.3),(0,0.45)]:
                m.box(c,x+dx,1.15,z+dz,0.15,0.15,0.15)
        m.box('#e8dcc3',0,0.13,0.15,0.75,0.04,3.4)
        crate(m,0.75,0.33,1.35)
    return m

ASSETS = {
 'toko': [
   ('toko-01-warung-makan', lambda: toko('#f6e3c5','#d95f4b','#e63946','#e63946','meja')),
   ('toko-02-kelontong',    lambda: toko('#a8cdea','#3d5a80','#2a9d8f','#2a9d8f')),
   ('toko-03-kafe',         lambda: toko('#ffc8dd','#7b5ea7','#7b5ea7','#ef476f','payung')),
   ('toko-04-bengkel',      lambda: toko('#ced4da','#343a40','#ffb703','#343a40','ban')),
   ('toko-05-apotek',       lambda: toko('#f1faee','#40916c','#40916c','#40916c')),
   ('toko-06-baju',         lambda: toko('#cdb4db','#ef476f','#ef476f','#7b5ea7')),
 ],
 'ruko': [
   ('ruko-01-2lantai-krem', lambda: ruko('#f6e3c5','#d95f4b','#e63946',2)),
   ('ruko-02-3lantai-biru', lambda: ruko('#a8cdea','#3d5a80','#3d5a80',3)),
   ('ruko-03-2lantai-hijau',lambda: ruko('#b7e4c7','#40916c','#40916c',2)),
   ('ruko-04-3lantai-abu',  lambda: ruko('#dee2e6','#6c757d','#e07a5f',3)),
   ('ruko-05-2lantai-pink', lambda: ruko('#ffc8dd','#ef476f','#7b5ea7',2)),
   ('ruko-06-3lantai-kuning',lambda: ruko('#f9d976','#9c6644','#d95f4b',3)),
 ],
 'gedung': [
   ('gedung-01-kantor',     lambda: gedung('#dbe7f3','#457b9d',4,4,'kantor')),
   ('gedung-02-apartemen',  lambda: gedung('#f6e3c5','#e07a5f',5,3,'kantor')),
   ('gedung-03-hotel',      lambda: gedung('#f1faee','#1d3557',5,4,'hotel')),
   ('gedung-04-sekolah',    lambda: gedung('#fff3d6','#e63946',3,4,'sekolah')),
   ('gedung-05-rumah-sakit',lambda: gedung('#ffffff','#40916c',4,4,'rs')),
   ('gedung-06-bank',       lambda: gedung('#e9e4d8','#9c6644',3,4,'bank')),
 ],
 'sungai-alam': [
   ('sungai-01-lurus',        lambda: sungai('lurus')),
   ('sungai-02-belok',        lambda: sungai('belok')),
   ('sungai-03-jembatan-kayu',lambda: sungai('jembatan-kayu')),
   ('sungai-04-jembatan-batu',lambda: sungai('jembatan-batu')),
   ('sungai-05-danau',        lambda: sungai('danau')),
   ('sungai-06-air-terjun',   lambda: sungai('air-terjun')),
   ('sungai-07-dermaga-perahu',lambda: sungai('dermaga-perahu')),
   ('sungai-08-kolam-ikan',   lambda: sungai('kolam-ikan')),
 ],
 'jalan-kota': [
   ('jalan-01-lurus',     lambda: jalan('lurus')),
   ('jalan-02-pertigaan', lambda: jalan('pertigaan')),
   ('jalan-03-halte',     lambda: jalan('halte')),
   ('jalan-04-taman-kota',lambda: jalan('taman-kota')),
   ('jalan-05-pasar-tenda',lambda: jalan('pasar-tenda')),
   ('jalan-06-lapangan',  lambda: jalan('lapangan')),
 ],
 'desa-sawah': [
   ('desa-01-sawah',  lambda: desa('sawah')),
   ('desa-02-saung',  lambda: desa('saung')),
   ('desa-03-lumbung',lambda: desa('lumbung')),
   ('desa-04-kandang',lambda: desa('kandang')),
   ('desa-05-sumur',  lambda: desa('sumur')),
   ('desa-06-kebun',  lambda: desa('kebun')),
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
