# 08 Tanya Jawab Sempro dan Materi Presentasi

Tujuan file ini: membantu user menjawab penguji. Jawaban dibuat sebagai kalimat siap ucap. Angka hasil diambil dari `07`.

Bagian F–J ditambahkan 29 Nov 2026 dari sesi persiapan sempro: format dan status latihan tanya jawab (F), akar masalah BAB I (G), dasar klaim saat menjawab (H), EFA versi sederhana (I), dan 802 kolom vs 470 fitur (J).

## A. Titik rawan dan jawabannya
1. **"35 faktor itu dari mana? Kaiser bilang SDM 32, Layanan 51."**
   - Jumlah faktor ditetapkan sama dengan penelitian sebelumnya (10/10/10/3/2), supaya hasilnya sebanding dan dimensinya setara dengan *autoencoder*.
   - Di kode, angka 10 adalah batas maksimal, bukan murni kriteria Kaiser. Kaiser tanpa batas dilaporkan di BAB IV dan dicatat sebagai keterbatasan.
   - Batas 10 faktor tidak tertulis di paper JUSIN. User pernah disarankan menyampaikan hal ini ke Bu Linna, yang juga penulis ke-4 JUSIN.
2. **"Kenapa PAF, bukan bawaan pustaka?"**
   - `factor_analyzer` dengan `method='principal'` ternyata PCA, sehingga PAF ditulis sendiri.
   - PAF hanya memakai variansi bersama, cocok untuk data yang tidak normal (banyak nol).
   - Paper JUSIN menulis PAF, tetapi kode lamanya memakai minres. Masalah ini tidak berlaku lagi untuk notebook skripsi.
3. **"785, 488, atau 470?"**
   - 785 = semua fitur numerik; 488 = jumlah anggota 5 domain (angka jurnal); 470 = fitur unik yang dipakai.
   - Analogi **ekskul**: anak yang ikut dua ekskul terhitung dua kali di daftar ekskul, padahal orangnya satu. Ada 17 kolom yang masuk lebih dari satu domain.
   - 802 = jumlah kolom (17 profil + 785 fitur), bukan jumlah fitur. Rincian dan kalimat siap ucap di J.
4. **"Kenapa k = 3 kalau Silhouette tertinggi di k = 2?"**
   - Aturan sudah ditetapkan di BAB III sebelum hasil keluar: k ≥ 3 dan klaster terkecil ≥ 1%.
   - Alasannya: segmentasi harus lebih rinci daripada dua kelompok, dan klaster tidak boleh hanya berisi segelintir RS ekstrem.
   - Metrik untuk semua k tetap dilaporkan.
5. **"Penunjang operasional cuma 4 variabel, KMO 0,554."**
   - Sürücü et al. (2024): satu faktor idealnya memiliki ≥ 3 variabel. Karena itu faktor di domain ini ditafsirkan hati-hati, tidak dijadikan satu-satunya dasar kesimpulan, dan dicatat sebagai keterbatasan.
   - Domain ini tetap dipakai agar sama dengan penelitian sebelumnya.
6. **"Pencilan tidak ditangani sebelum EFA?"**
   - Benar. Naskah mencatatnya sebagai keterbatasan.
   - *Winsorization* diterapkan sebelum K-Means, pada kedua jalur.
   - Paper JUSIN menulis pencilan "diidentifikasi dan ditangani", padahal *pipeline*-nya tidak. Jangan diklaim.
7. **"Variabel yang berkorelasi > 0,90 dibuang?"** Tidak. Yang dibuang hanya kolom kembar persis (Sürücü hlm. 953–954 menyarankan pemeriksaan ini).
8. **"Kenapa Varimax, bukan oblique?"**
   - Tiga alasan bersumber: mengikuti Jondya 2026b; rotasi paling banyak dipakai (Sürücü 2024); ortogonal, sehingga *loading* = korelasi dan sebanding dengan korelasi Pearson pada AE untuk keterlacakan.
   - Akui pula bahwa Stefana et al. (2025) menyebut rotasi oblique bisa lebih akurat bila tidak ada teori.
