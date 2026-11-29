# K-Means dan Evaluasi

[← Kembali ke README](../README.md)

Notebook: [`Skripsi/03_kmeans.ipynb`](../Skripsi/03_kmeans.ipynb). Masukannya representasi 35 dimensi dari kedua jalur:
- `skripsi_faktor_efa.csv` (35 skor faktor EFA);
- `skripsi_laten_ae.csv` dan `skripsi_laten_ae_semua_seed.npz` (35 kode laten *autoencoder*, lima seed).

> Hasil di bawah adalah hasil sementara dari data Oktober 2026 dan dapat berubah sampai skripsi selesai.

---

## Protokol (sama untuk kedua jalur)

1. *Winsorization* persentil 1–99 pada setiap dimensi, untuk meredam pencilan.
2. Standardisasi z-score (`StandardScaler`).
3. K-Means untuk k = 2 sampai 10: `KMeans(random_state=42, n_init=50)` dengan inisialisasi k-means++ (bawaan scikit-learn).
4. **Aturan pemilihan k** (ditetapkan sebelum hasil dilihat): dari k ≥ 3 yang klaster terkecilnya paling sedikit 1% populasi (34 RS), pilih yang Silhouette-nya tertinggi.
   - k ≥ 3 karena segmentasi harus lebih rinci daripada dua kelompok.
   - Batas 1% mencegah klaster yang hanya berisi segelintir RS ekstrem.
5. **Perbandingan utama** dilakukan pada k yang sama, yaitu k hasil aturan pada EFA. Hasil pada k pilihan masing-masing metode menjadi analisis pelengkap. Pada data Oktober, aturan memilih k = 3 untuk EFA dan untuk kelima seed *autoencoder*, sehingga keduanya sama.
6. **Penomoran klaster**: dari skor ukuran terkecil ke terbesar.
   - Skor ukuran = rata-rata z-score `total_tt`, `total_layanan`, dan `total_sdm` (data asli setelah *winsorization*).
   - Aturan ini sama untuk kedua jalur, sehingga klaster 1 EFA dan klaster 1 *autoencoder* sebanding.
   - Kolom ukuran ini tidak dipakai sebagai masukan K-Means.

## Ukuran evaluasi

| Ukuran | Arti singkat | Arah |
|---|---|---|
| Silhouette | Apakah setiap RS lebih dekat ke anggota klasternya sendiri daripada ke klaster tetangga terdekat | −1 sampai 1, makin tinggi makin baik |
| Calinski-Harabasz (CH) | Perbandingan jarak antar-*centroid* dengan kerapatan di dalam klaster | Makin tinggi makin baik |
| Davies-Bouldin (DB) | Rata-rata kemiripan setiap klaster dengan klaster yang paling mirip dengannya | ≥ 0, makin rendah makin baik |
| ARI | Kesesuaian dua partisi berdasarkan pasangan RS | 1 = sama persis, 0 = setara acak |
| Keterlacakan | Persentase dimensi yang punya paling sedikit satu fitur dengan \|*loading*\| (EFA) atau \|korelasi Pearson\| (*autoencoder*) ≥ 0,40 | Makin tinggi makin mudah ditafsirkan |
| *Fidelity* | Ketepatan pohon keputusan (kedalaman maksimum 3, `random_state=42`) pada 470 fitur asli dalam meniru label klaster | Makin tinggi makin mudah dijelaskan dengan aturan sederhana |

Istilah lain:
- **Ruang bersama.** Silhouette, CH, dan DB dihitung ulang pada ruang yang sama untuk kedua jalur, yaitu 470 fitur asli (z-score, dan varian *winsorization* + z-score). Tujuannya memastikan keunggulan suatu jalur tidak semata-mata karena dihitung di ruang representasinya sendiri.
- **Selisih / SD.** Selisih rata-rata *autoencoder* dan EFA dibagi simpangan baku lima seed *autoencoder*. Ini **patokan deskriptif, bukan uji signifikansi**.
- ***Fidelity*** hanya menunjukkan seberapa mudah klaster dijelaskan dengan aturan sederhana, bukan validitas atau kebenaran klaster.

