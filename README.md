# Segmentasi Rumah Sakit Indonesia dari Data SIRS Kemenkes

Kode, data olahan, dan dokumentasi skripsi S1 Teknik Informatika, Universitas Riau:

> **Perbandingan *Exploratory Factor Analysis* dan *Autoencoder* sebagai Metode Reduksi Dimensi pada Segmentasi Rumah Sakit di Indonesia Menggunakan *K-Means Clustering***

Status: tahap seminar proposal. Angka hasil di bawah adalah keluaran notebook yang akan dibahas di BAB IV, jadi masih bersifat sementara.

## Daftar Isi

| | |
|--|--|
| [Ringkasan penelitian](#ringkasan-penelitian) | [Alur penelitian](#alur-penelitian) |
| [Struktur repo](#struktur-repo) | [Cara menjalankan](#cara-menjalankan) |
| [Data](#data) | [Hasil ringkas](#hasil-ringkas-k--3) |
| [Dokumentasi](#dokumentasi) | [Batasan](#batasan) |

---

## Ringkasan penelitian

- **Masalah:** satu kelas rumah sakit menampung rumah sakit dengan profil sumber daya yang sangat beragam. Contohnya, 263 RSU kelas C sama-sama memiliki 100 tempat tidur, tetapi jumlah SDM dan layanannya sangat berbeda. Kelas saja belum cukup untuk membedakan karakteristik rumah sakit, sehingga diperlukan segmentasi berbasis data sebagai **pelengkap** klasifikasi, bukan pengganti.
- **Data:** SIRS Kemenkes, ditarik dengan *web scraping* pada 12–13 Oktober 2026. Hasilnya 3.322 RS, atau 3.310 RS setelah dibersihkan.
- **Fitur:** 470 fitur unik dari lima domain, yaitu SDM, layanan, kapasitas tempat tidur, fasilitas penunjang, dan penunjang operasional.
- **Perbandingan:** data direduksi ke 35 dimensi dengan dua cara, lalu dikelompokkan dengan K-Means memakai protokol yang sama.
  - **Jalur A, EFA (linear):** *Principal Axis Factoring* dan rotasi Varimax, dijalankan per domain (10/10/10/3/2 faktor).
  - **Jalur B, *autoencoder* (nonlinear):** arsitektur 470-256-128-35, seluruh fitur sekaligus, dilatih dengan 5 *seed*.
- **Evaluasi:** Silhouette, Calinski-Harabasz, Davies-Bouldin, *Adjusted Rand Index* (ARI), stabilitas, profil segmen, keterlacakan dimensi, dan *fidelity* pohon keputusan.
- **Penelitian yang dilanjutkan:** EFA per domain pada data SIRS (Jondya et al., 2026b) dan K-Means pada skor faktornya (Jondya et al., 2026a).

---

## Alur penelitian

```
SIRS (sirs.kemkes.go.id)
   │  scripts/tarik_rs.py            web scraping 3.322 RS
   ▼
data mentah: profil, tempat tidur, layanan, SDM
   │  scripts/olah_tarikan.py        gabung dan bersihkan
   ▼
data_bersih.csv  (3.310 RS × 792 kolom = 7 identitas + 785 fitur)
   │  ambil 470 fitur unik dari 5 domain
   ├───────────────────────────────────┐
   ▼                                   ▼
Skripsi/01_efa.ipynb                  Skripsi/02_autoencoder.ipynb
EFA per domain → 35 skor faktor       autoencoder → 35 kode laten
   └─────────────────┬─────────────────┘
                     ▼
Skripsi/03_kmeans.ipynb
winsorization + z-score → K-Means (k = 2–10) → evaluasi dan perbandingan
```

---

## Struktur repo

```
sirs.kemkes.go.id/
├── README.md
├── docs/                          ← dokumentasi (lihat bagian Dokumentasi)
├── scripts/
│   ├── tarik_rs.py                ← scraper SIRS tarikan Oktober 2026; bisa dilanjutkan bila terputus
│   ├── olah_tarikan.py            ← data mentah → fitur.csv (802 kolom) → data_bersih.csv
│   ├── lokasi_data.py             ← jalur folder per tanggal tarikan
│   ├── test_*.py                  ← uji pytest
│   └── scraper_sirs.py, scrape_rs_baru.py, repair_profil.py, download_daftar_rs.py
│                                    ← skrip tarikan lama (Mei 2026), disimpan sebagai riwayat
├── Skripsi/                       ← notebook final; jalankan berurutan
│   ├── 01_efa.ipynb               ← jalur A: EFA per domain (±8 detik)
│   ├── 02_autoencoder.ipynb       ← jalur B: autoencoder 5 seed + uji varian (±3,5 menit di CPU)
│   └── 03_kmeans.ipynb            ← K-Means kedua jalur, evaluasi, dan profil segmen (±40 detik)
├── data/tarikan_2026-10-12/
│   ├── olahan/data_bersih.csv     ← masukan notebook (3.310 × 792)
│   ├── olahan/label_tak_dikenal.csv, rs_dibuang_semua_fitur_nol.csv
│   └── hasil/                     ← skor faktor EFA, laten AE, dan label klaster per RS
└── output/tarikan_2026-10-12/     ← tabel ringkasan, gambar, dan model AE (awalan skripsi_)
```

---

## Cara menjalankan

1. Pasang pustaka. Versi yang dipakai dalam penelitian:
   - Python 3.13.5;
   - pandas 2.2.3, NumPy 2.1.3, SciPy 1.15.3;
   - factor_analyzer 0.5.1 (PAF ditulis sendiri dengan NumPy);
   - PyTorch 2.9.1 versi CPU;
   - scikit-learn 1.6.1;
   - matplotlib 3.10.0, seaborn 0.13.2;
   - untuk menarik data: requests 2.32.3, beautifulsoup4 4.12.3, lxml 5.3.0.
2. Jalankan notebook di `Skripsi/` secara berurutan: `01_efa` → `02_autoencoder` → `03_kmeans`. Folder repo dideteksi otomatis, sehingga notebook bisa dijalankan dari akar repo maupun dari `Skripsi/`.
3. Keluaran notebook akan **menimpa** isi `data/tarikan_2026-10-12/hasil/` dan `output/tarikan_2026-10-12/`.
4. Reproduksibilitas: K-Means memberi hasil identik bila dijalankan ulang, dan laten AE *seed* 42 hanya berselisih sekitar 5e-7 bila dilatih ulang di CPU.

Contoh membaca data:

```python
import pandas as pd

bersih = pd.read_csv("data/tarikan_2026-10-12/olahan/data_bersih.csv")
print(bersih.shape)  # (3310, 792): 7 kolom identitas + 785 fitur

efa = pd.read_csv("data/tarikan_2026-10-12/hasil/skripsi_hasil_klaster_efa.csv")
ae = pd.read_csv("data/tarikan_2026-10-12/hasil/skripsi_hasil_klaster_ae.csv")
print(efa.shape, ae.shape)  # (3310, 43): 7 identitas + 35 dimensi + kolom 'klaster'
```

---

## Data

- **Sumber:** portal publik SIRS Kemenkes, yang bisa dibuka tanpa *login*.
  - Daftar RS diambil dari rekap RS di *dashboard* SIRS, yang mencakup RS aktif selain RS darurat.
  - Isi setiap RS diambil dari halaman profilnya: profil, tempat tidur, layanan, dan SDM.
- **Waktu penarikan:** 12 Oktober 2026 pukul 23.35 sampai 13 Oktober 2026 pukul 01.30. Seluruh 3.322 RS tersimpan.
- **Yang ada di repo:** `data_bersih.csv`, yang tidak memuat nama RS, nama direktur, alamat, maupun telepon, serta hasil per RS.
- **Yang tidak ada di repo:** data mentah dan `olahan/fitur.csv`, karena memuat nama direktur, alamat, dan nomor telepon rumah sakit.
  - Data mentah bisa ditarik ulang dengan `python scripts/tarik_rs.py <tanggal>`, tetapi isi SIRS mungkin sudah berubah.
  - `olah_tarikan.py` juga memakai dua berkas acuan dari tarikan Mei 2026 (urutan 802 kolom dan peta nama SDM) yang tidak disertakan.
- **Tidak bisa diakses tanpa *login* institusi:** akreditasi rinci, BOR/ALOS, data rujukan (SISRUTE), dan data ASPAK.
- Rincian angka dan definisi domain ada di [domain dan angka](docs/domain_dan_angka.md).

---

## Hasil ringkas (k = 3)

Aturan memilih k ditetapkan sebelum hasil keluar: di antara k ≥ 3 yang klaster terkecilnya berisi paling sedikit 1% RS, pilih k dengan Silhouette tertinggi. Hasilnya k = 3, baik untuk EFA maupun untuk kelima *seed* AE.

| Ukuran | EFA | *Autoencoder* (5 *seed*, rata-rata ± SD) |
|---|---|---|
| Silhouette (makin tinggi makin baik) | 0,096 | 0,264 ± 0,042 |
| Calinski-Harabasz (makin tinggi makin baik) | 229,9 | 439,0 ± 52,2 |
| Davies-Bouldin (makin rendah makin baik) | 3,03 | 2,11 ± 0,14 |
| Keterlacakan dimensi | 94,3% | 56,6% ± 12,4% |
| *Fidelity* pohon keputusan | 0,813 | 0,880 ± 0,012 |

- ARI antara EFA dan AE adalah 0,31 ± 0,04, artinya segmen yang terbentuk dari kedua jalur berbeda.
- Pada k = 3, klaster AE lebih rapat dan lebih terpisah, dan keunggulan ini tetap ada ketika metrik dihitung ulang pada ruang 470 fitur asli. Namun, keunggulannya terkonsentrasi pada k kecil: AE unggul di ketiga metrik pada k = 2–5, sedangkan pada k ≥ 6 hasilnya bercampur.
- EFA lebih mudah ditelusuri dimensinya. AE lebih mudah dijelaskan segmennya dengan aturan pohon sederhana, dan memunculkan segmen yang kaya layanan.
- Rincian ada di [K-Means dan evaluasi](docs/kmeans_dan_evaluasi.md).

---

## Dokumentasi

| Dokumen | Isi |
|---|---|
| [domain_dan_angka.md](docs/domain_dan_angka.md) | Arti angka 802, 785, 488, 470, 315, dan 35; definisi lima domain; sifat data |
| [efa.md](docs/efa.md) | Jalur A: langkah EFA dan hasil per domain |
| [autoencoder.md](docs/autoencoder.md) | Jalur B: arsitektur, pelatihan, hasil, dan uji varian |
| [kmeans_dan_evaluasi.md](docs/kmeans_dan_evaluasi.md) | Protokol K-Means, aturan memilih k, metrik, profil segmen, dan interpretabilitas |
| [profil_rs.md](docs/profil_rs.md), [tempat_tidur.md](docs/tempat_tidur.md), [layanan.md](docs/layanan.md), [sdm.md](docs/sdm.md) | Kamus data mentah per tabel (data Oktober 2026) |
| [fitur.md](docs/fitur.md) | `fitur.csv` dan `data_bersih.csv`: komposisi kolom dan langkah pembersihan |
| [materi_sempro.md](docs/materi_sempro.md) | Penjelasan sederhana dan jawaban siap ucap untuk seminar proposal |
| [prompt_notebooklm_bab1.md](docs/prompt_notebooklm_bab1.md) | Prompt NotebookLM untuk memahami BAB I proposal per paragraf |

---

## Batasan

- Tidak ada validasi eksternal, karena tidak ada label kebenaran dan kolom akreditasi SIRS kosong.
- Sebanyak 315 dari 785 fitur tidak dipakai karena tidak masuk lima domain yang definisinya mengikuti penelitian sebelumnya. Di antaranya ada 269 kolom jenis tenaga yang memuat 53,6% seluruh tenaga, termasuk ners dan apoteker.
- EFA dijalankan per domain, sedangkan *autoencoder* pada seluruh fitur sekaligus. Karena itu, pengaruh "per domain vs sekaligus" tidak terpisah dari pengaruh "linear vs nonlinear".
- Hasil mencerminkan kondisi SIRS pada tanggal penarikan.
- Segmentasi tidak dimaksudkan untuk menggantikan akreditasi maupun penetapan kelas rumah sakit.

---

## Rujukan utama

- Jondya, A. G., Fitriani, R., Shiddiq, A., & Pratama, A. N. (2026a). Segmentasi rumah sakit Indonesia berbasis data menggunakan faktor laten dengan unsupervised machine learning. *Jurnal Sistem Komputer dan Informatika (JSON), 8*(1), 275–283. https://doi.org/10.30865/json.v8i1.10125
- Jondya, A. G., Yani, R. F., Shiddiq, A., Sari, L. O., & Saiya, A. N. P. (2026b). Pengembangan representasi data rumah sakit di Indonesia menggunakan exploratory factor analysis. *Jurnal Sistem Informasi (JUSIN), 7*(1), 31–42. https://doi.org/10.32546/jusin.v7i1.3509

---

*Sumber data: [sirs.kemkes.go.id](https://sirs.kemkes.go.id), Kementerian Kesehatan Republik Indonesia.*
