# 05 Data dan Angka

## Sumber dan penarikan (data skripsi = tarikan Oktober)
- **Daftar RS:** endpoint publik `https://sirs.kemkes.go.id/fo/home/rekap_rs_all?id=0`.
  - Format JSON, berisi 3.322 RS dengan kolom kode, nama, nama_prop, kab, alamat, telepon, pemilik, kelas, jenis.
  - Cakupannya "RS aktif, selain RS Darurat".
- **Isi tiap RS:** halaman `https://sirs.kemkes.go.id/fo/home/profile_rs/{kode}`.
  - Halaman ini memuat profil, tempat tidur, layanan, dan SDM.
  - Provinsi dan kab/kota tidak lagi tampil di halaman ini, sehingga diisi dari daftar `rekap_rs_all`.
- **Penarikan:** 12 Okt 2026 pukul 23.35 sampai 13 Okt 2026 pukul 01.30, satu RS per ±1,8 detik. Hasilnya 3.322/3.322 RS tersimpan.
  - Skrip: `kode/scripts/tarik_rs.py`, yang bisa dilanjutkan bila terputus.
- **SIRS 12 Okt 2026 = 3.322 RS.**
  - Per kelas: C 1.822, D 871, B 452, A 86, D Pratama 85, Non Kelas 5, Belum Ditetapkan 1.
  - Per jenis: RSU 2.823, RSIA 298. Swasta 946.
- SIRS masih memakai kelas A–D karena Permenkes 6/2026 memberi masa penyesuaian 2 tahun.

## Data mentah (Tabel 3.2)
| Tabel | Isi | Baris | RS |
|---|---|---|---|
| Profil | 17 kolom | 3.322 | 3.322 |
| Tempat tidur | 33 kelas perawatan | 57.047 | 3.299 |
| Layanan | 316 jenis | 186.526 | 3.308 |
| SDM | 409 jenis + 43 kelompok | 171.247 | 3.289 |

- **29 RS** tidak punya baris di paling sedikit satu tabel TT, layanan, atau SDM. Uji sensitivitas tanpa ke-29 RS ini belum dijalankan.
- **19 label di luar 802 kolom acuan** tidak masuk fitur, tetapi tetap dihitung di `total_*`:
  - 18 jenis SDM baru, misalnya Psikolog Klinis (671 RS, 1.142 tenaga), ditambah 17 subspesialis; totalnya 0,10% tenaga;
  - 1 kelas TT "ujicoba B" (9 TT, data uji coba).
  - Inilah sebabnya data mentah berisi 409 jenis SDM dan 33 kelas TT, sedangkan fitur hanya 391 dan 32.

## Pembersihan
- `fitur.csv` berukuran 3.322 × 802 (17 kolom profil + 785 fitur numerik).
- `data_bersih.csv` berukuran **3.310 × 792**: 12 RS dibuang karena semua fiturnya nol, dan provinsi/kabkota tidak ada yang kosong.
- Kelas pada data bersih: C 1.819, D 867, B 452, A 86, D Pratama 81, Non Kelas 4, Belum Ditetapkan 1.
- Kolom yang dibuang:
  - 100% kosong: lon, lat, akreditasi, kecamatan;
  - bukan fitur: nama, direktur, alamat, telepon;
  - luas tanah dan luas bangunan.
- Kolom identitas: kode_rs, jenis, kelas, status_blu, kepemilikan, provinsi, kabkota.
- **Aturan penamaan kolom** (hasil rekayasa balik dari fitur.csv lama, dan terbukti menghasilkan ulang berkas lama persis):
  - huruf kecil;
  - setiap spasi, "/", dan "-" menjadi "_" satu per satu (tidak digabung);
  - label dipotong: layanan 50 karakter, jenis SDM 50, grup SDM 40, TT tidak dipotong;
  - nama SDM yang bentrok setelah dipotong diberi akhiran _1, _2 menurut abjad label mentah.

## Komposisi 785 fitur numerik (Tabel 3.3)
| Kelompok | Awalan | Jumlah | Nilai |
|---|---|---|---|
| Agregat | `total_` | 3 | cacah (total_tt, total_layanan, total_sdm) |
| Tempat tidur per kelas | `tt_` | 32 | cacah |
| Layanan | `layan_` | 316 | biner 0/1 |
| SDM per jenis | `sdm_` | 391 | cacah |
| SDM per kelompok | `grpsdm_` | 43 | cacah |

Sifat data: 81,2% sel bernilai nol, 255 fitur berisi lebih dari 90% nol, berekor panjang, dan merupakan campuran biner dan cacah.

