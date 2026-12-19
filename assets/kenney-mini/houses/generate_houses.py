#!/usr/bin/env python3
"""Rumah bergaya Kenney Mini buatan sendiri: low-poly chunky, flat color,
tile rumput diorama, trim putih. Output GLB (material per warna)."""
import json, struct, math, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mini-style")
os.makedirs(OUT, exist_ok=True)

def hexrgb(h):
    h = h.lstrip('#')
    return [int(h[i:i+2], 16)/255 for i in (0, 2, 4)] + [1.0]

class Mesh:
    def __init__(self): self.parts = {}  # color -> (pos[], norm[])
    def tri(self, color, a, b, c):
        u = [b[i]-a[i] for i in range(3)]; v = [c[i]-a[i] for i in range(3)]
        n = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]]
        l = math.sqrt(sum(x*x for x in n)) or 1
        n = [x/l for x in n]
        p, nn = self.parts.setdefault(color, ([], []))
        for pt in (a, b, c): p += list(pt); nn += n
    def quad(self, color, a, b, c, d):  # a-b-c-d berurutan
        self.tri(color, a, b, c); self.tri(color, a, c, d)
    def box(self, color, cx, cy, cz, sx, sy, sz):
        x0, x1 = cx-sx/2, cx+sx/2; y0, y1 = cy-sy/2, cy+sy/2; z0, z1 = cz-sz/2, cz+sz/2
        self.quad(color, (x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1))      # depan +z
        self.quad(color, (x1,y0,z0),(x0,y0,z0),(x0,y1,z0),(x1,y1,z0))      # belakang
        self.quad(color, (x1,y0,z1),(x1,y0,z0),(x1,y1,z0),(x1,y1,z1))      # kanan
        self.quad(color, (x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0))      # kiri
        self.quad(color, (x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0))      # atas
        self.quad(color, (x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1))      # bawah
    def gable_roof(self, color, cx, ybase, cz, sx, sy, sz):
        """Atap pelana, bubungan sejajar sumbu x."""
        x0, x1 = cx-sx/2, cx+sx/2; z0, z1 = cz-sz/2, cz+sz/2; yt = ybase+sy
        self.quad(color, (x0,ybase,z1),(x1,ybase,z1),(x1,yt,cz),(x0,yt,cz))
        self.quad(color, (x1,ybase,z0),(x0,ybase,z0),(x0,yt,cz),(x1,yt,cz))
        self.tri(color, (x1,ybase,z1),(x1,ybase,z0),(x1,yt,cz))
        self.tri(color, (x0,ybase,z0),(x0,ybase,z1),(x0,yt,cz))
        self.quad(color, (x0,ybase,z0),(x1,ybase,z0),(x1,ybase,z1),(x0,ybase,z1))
    def pyramid_roof(self, color, cx, ybase, cz, sx, sy, sz):
        x0, x1 = cx-sx/2, cx+sx/2; z0, z1 = cz-sz/2, cz+sz/2; yt = ybase+sy; apex = (cx, yt, cz)
        self.tri(color, (x0,ybase,z1),(x1,ybase,z1),apex)
        self.tri(color, (x1,ybase,z0),(x0,ybase,z0),apex)
        self.tri(color, (x1,ybase,z1),(x1,ybase,z0),apex)
        self.tri(color, (x0,ybase,z0),(x0,ybase,z1),apex)
        self.quad(color, (x0,ybase,z0),(x1,ybase,z0),(x1,ybase,z1),(x0,ybase,z1))
    def shed_roof(self, color, cx, ybase, cz, sx, sy, sz):
        """Atap miring satu arah (depan rendah, belakang tinggi)."""
        x0, x1 = cx-sx/2, cx+sx/2; z0, z1 = cz-sz/2, cz+sz/2
        self.quad(color, (x0,ybase,z1),(x1,ybase,z1),(x1,ybase+sy,z0),(x0,ybase+sy,z0))
        self.quad(color, (x0,ybase,z0),(x1,ybase,z0),(x1,ybase+sy,z0),(x0,ybase+sy,z0))
        self.tri(color, (x1,ybase,z1),(x1,ybase,z0),(x1,ybase+sy,z0))
        self.tri(color, (x0,ybase,z0),(x0,ybase,z1),(x0,ybase+sy,z0))
        self.quad(color, (x0,ybase,z0),(x1,ybase,z0),(x1,ybase,z1),(x0,ybase,z1))

