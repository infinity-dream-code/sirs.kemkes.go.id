# 01 Proyek dan Status

## Masalah penelitian (ringkas dari BAB I R31)
- Banyak RS dengan profil sumber daya yang berbeda berada dalam kelas yang sama.
  - Contoh di Tabel 1.1: empat RSU kelas C dengan 100 TT memiliki SDM 120–572 orang dan layanan 26–216 jenis.
  - Pada data, 263 RSU kelas C memiliki tepat 100 TT.
  - Karena itu dibutuhkan segmentasi berbasis data sebagai **pelengkap** klasifikasi administratif.
- Pada 2019 lebih dari separuh RS berada di kelas C, tepatnya 51,6% (Hammad dan Ramie, 2022; angkanya di 2.2.1).
  - Pada data bersih Okt 2026 masih 54,95% (1.819 dari 3.310 RS, Tabel 3.4).
  - Akar masalahnya bukan banyaknya RS kelas C, melainkan RS dalam satu kelas sangat beragam. Jangan katakan "penilaian Kemenkes tidak akurat" (lihat `08` bagian G).
- Permenkes 3/2020 dicabut oleh Permenkes 6/2026, dengan masa penyesuaian 2 tahun. Akibatnya data SIRS saat ditarik masih memakai kelas A–D.
- K-Means dipilih karena *centroid* membuat tiap segmen dapat dibaca sebagai profil rata-rata (Harris dan de Amorim, 2022).
- **Celah penelitian.** Sejak BAB I R21 hanya ada dua celah, karena celah ketiga sudah digabung ke celah kedua.
  1. Penelitian segmentasi RS di Indonesia umumnya terbatas pada satu wilayah, satu jenis data, atau sedikit variabel (Rizqi, Martanto, dan Hayati, 2024; Setiawan dan Kurniawan, 2023). Reduksi dimensi, bila dipakai, hanya untuk meringkas variabel SDM atau untuk visualisasi.
     - Contoh penelitian K-Means di 1.1 paragraf 5: Setiawan et al. (2023); Mayola, Hafizh, dan Syahputra (2025); Azhar S et al. (2026).
  2. Data SIRS baru diuji dengan EFA, yaitu satu metode linear (Jondya et al., 2026a, 2026b). *Autoencoder* menangkap hubungan nonlinear (Al Digeil et al., 2023). Belum ditemukan studi yang membandingkan EFA dan *autoencoder* pada data SIRS.

## Rumusan masalah (3)
1. Bagaimana menerapkan EFA dan *autoencoder* pada data SIRS sehingga menghasilkan representasi dengan jumlah dimensi yang sama?
2. Bagaimana perbandingan struktur klaster K-Means pada representasi EFA dan pada representasi *autoencoder*?
3. Bagaimana perbedaan karakteristik dan kemudahan interpretasi segmen yang terbentuk dari kedua metode?

Tujuan penelitian mencerminkan rumusan di atas. Tujuan 2 menyebut Silhouette Coefficient, Calinski-Harabasz Index, Davies-Bouldin Index, dan Adjusted Rand Index (ARI).

## Batasan masalah (7)
1. Data SIRS hasil *web scraping* dengan Python pada 12–13 Okt 2026, mencakup seluruh RS aktif selain RS darurat.
2. Variabel numerik dari 5 domain: SDM, layanan, kapasitas TT, fasilitas penunjang, dan penunjang operasional.
3. Reduksi dimensi dengan EFA (rotasi Varimax) dan *autoencoder fully connected*, masing-masing 35 dimensi.
4. K-Means dengan *winsorization* persentil 1–99 dan standardisasi, k = 2–10.
5. Evaluasi dengan validitas internal, ARI, dan kemudahan interpretasi:
   - interpretasi dinilai secara kualitatif lewat profil segmen;
   - interpretasi juga dinilai secara kuantitatif lewat keterlacakan dan *fidelity*;
   - tanpa validasi eksternal.
6. Implementasi dengan Python, tanpa membuat aplikasi atau *dashboard*.
7. Segmentasi tidak menggantikan akreditasi maupun penetapan kelas.