---

## Metrik untuk setiap k

Dihitung di ruang representasi masing-masing. *Autoencoder* memakai model utama (seed 42).

| k | Silhouette EFA | Silhouette AE | CH EFA | CH AE | DB EFA | DB AE | Klaster terkecil EFA | Klaster terkecil AE |
|---|---|---|---|---|---|---|---|---|
| 2 | 0,262 | 0,352 | 281,6 | 463,0 | 3,08 | 2,38 | 828 | 769 |
| **3** | **0,096** | **0,307** | **229,9** | **424,6** | **3,03** | **2,10** | **312** | **385** |
| 4 | 0,083 | 0,174 | 207,5 | 349,3 | 2,76 | 2,18 | 250 | 378 |
| 5 | 0,080 | 0,179 | 192,0 | 302,2 | 2,60 | 2,38 | 234 | 145 |
| 6 | 0,080 | 0,070 | 183,1 | 269,5 | 2,48 | 2,43 | 159 | 108 |
| 7 | 0,072 | 0,067 | 175,9 | 241,1 | 2,42 | 2,62 | 160 | 101 |
| 8 | 0,073 | 0,057 | 169,3 | 220,3 | 2,33 | 2,62 | 72 | 90 |
| 9 | 0,075 | 0,063 | 159,3 | 202,7 | 2,26 | 2,45 | 57 | 30 |
| 10 | 0,056 | 0,069 | 151,5 | 189,0 | 2,28 | 2,44 | 56 | 39 |

- Silhouette tertinggi ada di k = 2 pada kedua jalur, tetapi k = 2 tidak memenuhi aturan k ≥ 3.
- Di antara k ≥ 3 yang memenuhi batas 34 RS, Silhouette tertinggi ada di k = 3 pada kedua jalur.
- Pada *autoencoder*, k = 9 tidak memenuhi batas karena klaster terkecilnya hanya 30 RS (0,9%).
- *Autoencoder* unggul di ketiga metrik pada k = 2–5. Pada k ≥ 6 hasilnya bercampur: CH selalu lebih tinggi pada *autoencoder*, tetapi Silhouette dan DB lebih sering lebih baik pada EFA.

## Perbandingan utama (k = 3)

| Ukuran | EFA | AE seed 42 | AE rata-rata 5 seed | Selisih / SD |
|---|---|---|---|---|
| Silhouette | 0,096 | 0,307 | 0,264 ± 0,042 | +4,0 |
| Calinski-Harabasz | 229,9 | 424,6 | 439,0 ± 52,2 | +4,0 |
| Davies-Bouldin | 3,03 | 2,10 | 2,11 ± 0,14 | −6,8 |
| Klaster terkecil | 9,4% | 11,6% | 11,6% ± 0,7 | |

Per seed *autoencoder* (k = 3):

| Seed | Silhouette | CH | DB | Klaster terkecil | Ukuran klaster |
|---|---|---|---|---|---|
| 42 | 0,307 | 424,6 | 2,10 | 11,6% | 513, 2.412, 385 |
| 0 | 0,228 | 411,9 | 2,16 | 11,4% | 377, 2.113, 820 |
| 1 | 0,213 | 390,4 | 2,27 | 11,0% | 2.172, 364, 774 |
| 7 | 0,300 | 526,1 | 1,90 | 11,3% | 575, 373, 2.362 |
| 21 | 0,273 | 441,9 | 2,10 | 12,9% | 646, 426, 2.238 |

Ukuran klaster ditulis menurut label mentah K-Means, sebelum dinomori ulang.

## Ruang bersama (470 fitur asli, k = 3)

| Ruang | Ukuran | EFA | AE rata-rata 5 seed | Selisih / SD |
|---|---|---|---|---|
| z-score | Silhouette | 0,072 | 0,234 ± 0,031 | +5,2 |
| z-score | Calinski-Harabasz | 215,8 | 323,2 ± 10,3 | +10,4 |
| z-score | Davies-Bouldin | 3,37 | 2,75 ± 0,06 | −10,2 |
| *winsorization* + z-score | Silhouette | 0,085 | 0,234 ± 0,027 | +5,5 |
| *winsorization* + z-score | Calinski-Harabasz | 281,8 | 418,8 ± 13,0 | +10,6 |
| *winsorization* + z-score | Davies-Bouldin | 3,15 | 2,57 ± 0,07 | −8,8 |

