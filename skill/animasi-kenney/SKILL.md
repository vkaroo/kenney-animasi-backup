---
name: animasi-kenney
description: Animasi bergaya Kenney Mini untuk ximo — video animasi 3D aset Mini Kenney (karakter + background full aset) untuk Animovasi (YouTube) dan versi stickman sederhana untuk TikTok. Berisi stok aset lengkap (karakter, rumah, toko/ruko/gedung, sungai, interior/perabotan, kendaraan, langit/awan/bulan/bintang/matahari/burung, pohon, bukit/gunung/jurang/lembah/tebing/gua/air terjun, jalan/jembatan/trotoar/zebra cross/lampu jalan, sawah/pematang/irigasi/saung), aturan adegan (tiap kata narator jadi aksi sinkron, karakter semua dibedakan, background+langit bervariasi bergantian, rumah diam, text box saja tanpa teks atas), generator aset buatan sendiri bergaya Mini, dan pipeline render Three.js. Dipakai setiap membuat/mengedit video Animasi Masyarakat/Animovasi atau menambah stok aset Kenney.
---

# Animasi Bergaya Kenney Mini

Jalur video animasi motivasi/inspirasi ximo: **Animovasi** di YouTube
(full aset 3D Mini Kenney termasuk karakter) dan **Animasi Masyarakat**
@animas.id di TikTok (versi sederhana stickman 2D, naskah sama).
Gaya Kenney juga cocok untuk video anak (warna cerah, bentuk sederhana).

## Stok aset — di mana, isinya apa

Semua di `~/workspace/asset-packs-background/kenney-mini/` (446+ GLB).
Baca `MANIFEST.md` tiap folder sebelum memilih; jangan mengarang nama file.

| Folder | Isi |
|---|---|
| `models/` | Karakter Mini Kenney asli CC0 (male/female/worker/dll, animasi bawaan walk/idle/emote/holding/attack/crouch) + prop |
| `houses/` | 12 rumah buatan sendiri bergaya Mini + 21 rumah Kenney City Suburban CC0 + potongan Mini Forest/Shop/Arcade. Generator `generate_houses.py` (Mesh/write_glb dipakai semua generator lain) |
| `stock/` | 38 buatan sendiri: toko 6, ruko 6, gedung 6, sungai-alam 8, jalan-kota 6, desa-sawah 6 + Kenney commercial/nature CC0. Generator `generate_stock.py` |
| `interior/` | 12 set ruangan (ruang tamu/kamar/dapur/ruang keluarga/kamar mandi/ruang kerja, 2 varian), 35 perabotan satuan (kipas, AC, TV, kulkas, kursi, ranjang, lemari, kompor, mesin cuci, dll), 99 Kenney Furniture Kit CC0 |
| `kendaraan/` | 27 buatan sendiri: mobil 5, motor matic 3, sport 2, bebek, sepeda 3, becak 2, angkot 2, bus 2, truk 3, perahu 4 (depan ke +X) |
| `langit-pohon/` | Panel langit 9 (pagi/siang/sore/senja/malam/purnama/mendung/hujan/pelangi), awan 7, benda langit 8 (matahari/terbit/bulan sabit/purnama/bintang/cluster/jatuh/pelangi), burung 8, pohon 19 (besar/kecil/cemara/palem/beringin/bambu/berbunga/sakura/flamboyan/kering/buah/gugur/semak/bonsai), alam 10 (bukit/gunung/salju/berapi/jurang/lembah/tebing/gua/air terjun), jalan 12 (aspal/belok/pertigaan/tanah/setapak/jembatan kayu/batu/gantung/trotoar/zebra cross/lampu jalan/taman), sawah 6 (berair/hijau/menguning/pematang/irigasi/saung), 22 Kenney Nature CC0 |

Paket Kenney lain di `~/workspace/asset-packs-background/`:
`kenney-nature/` (329 GLB), `kenney-city-suburban/commercial/roads`,
`kenney-furniture/`. Daftar link unduh CC0 hemat ruang:
`~/workspace/asset-packs-background/LIST-LINK-DOWNLOAD.md` — unduh hanya
yang dibutuhkan, cek lisensi per paket/model, hanya CC0/CC BY (NC/ND jangan).

Lisensi: semua buatan sendiri bebas pakai. Kenney asli CC0 (kenney.nl),
tanpa atribusi wajib. Papan nama toko/ruko/gedung buatan sendiri berupa
balok warna tanpa teks huruf — tambah teks 2D di adegan bila perlu.

## Aturan adegan (keputusan ximo, jangan dilanggar)

1. **Pahami dulu alur/lokasi/situasi**, baru putuskan background. Jangan
   asal cari/tempel aset. Contoh logika tempat: orang pinjam datang ke
   rumah; menagih kita yang ke rumah dia, dia ngintip jendela.
2. **Background kaya objek beda-beda**, bukan copy-paste. Tiap adegan
   daftar objeknya dibuat dulu; tiap rumah/pohon/properti beda bentuk,
   ukuran, gerak. Aset hanya memperindah, terutama view depan, dipakai
   seperlunya; yang tidak ada asetnya bikin sendiri on the spot (generator),
   jangan dipaksakan/diulang. Bangunan habis → pepohonan taman/hutan,
   pertokoan, apa saja yang masuk akal.
3. **Langit tidak boleh kosong**: panel langit + awan/bintang/bulan/
   matahari/burung, bergantian siang berawan/malam berbintang/fajar/sore
   antar adegan supaya timeline terasa beda.
4. **Rumah/bangunan diam** di tanahnya; yang bergerak karakter + kamera
   pelan. Rumah ikut jalan = ditolak.
