#!/usr/bin/env python3
"""Kendaraan bergaya Kenney Mini buatan sendiri: mobil, motor matic/sport/
bebek, sepeda, becak, angkot, truk, bus, perahu. Low-poly chunky, flat color.
Sumbu panjang = X, depan kendaraan ke +X, origin di tanah tengah."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'houses'))
from generate_houses import Mesh, write_glb

ROOT = os.path.dirname(os.path.abspath(__file__))
WHITE='#ffffff'; DARK='#343a40'; GLASS='#9fd8ef'; WOOD='#9c6644'; DWOOD='#7f4f24'
TIRE='#212529'; HUB='#ced4da'; LIGHT='#ffd94d'; RED='#e63946'

def wheel(m,x,z,r=0.3,w=0.22):
    """Roda silinder sumbu Z (8 sisi, chunky)."""
    n=8; pts=[(x+r*math.cos(i*2*math.pi/n), r+r*math.sin(i*2*math.pi/n)) for i in range(n)]
    for i in range(n):
        a=pts[i]; b=pts[(i+1)%n]
        m.quad(TIRE,(a[0],a[1],z-w/2),(b[0],b[1],z-w/2),(b[0],b[1],z+w/2),(a[0],a[1],z+w/2))
        m.tri(TIRE,(x,r,z+w/2),(a[0],a[1],z+w/2),(b[0],b[1],z+w/2))
        m.tri(TIRE,(x,r,z-w/2),(b[0],b[1],z-w/2),(a[0],a[1],z-w/2))
    m.box(HUB,x,r,z, r*0.75,r*0.75,w+0.04)

def wheels4(m,dx,dz,r=0.3):
    for sx in (-dx,dx):
        for sz in (-dz,dz): wheel(m,sx,sz,r)

def lights(m,x,y,dz):
    for sz in (-dz,dz):
        m.box(LIGHT,x,y,sz,0.07,0.16,0.24)
        m.box(RED,-x,y,sz,0.07,0.14,0.22)

def windows_side(m,x,y,z,w,h=0.42):
    m.box(GLASS,x,y,z,w,h,0.05)

# ---------- MOBIL ----------
def mobil(c,kind='hatchback'):
    m=Mesh()
    if kind=='suv':
        m.box(c,0,0.62,0,2.5,0.72,1.25); m.box(c,-0.1,1.28,0,1.7,0.62,1.15)
        m.box(GLASS,-0.1,1.3,0.59,1.5,0.44,0.04); m.box(GLASS,-0.1,1.3,-0.59,1.5,0.44,0.04)
        m.box(GLASS,0.78,1.3,0,0.05,0.44,0.95)
        m.box(DARK,0,1.64,0,1.5,0.08,0.9)                    # roof rail panel
        wheels4(m,0.82,0.58,0.36); lights(m,1.27,0.72,0.42)
    elif kind=='pickup':
        m.box(c,0.25,0.6,0,2.6,0.65,1.2)
        m.box(c,0.72,1.18,0,1.15,0.6,1.1)
        m.box(GLASS,0.72,1.2,0.56,0.95,0.4,0.04); m.box(GLASS,0.72,1.2,-0.56,0.95,0.4,0.04)
        m.box(GLASS,1.32,1.2,0,0.05,0.4,0.9)
        m.box(DARK,-0.75,0.86,0,1.15,0.12,1.05)              # bak terbuka
        for sz in (-0.55,0.55): m.box(c,-0.75,1.02,sz,1.2,0.42,0.09)
        m.box(c,-1.33,1.02,0,0.09,0.42,1.15)
        m.box('#c68b4e',-0.85,1.08,0.2,0.5,0.42,0.5); m.box('#2a9d8f',-0.55,1.05,-0.28,0.42,0.36,0.42)
        wheels4(m,0.88,0.56,0.34); lights(m,1.57,0.68,0.4)
    elif kind=='taksi':
        m=mobil(c,'sedan')
        m.box(LIGHT,0,1.52,0,0.55,0.2,0.3)                   # papan taksi
        m.box(DARK,0,0.55,0.64,2.3,0.16,0.03)
        for i in range(6): m.box(WHITE,-0.95+i*0.38,0.55,0.66,0.18,0.14,0.02)
        return m
    else:  # hatchback / sedan
        L=2.35 if kind=='hatchback' else 2.65
        m.box(c,0,0.58,0,L,0.62,1.18)
        cx=-0.12 if kind=='hatchback' else -0.05
        m.box(c,cx,1.14,0,1.35,0.55,1.08)
        m.box(GLASS,cx,1.16,0.55,1.18,0.38,0.04); m.box(GLASS,cx,1.16,-0.55,1.18,0.38,0.04)
        m.box(GLASS,cx+0.7,1.14,0,0.05,0.38,0.9)
        m.box(c,cx-0.72,1.14,0,0.08,0.5,1.0) if kind=='hatchback' else m.box(GLASS,cx-0.7,1.14,0,0.05,0.36,0.9)
        m.box(DARK,0,0.3,0.6,L-0.3,0.12,0.03)
        wheels4(m,L/2-0.42,0.55,0.31); lights(m,L/2+0.02,0.66,0.4)
    m.box(WHITE,1.28 if kind=='suv' else 1.35,0.42,0,0.05,0.18,0.5)  # plat
    return m

# ---------- MOTOR ----------
def motor_matic(c):
    m=Mesh()
    wheel(m,0.72,0,0.3,0.16); wheel(m,-0.72,0,0.3,0.16)
    m.box(c,-0.15,0.62,0,1.25,0.34,0.42)                     # bodi bawah/dek
    m.box(c,0.58,0.88,0,0.42,0.85,0.44)                      # tameng depan
    m.box(GLASS,0.72,1.42,0,0.08,0.42,0.5)                   # windshield
    m.box(DARK,0.55,1.32,0,0.3,0.09,0.72)                    # setang
    for sz in (-0.42,0.42):
        m.box(DARK,0.5,1.52,sz,0.06,0.28,0.06); m.box(GLASS,0.5,1.7,sz,0.2,0.16,0.05)  # spion
    m.box(LIGHT,0.8,1.05,0,0.07,0.2,0.3)
    m.box(DARK,-0.42,0.95,0,0.95,0.2,0.46)                   # jok panjang
    m.box(c,-0.95,0.78,0,0.35,0.4,0.42)                      # buntut
    m.box(RED,-1.14,0.85,0,0.06,0.16,0.26)
    m.box(DARK,0.05,0.38,0.24,0.7,0.07,0.18)                 # pijakan
    return m

def motor_sport(c):
    m=Mesh()
    wheel(m,0.85,0,0.36,0.18); wheel(m,-0.85,0,0.36,0.2)
    m.box(c,0.25,0.72,0,1.35,0.5,0.44)                       # fairing
    m.box(c,0.82,0.95,0,0.55,0.42,0.4)                       # moncong
    m.box(GLASS,0.62,1.28,0,0.5,0.34,0.42)                   # windshield miring (blok)
    m.box(DARK,0.35,1.22,0,0.28,0.08,0.66)
    m.box(DARK,-0.35,1.02,0,0.85,0.2,0.42)                   # jok
    m.box(c,-0.92,1.08,0,0.45,0.22,0.36)                     # buntut runcing
    m.box(DARK,0.0,0.42,0,0.75,0.42,0.4)                     # mesin
    m.box('#adb5bd',-0.55,0.38,0.28,0.85,0.16,0.16)          # knalpot
    m.box(LIGHT,1.11,0.98,0,0.06,0.18,0.3); m.box(RED,-1.16,1.1,0,0.06,0.13,0.24)
    m.box(WHITE,0.45,0.78,0.24,0.6,0.2,0.03)                 # striping
    return m

def motor_bebek(c):
    m=Mesh()
    wheel(m,0.78,0,0.32,0.14); wheel(m,-0.78,0,0.32,0.14)
    m.box(c,0.45,0.82,0,0.5,0.7,0.36)
    m.box(DARK,0.42,1.3,0,0.26,0.08,0.68)
    for sz in (-0.4,0.4):
        m.box(DARK,0.38,1.48,sz,0.05,0.26,0.05); m.box(GLASS,0.38,1.64,sz,0.18,0.14,0.05)
    m.box(LIGHT,0.72,1.02,0,0.06,0.2,0.26)
    m.box(c,-0.25,0.68,0,1.1,0.34,0.4)
    m.box(DARK,-0.45,0.98,0,0.9,0.18,0.42)
    m.box('#adb5bd',-0.5,0.34,0.24,0.8,0.13,0.13)
    m.box(DARK,0.05,0.4,0.22,0.55,0.06,0.16)
    return m

# ---------- SEPEDA ----------
def sepeda(c,kind='kota'):
    m=Mesh()
    wheel(m,0.72,0,0.38,0.09); wheel(m,-0.72,0,0.38,0.09)
    # rangka: palang-palang blok
    m.box(c,0.05,0.82,0,1.05,0.09,0.09)                      # palang atas
    m.box(c,0.42,0.62,0,0.09,0.55,0.09)                      # tiang depan miring approx
    m.box(c,-0.38,0.68,0,0.09,0.6,0.09)                      # tiang jok
    m.box(c,-0.35,0.5,0,0.85,0.08,0.08)
    m.box(DARK,-0.42,1.04,0,0.42,0.1,0.3)                    # sadel
    m.box(DARK,0.58,1.12,0,0.08,0.35,0.08)
    m.box(DARK,0.58,1.32,0,0.1,0.08,0.72)                    # setang
    m.box(DARK,0.0,0.38,0.14,0.3,0.07,0.2)                   # pedal/engkol
    m.box(HUB,0.0,0.38,0,0.24,0.24,0.12)
    if kind=='kota':
        m.box('#c68b4e',0.88,0.95,0,0.42,0.36,0.5)           # keranjang depan
        m.box(WOOD,-0.78,0.88,0,0.5,0.07,0.42)               # boncengan
        m.box(c,0.72,0.82,0,0.55,0.06,0.2)                   # spakbor
    elif kind=='gunung':
        m.box(DARK,0.55,0.95,0,0.14,0.5,0.14)                # suspensi depan
        m.box('#ffb703',-0.1,0.72,0.08,0.5,0.28,0.05)        # botol/frame bag
    elif kind=='anak':
        for sz in (-0.3,0.3): wheel(m,-0.72,sz,0.16,0.08)    # roda bantu
        m.box('#ffd166',0.88,0.95,0,0.34,0.3,0.42)
        m.box(RED,0.58,1.48,0,0.06,0.3,0.06); m.box('#ef476f',0.72,1.6,0,0.3,0.18,0.03)  # bendera
    return m

# ---------- BECAK ----------
def becak(motor=False):
    m=Mesh()
    # kabin penumpang di depan (+X), pengemudi belakang
    m.box('#2a9d8f',0.75,0.55,0,1.05,0.5,1.15)
    m.box(DARK,0.72,0.92,0,0.85,0.18,1.0)                    # jok penumpang
    m.box('#2a9d8f',0.32,1.12,0,0.16,0.65,1.05)              # sandaran
    # tenda/kanopi
    for sz in (-0.52,0.52): m.box(DWOOD,0.45,1.35,sz,0.08,0.85,0.08)
    m.box('#e63946',0.78,1.82,0,1.25,0.1,1.3)
    m.box('#ffb703',0.78,1.9,0,1.05,0.07,1.1)
    wheel(m,0.95,0.62,0.34,0.14); wheel(m,0.95,-0.62,0.34,0.14)
    m.box(LIGHT,1.3,0.72,0.35,0.07,0.16,0.2); m.box(LIGHT,1.3,0.72,-0.35,0.07,0.16,0.2)
    if motor:
        mm=motor_matic('#e07a5f')
        # geser motor ke belakang: bangun ulang manual sederhana
        wheel(m,-0.95,0,0.32,0.16)
        m.box('#e07a5f',-0.55,0.62,0,0.95,0.36,0.44)
        m.box(DARK,-0.72,0.98,0,0.8,0.2,0.46)
        m.box(DARK,-0.18,1.25,0,0.24,0.08,0.66)
        m.box(GLASS,-0.05,1.35,0,0.07,0.36,0.46)
    else:
        wheel(m,-0.85,0,0.38,0.1)
        m.box(DARK,-0.55,0.85,0,0.75,0.09,0.09)
        m.box(DARK,-0.85,1.05,0,0.42,0.1,0.3)                # sadel pengayuh
        m.box(DARK,-0.42,1.22,0,0.09,0.08,0.68)              # setang
        m.box(HUB,-0.55,0.42,0,0.26,0.26,0.14)               # engkol pedal
    return m

# ---------- ANGKOT / BUS ----------
def angkot(c):
    m=Mesh()
    m.box(c,0,0.85,0,2.9,1.25,1.3)
    m.box(WHITE,0,1.55,0,2.95,0.18,1.35)
    m.box(GLASS,1.46,1.12,0,0.05,0.55,1.05)                  # kaca depan
    for i in range(3):
        x=0.75-i*0.85
        windows_side(m,x,1.18,0.66,0.62,0.5); windows_side(m,x,1.18,-0.66,0.62,0.5)
    m.box(DARK,-0.15,0.72,0.66,0.62,1.05,0.04)               # pintu geser terbuka gelap
    m.box(WHITE,0,0.42,0.66,2.7,0.18,0.03)                   # strip bawah
    wheels4(m,0.98,0.6,0.34); lights(m,1.47,0.62,0.45)
    m.box('#ffd94d',1.1,1.72,0,0.6,0.16,0.34)                # papan trayek
    return m

def bus(c,kind='kota'):
    m=Mesh(); L=3.9 if kind=='pariwisata' else 3.5
    m.box(c,0,1.02,0,L,1.65,1.4)
    m.box(WHITE,0,1.92,0,L+0.05,0.16,1.45)
    m.box(GLASS,L/2+0.01,1.35,0,0.05,0.72,1.15)
    n=5 if kind=='pariwisata' else 4
    for i in range(n):
        x=L/2-0.75-i*(L-1.2)/max(n-1,1)
        windows_side(m,x,1.42,0.71,0.55,0.55); windows_side(m,x,1.42,-0.71,0.55,0.55)
    m.box(DARK,L/2-0.45,0.82,0.71,0.6,1.35,0.04)             # pintu depan
    m.box(WHITE,0,0.5,0.71,L-0.4,0.22,0.03)
    if kind=='pariwisata':
        m.box('#4361ee',-0.3,0.85,0.71,2.2,0.4,0.03)         # livery gelombang blok
        m.box(DARK,0,2.08,0,1.4,0.16,0.8)                    # AC atap
    wheels4(m,L/2-0.65,0.64,0.4); lights(m,L/2+0.02,0.62,0.48)
    return m

# ---------- TRUK ----------
def truk(kind='box'):
    m=Mesh()
    cab='#e63946' if kind=='box' else ('#457b9d' if kind=='bak' else '#ffb703')
    m.box(cab,1.25,0.85,0,1.05,1.25,1.3)                     # kabin
    m.box(GLASS,1.79,1.22,0,0.05,0.55,1.05)
    windows_side(m,1.3,1.22,0.66,0.7,0.5); windows_side(m,1.3,1.22,-0.66,0.7,0.5)
    m.box(DARK,1.82,0.5,0,0.1,0.4,1.15)                      # bumper/grill
    lights(m,1.86,0.78,0.45)
    m.box(DARK,0,0.42,0,3.6,0.22,1.05)                       # sasis
    if kind=='box':
        m.box(WHITE,-0.75,1.35,0,2.5,1.75,1.45)
        m.box('#e63946',-0.75,1.55,0.74,1.7,0.5,0.03)        # logo blok samping
        m.box(WHITE,-0.75,1.55,0.76,1.2,0.22,0.02)
        m.box('#adb5bd',-2.02,1.35,0,0.06,1.6,1.3)           # pintu belakang
    elif kind=='bak':
        for sz in (-0.66,0.66): m.box(WOOD,-0.8,0.98,sz,2.45,0.85,0.1)
        m.box(WOOD,-2.0,0.98,0,0.1,0.85,1.4); m.box(WOOD,0.42,0.98,0,0.1,0.85,1.4)
        for i,c in enumerate(['#c68b4e','#2a9d8f','#e07a5f','#ffd166']):
            m.box(c,-1.55+i*0.55,1.25,(0.28 if i%2 else -0.28),0.48,0.48,0.48)  # muatan peti
        m.box('#8ac926',-0.8,1.55,0,1.6,0.3,0.9)             # muatan sayur/terpal
    else:  # tangki
        # tangki silinder sumbu X
        n=10; r=0.68; cx=-0.8; L=2.5
        pts=[(r*math.cos(i*2*math.pi/n), r*math.sin(i*2*math.pi/n)) for i in range(n)]
        for i in range(n):
            a=pts[i]; b=pts[(i+1)%n]
            m.quad('#ced4da',(cx-L/2,1.25+a[0],a[1]),(cx+L/2,1.25+a[0],a[1]),
                   (cx+L/2,1.25+b[0],b[1]),(cx-L/2,1.25+b[0],b[1]))
            m.tri('#adb5bd',(cx-L/2,1.25,0),(cx-L/2,1.25+b[0],b[1]),(cx-L/2,1.25+a[0],a[1]))
        m.box('#e63946',-0.8,1.25,0.7,1.8,0.3,0.03)
        m.box(DARK,-0.8,2.0,0,0.5,0.14,0.5)                  # lubang atas
    wheels4(m,1.25,0.6,0.4)
    wheel(m,-1.35,0.62,0.42,0.26); wheel(m,-1.35,-0.62,0.42,0.26)
    return m

# ---------- PERAHU ----------
def perahu(kind='nelayan'):
    m=Mesh()
    hull={'nelayan':'#2a9d8f','layar':'#e07a5f','speed':'#e63946','feri':'#457b9d'}[kind]
    L=3.2 if kind=='feri' else 2.6
    m.box(hull,0,0.42,0,L,0.55,1.05)                         # lambung
    m.box(hull,L/2+0.22,0.55,0,0.55,0.42,0.62)               # haluan menyempit blok
    m.box(WHITE,0,0.74,0,L-0.25,0.1,0.9)                     # dek
    m.box(DARK,0,0.2,0,L-0.4,0.14,0.8)
    if kind=='nelayan':
        m.box(WHITE,-0.55,1.15,0,0.95,0.75,0.85)             # kabin kecil
        m.box(GLASS,-0.55,1.25,0.44,0.7,0.38,0.04); m.box(GLASS,-0.05,1.25,0,0.04,0.38,0.6)
        m.box('#e63946',-0.55,1.58,0,1.1,0.12,1.0)
        m.box(DWOOD,0.65,1.35,0,0.09,1.25,0.09)              # tiang
        m.box('#ffd166',0.65,1.95,0,0.22,0.22,0.22)          # lampu
        for i,c in enumerate(['#c68b4e','#ffb703','#4cc9f0']):
            m.box(c,0.95-i*0.05,0.95,-0.25+i*0.25,0.42,0.34,0.42)  # peti ikan
        m.box(DARK,-1.45,0.55,0,0.25,0.65,0.4)               # motor tempel
    elif kind=='layar':
        m.box(DWOOD,-0.1,1.65,0,0.1,1.9,0.1)                 # tiang layar
        # layar segitiga
        m.tri(WHITE,(-0.02,2.5,0),(-0.02,0.95,0),(1.15,0.95,0))
        m.tri('#ffd166',(-0.2,2.35,0),(-0.2,0.95,0),(-1.15,0.95,0))
        m.box(RED,-0.1,2.68,0,0.42,0.2,0.03)                 # bendera
        m.box(WOOD,-0.85,0.92,0,0.7,0.22,0.7)
    elif kind=='speed':
        m.box(GLASS,0.55,1.02,0,0.75,0.42,0.85)              # windshield
        m.box(DARK,-0.35,0.92,0,0.95,0.3,0.8)                # jok
        m.box(WHITE,0.1,0.72,0.54,L-0.7,0.14,0.03)           # strip
        m.box(DARK,-1.5,0.6,0.28,0.28,0.7,0.34); m.box(DARK,-1.5,0.6,-0.28,0.28,0.7,0.34)  # twin motor
    else:  # feri mini
        m.box(WHITE,-0.15,1.25,0,2.3,0.95,1.15)
        for i in range(4):
            windows_side(m,0.7-i*0.55,1.38,0.59,0.38,0.42)
            windows_side(m,0.7-i*0.55,1.38,-0.59,0.38,0.42)
        m.box('#e63946',-0.15,1.82,0,2.45,0.16,1.3)
        m.box(DARK,-1.05,2.15,0,0.42,0.55,0.42)              # cerobong
        m.box(RED,-1.05,2.48,0,0.46,0.14,0.46)
        m.box(GLASS,1.02,1.38,0,0.05,0.5,0.9)
    return m

ASSETS = [
 ('mobil-hatchback-merah', lambda: mobil('#e63946','hatchback')),
 ('mobil-sedan-biru',      lambda: mobil('#457b9d','sedan')),
 ('mobil-suv-hijau',       lambda: mobil('#40916c','suv')),
 ('mobil-pickup-oranye',   lambda: mobil('#e07a5f','pickup')),
 ('mobil-taksi-kuning',    lambda: mobil('#ffd94d','taksi')),
 ('motor-matic-merah',     lambda: motor_matic('#e63946')),
 ('motor-matic-biru',      lambda: motor_matic('#4361ee')),
 ('motor-matic-hijau',     lambda: motor_matic('#2a9d8f')),
 ('motor-sport-merah',     lambda: motor_sport('#d90429')),
 ('motor-sport-hitam',     lambda: motor_sport('#343a40')),
 ('motor-bebek-kuning',    lambda: motor_bebek('#ffb703')),
 ('sepeda-kota',           lambda: sepeda('#e63946','kota')),
 ('sepeda-gunung',         lambda: sepeda('#2a9d8f','gunung')),
 ('sepeda-anak',           lambda: sepeda('#ef476f','anak')),
 ('becak-kayuh',           lambda: becak(False)),
 ('becak-motor',           lambda: becak(True)),
 ('angkot-kuning',         lambda: angkot('#ffd94d')),
 ('angkot-biru',           lambda: angkot('#4cc9f0')),
 ('bus-kota',              lambda: bus('#2a9d8f','kota')),
 ('bus-pariwisata',        lambda: bus(WHITE,'pariwisata')),
 ('truk-box',              lambda: truk('box')),
 ('truk-bak-muatan',       lambda: truk('bak')),
 ('truk-tangki',           lambda: truk('tangki')),
 ('perahu-nelayan',        lambda: perahu('nelayan')),
 ('perahu-layar',          lambda: perahu('layar')),
 ('speedboat',             lambda: perahu('speed')),
 ('kapal-feri-mini',       lambda: perahu('feri')),
]

if __name__ == '__main__':
    os.makedirs(ROOT, exist_ok=True)
    for name, fn in ASSETS:
        p = os.path.join(ROOT, name + '.glb')
        write_glb(fn(), p, name)
        print(name, os.path.getsize(p))
    print('TOTAL', len(ASSETS))