## Manfaat (3)
- **Kemenkes dan pemangku kebijakan:** pelengkap klasifikasi administratif untuk pemantauan dan perencanaan.
- **Pengelola RS:** pembanding profil dengan RS lain dalam segmen yang sama.
- **Penelitian selanjutnya:** rujukan memilih metode reduksi dimensi, serta dasar untuk validasi eksternal dan pengujian algoritma lain.

## *Prior work* (user ikut menjadi penulis)
- **Jondya et al. (2026b)**, JUSIN 7(1):31–42.
  - Isi: EFA per domain pada data SIRS Mei 2026 (3.292 RS). Paper menulis "488 variabel menjadi 35 faktor".
  - User adalah penulis ke-5 ("Saiya, A. N. P.").
- **Jondya et al. (2026a)**, JSON 8(1):275–283.
  - Isi: K-Means pada 35 skor faktor EFA.
  - DOI-nya belum aktif saat dicek 22 Nov.
  - **Angka di paper ini tidak valid** (Silhouette 0,1802; klaster 2.138/417/737) karena bug kolom kembar. Jangan dikutip.
- Posisi skripsi: *pipeline* EFA + K-Means adalah *prior work* yang dipakai sebagai *baseline*. Kontribusi skripsi = jalur *autoencoder* + perbandingan adil kedua jalur.

## Dokumen aktif (salinan di folder ini)
| Dokumen | Berkas | Catatan |
|---|---|---|
| Proposal gabungan | `proposal/Proposal_Sempro_Revisi21_BAB_I_R31_BAB_II_R22_BAB_III_R13.docx` + `.pdf` | 60 hal., 25 Nov 2026, md5 docx 1495a612…, pdf 88065674… |
| Lampiran 1 | `proposal/Lampiran_1_Aturan_Pemilihan_Kolom_dan_Daftar_Fitur.pdf` | Aturan pemilihan kolom + daftar fitur (dari BAB III R13). Tidak dilampirkan di proposal gabungan (pilihan user) |
| PPT sempro | `ppt/PPT_Sempro_AdityaNugrahaPratamaSaiya_2307110467.pptx` + `.pdf` | 29 slide, 25 Nov 2026, md5 pptx 718da5dd…, pdf addef7e2… |

Isi Proposal R21:
- Sampul (i, tidak dicetak), Daftar Isi (ii), Daftar Gambar (iii), Daftar Tabel (iv).
- BAB I (hal. 1–9), BAB II (10–33), BAB III (34–52), Daftar Pustaka 39 entri (53–).
- Gambar:
  - 2.1 Model Faktor EFA;
  - 2.2 Arsitektur *Autoencoder*;
  - 2.3 Alur Algoritma *K-Means* (baru di R21);
  - 2.4 Skema Rancangan Eksperimen Komputasional (Xue);
  - 3.1 Alur Penelitian;
  - 3.2 Arsitektur *Autoencoder* Penelitian.
- Tabel 1.1, 2.1, dan 3.1–3.10.

Perubahan R20 → R21 (4 tempat):
1. Entri baru di Daftar Gambar.
2. Kalimat baru "Alur algoritma tersebut ditunjukkan pada Gambar 2.3.", gambar, keterangan, dan baris sumber di 2.2.5.
3. Rujukan di teks 2.2.8 diganti dari "Gambar 2.3" menjadi "Gambar 2.4".
4. Keterangan gambar Xue menjadi Gambar 2.4.

Isi PPT R10, urut slide:
- 1: sampul (pembimbing + 3 penguji);
- 2–4: Latar Belakang (11 poin; urutan poin slide 2 sengaja berbeda dari naskah, pilihan user);
- 5: Rumusan; 6: Tujuan; 7: Batasan; 8: Manfaat;
- 9–11: Penelitian Terdahulu (3 kelompok, 14 penelitian); 12: Posisi Penelitian;
- 13–19: Landasan Teori, satu topik per slide sesuai urutan 2.2.1–2.2.8, dengan kartu dan ikon;
- 20: Jenis dan Pendekatan + Tabel 3.1; 21: Gambar 3.1;
- 22–27: tahap penelitian, hanya tabel atau gambar; 28: Lingkungan Implementasi;
- 29: Terima Kasih.
- Tanpa slide Daftar Pustaka dan tanpa slide pembatas BAB (pilihan user).