9. **"Kenapa ada PCA kalau tidak dibandingkan?"**
   - PCA hanya disebut untuk tiga keperluan:
     - (a) penelitian terdahulu memakainya: Setiawan 2023 meringkas SDM, Azhar S 2026 hanya untuk visualisasi 2D, Peixoto 2026;
     - (b) membedakan EFA dari PCA (variansi bersama vs seluruh variansi), atas permintaan Bu Linna;
     - (c) kalimat bahwa AE linear setara PCA.
   - Perbandingan PCA vs AE sudah sering dilakukan (misalnya Huang 2023), sedangkan EFA vs AE pada data SIRS belum ditemukan. Batasan masalah pun hanya EFA dan AE.
10. **"Kenapa *autoencoder* memakai seluruh fitur sekaligus, bukan per domain?"**
    - Jawaban logis (belum tertulis di naskah): AE dapat mempelajari hubungan antardomain. AE per domain menjadi saran penelitian lanjutan.
    - Kelemahan ini diakui di akhir 2.2.8: pengaruh "per domain vs sekaligus" tidak terpisah dari pengaruh "linear vs nonlinear".
11. **"Kenapa tidak ada validasi eksternal?"**
    - Tidak ada label kebenaran, dan kolom akreditasi SIRS kosong seluruhnya.
    - Kelas RS tidak bisa dijadikan kebenaran karena justru kelas itulah yang ingin dilengkapi.
    - Validasi eksternal menjadi pengembangan lanjut (Manfaat 3).
12. **"Ini penelitian kualitatif atau kuantitatif?"**
    - Kuantitatif (3.1, kalimat pertama).
    - "Kualitatif" hanya berarti tafsir profil segmen dari angka. Interpretasi juga diukur secara kuantitatif lewat keterlacakan (≥ 0,40, Kaçak dan Kılıç 2025) dan *fidelity* (Hu et al. 2026).
13. **"Apa itu ruang bersama?"**
    - Metrik dihitung ulang pada ruang yang sama untuk kedua jalur, yaitu 470 fitur asli dalam bentuk z-score, agar keunggulan tidak semata-mata karena ruang masing-masing.
    - **Rawan:** istilah ini muncul di Tabel 3.9, tetapi tidak dijelaskan di teks BAB III karena subbab 3.9.2–3.9.5 dihapus. Siapkan jawaban lisan ini.
14. **"Angka paper Jondya 2026a kok beda?"**
    - Angka di paper itu (Silhouette 0,1802; klaster 2.138/417/737) berasal dari bug kolom kembar pada data Mei, sehingga tidak dikutip.
    - Skripsi menjalankan ulang seluruh *pipeline* pada data Oktober.
    - Soal erratum adalah urusan dengan Bu Aisha. Jangan dibuka di forum kecuali ditanya.
15. **"Yakin belum ada studi EFA vs AE untuk segmentasi RS?"**
    - Rumusan aman: "belum **ditemukan**". Penelusuran OpenAlex, PubMed, Europe PMC, arXiv, dan Garuda (37 kueri) tidak menemukan studi yang memenuhi ketiga syarat.
    - Scopus dan Google Scholar belum dijalankan; ini tugas user.
16. **"Kenapa K-Means?"**
    - Alasan: melanjutkan Jondya 2026a; perbandingan adil karena algoritmanya sama; *centroid* mudah dibaca sebagai profil rata-rata (Harris dan de Amorim 2022).
    - Kelemahan K-Means sudah ditangani:
      - *centroid* awal → k-means++ dengan 50 inisialisasi;
      - pemilihan k → k = 2–10 dengan metrik dan aturan;
      - skala → z-score;
      - pencilan → *winsorization*.
17. **"Kenapa eksperimen komputasional?"**
    - Tujuan penelitian membandingkan metode, dan percobaan tidak mungkin dilakukan pada RS sungguhan.
    - Kondisi dibuat identik dan dapat diulang (Van Mechelen et al. 2023). Keacakan AE dikendalikan dengan 5 seed.
    - Contoh penelitian serupa: Prasetyawan dan Gatra (2025); Fajrin, Apriani, dan Rismayati (2026).
    - Beda dengan desain Hashfi (O1-X-O2, satu sistem sebelum dan sesudah): di sini dua perlakuan diterapkan pada data yang sama. Tidak ada kelompok tanpa perlakuan; kontrol diperoleh dengan menjaga faktor lain tetap sama.
18. **"BatchNorm terbaik?"**
    - Jangan klaim begitu. Varian *dropout* 0,1 sedikit lebih baik (0,5648 vs 0,5680), tetapi selisihnya lebih kecil dari SD antar-seed.
    - Uji varian hanya uji kewajaran, bukan pencarian hiperparameter.