Pada ruang bersama pun, ketiga metrik lebih baik untuk *autoencoder*.

## Kesesuaian dan stabilitas (ARI)

| Perbandingan | ARI |
|---|---|
| Klaster EFA vs *autoencoder* (per seed 42 / 0 / 1 / 7 / 21) | 0,265 / 0,356 / 0,336 / 0,276 / 0,295; rata-rata **0,31 ± 0,04** |
| Antar-seed *autoencoder* | rata-rata 0,79 (0,69–0,87) |
| Antar-seed K-Means (10 seed: 0, 1, 7, 21, 42, 99, 123, 2026, 2027, 2028), EFA | rata-rata 0,9944 (minimum 0,9855) |
| Antar-seed K-Means (10 seed yang sama), *autoencoder* seed 42 | 1,0000 (minimum 1,0000) |

- Kedua jalur menghasilkan pembagian RS yang cukup berbeda (ARI sekitar 0,31).
- Pengaruh seed K-Means hampir tidak ada. Variasi terbesar berasal dari inisialisasi bobot *autoencoder*.

---

## Profil segmen (k = 3)

Dibaca dengan variabel asli: median total tempat tidur (TT), total jenis layanan, dan total SDM. Median seluruh RS: TT 100, layanan 39, SDM 256.

| Jalur | Klaster | Jumlah RS | Median TT | Median layanan | Median SDM |
|---|---|---|---|---|---|
| EFA | 1 | 1.669 (50,4%) | 54 | 26 | 131 |
| EFA | 2 | 1.329 (40,2%) | 134 | 57 | 410 |
| EFA | 3 | 312 (9,4%) | 217 | 122,5 | 756 |
| AE seed 42 | 1 | 2.412 (72,9%) | 80 | 31 | 188,5 |
| AE seed 42 | 2 | 513 (15,5%) | 200 | 89 | 614 |
| AE seed 42 | 3 | 385 (11,6%) | 146 | 141 | 416 |

- EFA membagi RS hampir berjenjang menurut ukuran.
- Pada *autoencoder*, klaster 3 memiliki median layanan tertinggi (141, sekitar 3,6 kali median seluruh RS), padahal median TT-nya (146) lebih rendah daripada klaster 2.

Rata-rata skor faktor EFA per domain:

| Klaster EFA | SDM | Layanan | Kapasitas TT | Fasilitas penunjang | Penunjang operasional |
|---|---|---|---|---|---|
| 1 | −0,022 | −0,152 | −0,097 | −0,285 | −0,141 |
| 2 | −0,011 | 0,085 | 0,054 | 0,148 | 0,106 |
| 3 | 0,162 | 0,451 | 0,289 | 0,894 | 0,306 |

Komposisi kelas RS. Kelas tidak menjadi masukan dan hanya dipakai untuk menafsirkan segmen.

| Jalur | Klaster | A | B | C | D | D Pratama | Lainnya* | Jumlah |
|---|---|---|---|---|---|---|---|---|
| EFA | 1 | 18 | 55 | 732 | 778 | 81 | 5 | 1.669 |
| EFA | 2 | 14 | 200 | 1.026 | 89 | 0 | 0 | 1.329 |
| EFA | 3 | 54 | 197 | 61 | 0 | 0 | 0 | 312 |
| AE seed 42 | 1 | 30 | 120 | 1.379 | 798 | 81 | 4 | 2.412 |
| AE seed 42 | 2 | 40 | 232 | 228 | 13 | 0 | 0 | 513 |
| AE seed 42 | 3 | 16 | 100 | 212 | 56 | 0 | 1 | 385 |

\* Lainnya = Non Kelas dan Belum Ditetapkan.

## Keterlacakan dan *fidelity*

