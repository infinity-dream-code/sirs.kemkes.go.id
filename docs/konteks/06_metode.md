# 06 Metode (sesuai BAB III R13 dan notebook final)

Jenis penelitian:
- **Kuantitatif**, dengan metode eksperimen komputasional komparatif pada data sekunder tanpa label (*unsupervised*).
- Kata "kualitatif" di naskah hanya berarti tafsir profil segmen dari angka. Ini bukan *mixed method*.
- Hanya metode reduksi dimensi yang diubah; faktor lain dibuat sama (Tabel 3.1).

Alur (Gambar 3.1):
1. pengumpulan data;
2. pembersihan data dan pembentukan fitur;
3. pengelompokan ke domain;
4. reduksi dimensi: 4a EFA, 4b *autoencoder*;
5. K-Means;
6. evaluasi;
7. perbandingan.

## Jalur A: EFA (notebook `kode/notebook/01_efa.ipynb`, ±19 detik)
Dijalankan per domain, lalu skor kelima domain digabung menjadi 35 kolom.
1. Fitur dengan simpangan baku nol dibuang, lalu dihitung matriks korelasi Pearson.
2. Uji KMO dan Bartlett, memakai factor_analyzer.
   - Acuan kelayakan praktis KMO ≥ 0,6.
   - Domain dengan KMO < 0,6 tetap dianalisis seperti penelitian sebelumnya, ditafsirkan hati-hati, dan dicatat sebagai keterbatasan.
3. Jumlah faktor **ditetapkan** 10/10/10/3/2, sama dengan penelitian sebelumnya.
   - Di kode: `max(2, min(jumlah eigenvalue>1, 10))`.
   - Jumlah faktor menurut Kaiser tanpa batas dilaporkan sebagai pembanding.
4. **PAF ditulis sendiri dengan NumPy.**
   - Alasan: `factor_analyzer` dengan `method='principal'` sebenarnya PCA (SVD, tanpa komunalitas).
   - Langkah:
     1. komunalitas awal = SMC, dibatasi 0,005–0,995;
     2. diagonal matriks korelasi diganti komunalitas;
     3. eigenvector × akar eigenvalue = *loading*;
     4. komunalitas diperbarui = jumlah kuadrat *loading*;
     5. ulangi sampai perubahan maksimum < 1e-6 atau 1.000 iterasi.
   - Batas 0,995 mencegah kasus Heywood.
5. Rotasi **Varimax** (factor_analyzer). Faktor diurutkan menurut variansi yang dijelaskan, dan tandanya diseragamkan sehingga jumlah *loading* tiap faktor tidak negatif.
6. Skor faktor dengan metode regresi: **F = Z R⁻¹ Λ** (Persamaan 3.1).
   - Hasil diperiksa: tidak ada nilai kosong dan tidak ada |skor| ≥ 100.
   - EFA deterministik, jadi cukup dijalankan sekali.

Alasan Varimax (bersumber):
- mengikuti Jondya 2026b;
- rotasi paling banyak dipakai (Sürücü et al. 2024);
- ortogonal, sehingga *loading* = korelasi dan sebanding dengan korelasi Pearson pada AE untuk ukuran keterlacakan.

## Jalur B: *autoencoder* (notebook `kode/notebook/02_autoencoder.ipynb`, ±4,5 menit di CPU)
**Arsitektur:**
- **470 → 256 → 128 → 35 → 128 → 256 → 470**, *undercomplete*, *fully connected*, PyTorch versi CPU.
- Setiap lapisan tersembunyi: Linear → BatchNorm1d → LeakyReLU (kemiringan 0,1).
- *Bottleneck* 35 berupa Linear tanpa aktivasi, sehingga rentang kode laten tidak dibatasi, seperti skor faktor. Lapisan keluaran juga Linear.
- **317.945 parameter**: 316.409 bobot dan bias ditambah 1.536 parameter BatchNorm.
- **BAB III sengaja tidak menulis ukuran 256/128 maupun jumlah parameter.** Tabel 3.7 hanya berisi Bagian | Lapisan | Komponen dengan Lapisan 1–6. Ukuran masuk BAB IV.

**Pembagian dan penskalaan data:**
- Pembagian acak sederhana dengan seed 42: latih **2.979**, validasi **331** RS (10%).
  - Pembagian dibuat sekali dan dipakai sama untuk kelima seed.
  - Disimpan di `kode/output/tarikan_2026-10-12/skripsi_ae_pembagian_data.csv`.
