#!/usr/bin/env python3
"""Perabotan satuan bergaya Kenney Mini buatan sendiri: kipas, AC, TV,
lemari es, kursi, ranjang, meja, sofa, lemari pakaian, kompor, mesin cuci,
dispenser, rice cooker, setrika, vacuum, dll. Origin di lantai tengah,
tanpa tile, siap ditaruh di adegan. Varian beda warna/bentuk, tidak mengulang
persis prop Kenney asli di kenney-furniture/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_interior import (Mesh, sofa, armchair, table, chair, tv, shelf,
    lamp_floor, lamp_table, plant, bed, wardrobe, stove, fridge, desk,
    computer, toilet, WHITE, WOOD, DWOOD, DARK, GLASS, BOOKS)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'houses'))
from generate_houses import write_glb

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'perabotan')

def kipas_berdiri(c='#457b9d'):
    m=Mesh()
    m.box(DARK,0,0.05,0,0.55,0.1,0.55); m.box('#868e96',0,0.75,0,0.09,1.35,0.09)
    m.box(c,0,1.62,-0.08,0.34,0.34,0.3)                     # motor
    for dx,dy in [(0,0.3),(0.28,-0.15),(-0.28,-0.15)]:       # 3 baling
        m.box('#a8cdea',dx,1.62+dy,0.1,0.3,0.34,0.05)
    m.box(WHITE,0,1.62,0.16,0.2,0.2,0.08)
    for i in range(3): m.box('#ced4da',0,1.28+i*0.34,0.2,0.85-i*0.12,0.035,0.03)  # jeruji
    return m

def kipas_dinding(c='#2a9d8f'):
    m=Mesh()
    m.box(DARK,0,1.55,-0.32,0.3,0.55,0.18)
    m.box(c,0,1.55,-0.12,0.32,0.32,0.28)
    for dx,dy in [(0,0.28),(0.26,-0.14),(-0.26,-0.14)]:
        m.box('#b7e4c7',dx,1.55+dy,0.06,0.28,0.32,0.05)
    m.box(WHITE,0,1.55,0.12,0.18,0.18,0.07)
    for i in range(3): m.box('#ced4da',0,1.24+i*0.31,0.15,0.78-i*0.1,0.03,0.03)
    return m

def kipas_langit(c=WOOD):
    m=Mesh()
    m.box(DARK,0,2.05,0,0.12,0.5,0.12); m.box(c,0,1.78,0,0.42,0.22,0.42)
    for dx,dz,w,d in [(0.75,0,1.15,0.3),(-0.75,0,1.15,0.3),(0,0.75,0.3,1.15),(0,-0.75,0.3,1.15)]:
        m.box(c,dx,1.82,dz,w,0.05,d)
    m.box('#ffd166',0,1.58,0,0.34,0.2,0.34)                 # lampu tengah
    return m

def ac_dinding(c=WHITE):
    m=Mesh()
    m.box(c,0,1.72,0,1.35,0.42,0.34)
    m.box('#dee2e6',0,1.56,0.16,1.2,0.12,0.06)              # sirip angin
    for i in range(5): m.box('#adb5bd',-0.48+i*0.24,1.56,0.2,0.05,0.1,0.03)
    m.box('#4cc9f0',0.48,1.8,0.18,0.16,0.09,0.03)           # display suhu
    m.box('#90e0ef',0,1.28,0.22,1.05,0.05,0.3)              # hembusan udara
    m.box('#caf0f8',0,1.08,0.3,0.85,0.04,0.36)
    return m

def ac_standing(c='#ced4da'):
    m=Mesh()
    m.box(c,0,0.85,0,0.62,1.7,0.5)
    m.box(DARK,0,1.35,0.26,0.48,0.5,0.04)
    for i in range(4): m.box('#868e96',0,1.18+i*0.12,0.29,0.44,0.04,0.03)
    m.box('#4cc9f0',0,0.72,0.26,0.24,0.14,0.03)
    return m

def tv_stand():
    m=Mesh(); table(m,0,0,1.6,0.45,0.45,DWOOD)
    tv(m,0,1.05,-0.05,1.45,'#4361ee')
    m.box(DARK,0,0.58,-0.05,0.5,0.08,0.3)
    m.box(DARK,-0.55,0.56,0.12,0.3,0.07,0.2)                # remote di meja
    return m

def kulkas_2pintu(c='#457b9d'):
    m=Mesh(); fridge(m,0,0,c,1.8)
    m.box(DARK,0,1.02,0.36,0.04,1.7,0.03)                   # belahan side-by-side
    m.box('#868e96',-0.09,1.15,0.38,0.05,0.5,0.04); m.box('#868e96',0.09,1.15,0.38,0.05,0.5,0.04)
    m.box(DARK,-0.2,1.45,0.36,0.2,0.3,0.03)                 # dispenser air
    return m

def lemari_pakaian(c='#9c6644',doors=3,mirror=False):
    m=Mesh(); w=0.52*doors
    m.box(c,0,1.02,0,w,1.8,0.58); m.box(DWOOD,0,1.97,0,w+0.1,0.1,0.64)
    for i in range(doors):
        x=-w/2+(i+0.5)*w/doors
        if mirror and i==doors-1:
            m.box(WHITE,x,1.05,0.3,w/doors-0.1,1.55,0.04); m.box(GLASS,x,1.05,0.32,w/doors-0.18,1.45,0.03)
        else:
            m.box(DWOOD,x,1.05,0.3,w/doors-0.12,1.5,0.03)
            m.box('#ffd94d',x+w/doors/2-0.12,1.05,0.34,0.05,0.2,0.04)
    return m

def kompor_gas():
    m=Mesh()
    m.box('#495057',0,0.45,0,0.95,0.66,0.62)
    m.box(DARK,0,0.82,0,0.95,0.07,0.62)
    for sx in (-0.24,0.24):
        m.box('#868e96',sx,0.88,0,0.32,0.05,0.32)
        m.box('#212529',sx,0.92,0,0.2,0.04,0.2)
    m.box('#adb5bd',-0.24,1.08,0,0.38,0.3,0.38)             # panci
    m.box(DARK,-0.24,1.26,0,0.42,0.06,0.42)
    m.box('#e63946',0.24,1.02,0,0.3,0.22,0.3)               # ketel/teko
    for i in range(3): m.box(DARK,-0.28+i*0.28,0.68,0.33,0.11,0.11,0.05)  # kenop
    m.box('#2a9d8f',0.78,0.42,0.1,0.42,0.84,0.42)           # tabung gas melon
    m.box('#1b4332',0.78,0.9,0.1,0.2,0.12,0.2)
    return m

def mesin_cuci(front=True,c=WHITE):
    m=Mesh()
    m.box(c,0,0.55,0,0.8,1.1,0.72)
    if front:
        m.box(DARK,0,0.52,0.37,0.56,0.56,0.04); m.box(GLASS,0,0.52,0.4,0.44,0.44,0.03)
        m.box('#90e0ef',-0.1,0.42,0.42,0.26,0.2,0.02)       # busa
    else:
        m.box('#dee2e6',0,1.13,0,0.72,0.07,0.64); m.box(GLASS,0,1.17,0,0.5,0.04,0.44)
    m.box('#adb5bd',0,0.98,0.37,0.64,0.13,0.03)
    m.box('#4cc9f0',0.18,0.98,0.4,0.18,0.08,0.02)
    m.box(DARK,-0.24,0.98,0.4,0.13,0.13,0.04)
    return m

def dispenser_galon():
    m=Mesh()
    m.box('#457b9d',0,0.5,0,0.5,1.0,0.5)
    m.box(DARK,0,0.78,0.26,0.36,0.34,0.04)
    m.box('#e63946',-0.1,0.9,0.3,0.09,0.12,0.05); m.box('#4cc9f0',0.1,0.9,0.3,0.09,0.12,0.05)
    m.box(GLASS,0,1.32,0,0.42,0.62,0.42)                    # galon
    m.box('#90e0ef',0,1.68,0,0.2,0.14,0.2)
    m.box(WHITE,0,0.18,0.3,0.3,0.05,0.18)                   # tatakan gelas
    return m

def rice_cooker(c='#e63946'):
    m=Mesh(); table(m,0,0,0.85,0.6,0.55)
    m.box(c,0,0.82,0,0.52,0.42,0.52)
    m.box(WHITE,0,1.06,0,0.46,0.09,0.46)
    m.box(DARK,0,1.14,0,0.2,0.07,0.12)
    m.box('#ffd166',0,0.82,0.28,0.16,0.12,0.03)             # tombol cook
    m.box(WHITE,0.55,0.66,0.15,0.26,0.14,0.26)              # mangkuk nasi
    m.box(WHITE,0.55,0.76,0.15,0.22,0.08,0.22)
    return m

def meja_setrika():
    m=Mesh()
    m.box('#4cc9f0',0,0.82,0,1.35,0.09,0.48)
    for sx in (-0.5,0.5):
        m.box('#868e96',sx,0.42,0,0.07,0.78,0.4)
    m.box('#e63946',-0.3,0.98,0,0.42,0.16,0.26)             # setrika
    m.box(DARK,-0.3,1.12,0,0.3,0.1,0.12)
    m.box(WHITE,0.35,0.9,0,0.55,0.07,0.4)                   # baju dilipat
    m.box('#ffb703',0.35,0.97,0,0.48,0.07,0.36)
    return m

def vacuum(c='#7b5ea7'):
    m=Mesh()
    m.box(c,0,0.32,0.25,0.55,0.5,0.8)                       # badan
    for sx in (-0.3,0.3): m.box(DARK,sx,0.18,0.45,0.12,0.3,0.3)
    m.box(DARK,0,0.72,0.05,0.14,0.5,0.14)                   # leher selang
    m.box('#868e96',0,0.95,-0.35,0.08,0.75,0.08)            # pipa
    m.box(DARK,0,0.08,-0.72,0.62,0.13,0.3)                  # kepala sikat
    m.box('#ffd166',0,0.45,0.67,0.3,0.16,0.03)
    return m

def water_heater():
    m=Mesh()
    m.box(WHITE,0,1.5,0,0.62,0.95,0.5)
    m.box('#e63946',0,1.72,0.26,0.3,0.16,0.03)
    m.box('#4cc9f0',0,1.3,0.26,0.18,0.1,0.03)
    m.box('#868e96',-0.15,0.92,0,0.08,0.25,0.08); m.box('#868e96',0.15,0.92,0,0.08,0.25,0.08)
    m.box('#868e96',0,1.95,-0.32,0.5,0.12,0.25)             # bracket dinding
    return m

def meja_rias(c='#ffc8dd'):
    m=Mesh(); table(m,0,0,1.15,0.5,0.68,c)
    m.box(WHITE,0,1.35,-0.18,0.72,1.0,0.07); m.box(GLASS,0,1.35,-0.14,0.6,0.88,0.04)
    for i,col in enumerate(['#e63946','#ef476f','#7b5ea7']):
        m.box(col,-0.38+i*0.24,0.85,0.08,0.13,0.24,0.13)    # botol kosmetik
    chair(m,0,0.62,'#ef476f',-1)
    return m

def rak_sepatu():
    m=Mesh()
    for sx in (-0.55,0.55): m.box(WOOD,sx,0.55,0,0.09,1.1,0.42)
    for i in range(4):
        y=0.16+i*0.3; m.box(WOOD,0,y,0,1.2,0.06,0.42)
        for j,col in enumerate(BOOKS):
            if (i+j)%2==0: m.box(col,-0.42+j*0.17,y+0.09,0.05,0.13,0.12,0.3)
    return m

def jam_dinding(c='#e63946'):
    m=Mesh()
    m.box(c,0,1.55,0,0.62,0.62,0.09); m.box(WHITE,0,1.55,0.05,0.52,0.52,0.05)
    m.box(DARK,0,1.66,0.09,0.05,0.24,0.03); m.box(DARK,0.1,1.55,0.09,0.2,0.05,0.03)
    m.box(c,0,1.55,0.1,0.09,0.09,0.04)
    return m

def cermin_berdiri():
    m=Mesh()
    m.box(DWOOD,0,0.95,0,0.72,1.75,0.09); m.box(GLASS,0,0.98,0.05,0.58,1.58,0.04)
    m.box(WHITE,-0.12,1.25,0.08,0.16,0.7,0.02)              # pantulan
    for sx in (-0.28,0.28): m.box(DWOOD,sx,0.08,0.12,0.1,0.16,0.5)
    return m

def ayunan_gantung():
    m=Mesh()
    for sx in (-0.75,0.75):
        m.box(DARK,sx,0.85,0,0.09,1.7,0.09); m.box(DARK,sx,0.06,0,0.12,0.12,0.95)
    m.box(DARK,0,1.72,0,1.6,0.09,0.09)
    for sx in (-0.45,0.45): m.box('#868e96',sx,1.25,0,0.05,0.9,0.05)  # rantai
    m.box('#2a9d8f',0,0.72,0,1.05,0.14,0.55)                 # dudukan
    m.box('#2a9d8f',0,1.05,-0.26,1.05,0.6,0.12)              # sandaran
    m.box('#ffd166',0,0.88,0.05,0.4,0.3,0.16)
    return m

def simple(fn,*a,**k):
    m=Mesh(); fn(m,*a,**k); return m

ASSETS = [
 ('kipas-berdiri',        lambda: kipas_berdiri()),
 ('kipas-dinding',        lambda: kipas_dinding()),
 ('kipas-langit',         lambda: kipas_langit()),
 ('ac-dinding',           lambda: ac_dinding()),
 ('ac-standing',          lambda: ac_standing()),
 ('tv-led-meja',          lambda: tv_stand()),
 ('kulkas-2pintu',        lambda: kulkas_2pintu()),
 ('kulkas-mini-pink',     lambda: simple(fridge,0,0,'#ffc8dd',1.05)),
 ('sofa-3dudukan-hijau',  lambda: simple(sofa,0,0,'#40916c',2.0,1)),
 ('sofa-2dudukan-biru',   lambda: simple(sofa,0,0,'#457b9d',1.45,1)),
 ('kursi-santai-kuning',  lambda: simple(armchair,0,0,'#ffb703',1)),
 ('kursi-makan-merah',    lambda: simple(chair,0,0,'#e63946',1)),
 ('meja-makan-kayu',      lambda: simple(table,0,0,1.4,0.85,0.68)),
 ('meja-kerja-komputer',  lambda: (lambda m:(desk(m,0,0),computer(m,0,0.76,-0.12),m)[2])(Mesh())),
 ('ranjang-besar-ungu',   lambda: simple(bed,0,0,'#7b5ea7',1.55)),
 ('ranjang-single-biru',  lambda: simple(bed,0,0,'#457b9d',1.05)),
 ('lemari-pakaian-3pintu',lambda: lemari_pakaian('#9c6644',3)),
 ('lemari-pakaian-cermin',lambda: lemari_pakaian(WHITE,2,True)),
 ('kompor-gas-tabung',    lambda: kompor_gas()),
 ('kompor-tanam-oven',    lambda: simple(stove,0,0)),
 ('mesin-cuci-depan',     lambda: mesin_cuci(True)),
 ('mesin-cuci-atas',      lambda: mesin_cuci(False,'#a8cdea')),
 ('dispenser-galon',      lambda: dispenser_galon()),
 ('rice-cooker',          lambda: rice_cooker()),
 ('meja-setrika',         lambda: meja_setrika()),
 ('vacuum-cleaner',       lambda: vacuum()),
 ('water-heater',         lambda: water_heater()),
 ('meja-rias',            lambda: meja_rias()),
 ('rak-sepatu',           lambda: rak_sepatu()),
 ('rak-buku-tinggi',      lambda: simple(shelf,0,0,0.95,1.6)),
 ('lampu-lantai',         lambda: simple(lamp_floor,0,0)),
 ('tanaman-pot',          lambda: simple(plant,0,0,1.15)),
 ('jam-dinding',          lambda: jam_dinding()),
 ('cermin-berdiri',       lambda: cermin_berdiri()),
 ('ayunan-gantung',       lambda: ayunan_gantung()),
]

if __name__ == '__main__':
    os.makedirs(ROOT, exist_ok=True)
    for name, fn in ASSETS:
        p = os.path.join(ROOT, name + '.glb')
        write_glb(fn(), p, name)
        print(name, os.path.getsize(p))
    print('TOTAL', len(ASSETS))