19. **"Ners dan apoteker tidak masuk domain SDM?"**
    - Benar. Ini akibat aturan kata kunci penelitian sebelumnya: 269 kolom `sdm_` tidak lolos, padahal memuat 53,6% tenaga.
    - Tenaga itu tetap terbaca lewat `total_sdm` di profil segmen, dan sudah dicatat sebagai keterbatasan di 3.5.
    - Kalimat siap ucap di J.
20. **Belum dikerjakan (akui bila ditanya):** uji sensitivitas tanpa 29 RS yang datanya tidak lengkap di salah satu tabel.

## B. Naskah bicara slide 14 (EFA)
Versi yang lebih sederhana, untuk orang awam, ada di I.

Analogi pegangan: **rapor siswa**.
- Nilai Matematika, Fisika, dan Kimia biasanya naik-turun bersama, begitu pula nilai pelajaran bahasa.
- Penyebabnya kemampuan tersembunyi, yaitu kemampuan eksakta dan kemampuan bahasa.
- EFA mencari kemampuan tersembunyi itu dari pola nilai.

Urutan bicara:
1. **Pengertian:** "EFA adalah teknik statistik untuk menentukan jumlah dan sifat faktor laten, yaitu variabel tersembunyi yang menjelaskan variasi dan kovariasi sekumpulan variabel teramati. Disebut eksploratori karena struktur faktornya tidak ditetapkan di awal (Rogers, 2022)."
2. **Gambar 2.1:** lihat bagian C.
3. **EFA vs PCA (lisan):** "Analisis faktor bersama hanya memakai variansi bersama. PCA mempertahankan variansi asli sebanyak mungkin, sehingga variansi unik dan galat ikut terhitung (Sürücü, Yıkılmaz, dan Maşlakçı, 2024)."
   - Arah panah di Gambar 2.1 dari faktor ke variabel, artinya faktor dianggap penyebab. Pada PCA, komponen justru dibentuk dari jumlah berbobot variabel.
4. **PAF:** "Faktor diekstraksi dengan *Principal Axis Factoring*, yang berfokus pada variansi bersama (Kaçak dan Kılıç, 2025)."
   - Cara kerjanya: diagonal korelasi diganti komunalitas → hitung *loading* → perbarui komunalitas → ulangi sampai stabil.
5. **Kelayakan data:**
   - KMO ≥ 0,6 layak (tingkatannya dari *marvelous* ≥ 0,90 sampai *unacceptable* < 0,50).
   - Bartlett p < 0,05 berarti variabel saling berkorelasi.
   - Sampel ≥ 200 cukup dan > 400 sangat baik; penelitian ini memakai 3.310 RS.
   - Analogi: Bartlett memastikan nilai rapor tidak acak total, sedangkan KMO mengukur seberapa kuat pola bersamanya.
6. **Jumlah faktor:**
   - Kaiser (eigenvalue > 1) sering dikritik. Stefana et al. (2025) menyarankan menggabungkan teori, *parallel analysis*, dan *scree test*.
   - Penelitian ini memakai 10/10/10/3/2 agar sebanding dengan penelitian sebelumnya dan dengan 35 dimensi AE.
7. **Varimax:** "Varimax memaksimalkan variansi kuadrat *loading* sehingga *loading* terdorong menjadi besar atau mendekati nol, dan faktor lebih mudah dinamai." Analogi: memutar peta agar jalannya sejajar garis bantu; isinya tetap, hanya lebih mudah dibaca.
8. **Skor faktor:** "Setiap RS mendapat 35 skor faktor dari lima domain, dan skor inilah masukan K-Means."
9. **Transisi ke AE:** "Namun, EFA tetap model linear, sehingga tidak menangkap hubungan nonlinear. Karena itu *autoencoder* diuji sebagai pembanding."