- StandardScaler di-*fit* pada data latih **saja**, lalu diterapkan ke data validasi dan seluruh RS.
  - Di jalur EFA, standardisasi memakai seluruh RS karena EFA tidak punya data validasi.
- Terdapat 1 kolom konstan di data latih: `sdm_dokter_gigi_spesialis_patologi_mulut_dan_maksilofa`. Kolom ini hanya terisi di 1 RS, dan RS itu masuk data validasi.

**Pelatihan (Tabel 3.8):**
- *Loss*: MSE rekonstruksi.
- Adam dengan lr 0,001; ReduceLROnPlateau faktor 0,5 bila tidak membaik selama 15 epoch.
- *Weight decay* 1e-5, *batch* 128, *gradient clipping* norma 1,0.
- Paling banyak 400 epoch. *Early stopping*: berhenti bila MSE validasi tidak turun lebih dari 1e-5 selama 40 epoch, lalu bobot terbaik dipulihkan.
- **Seed: 42 (model utama), 0, 1, 7, 21.** Hasil AE dilaporkan sebagai rata-rata ± SD dari 5 seed.

**Ukuran tambahan:**
- R² = 1 − MSE / variansi total.
- Pemeriksaan dimensi laten: SD < 0,01 dianggap tidak informatif. Rata-rata |korelasi| antardimensi juga dihitung.

**Uji kewajaran (bukan pencarian hiperparameter):** arsitektur dasar dibandingkan dengan 4 varian pada seed yang sama:
- tanpa BatchNorm;
- *dropout* 0,1;
- lebih lebar (512-256);
- lebih dalam (256-128-64).
- Tiga varian terakhir tanpa BatchNorm.

## K-Means (notebook `kode/notebook/03_kmeans.ipynb`, ±1,5 menit; satu notebook untuk kedua jalur)
**Protokol identik untuk kedua representasi 35 dimensi:**
1. *Winsorization* persentil 1–99 per dimensi (Persamaan 3.2: x′ = min(max(x, P1), P99)).
2. Standardisasi z-score.
3. K-Means dengan k = 2–10, k-means++ (scikit-learn), `n_init` 50, `random_state` 42. Hasil dengan *inertia* terendah yang dipakai.
4. Setiap k dinilai dengan Silhouette, CH, DB, dan persentase klaster terkecil.
5. **Aturan memilih k:** di antara k ≥ 3 yang klaster terkecilnya berisi ≥ 1% RS (≥ 34 RS), pilih k dengan Silhouette tertinggi. Bila tidak ada yang memenuhi, pilih Silhouette tertinggi tanpa syarat.
6. Kedua jalur dibandingkan pada **k hasil aturan di EFA**; ini perbandingan utama.
   - k pilihan aturan pada AE dilaporkan sebagai pelengkap (Step 5a).
   - Hasilnya: k = 3 untuk EFA dan untuk kelima seed AE, jadi perbandingan pelengkap sama dengan perbandingan utama.

**Alasan dan aturan tambahan:**
- Alasan k ≥ 3: segmentasi harus lebih rinci daripada dua kelompok.
- Alasan batas 1%: mencegah klaster yang hanya berisi segelintir RS ekstrem.
  - Jondya 2026a melaporkan K-Means tanpa *winsorization* memisahkan 1 RS sebagai klaster tersendiri. Kemungkinan besar itu gejala bug kolom kembar.
- **Penomoran klaster:** diurutkan dari skor ukuran terkecil. Skor ukuran = rata-rata z-score `total_tt`, `total_layanan`, dan `total_sdm` setelah *winsorization*. Skor ini hanya untuk penomoran, bukan masukan K-Means.
- Stabilitas K-Means diuji dengan 10 seed: 0, 1, 7, 21, 42, 99, 123, 2026, 2027, 2028.

