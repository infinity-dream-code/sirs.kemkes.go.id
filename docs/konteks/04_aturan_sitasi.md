# 04 Aturan Sitasi dan Daftar Pustaka

## Dari pedoman (wajib)
- Gaya APA.
- Kutipan langsung (kata demi kata, bertanda petik) WAJIB mencantumkan halaman: "(Jones, 1998, hal. 199)".
- Kutipan tidak langsung (parafrase) tanpa halaman. Skripsi ini memakai parafrase.
- Semua yang dikutip di teks harus ada di Daftar Pustaka, dan sebaliknya.
- Daftar Pustaka:
  - urut abjad nama belakang, tanpa nomor, tidak dipisah per jenis;
  - satu spasi, menggantung;
  - judul artikel huruf kecil kecuali kata pertama;
  - nama jurnal Title Case, nama jurnal + volume dicetak miring.
- Penulis sama dengan tahun sama dibedakan huruf: 2026a, 2026b.

## Dari APA 7 (jangan disebut "diwajibkan pedoman")
- Naratif: Jondya et al. (2026b). Parentetis: (Jondya et al., 2026b).
- Beberapa sitasi dalam satu kurung dipisah titik koma dan **diurutkan abjad**.
  - Contoh: (Azhar S et al., 2026; Setiawan et al., 2023).
- Penulis sama dengan tahun sama ditulis: (Jondya et al., 2026a, 2026b).
- Penulis organisasi tidak memakai "et al.". Contoh: Kementerian Kesehatan Republik Indonesia (2026), Direktorat Jenderal Kesehatan Lanjutan (t.t.).

## Aturan user (berlaku di BAB I, II, III)
1. **Tahun terbit 2022–2026.**
   - Pengecualian: peraturan pemerintah atau kementerian (arahan Bu Aisha, 23 Okt 2026). Contoh: Permenkes 3/2020.
   - Sumber tanpa tanggal tetap boleh dipakai (Dashboard SIRS, t.t.).
   - Teori klasik (Kaiser, MacQueen, Rousseeuw, dst.) sudah diganti sumber 2022+.
   - Asal aturan ini adalah keputusan user, **bukan** aturan prodi. Jangan disebut aturan prodi.
2. **Setiap sumber dikutip SEKALI per bab**, termasuk di dalam tabel. Baris "Sumber:" pada gambar tidak dihitung.
   - Teknik: sebut sumber secara naratif di kalimat pertama paragraf, lalu kalimat berikutnya memakai "Kajian tersebut …".
   - Kalimat tentang penelitian ini sendiri ditulis tanpa sitasi.
3. **Jumlah penulis:**
   - 1–3 penulis ditulis lengkap dengan "dan". Contoh: "Rizqi, Martanto, dan Hayati (2024)", "Sürücü, Yıkılmaz, dan Maşlakçı (2024)".
   - "et al." hanya untuk 4 penulis atau lebih, ditulis **tegak** (tidak miring).
   - Di Daftar Pustaka tetap memakai "&".
4. Sumber baru wajib diverifikasi dulu (DOI, Crossref, atau halaman penerbit): urutan penulis, tahun, volume, nomor, halaman atau nomor artikel.

## Status Daftar Pustaka Proposal R21
- 39 entri, cocok 1:1 dengan sitasi di teks. Dicek ke Crossref pada 22 Nov untuk Revisi 18, lalu 2 temuannya diperbaiki di R19.
- Peta "bab mana mengutip apa": lihat `referensi/00_INDEKS_DAFTAR_PUSTAKA.md`.
- Entri yang perlu diperhatikan:
  - **Sürücü, Yıkılmaz, & Maşlakçı (2024).** Urutan penulis sesuai DergiPark. Versi lama tertukar dan sudah diperbaiki di R19, tetapi file BAB II R22 dan BAB III R13 di `Perbaikan` masih memuat urutan salah.
  - **Fajrin, Apriani, & Rismayati, R. (2026).** Dua penulis pertama bernama tunggal, sehingga ditulis tanpa inisial, sama seperti "Hammad" dan "Martanto". Di teks ditulis "Fajrin, Apriani, dan Rismayati".
  - **Jondya et al. (2026a).**
    - Sudah terbit di JSON 8(1):275–283 dengan judul berbahasa Indonesia. DOI 10.30865/json.v8i1.10125 masih "Handle Not Found" saat dicek 22 Nov; cek lagi sebelum sempro.
    - Berkas lokal hanya **naskah sebelum terbit** (versi JIKO).
    - Angka hasilnya tidak valid; kutip metodenya saja.
  - **Jondya et al. (2026b).** JUSIN 7(1):31–42. User adalah penulis ke-5 ("Saiya, A. N. P.").
  - **Hu et al. (2026).** Ditulis "Article 215". Crossref menulis halaman 1–21, tetapi APA memakai nomor artikel.
  - **Stefana et al. (2025).** Ditulis 2025, sedangkan volume 15 dan DOI-nya berlabel fpsyg.2024. Tahun terbit artikelnya memang 2025.
  - **Xue et al. (2023).** Terbit dalam bahasa Mandarin (Acta Automatica Sinica) dengan 7 penulis, termasuk Peng Chao. Versi bahasa Inggrisnya ada di arXiv 2202.13690. Gambar 2.4 = terjemahan dari Fig. 10.
  - **Ikotun, Habyarimana, dan Ezugwu (2025).** Rumus Calinski-Harabasz di paper itu (persamaan 13) keliru. Rumus di naskah jangan disalin mentah dari sana.
  - **Peixoto et al. (2026).** Ditulis "Advance online publication", karena belum ada volume dan nomor.
  - **Kementerian Kesehatan RI (2020), Permenkes 3/2020:** sudah dicabut. Dikutip hanya di BAB I sebagai konteks sejarah.
  - **Kementerian Kesehatan RI (2026), Permenkes 6/2026:** aturan yang berlaku. Isinya:
    - Pasal 84 huruf q mencabut Permenkes 3/2020;
    - klasifikasi baru berdasarkan kemampuan pelayanan: paripurna, utama, madya, dasar;
    - masa penyesuaian 2 tahun (Pasal 83).
  - **Republik Indonesia (2023), UU 17/2023:** menggantikan UU 44/2009 tentang Rumah Sakit.
  - **Khan et al. (2024)** (e-commerce): SUDAH DIHAPUS dan diganti Lee et al. (2022). Jangan dipakai lagi.

## Skrip cek sitasi
Akun lama punya skrip `ekstrak_sitasi.py`, `cocokkan.py`, dan `cek_penulis_crossref.py`. Skrip itu tidak ikut disalin karena tersimpan di folder sementara. Cara kerjanya mudah dibuat ulang:
1. Ekstrak semua pola "(Nama …, tahun)" dan "Nama … (tahun)" dari teks markdown.
2. Cocokkan hasilnya dengan entri DP.
3. Cek DOI di `https://api.crossref.org/works/<DOI>`.