## C. Gambar 2.1: satu kalimat per komponen (siap ucap)
- **V1–V10 (kotak):** "V1–V10 adalah variabel teramati, yaitu fitur SIRS yang tercatat langsung di setiap rumah sakit, seperti jumlah tenaga per jenis, ketersediaan layanan (1 = ada, 0 = tidak), dan jumlah tempat tidur per kelas perawatan, yang pada penelitian ini berjumlah 470 fitur dari lima domain."
- **F1, F2 (lingkaran merah):** "F1 dan F2 adalah faktor laten, yaitu pola tersembunyi yang membuat beberapa fitur naik-turun bersama, dan pada penelitian ini EFA membentuk 35 faktor, yaitu 10 faktor SDM, 10 layanan, 10 kapasitas tempat tidur, 3 fasilitas penunjang, dan 2 penunjang operasional."
- **Panah merah:** "Panah merah adalah nilai *loading*, yaitu angka antara −1 dan 1 yang menunjukkan seberapa kuat suatu fitur terikat pada suatu faktor, dan nilai ini dipakai untuk menamai faktor, misalnya faktor dengan *loading* besar pada fitur-fitur dokter spesialis dapat dinamai faktor tenaga spesialis."
- **u1–u10 (lingkaran kecil):** "u1–u10 adalah faktor unik, yaitu bagian dari setiap fitur yang tidak ikut pola bersama, misalnya fitur layanan langka yang tidak naik-turun bersama fitur lain atau kesalahan pengisian data di SIRS."
- **Panah hitam:** "Panah hitam menunjukkan bahwa setiap fitur juga dipengaruhi oleh faktor uniknya sendiri, dan bagian ini tidak ikut dihitung karena PAF hanya memakai variansi bersama."
- **Penutup:** "Jadi, pada penelitian ini EFA meringkas 470 fitur SIRS menjadi 35 faktor melalui nilai *loading*, tanpa memakai bagian unik setiap fitur, sehingga setiap dari 3.310 rumah sakit memperoleh 35 skor faktor yang menjadi masukan K-Means."
- **Bila ditanya "kenapa F1 tidak terhubung ke V6–V10?":** gambar ini versi sederhana. Sebenarnya setiap variabel punya *loading* di semua faktor; setelah Varimax, idealnya *loading* besar di satu faktor dan mendekati nol di faktor lain, sehingga gambar hanya menampilkan panah yang kuat.
- Asal gambar: adaptasi Kaçak dan Kılıç (2025) Figure 1 panel B (CC BY 4.0), dengan tambahan faktor unik u1–u10.

## D. Metrik evaluasi (Silhouette, CH, DB)
Analogi **kampung**: rumah dalam satu kampung saling berdekatan, dan kampung yang satu jauh dari kampung lain. Data tanpa label tidak punya kunci jawaban, jadi klaster dinilai dari kerapatan dan keterpisahannya (Ikotun, Habyarimana, dan Ezugwu, 2025).
- **Silhouette (−1 sampai 1, makin tinggi makin baik):** "Silhouette menilai apakah setiap rumah sakit lebih dekat ke anggota klasternya sendiri daripada ke klaster tetangga terdekat."
  - Nilai ≈1 berarti tepat; ≈0 berarti di perbatasan; negatif berarti lebih cocok di klaster tetangga. Nilai akhirnya rata-rata semua RS.
- **Calinski-Harabasz (makin tinggi makin baik):** "membandingkan seberapa jauh *centroid* tiap klaster dari pusat seluruh data dengan seberapa rapat data di sekitar *centroid* klasternya."
- **Davies-Bouldin (≥ 0, makin rendah makin baik):** "mengukur rata-rata kemiripan setiap klaster dengan klaster yang paling mirip dengannya." Nilai kecil berarti klaster tidak mudah tertukar.
- **Kenapa tiga indeks sekaligus:** sudut pandangnya berbeda (per RS, keseluruhan lewat *centroid*, dan per klaster terhadap tetangganya). Kalau ketiganya sepakat, kesimpulannya lebih kuat.
- **Kegunaan di penelitian ini:** (1) memilih k (k ≥ 3, klaster terkecil ≥ 1% atau 34 RS, Silhouette tertinggi); (2) membandingkan jalur EFA dan AE dengan aturan yang sama (Tujuan 2).
- **ARI:** "mengukur kesesuaian dua partisi berdasarkan pasangan objek; 1 berarti sama persis dan 0 berarti setara acak (Warrens dan van der Hoef, 2022)." Dipakai untuk membandingkan EFA vs AE dan menguji stabilitas antar-seed.

