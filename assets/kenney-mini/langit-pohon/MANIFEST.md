# Langit, Pohon, Alam, Jalan, Sawah — bergaya Kenney Mini

Stok background buatan sendiri bergaya Kenney Mini (low-poly chunky, flat color)
+ pendamping Kenney Nature Kit asli CC0. Generator: `generate_langit_pohon.py`
(butuh `../houses/generate_houses.py` untuk Mesh/write_glb).
Preview: `preview-langit.png`, `preview-pohon.png`, `preview-alam-jalan-sawah.png`
(render ulang: `node render-preview.mjs`).

## Isi (101 GLB)

- `langit/` 9 panel backdrop 14x8 gradasi + dekor: pagi, siang, sore, senja,
  malam (bulan sabit), malam purnama, mendung, hujan, pelangi.
  Panel berdiri di z=-0.35, dasar y=0; taruh di belakang adegan, skala bebas.
- `awan/` 7 awan melayang (origin tengah): kecil, besar, panjang, mendung,
  senja, malam, hujan (dengan garis hujan).
- `benda-langit/` 8: matahari, matahari-terbit, bulan-sabit, bulan-purnama,
  bintang, bintang-cluster, bintang-jatuh, pelangi (origin tengah).
- `burung/` 8: burung-terbang, burung-terbang-turun, kawanan-burung,
  burung-hinggap, merpati, gagak, burung-hantu, burung-camar (origin tengah,
  yang hinggap lengkap dengan dahan).
- `pohon/` 19 di tile diorama: pohon-besar/sedang/kecil, cemara, cemara-kecil,
  pinus-tinggi, palem, palem-miring, beringin (akar gantung), bambu-rumpun,
  pohon-berbunga-pink, sakura, flamboyan, pohon-kering, pohon-buah-apel,
  pohon-buah-jeruk, pohon-musim-gugur, semak-bunga, bonsai.
- `alam/` 10 di tile diorama: bukit, bukit-bunga, gunung, gunung-salju,
  gunung-berapi, jurang (sungai di dasar), lembah (sungai + rumah kecil),
  tebing, gua (mulut gelap + mata), air-terjun-alam (kolam + pelangi kecil).
- `jalan/` 12 di tile diorama: jalan-aspal, jalan-aspal-belok,
  jalan-aspal-pertigaan, jalan-tanah, jalan-setapak, jembatan-kayu,
  jembatan-batu, jembatan-gantung, trotoar, zebra-cross (lampu lalu lintas),
  lampu-jalan, lampu-taman.
- `sawah/` 6 di tile diorama: sawah-berair, sawah-hijau, sawah-menguning,
  sawah-pematang, sawah-irigasi (saluran beton + pintu air), saung-sawah
  (saung panggung + orang-orangan sawah).
- `kenney-nature/` 22 Kenney Nature Kit asli CC0: tree_oak (+fall/dark),
  tree_palm, tree_palmBend, tree_pineTallA, tree_pineRoundA, tree_cone,
  tree_fat, tree_tall, tree_small, tree_blocks, tree_detailed, tree_plateau,
  plant_bushLarge, plant_bush, flower_redA, mushroom_redGroup, stump_round,
  log, cactus_tall, rock_largeA.

## Catatan pakai

- Langit panel + awan/benda/burung melayang: posisikan manual di adegan,
  gerakkan pelan (awan drift, burung lewat, bintang kelip via skala).
- Ganti panel langit per adegan (pagi/siang/sore/malam bergantian) supaya
  timeline terasa beda; jangan satu langit untuk semua adegan.
- Pohon/alam/jalan/sawah tile-nya bisa disembunyikan dengan menenggelamkan
  y sedikit bila mau menyatu dengan tanah adegan.
- Semua buatan sendiri bebas pakai; Kenney asli CC0 (kenney.nl).