## Evaluasi (Tabel 3.9)
| Aspek | Alat ukur | Arah | Dihitung pada |
|---|---|---|---|
| Struktur klaster | Silhouette, CH (makin tinggi makin baik); DB (makin rendah makin baik) | | ruang representasi dan **ruang bersama** |
| Ukuran klaster | % klaster terkecil | ≥ 1% | semua k |
| Kesesuaian partisi | ARI EFA vs AE | 1 = identik, ≈0 = setara acak | k pembanding |
| Stabilitas | ARI antar-seed AE dan antar-seed K-Means | makin tinggi makin stabil | k pembanding |
| Profil segmen | median variabel asli, komposisi kelas, profil domain EFA, label segmen | deskriptif | variabel asli |
| Keterlacakan dimensi | % dimensi yang punya ≥ 1 fitur dengan \|loading\| (EFA) atau \|r Pearson laten–fitur\| (AE) ≥ 0,40 | makin tinggi makin mudah ditafsirkan | 35 dimensi |
| Kejelasan segmen | *fidelity* pohon keputusan pengganti (kedalaman ≤ 3, `random_state` 42, 470 fitur asli dalam satuan asli) | makin tinggi makin mudah dijelaskan | 470 fitur asli |

**Penjelasan istilah:**
- **Ruang bersama:** metrik internal dihitung ulang pada ruang yang sama untuk kedua jalur, yaitu 470 fitur asli dalam bentuk z-score, dan juga dalam bentuk *winsorization* + z-score (Step 5b). Tujuannya agar keunggulan satu jalur tidak semata-mata karena ruang representasinya sendiri.
- **Patokan deskriptif:** selisih AE − EFA dibagi SD antar-seed AE. Selisih < 2 SD belum dianggap tegas. Ini bukan uji signifikansi.
- **Keterlacakan:**
  - Ambang 0,40 mengacu pada Kaçak dan Kılıç (2025).
  - Cakupan domain dihitung pada 3 kelompok yang tidak tumpang tindih: `sdm_`, `layan_`, `tt_`.
- ***Fidelity*** = seberapa tepat pohon keputusan sederhana menirukan label klaster (Hu et al. 2026). *Fidelity* bukan "kebenaran" klaster.
- **Tanpa validasi eksternal**, karena:
  - tidak ada label kebenaran;
  - kolom akreditasi SIRS kosong seluruhnya;
  - kelas RS bukan label kebenaran (memakai kelas sebagai kebenaran bertentangan dengan masalah penelitian), sehingga kelas hanya dipakai sebagai penafsir segmen.

## Eksperimen komputasional komparatif (2.2.8, Gambar 2.4 dari Xue et al. 2023)
**Pemetaan unsur gambar ke penelitian ini:**
- masukan = 470 fitur RS;
- faktor terkendali = metode reduksi (EFA atau AE);
- faktor tak terkendali = bobot awal acak AE, ditekan dengan 5 seed;
- keluaran = klaster dan metriknya.

**Yang dijaga sama:** fitur, 35 dimensi, pra-pemrosesan, protokol K-Means, dan cara evaluasi. Ini pemblokan: kedua jalur memakai data yang sama persis.

**Alasan memakai metode ini:**
- tujuan penelitian memang membandingkan metode;
- percobaan tidak mungkin dilakukan pada RS fisik;
- data tanpa label menuntut perbandingan yang adil dan dapat diulang (Van Mechelen et al. 2023);
- penelitian serupa: Prasetyawan dan Gatra (2025); Fajrin, Apriani, dan Rismayati (2026).

**Kelemahan yang diakui:** EFA dijalankan per domain, sedangkan AE pada seluruh fitur sekaligus. Pengaruh perbedaan ini tidak terpisah dari pengaruh linear vs nonlinear (ditulis di akhir 2.2.8).

## Lingkungan (Tabel 3.10)
- Perangkat: Intel Core i5-12450HX (8 inti, 12 *thread*), RAM 19,7 GB, RTX 3050 6 GB (tidak dipakai karena PyTorch versi CPU), Windows 11 Home Single Language.
- Pustaka:
  - Python 3.13.5;
  - penarikan data: requests 2.32.3, beautifulsoup4 4.12.3, lxml 5.3.0;
  - pengolahan: pandas 2.2.3, NumPy 2.1.3, SciPy 1.15.3;
  - EFA: factor_analyzer 0.5.1 (PAF ditulis dengan NumPy);
  - *autoencoder*: PyTorch 2.9.1 (CPU);
  - K-Means, metrik, dan pohon keputusan: scikit-learn 1.6.1;
  - visualisasi: matplotlib 3.10.0, seaborn 0.13.2.
- Setiap notebook mencetak versi Python dan pustaka. Reproduksibilitas sudah dicek:
  - K-Means dijalankan 2× dengan hasil identik;
  - AE seed 42 dilatih ulang, selisih laten hanya 5e-7.