## E. Bahan sempro lama (usang, hanya rujukan)
- Ada di `C:\Skripsi\Skripsi\Persiapan_Sempro\Poin_Penting_Sempro_BAB_I_R29_BAB_II_R17_BAB_III_R6.pdf`: 85 catatan berlabel INTI, ALASAN, ANGKA, KALAU DITANYA, KELEMAHAN, KALIMAT KUNCI.
- Berkas itu dibuat dari BAB I R29, BAB II R17, dan BAB III R6, sehingga sebagian isinya sudah berubah. Sebelum memakainya, cocokkan dengan Proposal R21.

## F. Latihan tanya jawab (simulasi sempro): format dan status
Format ini disepakati 28 Nov 2026 atas permintaan user ("saya mau sesi tanya jawab dengan kamu untuk persiapan sempro").
- AI berperan sebagai penguji dan bertanya satu per satu.
- Setelah user menjawab, AI:
  1. memberi nilai **AMAN**, **KURANG**, atau **KELIRU**;
  2. menunjukkan bagian yang kurang;
  3. memberi kalimat siap ucap;
  4. lanjut ke pertanyaan berikutnya.
- Urutan: BAB I → BAB II → BAB III → pertanyaan jebakan.
- Perintah user:
  - "contoh jawaban";
  - "lewati";
  - "loncat BAB II" (atau bab lain);
  - "selesai", lalu AI memberi rekap.
- Gaya: komentar AI singkat. Pertanyaan penguji dan kalimat siap ucap ditulis dalam kalimat Indonesia yang lengkap.
- **Status 29 Nov: latihan belum dimulai.**
  - User masih membaca materi ("fase scanning") dan bertanya dulu. Jawaban atas pertanyaannya dicatat di G–J.
  - Mulai ketika user mengetik "mulai".
- **Pertanyaan 1** (sudah disiapkan, belum dijawab user): "Saudara mengatakan rumah sakit perlu disegmentasi berbasis data. Padahal rumah sakit sudah punya kelas A, B, C, dan D, dan sekarang ada Permenkes 6 Tahun 2026 yang mengatur klasifikasi baru. Jadi, sebenarnya masalah apa yang mau Saudara selesaikan?"
  - Bahan penilaiannya ada di G.

## G. Akar masalah BAB I (cek pemahaman user, 29 Nov)
Rumusan user: "akar masalahnya karena pada 2019 lebih dari separuh RS berada di kelas C, penilaiannya juga tidak terlalu akurat, sehingga dilakukan segmentasi berbasis data yang multidimensional?"

Penilaian: **hampir tepat, tetapi satu frasa salah.**
- **Benar:**
  - Pada 2019 lebih dari separuh RS berada di kelas C, tepatnya 51,6% (Hammad dan Ramie, 2022). Angka ini ada di 2.2.1.
  - Solusinya memang segmentasi berbasis data dengan banyak fitur sekaligus.
- **Salah: "penilaiannya tidak terlalu akurat".**
  - Naskah tidak pernah menyatakan penilaian Kemenkes salah, dan tidak ada data untuk membuktikannya.
  - Klaim naskah (1.1 paragraf 1): **kelas administratif saja belum cukup untuk membedakan karakteristik rumah sakit.**
- Akar masalahnya bukan banyaknya RS kelas C, melainkan **RS dalam satu kelas sangat beragam**.
- Analogi: semua murid kelas 3 sah berada di kelas 3, jadi penentuan kelasnya tidak salah. Namun, tahu "kelas 3" saja belum cukup untuk tahu kemampuan tiap murid.

Alur logika yang aman:
1. **Fakta:** pada 2019 kelas C 51,6%. Pada data bersih Oktober 2026 masih 54,95% (1.819 dari 3.310 RS, Tabel 3.4).
2. **Masalah:** satu kelas berisi RS yang sangat beragam. Buktinya Tabel 1.1: 263 RSU kelas C sama-sama memiliki 100 TT, dan empat contoh di antaranya memiliki SDM 120–572 orang (hampir 5×) serta layanan 26–216 jenis (lebih dari 8×).
3. **Akibat:** kelas atau satu ukuran saja tidak cukup, sehingga RS dikelompokkan dengan banyak fitur sekaligus melalui *clustering* K-Means.
4. **Posisi:** segmentasi adalah **pelengkap, bukan pengganti** (batasan 7). Kelas tidak menjadi masukan analisis dan hanya dipakai untuk menafsirkan segmen (3.4).