5. **Semua karakter dibedakan.** Hitung dulu berapa kali tokoh utama
   berinteraksi dengan orang, siapkan aset karakternya satu-satu; penipu
   tidak boleh sama dengan peminjam. Tokoh utama konsisten satu model.
6. **Tiap kata narator jadi aksi sinkron** pada detik yang sama (timing
   kata dari Whisper). Cut/geser/tambah adegan boleh supaya pas. Adegan
   pengulangan diubah aksinya (pinjam koin ≠ titip modal koper ≠ memberi
   makanan). Pembuka paling bervariasi, beda aksi dari adegan berikut
   (mis. santai nonton TV di halaman, bukan memberi pinjaman lagi).
7. **Text box obrolan saja, tanpa teks atas** — penonton dengar narator +
   baca text box, teks atas bikin sibuk. Karaoke frasa 2–3 kata di bawah.
8. **Kontak/logika tubuh benar**: tangan menyentuh benda, duduk di
   sadel/jok kendaraan tangan di setang kaki di pedal/footstep, arah
   langkah/tatapan terbaca maju, tidak menatap kamera saat bergerak.
   Model Mini tanpa jari — benda dekat tangan, jangan klaim digenggam jari.
9. **Gerakan luwes**: pose-to-pose, antisipasi → aksi → kontak → settle,
   easing, follow-through; spacing konstan terasa robot. Animasi bawaan
   Mini (walk/idle/emote) dipakai dan disesuaikan, bukan copy-paste identik.
10. Suara narator laki-laki Sadachbia (Gemini TTS) tempo bawaan ±89
    kata/menit. Jangan pernah suara wanita.
11. Thumbnail cukup judul, jangan bocorkan jawaban/pemenang. Caption hook
    kedua, kata terkuat di depan, tutup satu ajakan, hashtag 5.
12. Draf dulu bila ximo minta: versi 2D sederhana (animasi sederhana,
    adegan detail, tanpa TTS) dinilai dulu, baru convert 3D aset.
    Versi TikTok = stickman 2D sederhana naskah+narasi sama, remake
    benar-benar beda — tidak boleh reupload file sama antar platform.

## Pipeline render (terbukti Orang Royal/Serabutan/Gaji Naik)

- Three.js + GLTFLoader, halaman adegan HTML per video (contoh
  `~/workspace/orang-royal/scene-full-v3.html`), render frame Playwright
  Chromium (`~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome`,
  helper `~/workspace/orang-royal/_cdp.mjs`), gabung ffmpeg 720×1280
  24fps + audio narasi + karaoke ASS.
- Kerja berat di sandbox ComputeSDK 16 vCPU (coba 32 bila kosong), satu
  sandbox dipakai terus maks 6 jam, jangan deploy/destroy berulang.
- QC internal sebelum kirim: frame ukuran HP + contact sheet, karakter
  utuh, balon/karaoke di dalam frame, kata karaoke cocok aksi, cek
  keseluruhan adegan tiap revisi bukan cuma detail yang baru diperbaiki.
  Sheet QC tidak ditampilkan ke chat; kirim videonya saja. Deadline tidak
  mengalahkan QC.
- Upload file cloud wajib browser cloud dikunci eksplisit sejak tugas
  dibuat (file ada di VM, bukan HP). Cek channel aktif sebelum upload.
  Upload hanya setelah ximo menilai dan setuju.

## Menambah aset baru bergaya Mini

Pola generator yang sudah terbukti (Python murni, tanpa dependensi):

1. Impor `Mesh, write_glb` dari `houses/generate_houses.py`.
   `Mesh.box(color,cx,cy,cz,sx,sy,sz)`, `gable_roof`, `pyramid_roof`,
   `shed_roof`; material per warna flat, GLB satu mesh.
2. Helper siap pakai di `langit-pohon/generate_langit_pohon.py`:
   `beam` (balok antar dua titik — cabang, dahan, tali, garis hujan),
   `disc` (cakram matahari/bulan), `star`, `cloud`, `sun`, `crescent`,
   `fullmoon`, `rainbow`, `bird_front`, `canopy`, `trunk`, `hill`,
   `lamp_post`, `rice_clumps`, `tile`, `mini_tree`, `rock`.
3. Konvensi: aset tanah di atas tile diorama (rumput `#7fb069`, tebal
   0.12, dasar y=0); aset melayang (awan/benda/burung) origin di tengah;
   kendaraan depan ke +X; panel langit 14×8 dasar y=0.
4. Warna flat cerah ala Kenney, bentuk chunky sederhana, trim putih.
   Deterministik: `random.Random(seed)` untuk sebaran bintang/buah/bunga.
5. Sesudah generate: tambah ke `items.json`, render preview
   (`preview.html` + `render-preview.mjs`, GLTFLoader, label sprite),
   verifikasi semua GLB termuat tanpa gagal, perbarui `MANIFEST.md`,
   kirim preview ke ximo.
6. Aset Kenney asli yang dibutuhkan: salin GLB dari paket CC0 yang sudah
   ada di `asset-packs-background/`, catat sumber+lisensi di manifest.

## Backup GitHub

Skill ini + asset pack `kenney-mini` dibackup ke repo GitHub ximo
(akun `vkaroo` via konektor `custom.github`, token di brankas konektor —
jangan pernah tampilkan/simpan token di chat/file/log). Push lewat
contents/Git Data API `api.github.com` (git push HTTPS tidak bisa memakai
konektor). Perbarui backup tiap stok aset/skill berubah besar.