## Folder asli (tidak dipindah, tetap ada)
| Lokasi | Isi |
|---|---|
| `C:\Skripsi\Skripsi\Perbaikan\BAB I\` `\BAB II\` `\BAB III\` | Semua revisi per bab (docx, `_Stabilo`, catatan perubahan, PDF, `_Komentar`) |
| `C:\Skripsi\Skripsi\Proposal_Sempro\Revisi 2…21\`, `PPT_Sempro\Revisi 2…10\` | Semua versi gabungan dan PPT |
| `C:\Skripsi\Skripsi\Proposal_Sempro\Syarat_Pendaftaran\` | Log Book STI-28 dan gabungan Log Book SITEI (lihat `konteks/09`) |
| `C:\Skripsi\Skripsi\Persiapan_Sempro\` | Bahan belajar sempro LAMA (berbasis BAB I R29, II R17, III R6; sudah usang) |
| `C:\MachineLearning Project\sirs.kemkes.go.id\` | Proyek kode lengkap (git), termasuk data Mei 2026 di `data/raw` dan `data/ml`. Notebook di akar proyek = versi lama; versi final ada di `Skripsi\` |
| `C:\Users\LENOVO\.claude\projects\C--MachineLearning-Project-sirs-kemkes-go-id\memory\` | Memori akun lama (cadangan, sangat rinci) |

Catatan ACC:
- Revisi yang terakhir di-ACC: BAB I **R30** (R31 hanya mengganti Khan dengan Lee), BAB II **R22**, BAB III **R13** (`_Komentar_v2`).
- BAB I pertama kali di-ACC pada R23 (15 Okt 2026).
- File di `Perbaikan` belum memuat perbaikan yang hanya ada di gabungan, yaitu format R13–R21: tabel, gambar hitam-merah, jorok, sitasi Sürücü/Fajrin, dan Gambar 2.3. Jadi kalau perlu menggabung ulang, mulailah dari docx R21, jangan dari file bab.

## Daftar terbuka
- Latihan tanya jawab sempro: formatnya disepakati 28 Nov, tetapi latihannya belum dimulai (lihat `08` bagian F).
- Kabari Bu Linna dan Bu Aisha soal Khan → Lee (BAB I) dan Gambar 2.3 K-Means.
- Tanggal sempro belum diketahui.
- BAB IV dan BAB V belum ditulis. Usulan urutan BAB IV yang mengikuti BAB III:
  - 4.1 data; 4.2 pembersihan dan fitur; 4.3 domain;
  - 4.4 EFA; 4.5 *autoencoder*; 4.6 K-Means;
  - 4.7 perbandingan; 4.8 pembahasan.
  - Kesimpulan BAB V dibuat 1:1 dengan 3 rumusan masalah.
- Pindahkan ke BAB IV hal-hal yang sengaja tidak ditulis di BAB III:
  - ukuran lapisan tersembunyi (256/128) dan 317.945 parameter;
  - KMO, Bartlett, dan Kaiser tanpa batas;
  - hasil uji varian arsitektur.
- Opsional: uji sensitivitas tanpa 29 RS yang tidak punya baris di salah satu tabel TT, layanan, atau SDM.
- Celah "belum ditemukan studi …": penelusuran Scopus dan Google Scholar harus dijalankan dan didokumentasikan sendiri oleh user.
- Angka paper Jondya 2026a tidak valid. Erratum atau tidaknya dibicarakan dengan Bu Aisha.
- Titik rawan data: 269 kolom `sdm_` yang tidak terpakai memuat 53,6% tenaga, termasuk ners. Belum ada keputusan (lihat `konteks/05`).