Catatan istilah: ucapkan "mengelompokkan RS berdasarkan karakteristik multidimensional", bukan "data RS yang berkarakteristik multidimensional". Multidimensional berarti banyak fitur sekaligus (470 fitur masukan).

Dua lapis masalah. Penguji sering bertanya, "Kalau masalahnya kelas, kenapa judulnya perbandingan?"
- **Lapis praktis:** kelas saja belum cukup, sehingga perlu segmentasi.
- **Lapis penelitian:**
  - Fiturnya ratusan, sehingga perlu reduksi dimensi sebelum K-Means.
  - Jondya et al. (2026a, 2026b) hanya menguji EFA, yang linear.
  - Data SIRS berisi nilai biner dan cacah yang menceng dengan banyak nol, sehingga hubungannya belum tentu linear.
  - Belum diketahui apakah *autoencoder* (nonlinear) menghasilkan segmentasi yang berbeda atau lebih baik. Karena itu keduanya dibandingkan.

Kalimat siap ucap (lengkap):
> Menurut Hammad dan Ramie (2022), pada tahun 2019 sebanyak 51,6% rumah sakit di Indonesia berada di kelas C, dan pada data SIRS Oktober 2026 pun masih sekitar 55%. Masalahnya, satu kelas menampung rumah sakit yang sangat beragam. Contohnya, ada 263 rumah sakit umum kelas C yang sama-sama memiliki 100 tempat tidur, dan empat di antaranya pada Tabel 1.1 menunjukkan jumlah SDM berbeda hampir lima kali lipat dan jumlah layanan lebih dari delapan kali lipat. Jadi kelas saja belum cukup untuk membedakan karakteristik rumah sakit, sehingga perlu segmentasi berdasarkan banyak fitur sekaligus sebagai pelengkap klasifikasi, bukan pengganti. Karena fiturnya ratusan, data perlu direduksi dulu sebelum K-Means. Penelitian sebelumnya hanya memakai EFA yang linear, sehingga penelitian ini membandingkannya dengan *autoencoder* yang mampu menangkap hubungan nonlinear.

Kalimat siap ucap (ringkas):
> Menurut Hammad dan Ramie (2022), pada tahun 2019 lebih dari separuh rumah sakit berada di kelas C. Namun, rumah sakit dalam kelas yang sama dapat memiliki profil sumber daya yang sangat berbeda, sehingga kelas saja belum cukup membedakan karakteristiknya. Karena itu dilakukan segmentasi berbasis data menurut karakteristik multidimensional sebagai pelengkap klasifikasi kelas, bukan pengganti.

Pertanyaan lanjutan yang perlu disiapkan:
1. "Permenkes 6/2026 sudah mengganti kelas. Masih relevan?"
   > Permenkes 6 Tahun 2026 memang mengganti kelas dengan klasifikasi berdasarkan kemampuan pelayanan pada setiap kelompok pelayanan, dengan tingkat paripurna, utama, madya, dan dasar, serta memberi masa penyesuaian paling lama dua tahun. Saat data ditarik, SIRS masih memuat kelas A sampai D. Segmentasi ini tidak menilai atau menggantikan penetapan pemerintah, tetapi mengelompokkan rumah sakit dari pola datanya sendiri, sehingga tetap berguna sebagai pelengkap apa pun sistem klasifikasinya.
2. "Tabel 1.1 cuma empat contoh. Jangan-jangan dipilih yang ekstrem?"
   > Empat rumah sakit itu memang ilustrasi untuk menunjukkan masalahnya, bukan bukti statistik. Pembuktian menyeluruhnya dilakukan dalam penelitian ini, yaitu dengan mengelompokkan seluruh 3.310 rumah sakit, lalu menafsirkan setiap segmen, termasuk dengan melihat kelas rumah sakit di dalamnya.
   - Catatan untuk AI: sebaran SDM dan layanan pada seluruh 263 RS belum pernah dihitung. Jangan sebut angka sebarannya sebelum dihitung dari data.

## H. Dasar klaim saat menjawab penguji (29 Nov)
User bertanya apakah setiap jawaban harus "menurut kutipan". Jawabannya: tidak harus selalu kutipan, tetapi **setiap klaim harus punya dasar**. Ada tiga jenis dasar:
1. **Kutipan**, untuk fakta dari luar penelitian.
   > Menurut Hammad dan Ramie (2022), pada tahun 2019 lebih dari separuh rumah sakit berada di kelas C.