def window(m, x, y, z, w=0.34, h=0.42):
    m.box('#ffffff', x, y, z, w+0.09, h+0.09, 0.05)
    m.box('#9fd8ef', x, y, z+0.015, w, h, 0.05)
    m.box('#ffffff', x, y, z+0.045, 0.035, h, 0.02)
    m.box('#ffffff', x, y, z+0.045, w, 0.035, 0.02)

def door(m, x, ybase, z, color, w=0.42, h=0.78):
    m.box('#ffffff', x, ybase+h/2, z, w+0.1, h+0.08, 0.05)
    m.box(color, x, ybase+h/2, z+0.02, w, h, 0.05)
    m.box('#ffd94d', x+w/2-0.09, ybase+h/2, z+0.06, 0.055, 0.055, 0.04)  # kenop

HOUSES = [
    # nama, dinding, atap, tipe atap, lebar, tinggi dinding, dalam, pintu, ekstra
    ("house-01-krem-atap-merah",   '#f6e3c5', '#d95f4b', 'gable',   2.0, 1.25, 1.7, '#8a5a3b', 'chimney'),
    ("house-02-biru-atap-navy",    '#a8cdea', '#3d5a80', 'gable',   2.1, 1.35, 1.8, '#ffffff', 'porch'),
    ("house-03-kuning-atap-coklat",'#f9d976', '#9c6644', 'pyramid', 1.9, 1.2,  1.9, '#7f4f24', 'chimney'),
    ("house-04-hijau-atap-hijau",  '#b7e4c7', '#40916c', 'gable',   2.2, 1.3,  1.7, '#1b4332', 'awning'),
    ("house-05-pink-atap-ungu",    '#ffc8dd', '#7b5ea7', 'pyramid', 1.8, 1.45, 1.8, '#ffffff', ''),
    ("house-06-putih-atap-abu",    '#f1faee', '#6c757d', 'flat',    2.3, 1.5,  1.9, '#457b9d', 'porch'),
    ("house-07-oranye-atap-teal",  '#ffb703', '#2a9d8f', 'shed',    2.1, 1.25, 1.8, '#264653', 'awning'),
    ("house-08-ungu-atap-pink",    '#cdb4db', '#ef476f', 'gable',   1.9, 1.6,  1.7, '#ffffff', 'chimney'),
    ("house-09-merahbata",         '#e07a5f', '#f2cc8f', 'pyramid', 2.0, 1.3,  2.0, '#3d405b', 'porch'),
    ("house-10-teal-atap-kuning",  '#90e0d0', '#ffb703', 'shed',    2.2, 1.4,  1.7, '#ffffff', ''),
    ("house-11-abu-atap-hitam",    '#ced4da', '#343a40', 'flat',    2.0, 1.7,  1.8, '#e63946', 'awning'),
    ("house-12-coklat-kayu",       '#bc8a5f', '#5f4127', 'gable',   2.1, 1.2,  1.9, '#3e2a18', 'chimney+porch'),
]