| Ukuran | EFA | AE seed 42 | AE rata-rata 5 seed |
|---|---|---|---|
| Dimensi terlacak (dari 35) | **94,3%** (33) | 60,0% (21) | 56,6% ± 12,4 |
| Median fitur kuat per dimensi | 5 | 3 | 2,4 |
| Dimensi terlacak yang hanya terkait satu domain | 100% | 61,9% | 68,1% ± 11,0 |
| *Fidelity* pohon keputusan (8 daun, kedalaman 3) | 0,813 | **0,896** | 0,880 ± 0,012 |

- Untuk menghitung jumlah domain, fitur dikelompokkan menjadi tiga kelompok yang tidak tumpang tindih: SDM (`sdm_`), kapasitas TT (`tt_`), dan layanan (sisanya, termasuk fasilitas penunjang dan penunjang operasional).
- Pada EFA, setiap faktor hanya punya *loading* pada fitur domainnya sendiri. Jadi angka 100% satu domain adalah konsekuensi rancangan EFA per domain.
- Pohon keputusan EFA pertama kali membelah RS menurut `layan_telinga_hidung_tenggorok_kepala_leher`, sedangkan pohon *autoencoder* menurut `layan_stroke_dan_cerebro_vaskuler`. Aturan lengkapnya ada di `output/tarikan_2026-10-12/skripsi_kmeans_aturan_pohon.txt`.

---

## Kesimpulan sementara

1. **Metrik klaster:** *autoencoder* unggul pada Silhouette, CH, dan DB, baik di ruang representasinya sendiri maupun di ruang bersama.
2. **Keterlacakan:** EFA unggul. Hampir semua faktor EFA dapat ditelusuri ke fitur asli dalam satu domain, sedangkan sebagian kode laten *autoencoder* tidak terlacak atau bercampur antardomain.
3. ***Fidelity*:** *autoencoder* sedikit lebih tinggi, artinya klasternya sedikit lebih mudah ditiru dengan aturan sederhana pada fitur asli.

Catatan kehati-hatian:
- Semua nilai Silhouette di bawah 0,5. Struktur klasternya tergolong lemah, sehingga perbandingan dibaca secara relatif antarmetode, dan klaster ditafsirkan lewat profil variabel asli.
- ARI EFA vs *autoencoder* sekitar 0,31, artinya kedua jalur membentuk segmen yang cukup berbeda.

---

## Keluaran

Tabel per RS (`data/tarikan_2026-10-12/hasil/`):

| Berkas | Isi |
|---|---|
| `skripsi_hasil_klaster_efa.csv` | 3.310 × 43: 7 kolom identitas + 35 skor faktor + `klaster` (k = 3) |
| `skripsi_hasil_klaster_ae.csv` | 3.310 × 43: 7 kolom identitas + 35 kode laten seed 42 + `klaster` (k = 3) |

Ringkasan (`output/tarikan_2026-10-12/`, awalan `skripsi_kmeans_`):

| Berkas | Isi |
|---|---|
| `metrik_efa.csv`, `metrik_ae_seed42.csv` | Metrik untuk setiap k |
| `perbandingan.csv` | Perbandingan utama pada k = 3 |
| `pelengkap_k_masing.csv`, `ae_per_seed.csv` | Hasil pada k pilihan masing-masing dan per seed |
| `ruang_bersama.csv` | Metrik di ruang bersama |
| `ari_efa_vs_ae.csv`, `ari_antar_seed_ae.csv` | ARI |
| `profil_variabel_asli.csv`, `profil_domain_efa.csv`, `komposisi_kelas.csv` | Profil segmen |
| `keterlacakan.csv`, `keterlacakan_per_dimensi.csv` | Keterlacakan |
| `fidelity_pohon.csv`, `fidelity_pohon_per_seed.csv`, `aturan_pohon.txt` | Pohon keputusan pengganti |
| `evaluasi_k.png`, `kurva_perbandingan.png`, `ari.png`, `pca_scatter.png`, `klaster_per_kelas.png`, `profil_domain_efa.png`, `profil_variabel_asli.png` | Gambar |