2. **Data penelitian sendiri.** Tidak perlu nama penulis; cukup sebut tabelnya.
   > Pada data SIRS yang ditarik Oktober 2026, 54,95% rumah sakit berada di kelas C (Tabel 3.4).
3. **Kesimpulan sendiri**, asal ditarik dari dasar 1 atau 2.
   > Hal tersebut mengindikasikan bahwa kelas saja belum cukup untuk membedakan karakteristik rumah sakit.

Dua jebakan:
- Jangan menempelkan nama penulis pada kesimpulan sendiri. "Kelas saja belum cukup" **bukan** pernyataan Hammad dan Ramie.
- Jangan mengklaim yang belum diuji. Jangan bilang "*autoencoder* lebih bagus"; katakan "belum diketahui dan akan diuji".
  - Catatan untuk AI: hasil notebook sudah ada di `07`, tetapi proposal tidak memuat hasil.

Bila tidak punya dasar sama sekali, jangan mengarang kutipan. Jawab:
> Mohon izin, hal tersebut belum diperiksa dalam penelitian ini dan akan dipelajari lebih lanjut.

## I. EFA versi sederhana untuk presentasi dan orang awam (29 Nov)
Bagian ini melengkapi B (naskah lengkap slide 14).
- **Satu kalimat:** EFA meringkas banyak variabel menjadi sedikit **faktor tersembunyi**, dengan melihat variabel mana yang naik-turun bersama.
- **Analogi rapor:**
  - Nilai Matematika, Fisika, dan Kimia naik-turun bersama karena ada "kemampuan eksakta".
  - Nilai Bahasa Indonesia dan Bahasa Inggris naik-turun bersama karena ada "kemampuan bahasa".
  - Lima nilai cukup diringkas menjadi dua skor. Itulah kerja EFA.
- **Contoh RS (ilustrasi, bukan hasil penelitian):** jumlah berbagai dokter spesialis cenderung naik bersama, lalu diringkas menjadi faktor "tenaga spesialis".
- **Kaitan dengan project:** 470 fitur → EFA → 35 skor faktor → K-Means → segmen RS.
  - EFA adalah jalur A (linear), sedangkan *autoencoder* jalur B (nonlinear).
  - Keduanya menghasilkan 35 dimensi, lalu hasilnya dibandingkan.
- **Per domain (Tabel 3.6), fitur → faktor:**
  - SDM: 122 → 10;
  - layanan: 316 → 10;
  - kapasitas tempat tidur: 32 → 10;
  - fasilitas penunjang: 14 → 3;
  - penunjang operasional: 4 → 2;
  - total: 488 keanggotaan (470 fitur unik) → 35 faktor.
- **Langkah di setiap domain (bahasa sederhana):**
  1. hitung korelasi untuk mencari fitur yang naik-turun bersama;
  2. cek kelayakan: Bartlett p < 0,05 (ada hubungan antarfitur) dan KMO ≥ 0,6 (pola bersamanya cukup kuat);
  3. tetapkan jumlah faktor sesuai Tabel 3.6;
  4. ekstraksi PAF: ambil bagian yang dimiliki bersama, hasilnya *loading*;
  5. rotasi Varimax supaya jelas setiap fitur ikut faktor mana;
  6. hitung skor faktor: setiap RS mendapat satu nilai per faktor.
  - Setelah itu, 35 skor digabung, di-*winsorization*, dan distandardisasi, lalu masuk K-Means.
- **Istilah:**
  - faktor laten = pola tersembunyi;
  - *loading* = kekuatan ikatan fitur dengan faktor (−1 sampai 1);
  - variansi bersama = bagian fitur yang ikut pola bersama fitur lain;
  - skor faktor = nilai setiap RS pada suatu faktor.

Naskah ringkas:
- **Slide 14 (pengertian):**
  > EFA adalah teknik statistik untuk menentukan jumlah dan sifat faktor tersembunyi yang menjelaskan hubungan antarvariabel (Rogers, 2022). Sederhananya seperti rapor: nilai Matematika, Fisika, dan Kimia cenderung naik-turun bersama karena ada kemampuan eksakta di baliknya. EFA mencari pola semacam itu dengan *Principal Axis Factoring*, yang berfokus pada variansi bersama (Kaçak dan Kılıç, 2025). Data diuji kelayakannya dengan KMO dan uji Bartlett, lalu faktor dirotasi dengan Varimax agar *loading* lebih mudah dibaca (Sürücü, Yıkılmaz, dan Maşlakçı, 2024).