## Domain (Tabel 3.5, aturan kata kunci dari penelitian sebelumnya)
| Domain | Kriteria | Fitur |
|---|---|---|
| SDM | kolom `sdm_` yang namanya memuat dokter, perawat, bidan, administrasi, atau manajemen | 122 |
| Layanan | semua kolom `layan_` | 316 |
| Kapasitas TT | semua kolom `tt_` | 32 |
| Fasilitas penunjang | kolom `layan_` yang memuat laborator, radiolog, ct_scan, bank_darah, atau rontgen | 14 |
| Penunjang operasional | kolom `layan_` yang memuat cssd, steril, farmasi, laundry, linen, atau gizi | 4 |
| **Jumlah keanggotaan** | | **488** |
| **Fitur unik** | | **470** |

## Angka kanonik (jangan tertukar)
- **785** = semua fitur numerik. Tidak semuanya dipakai.
- **488** = jumlah ukuran 5 domain (122 + 316 + 32 + 14 + 4). **Angka ini yang tertulis di jurnal JUSIN.**
  - Angkanya menggelembung karena 17 kolom masuk ke lebih dari satu domain: 16 kolom di 2 domain, dan 1 kolom (`layan_laboratorium_gizi`) di 3 domain. Kelebihannya 16 + 2 = 18.
- **470** = fitur unik yang dipakai EFA **dan** *autoencoder* (data Oktober). Angka ini hitungan sendiri, tidak tertulis di jurnal.
- **469** = angka untuk data Mei saja, karena di data Mei ada 1 kolom kembar. Jangan dipakai untuk skripsi.
- **315** = 785 − 470, yaitu 269 `sdm_` yang tidak lolos kata kunci + 43 `grpsdm_` + 3 `total_`.
- **35** = jumlah faktor EFA (10 + 10 + 10 + 3 + 2) = ukuran *bottleneck autoencoder* (sengaja disamakan).
- Aturan pakai:
  - Di BAB I/II dan saat mengutip JUSIN, tulis 488 dan sebut "menurut jurnal".
  - Di BAB III/IV (*pipeline* sendiri), tulis 470.
  - Jangan pernah menulis "470 disebut di jurnal".
- *Autoencoder* sengaja TIDAK memakai 785 fitur, supaya perbandingannya adil. Gagasan "AE pada 785 fitur" cukup menjadi saran penelitian lanjutan.

## Titik rawan data (belum ada keputusan user)
- 269 kolom `sdm_` yang tidak lolos kata kunci memuat **53,6% tenaga** (650.972 dari 1.214.642 orang).
  - Termasuk `sdm_ners` (122.732) dan `sdm_apoteker` (22.620).
  - Sebaliknya, `sdm_perawat_(non_ners)` masuk domain karena namanya memuat "perawat".
  - Tenaga tersebut tetap terbaca lewat `total_sdm` pada profil segmen.
  - BAB III 3.5 hanya menyebutnya sebagai keterbatasan, tanpa angka.
- `grpsdm_` bukan rekap persis `sdm_` (jumlah 1.048.674 vs 1.214.642).
- Data tanpa koordinat (lon/lat kosong), sehingga peta sebaran hanya bisa dibuat per provinsi.

## Data lama (Mei 2026), hanya untuk konteks
- Ditarik 7 Mei 2026: 3.304 RS, 3.292 RS setelah bersih. Daftar kodenya berasal dari GitHub zakiego 2021 ditambah 576 kode dari rekap SIRS.
- Data inilah yang dipakai paper JUSIN. Paper menulis "data rumah sakit di seluruh Indonesia" tanpa menyebut tanggal penarikan.
- Paper JUSIN menulis kalimat BLU/BLUD secara terbalik: 2.410 RS adalah **non** BLU/BLUD, sedangkan paper menyebutnya "BLU/BLUD mendominasi".
- **Bug kolom kembar (data Mei):**
  - `layan_transplantasi_jaringan_sklera` identik dengan `layan_penyimpanan_(bank)_mata`, sehingga matriks korelasi domain Layanan singular.
  - Akibatnya Bartlett bernilai `nan` dan skor faktor Layanan meledak.
  - Dari situ lahir hasil K-Means yang tidak valid: Silhouette 0,1802 dan klaster 2.138/417/737.
  - Bug sudah diperbaiki di notebook final. Data Oktober tidak lagi memiliki kolom kembar.
- Jangan menulis "seluruh rumah sakit di Indonesia" tanpa bukti. Untuk data Oktober, tulis "seluruh RS aktif selain RS darurat yang tercantum di rekap SIRS per 12 Okt 2026".