def build(spec):
    name, wall, roof, rtype, w, wh, d, doorc, extra = spec
    m = Mesh()
    # tile rumput diorama ala Mini + jalan setapak
    m.box('#7fb069', 0, 0.06, 0, w+1.1, 0.12, d+1.3)
    m.box('#e8dcc3', 0, 0.135, d/2+0.42, 0.55, 0.03, 0.85)
    y0 = 0.12
    # badan + trim bawah/atas
    m.box(wall, 0, y0+wh/2, 0, w, wh, d)
    m.box('#ffffff', 0, y0+0.07, 0, w+0.08, 0.14, d+0.08)
    m.box('#ffffff', 0, y0+wh-0.05, 0, w+0.08, 0.1, d+0.08)
    # atap
    ry = y0+wh
    if rtype == 'gable':   m.gable_roof(roof, 0, ry, 0, w+0.42, 0.72, d+0.42)
    elif rtype == 'pyramid': m.pyramid_roof(roof, 0, ry, 0, w+0.42, 0.8, d+0.42)
    elif rtype == 'shed':  m.shed_roof(roof, 0, ry, 0, w+0.4, 0.55, d+0.4)
    else:  # flat
        m.box(roof, 0, ry+0.11, 0, w+0.36, 0.22, d+0.36)
        m.box('#ffffff', 0, ry+0.25, 0, w+0.1, 0.06, d+0.1)
    if 'chimney' in extra:
        m.box('#b5654d', w/2-0.38, ry+0.55, -0.25, 0.3, 0.85, 0.3)
        m.box('#8d4a38', w/2-0.38, ry+1.0, -0.25, 0.4, 0.12, 0.4)
    # pintu tengah + jendela kiri-kanan depan, jendela samping
    fz = d/2
    door(m, 0, y0, fz+0.01, doorc)
    window(m, -w/2+0.42, y0+wh*0.58, fz+0.01)
    window(m,  w/2-0.42, y0+wh*0.58, fz+0.01)
    if wh > 1.45:  # lantai atas: jendela tengah atas
        window(m, 0, y0+wh-0.42, fz+0.01, 0.3, 0.36)
    m.box('#ffffff', w/2+0.01, y0+wh*0.58, 0, 0.05, 0.5, 0.42)
    m.box('#9fd8ef', w/2+0.03, y0+wh*0.58, 0, 0.05, 0.42, 0.34)
    if 'porch' in extra:
        m.box('#ffffff', 0, y0+0.95, fz+0.34, 1.15, 0.08, 0.72)          # kanopi teras
        for sx in (-0.5, 0.5):
            m.box('#ffffff', sx, y0+0.47, fz+0.62, 0.09, 0.94, 0.09)     # tiang
        m.box('#d9c7a7', 0, y0+0.04, fz+0.34, 1.2, 0.08, 0.78)          # lantai teras
    if 'awning' in extra:
        for sx in (-w/2+0.42, w/2-0.42):
            m.box(roof, sx, y0+wh*0.58+0.32, fz+0.16, 0.58, 0.06, 0.36)
    # semak + bunga kecil di tile
    m.box('#4c956c', -w/2-0.28, 0.3, fz+0.25, 0.42, 0.36, 0.42)
    m.box('#4c956c',  w/2+0.28, 0.26, fz+0.3, 0.34, 0.28, 0.34)
    m.box('#ef476f', -w/2-0.28, 0.52, fz+0.25, 0.12, 0.1, 0.12)
    m.box('#ffd166',  w/2+0.28, 0.44, fz+0.3, 0.11, 0.09, 0.11)
    return m

def write_glb(m, path, name):
    bin_data = b''; accessors = []; buffer_views = []; materials = []; prims = []
    for color, (pos, norm) in m.parts.items():
        pb = struct.pack('<%df' % len(pos), *pos)
        nb = struct.pack('<%df' % len(norm), *norm)
        off = len(bin_data); bin_data += pb
        buffer_views.append({"buffer": 0, "byteOffset": off, "byteLength": len(pb)})
        xs = pos[0::3]; ys = pos[1::3]; zs = pos[2::3]
        accessors.append({"bufferView": len(buffer_views)-1, "componentType": 5126,
                          "count": len(pos)//3, "type": "VEC3",
                          "min": [min(xs), min(ys), min(zs)], "max": [max(xs), max(ys), max(zs)]})
        pa = len(accessors)-1
        off = len(bin_data); bin_data += nb
        buffer_views.append({"buffer": 0, "byteOffset": off, "byteLength": len(nb)})
        accessors.append({"bufferView": len(buffer_views)-1, "componentType": 5126,
                          "count": len(norm)//3, "type": "VEC3"})
        materials.append({"name": color, "pbrMetallicRoughness": {
            "baseColorFactor": hexrgb(color), "metallicFactor": 0.0, "roughnessFactor": 0.85},
            "doubleSided": True})
        prims.append({"attributes": {"POSITION": pa, "NORMAL": len(accessors)-1},
                      "material": len(materials)-1, "mode": 4})
    gltf = {"asset": {"version": "2.0", "generator": "mini-style house generator (buatan sendiri, gaya Kenney Mini)"},
            "scene": 0, "scenes": [{"nodes": [0]}],
            "nodes": [{"mesh": 0, "name": name}],
            "meshes": [{"name": name, "primitives": prims}],
            "materials": materials, "accessors": accessors, "bufferViews": buffer_views,
            "buffers": [{"byteLength": len(bin_data)}]}
    js = json.dumps(gltf).encode()
    js += b' ' * ((4 - len(js) % 4) % 4)
    bin_data += b'\x00' * ((4 - len(bin_data) % 4) % 4)
    total = 12 + 8 + len(js) + 8 + len(bin_data)
    with open(path, 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, total))
        f.write(struct.pack('<II', len(js), 0x4E4F534A)); f.write(js)
        f.write(struct.pack('<II', len(bin_data), 0x004E4942)); f.write(bin_data)

if __name__ == '__main__':
    for spec in HOUSES:
        p = os.path.join(OUT, spec[0] + '.glb')
        write_glb(build(spec), p, spec[0])
        print(spec[0], os.path.getsize(p))