- **Slide 24–25 (cara kerja):**
  > Sebanyak 470 fitur dikelompokkan ke dalam lima domain, yaitu SDM, layanan, kapasitas tempat tidur, fasilitas penunjang, dan penunjang operasional. EFA dijalankan pada setiap domain, dengan jumlah faktor 10, 10, 10, 3, dan 2, sama seperti penelitian sebelumnya, sehingga totalnya 35. Setiap rumah sakit memperoleh 35 skor, dan skor inilah yang dikelompokkan dengan K-Means.
- **Untuk orang awam:**
  > Setiap rumah sakit punya ratusan catatan data. EFA merangkumnya menjadi 35 nilai berdasarkan catatan yang sering muncul bersama, sehingga rumah sakit lebih mudah dikelompokkan.

Rawan ditanya: "Namanya *exploratory*, kok jumlah faktornya ditetapkan?"
> Jumlah faktor disamakan dengan penelitian sebelumnya agar hasilnya dapat dibandingkan dan setara dengan 35 dimensi *autoencoder*. Sifat eksploratifnya ada pada pembentukan *loading* dan skor faktor dari data, dan penetapan ini dicatat sebagai keterbatasan.
- Dasar naskahnya ada di akhir 2.2.3. Lihat juga A1.

## J. 802 kolom vs 470 fitur (29 Nov)
User bertanya, "fiturnya 802, kenapa jadi 470?" Jawabannya: **802 adalah jumlah kolom, bukan jumlah fitur.**

```
802 kolom
├── 17 kolom profil (nama, kelas, alamat, dan lain-lain) → identitas, bukan masukan
└── 785 fitur numerik
    ├── 470 dipakai     = 122 SDM + 316 layanan + 32 tempat tidur
    └── 315 tidak dipakai = 269 jenis tenaga (sdm_) + 43 kelompok tenaga (grpsdm_) + 3 kolom total (total_)
```

- Fasilitas penunjang (14) dan penunjang operasional (4) adalah bagian dari kolom layanan, jadi tidak dihitung lagi. Bila dijumlah per domain, hasilnya 488 (lihat A3).
- 315 kolom tidak dipakai karena tidak masuk lima domain, yang definisinya mengikuti penelitian sebelumnya.
- Diperiksa ulang 29 Nov dari `kode/data/tarikan_2026-10-12/olahan/`, dan semuanya cocok dengan naskah:
  - `fitur.csv` berukuran 3.322 × 802: 17 kolom profil + 785 numerik (`total_` 3, `tt_` 32, `layan_` 316, `sdm_` 391, `grpsdm_` 43);
  - `data_bersih.csv` berukuran 3.310 × 792;
  - kolom `sdm_` yang lolos kata kunci 122 dan yang tidak lolos 269;
  - fitur unik yang dipakai 470.

Kalimat siap ucap:
> Angka 802 adalah jumlah kolom, yang terdiri atas 17 kolom profil dan 785 fitur numerik. Dari 785 fitur tersebut, digunakan 470 fitur unik yang masuk ke lima domain, mengikuti definisi pada penelitian sebelumnya. Sebanyak 315 fitur lainnya tidak digunakan.

**Awas: jangan bilang 315 fitur itu "tidak penting".**
- 269 kolom tenaga yang tidak dipakai memuat 53,6% seluruh tenaga (650.972 dari 1.214.642 orang). Di dalamnya termasuk `sdm_ners` (122.732) dan `sdm_apoteker` (22.620). Angka ini diperiksa ulang 29 Nov dari `data_bersih.csv`.
- Kolom "perawat (non ners)" masuk karena namanya memuat kata "perawat", sedangkan kolom "ners" tidak.
- Angka 53,6% tidak ada di proposal. Naskah (3.5) hanya menyebutnya sebagai keterbatasan.

Bila ditanya "ners kok tidak masuk?":
> Benar. Pemilihan kolom SDM memakai kata kunci dari penelitian sebelumnya, sehingga kolom ners tidak terjaring. Hal ini dicatat sebagai keterbatasan penelitian. Tenaga tersebut tetap terbaca melalui total SDM pada profil segmen.
