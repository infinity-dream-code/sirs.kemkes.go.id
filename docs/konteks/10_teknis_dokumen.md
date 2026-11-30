# 10 Teknis Dokumen di Komputer User (Windows 11)

## Perangkat yang ada dan tidak ada
- **Ada:**
  - dua versi Word: **Office14 (Word 2010)** dan **Office16** (`C:\Program Files\Microsoft Office\root\Office16\`);
  - PowerPoint Office16;
  - Python 3.13 dengan python-docx, PyMuPDF (fitz), matplotlib, pandas, dan sebagainya;
  - Pandoc 2.12.
- **Tidak ada:** LibreOffice (`soffice`) dan pdftoppm. Untuk melihat PDF, render halamannya dengan PyMuPDF.
- Asosiasi `.docx` mengarah ke Office14. Akibatnya, mengklik dua kali atau `Start-Process berkas.docx` membuka Word 2010 yang **macet**.
  - Kalau membukakan docx untuk user, panggil Office16 secara eksplisit:
    `Start-Process 'C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE' -ArgumentList '"<docx>"'`

## Word → PDF (cara yang berhasil)
- **JANGAN** memakai `New-Object -ComObject Word.Application`. COM terdaftar ke Office14, sehingga hasilnya galat RPC atau Word macet.
- Pakai `alat/ekspor_pdf.ps1`, yang bekerja sebagai berikut:
  1. Batal bila ada WINWORD yang sedang jalan, supaya Word milik user tidak tersentuh.
  2. Membuka docx dengan `Office16 WINWORD.EXE /q "<docx>"`.
  3. Mencari dokumen itu di Running Object Table berdasarkan potongan nama berkas.
  4. Menjalankan `ExportAsFixedFormat(pdf, 17, …)` dengan *bookmark* dari judul.
  5. Menutup Word tanpa menyimpan.
- Jalankan lewat:
  `powershell -NoProfile -ExecutionPolicy Bypass -File alat\ekspor_pdf.ps1 -docx "<path docx>" -potongan "<akhir nama berkas>" -pdf "<path pdf baru>"`
  - Memanggilnya dengan `&` di sesi alat gagal tersambung ke ROT.
- Skrip menolak menimpa PDF yang sudah ada.
- Berkas dari WhatsApp membawa Zone.Identifier. Buat salinan lewat `ReadAllBytes`/`WriteAllBytes` dulu, supaya Word tidak membukanya dalam Protected View.
- Kalau ada `~$nama.docx`, berkas sedang dibuka user. Jangan ditimpa; simpan dengan nama versi baru.

## PowerPoint
- Hanya pakai cara ini: `Start-Process Office16 POWERPNT.EXE /automation`, lalu `GetActiveObject("PowerPoint.Application")`.
- Jalankan hanya bila **tidak ada POWERPNT milik user** yang sedang terbuka. Tutup instance milik sesi sesudahnya.
- PPT memakai huruf **Poppins** yang tersemat di berkas. Poppins tidak punya U+2011 (tanda hubung tak terputus), jadi atur lebar kotak agar "k-means++" tidak terpotong.
- Ekstraksi teks:
  - skrip `slide_text.py` dari skill pptx;
  - lalu `alat/rapikan_ppt.py` (membuang ikon hiasan dan nomor lingkaran).
- Struktur PPT R10:
  - kartu abu-abu F2F2F2 dengan ikon garis buatan sendiri;
  - penanda 7 topik di kanan atas slide Landasan Teori (topik aktif merah, lainnya abu-abu);
  - isi 22 pt, judul 26 pt;
  - teks dalam kartu berjarak ≥ 0,30 in dari tepi.

## docx: hal yang perlu diketahui
- Proposal R21 dibangun dengan menyunting `word/document.xml` langsung di dalam zip: paragraf, `w:ind`, media, dan rels.
  - Pola aman: salin blok XML yang sudah benar (misalnya blok Gambar 2.2), lalu ganti isinya.
  - Sesudahnya jalankan `validate.py` dari skill docx (tanpa `-I`).
- Verifikasi standar sesudah mengubah docx:
  1. ekspor PDF;
  2. bandingkan teks PDF lama dan baru: yang boleh berbeda hanya bagian yang direncanakan;
  3. bandingkan piksel per halaman dengan PyMuPDF: halaman yang berubah hanya yang diperkirakan;
  4. cocokkan nomor halaman di Daftar Isi/Gambar/Tabel;
  5. ukur posisi (cm) teks di PDF bila menyangkut jorok.
- **Komentar bertingkat** (berkas `_Komentar` untuk balasan ke dosen):
  1. Pakai python-docx `add_comment`.
  2. Setiap `w:p` komentar diberi `w14:paraId` unik.
  3. Tambahkan `commentsExtended.xml` (`w15:paraIdParent` untuk balasan), **ditambah** `commentsIds.xml` dan `commentsExtensible.xml`, beserta content type dan relasi keduanya.
  4. Urutan penanda harus seperti buatan Word.
  5. Uji di Word lewat COM: `Comment.Ancestor` harus ≠ 0 untuk balasan.
  - Kalau hanya `commentsExtended`, balasan tampil sebagai komentar lepas.
- **Stabilo per sumber** (`_Stabilo`): sorot setiap kalimat bersumber dengan warna per sumber, dan sorot entri DP dengan warna yang sama.
  - Contoh warna yang pernah dipakai: Lee 2022 = BDB76B, Harris = D2B48C.

## Konversi ke teks untuk AI
- docx → markdown: `pandoc -f docx -t gfm --wrap=none <docx> -o <md> 2> err.txt`, lalu `python alat/rapikan_md_proposal.py <md> <md_rapi>`.
  - Jangan menyalurkan pandoc ke `head`, karena SIGPIPE membuat berkas tidak tertulis.
- Teks PDF: PyMuPDF (`fitz`). Teks yang rata kiri-kanan bisa terbaca terpotong per kata; itu normal.
- Di konsol Windows, cetak UTF-8 dengan `sys.stdout.reconfigure(encoding="utf-8")`. Variabel `PYTHONIOENCODING` diabaikan bila memakai `python -I`.

## Gambar hitam-merah
- `alat/gambar_hm.py <folder_keluar>` membuat Gambar 2.1, 2.2, 3.1, dan 3.2.
  - Memakai matplotlib dengan huruf Times New Roman dari `C:\Windows\Fonts`, merah #C00000.
  - Gambar 3.1 dan 3.2 digambar ulang dari koordinat gambar lama, dengan resolusi 2×.
- `alat/gambar_kmeans.py <keluar.png>` membuat Gambar 2.3 (alur K-Means): lebar 13 cm, TNR 10 pt, garis 0,8 pt, 600 dpi.
- Hasil akhir yang sudah tertanam di docx R21 juga disalin ke `proposal/gambar/`.
- Asal setiap gambar:
  - 2.1: adaptasi Kaçak dan Kılıç (2025) Fig. 1B, ditambah faktor unik;
  - 2.2: adaptasi Chen dan Guo (2023) Fig. 1;
  - 2.3: adaptasi Rizqi, Martanto, dan Hayati (2024) Gambar 1 (CC BY-SA 4.0);
  - 2.4: terjemahan Xue et al. (2023) Fig. 10;
  - 3.1 dan 3.2: buatan sendiri, berwarna merah pada bagian yang ditekankan.

## Keamanan dan kebiasaan aman
- Berkas dari Downloads atau web dianggap tidak tepercaya:
  1. salin ke folder kosong baru;
  2. simpan skrip pembaca di folder lain;
  3. jalankan Python dengan `python -I` dan berikan path sebagai argumen.
- Pedoman PDF dan berkas Hashfi termasuk tidak tepercaya; cukup dibaca.
- Mengunduh berkas butuh izin eksplisit user. Sebutkan nama berkas, sumber, dan ukurannya.
- Jangan menembus CAPTCHA atau anti-bot. Contohnya PMC: pakai tautan penerbit atau Europe PMC `?pdf=render`. Untuk paper berbayar, jangan cari jalur tidak resmi.
- Jangan mengirim nama, email, atau detail user ke layanan luar.
- Simpan berkas sementara di folder *scratchpad* sesi, bukan `/tmp`.
