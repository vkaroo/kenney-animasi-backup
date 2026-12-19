# Kenney Animasi — Skill + Asset Pack Backup

Backup skill animasi bergaya Kenney Mini dan stok asetnya untuk
Animovasi (YouTube) / Animasi Masyarakat (TikTok).

## Lihat hasilnya di YouTube

Penasaran aset ini dipakai buat apa? Mampir ke channel kami:

- ▶️ **Animovasi** — ANIMASI, MOTIVASI & INSPIRASI, yang lahir dari
  keresahan kehidupan sehari-hari:
  https://www.youtube.com/@animovasi
- 🎬 Contoh video: **Orang Royal Sering Tertipu, Kok Hidupnya Enak?**
  https://youtube.com/shorts/21p4p8ySyvw

- `skill/animasi-kenney/SKILL.md` — skill khusus animasi bergaya Kenney:
  stok aset, aturan adegan, pipeline render, cara menambah aset.
- `assets/kenney-mini/` — 446+ GLB: karakter Mini, rumah, toko/ruko/gedung,
  sungai, interior/perabotan, kendaraan, langit/awan/benda langit/burung,
  pohon, alam (bukit/gunung/jurang/lembah/tebing/gua/air terjun),
  jalan/jembatan/trotoar/zebra cross/lampu jalan,
  sawah/pematang/irigasi/saung. Tiap folder ada `MANIFEST.md`,
  generator Python, dan preview PNG.

Aset buatan sendiri bebas pakai. Aset Kenney asli dari kenney.nl berlisensi
CC0. Generator butuh `assets/kenney-mini/houses/generate_houses.py`.

## Sumber & Kredit — Kenney (CC0)

Sebagian aset di repo ini adalah aset asli **Kenney** — terima kasih,
Kenney! Sumber resmi: [kenney.nl](https://kenney.nl) ·
semua paket di bawah berlisensi
[CC0 1.0 (public domain)](https://creativecommons.org/publicdomain/zero/1.0/),
bebas dipakai termasuk komersial, kredit tidak wajib tapi kami cantumkan.

| Paket Kenney asli | Sumber resmi | Dipakai di repo ini |
|---|---|---|
| Mini Characters | https://kenney.nl/assets/mini-characters | `assets/kenney-mini/models/` (karakter + koper) |
| Mini Forest | https://kenney.nl/assets/mini-forest | `models/`, `houses/kenney-mini-pieces/` |
| Mini Shop | https://kenney.nl/assets/mini-shop | `models/`, `houses/kenney-mini-pieces/` |
| Mini Skate | https://kenney.nl/assets/mini-skate | `models/`, `kendaraan/kenney-mini-skate-vehicle.glb` |
| Mini Arcade | https://kenney.nl/assets/mini-arcade | `models/`, `houses/kenney-mini-pieces/` |
| Mini Arena | https://kenney.nl/assets/mini-arena | `models/` |
| Mini Dungeon | https://kenney.nl/assets/mini-dungeon | `models/` (koin, peti, tong, dll) |
| City Kit Suburban | https://kenney.nl/assets/city-kit-suburban | `houses/kenney-suburban/` (21 rumah) |
| City Kit Commercial | https://kenney.nl/assets/city-kit-commercial | `stock/kenney-commercial/` |
| Furniture Kit | https://kenney.nl/assets/furniture-kit | `interior/kenney-furniture/` (99 properti) |
| Nature Kit | https://kenney.nl/assets/nature-kit | `stock/kenney-nature/`, `langit-pohon/kenney-nature/` |

Catatan asal file: GLB paket Mini diambil dari dataset
[HuggingFace `codepawl/kenney-glb`](https://huggingface.co/datasets/codepawl/kenney-glb)
(salinan GLB Kenney CC0 yang sama) karena kenney.nl memblokir unduhan
langsung dari server kami; sumber resmi dan lisensinya tetap Kenney di
tautan di atas. Rincian per file ada di `MANIFEST.md` tiap folder.

Aset lain di repo ini (rumah/toko/ruko/gedung/sungai/interior/perabotan/
kendaraan/langit/pohon/alam/jalan/sawah buatan sendiri) hanya **bergaya**
Kenney Mini — dibuat sendiri dengan generator Python di repo ini, bukan
aset Kenney, dan bebas dipakai.
