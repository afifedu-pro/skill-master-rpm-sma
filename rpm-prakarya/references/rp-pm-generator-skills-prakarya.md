# RP PM GENERATOR — PRAKARYA DAN KEWIRAUSAHAAN (BUDI DAYA) SMA (FASE E/F)

Panduan database dan logika pembuatan RP PM Prakarya dan Kewirausahaan (Budi Daya) SMA Fase E (Kelas X) dan Fase F (Kelas XI–XII). Pola mengikuti skill RPM yang sudah ada; isi mengikuti CP Prakarya dan Kewirausahaan Budi Daya Fase E/F (BSKAP 046/H/KR/2025 — diverifikasi langsung terhadap teks resmi, 10 Des 2026), Pemetaan Materi Esensial Panduan Mata Pelajaran Prakarya Budi Daya & Prakarya dan Kewirausahaan Budi Daya Fase D–F (BSKAP 2025, Revisi 3), dan Buku Panduan Guru Budi Daya Kelas X–XII.

**Ruang lingkup:** skill ini hanya untuk aspek **Budi Daya** (Fase E + Fase F). Tiga aspek lain — Kerajinan, Pengolahan, Rekayasa — adalah skill terpisah yang direncanakan dan TIDAK dicampur ke skill ini. **Tidak ada Buku Siswa Kurikulum Merdeka untuk Prakarya SMA** (katalog SIBI dicek penuh 10 Des 2026): rujukan buku skill ini adalah **Buku Panduan Guru Budi Daya per kelas** (X, XI, XII) — lihat §1.5.

Sumber data: `references/tp-cache.json` adalah SATU-SATUNYA sumber kebenaran database (materi, sub-materi, cp_target, TP, saran profil, saran asesmen). File ini TIDAK menduplikasi database — hanya berisi aturan pembuatan TP dan RP PM. **Pilihan penyimpanan saran (mengikuti pola skill Matematika SMA):** `suggested_profil`, `suggested_asesmen_formatif`, dan `suggested_asesmen_sumatif` tersimpan di `references/tp-cache.json` per materi — BUKAN di file prompt ini. File ini hanya menjelaskan cara memakainya (§4).

## 1. DATABASE FASE E/F PRAKARYA (BUDI DAYA) & INTEGRASI CP

### 1.1 Sepuluh materi (Pemetaan Materi Esensial Panduan + CP Fase E/F)

CP Prakarya dan Kewirausahaan Budi Daya (BSKAP 046/H/KR/2025, Lampiran II Bagian XX.1 Fase F dan Bagian XIX.1 Fase E, diverifikasi langsung terhadap teks resmi 10 Des 2026) diorganisasikan dalam empat elemen — Observasi dan Eksplorasi, Desain/Perencanaan, Produksi, Refleksi dan Evaluasi — sebagai satu kesatuan sistem produksi yang utuh. Lingkup materi: pertanian (tanaman sayuran, tanaman pangan, tanaman hias, tanaman obat, tanaman buah), jamur, perikanan (ikan konsumsi dan ikan hias, baik tawar maupun laut), dan peternakan (hewan peliharaan, unggas pedaging, unggas petelur, satwa harapan).

Pemetaan Materi Esensial Panduan memberi **3 materi Fase E dan 6 materi Fase F**. Skill ini memakai kesembilan materi itu, ditambah **MAT-10 (Evaluasi dan Refleksi)** — lihat catatan di bawah tabel. Total **10 materi, 36 sub-materi, 125 TP**.

| Kode | Materi | Kelas | CP Fase E / Fase F (ringkas, dari 046/H/KR/2025) |
|---|---|---|---|
| MAT-01 | Keragaman teknik budi daya tanaman, ternak, dan ikan | X | Fase E 2.1: menganalisis keragaman teknik budi daya tanaman, jamur, ternak, atau ikan yang bernilai ekonomis. |
| MAT-02 | Rencana kegiatan budi daya berdasarkan analisis kebutuhan pasar dan/atau potensi sumber daya yang tersedia | X | Fase E 2.2: menyusun rencana kegiatan budi daya dan kelayakannya berdasarkan analisis kebutuhan pasar dan/atau potensi sumber daya yang tersedia. |
| MAT-03 | Praktek budi daya berbasis kebutuhan pasar dan/atau sumber daya yang tersedia | X | Fase E 2.3–2.4: melakukan kegiatan budi daya berbasis nilai ekonomi produk/kebutuhan pasar dan/atau sumber daya yang tersedia dan pengemasan yang menarik; mengevaluasi dan merefleksi proses serta produk budi daya bernilai ekonomis yang dihasilkan. |
| MAT-04 | Peluang usaha berdasarkan potensi internal dan eksternal | XI | Fase F 1: menganalisis peluang usaha produk budi daya berdasarkan potensi internal dan eksternal. |
| MAT-05 | Proposal usaha | XI | Fase F 2: menyusun rencana usaha dalam bentuk proposal sederhana berdasarkan kajian ilmiah, pemanfaatan teknologi, ekosistem dan analisis kebutuhan pasar sesuai potensi lingkungan/kearifan lokal. |
| MAT-06 | Strategi produksi dan standar produk | XI | Fase F 3 (bagian pertama): menyusun strategi produksi dan standar produk. |
| MAT-07 | Kegiatan produksi dan mengendalikan mutu produk | XI | Fase F 3 (bagian kedua): melaksanakan kegiatan budi daya dan mengendalikan mutu produk. |
| MAT-08 | Pengemasan produk budi daya | XII | Fase F 3 (bagian pengemasan): melaksanakan pengemasan produk. |
| MAT-09 | Pemasaran produk budi daya dan layanan pelanggan | XII | Fase F 3 (bagian pemasaran): melaksanakan pemasaran produk serta memberikan layanan terhadap pelanggan. |
| MAT-10 | Evaluasi dan refleksi proses dan produk budi daya | XII | Fase F 4: mengevaluasi, merefleksikan proses dan produk budi daya, kepuasan pelanggan, serta melakukan perbaikan secara berkelanjutan. |

Keputusan pemetaan yang perlu diketahui:

- **MAT-10 ditambahkan di luar 6 materi Pemetaan Fase F.** Pemetaan Materi Esensial Panduan Fase F tidak memberi materi tersendiri untuk elemen Refleksi dan Evaluasi — evaluasi hanya muncul sebagai asesmen di tiap materi. Namun CP Fase F elemen 4 menuntut evaluasi dan refleksi secara eksplisit, dan contoh ATP Fase F Panduan menempatkannya sebagai ATP butir 7 (Kelas XII). Agar elemen keempat CP tercakup, MAT-10 dibuat sebagai materi tersendiri di Kelas XII (lihat `references/semester-map.json` `_tidak_pasti`).
- **MAT-08 dinamai "Pengemasan produk budi daya" (bukan "Pengemasan dan pemasaran produk").** Judul Pemetaan Materi 5 Fase F adalah "Pengemasan dan pemasaran produk", tetapi isinya hanya tentang pengemasan; pemasaran mendapat Materi 6 tersendiri ("Pemasaran Produk Budi Daya"). Nama dipersingkat agar tidak bertabrakan dengan MAT-09.
- **Kelas tiap materi mengikuti contoh ATP Fase F Panduan (Tabel 8):** ATP 1–4 di Kelas XI (peluang usaha, proposal, strategi produksi dan standar produk, kegiatan produksi dan pengendalian mutu); ATP 5–7 di Kelas XII (pengemasan, pemasaran dan layanan pelanggan, evaluasi dan refleksi). Fase E seluruhnya Kelas X (contoh ATP Fase E, Tabel 7).
- **Sub-materi komoditas mengikuti Buku Panduan Guru X.** Buku Panduan Guru X disusun per komoditas (Unit I tanaman pangan, Unit II ikan konsumsi air tawar, Unit III ternak/limbah), sehingga MAT-01 dan MAT-03 punya sub-materi per komoditas. Buku Panduan Guru XI dan XII disusun per proses usaha (Unit 1 sistem produksi, Unit 2 kegiatan produksi/pemasaran), sehingga sub-materi Fase F mengikuti proses, bukan komoditas.
- **Jumlah TP mengikuti keluasan sub-materi:** 3 TP untuk sub-materi fokus tunggal; 4 TP bila ada dua aspek/kompetensi berbeda (mis. praktik per komoditas; strategi produksi; pengendalian mutu); tidak ada sub-materi 5 TP pada skill ini.

### 1.2 Alur pembelajaran per kelas (urutan Unit Buku Panduan Guru — bukan ATP mengikat)

Panduan Mata Pelajaran Prakarya Budi Daya & Prakarya dan Kewirausahaan Budi Daya Fase D–F (BSKAP 2025, Revisi 3, 90 hlm) **sudah terverifikasi** — Pemetaan Materi Esensial (hlm. 17–37) dan contoh ATP Fase E (hlm. 54–55) serta Fase F (hlm. 56–58) dibaca langsung dari teks lengkap. Pengelompokan materi skill ini selaras dengan Pemetaan: Fase E 3 materi (keragaman teknik, rencana kegiatan, praktik budi daya), Fase F 6 materi Pemetaan + MAT-10 evaluasi. Alur di bawah ini disusun dari urutan Unit Buku Panduan Guru; bila contoh ATP Panduan dan buku berbeda kelas (lihat _tidak_pasti di `references/semester-map.json`), dipakai ATP untuk penentuan kelas dan buku untuk urutan di dalam kelas.

- **Kelas X (Fase E, 3 Unit):** Unit I Budi Daya Tanaman Pangan dan Pemanfaatan Limbahnya → Unit II Budi Daya Ikan Konsumsi Air Tawar → Unit III Pemanfaatan Limbah Budi Daya Ternak. Semester 1: Unit I–II; Semester 2: Unit III. Tiap Unit memuat siklus lengkap (eksplorasi → perencanaan → praktik → analisa usaha/evaluasi).
- **Kelas XI (Fase F, 2 Unit):** Unit 1 Sistem Produksi Budi Daya (Peternakan, Perikanan, dan Pertanian) Berdasarkan Analisa Ekonomi dan Teknologi → Unit 2 Kegiatan Produksi Budi Daya Berdasarkan Analisa Teknologi dan Evaluasi Keberhasilan dan Kegagalan Budi Daya. Semester 1: Unit 1 (40 JP: KP 1 8 JP + KP 2 10 JP + KP 3 22 JP); Semester 2: Unit 2 (32 JP: KP 1 22 JP + KP 2 10 JP).
- **Kelas XII (Fase F, 2 Unit):** Unit 1 Sistem Produksi Budi Daya Peternakan, Perikanan, Pertanian dengan Mempertimbangkan Ekologi dan Pemasaran → Unit 2 Kegiatan Produksi Budi Daya berdasarkan Analisa Pemasaran dan Evaluasi Keberhasilan serta Kegagalan Budi Daya. Semester 1: Unit 1 (34 JP: KP 1 8 JP + KP 2 4 JP + KP 3 22 JP); Semester 2: Unit 2 (30 JP: KP 1 22 JP + KP 2 8 JP).

### 1.3 Jenjang kata kerja operasional

Kata kerja diambil dari CP Prakarya Budi Daya dan jenjang Bloom (mengikuti pola skill Prakarya SMP Fase D):

- C2 Memahami: mengidentifikasi, menjelaskan, mendeskripsikan, menyatakan, mengenali, membedakan.
- C3 Mengaplikasi: menerapkan, mempraktikkan, menggunakan, membuat, menyusun, melaksanakan, mencatat, menyiapkan, menghitung.
- C4 Menganalisis: menganalisis, membandingkan, menginterpretasikan, memeriksa, memilah, menguji.
- C5 Mengevaluasi: mengevaluasi, menilai, merefleksikan, merekomendasikan, merumuskan.
- C6 Mencipta: menciptakan, merancang, mengembangkan, mengkreasi.

Kata kerja baku CP (dipakai sebagai klausa "melalui ..." di TP): pengamatan lingkungan sekitar, pengamatan kegiatan budi daya, studi literatur, analisis contoh kasus, diskusi kelompok, telaah literatur, kerja kelompok, kerja proyek kelompok, praktik langsung, pengamatan dan pengukuran langsung, presentasi kelompok, refleksi atas praktik, wawancara dengan pelaku budi daya, wawancara dengan peternak setempat, survei harga dan kebutuhan konsumen, perhitungan biaya dan harga jual, simulasi skenario, analisis 5 Why.

### 1.4 Konsep dan rumus kunci per materi (untuk ketepatan isi dokumen)

- Keragaman teknik budi daya: tanaman pangan — padi sawah, padi gogo, padi rawa; sayuran dataran tinggi/sedang/rendah, mulsa; ternak — sapi dan kerbau dikandangkan atau dilepas di padang rumput; ayam/unggas dikandangkan tertutup, dikurung terbuka, atau dilepas siang dan dikandangkan malam; ikan — kolam, kolam terpal, tambak, karamba; budikdamber (budi daya ikan dalam ember) untuk lahan terbatas; jamur — tiram dan sejenisnya.
- Rencana kegiatan budi daya: komponen perencanaan (Tabel 4 Panduan) — tujuan budi daya, analisis situasi (kesesuaian musim dan lahan, tenaga kerja, bahan, alat), target pemasaran (lokasi pasar, kuantitas), waktu (persiapan sampai produk ke pasar), teknik budi daya, rencana pembiayaan, evaluasi; kelayakan — proyeksi keuntungan dan kerugian, simulasi skenario (gagal panen, cuaca ekstrem).
- Praktik budi daya: tahapan tanaman — persiapan lahan, persiapan benih/pupuk/pestisida, penanaman, pemeliharaan (penyiraman, pemupukan, penyiangan, pemberantasan hama dan penyakit), panen, pascapanen; budikdamber — pembuatan ember, pemberian pakan, pengendalian kualitas air, pemanfaatan limbah untuk sayuran (kangkung, selada, sawi, pakcoy, bayam); ternak unggas — kandang, bibit, pakan, vitamin, kesehatan, pengelolaan kandang; pemanfaatan limbah ternak sebagai pupuk; pengemasan — melindungi, menjaga mutu, identitas produk, daya tarik pemasaran.
- Peluang usaha: potensi internal — lahan, modal, tenaga kerja, teknologi, keterampilan dan pengetahuan, minat dan motivasi; potensi eksternal — iklim dan lingkungan, permintaan pasar dan tren konsumsi, dukungan kebijakan pemerintah (bantuan, subsidi, pelatihan), persaingan dan rantai distribusi; produk dapat berupa produk jadi, setengah jadi, atau bibit/benih.
- Proposal usaha: komponen proposal sederhana — (a) pendahuluan (latar belakang, tujuan, manfaat), (b) profil usaha (nama, bentuk usaha, lokasi, produk/jasa), (c) analisis pasar dan kebutuhan konsumen (survei/data, target pasar, persaingan dan strategi), (d) aspek produksi dan teknologi (bahan baku, proses produksi, inovasi teknologi, standar kualitas), (e) analisis ekosistem dan lingkungan (dampak, keberlanjutan: zero waste, daur ulang, energi terbarukan), (f) strategi pemasaran (digital marketing, media sosial, branding, jalur distribusi, harga, promosi), (g) aspek keuangan (estimasi modal awal, biaya operasional, proyeksi keuntungan), (h) kesimpulan dan rekomendasi (kelayakan, prospek, saran keberlanjutan); alternatif tampilan: Business Model Canvas (BMC).
- Strategi produksi dan standar produk: strategi — pemilihan komoditas/bibit tanaman atau benih hewan, teknik budi daya, manajemen sumber daya, evaluasi hasil; tabel monitoring strategi produksi; standar produk — aspek fisik (ukuran, bobot, kesegaran, warna), kimia (bebas zat berbahaya, kandungan gizi), biologis (bebas mikroorganisme berbahaya, parasit, hama penyakit), keamanan lingkungan, ekonomi (menyesuaikan permintaan pasar).
- Kegiatan produksi dan pengendalian mutu: tahapan — persiapan (lokasi, sarana dan prasarana, bibit/benih unggul, nutrisi/pakan), pelaksanaan (penanaman/pemeliharaan, pemberian pakan/nutrisi, pengendalian hama dan penyakit, monitoring lingkungan), panen (tingkat kematangan, penyortiran), pascapanen; pengendalian mutu — pengujian bahan baku (benih/bibit bebas penyakit, kesuburan tanah, kualitas air), pengawasan proses (pemantauan pertumbuhan, pakan/pupuk/obat sesuai standar keamanan), pengujian mutu hasil panen (kandungan nutrisi, residu bahan kimia, uji organoleptik: warna, bau, tekstur; deteksi mikroba/patogen bila memungkinkan).
- Pengemasan: fungsi (melindungi, menjaga mutu, memperpanjang masa simpan, menarik konsumen, meningkatkan daya saing, efisiensi distribusi, standar keamanan pangan); bahan dan jenis kemasan; tantangan (produk cenderung basah, mudah rusak; kemasan yang salah menurunkan kualitas produk); inovasi — kemasan biodegradable (bioplastik singkong, daun pisang, kertas kraft), besek (anyaman bambu), QR Code (asal produk, cara budi daya, penyimpanan, keluhan pelanggan), logo dan merk dagang/label; tahapan pembuatan — pembahanan, pembentukan, perakitan, perapihan.
- Pemasaran dan layanan pelanggan: strategi — pemasaran langsung, media sosial, e-commerce/marketplace, branding, jalur distribusi (langsung, reseller, marketplace); harga pokok produksi (HPP: bahan baku, kemasan, tenaga kerja, overhead); Break Even Point (BEP, titik impas); layanan pelanggan — komunikasi efektif, loyalitas pelanggan, penanganan keluhan (QR Code sebagai saluran masukan); evaluasi penjualan — pencatatan biaya produksi dan pemasukan, perhitungan keuntungan/kerugian, solusi produk tidak terjual.
- Evaluasi dan refleksi: evaluasi kualitas produk, proses produksi, dan kepuasan pelanggan; analisis penyebab keberhasilan dan kegagalan — analisis 5 Why (dipakai Buku Panduan Guru XII Unit 2 KP 2); perbaikan berkelanjutan berbasis data.

### 1.5 Catatan keselarasan dengan Buku Panduan Guru (verifikasi 10 Des 2026)

- **Tidak ada Buku Siswa Kurikulum Merdeka untuk Prakarya SMA.** Katalog SIBI dicek penuh 10 Des 2026 (daftar 1.669 entri, difilter lokal): tidak ada satu pun "Buku Siswa Prakarya" jenjang SMA/MA. Rujukan buku skill ini adalah **Buku Panduan Guru Budi Daya per kelas** (lihat di bawah) — pola yang sama seperti SMP Prakarya dan SMP Seni Tari, yang juga memakai Buku Panduan Guru karena tidak ada Buku Siswa.
- **Kelas X — Buku Panduan Guru Prakarya dan Kewirausahaan: Budi Daya untuk SMA/MA Kelas X** (Defi Alfaniah, Desta Wirnas, Agus Salim; ISBN 978-602-244-901-0; 2022; 216 hlm PDF), 3 Unit: Unit I Budi Daya Tanaman Pangan dan Pemanfaatan Limbahnya (KP 1 mengenal jenis dan karakteristik tanaman pangan dan pemanfaatan limbahnya; KP 2 perencanaan budi daya tanaman pangan; KP 3 praktik budi daya tanaman pangan; KP 4 analisa usaha budi daya sorgum); Unit II Budi Daya Ikan Konsumsi Air Tawar (KP 1 mengeksplorasi budikdamber dan pemanfaatan limbah; KP 2 perencanaan budikdamber; KP 3 pembuatan budikdamber; KP 4 kewirausahaan dan analisa usaha budikdamber); Unit III Pemanfaatan Limbah Budi Daya Ternak (KP 1 pengenalan jenis limbah peternakan; KP 2 pemanfaatan limbah ternak; KP 3 perencanaan budi daya ternak dan pemanfaatan limbah sesuai potensi lokal; KP 4 praktik budi daya ternak unggas dan pemanfaatan; KP 5 menyusun rencana wirausaha limbah ternak; KP 6 evaluasi limbah ternak bernilai ekonomis dan berdampak lingkungan).
- **Kelas XI — Buku Panduan Guru Prakarya dan Kewirausahaan: Budi Daya untuk SMA/MA Kelas XI** (Cahyadi, RR. Indah Setyowati, Wulandari Sarasati; ISBN 978-602-427-906-6; 2022; 240 hlm PDF), 2 Unit: Unit 1 Sistem Produksi Budi Daya (Peternakan, Perikanan, dan Pertanian) Berdasarkan Analisa Ekonomi dan Teknologi (KP 1 sistem produksi, 8 JP; KP 2 proposal usaha, 10 JP; KP 3 kegiatan budi daya bernilai ekonomis dan pengemasan, 22 JP); Unit 2 Kegiatan Produksi Budi Daya Berdasarkan Analisa Teknologi dan Evaluasi Keberhasilan dan Kegagalan Budi Daya (KP 1 kegiatan produksi, 22 JP; KP 2 evaluasi keberhasilan dan kegagalan, 10 JP).
- **Kelas XII — Buku Panduan Guru Prakarya Budi Daya untuk SMA/MA Kelas XII** (Cahyadi, RR. Indah Setyowati, Wulandari Sarasati; ISBN 978-602-427-907-3; 2022; 216 hlm PDF), 2 Unit: Unit 1 Sistem Produksi Budi Daya Peternakan, Perikanan, Pertanian dengan Mempertimbangkan Ekologi dan Pemasaran (KP 1 sistem produksi dan ekologi, 8 JP; KP 2 proposal usaha dan pemasaran produk ramah lingkungan, 4 JP; KP 3 kegiatan produksi budi daya, 22 JP); Unit 2 Kegiatan Produksi Budi Daya berdasarkan Analisa Pemasaran dan Evaluasi Keberhasilan serta Kegagalan Budi Daya (KP 1 pemasaran produk budi daya, 22 JP; KP 2 evaluasi keberhasilan serta kegagalan budi daya, 8 JP).
- **Edisi buku: hanya ada satu edisi tiap kelas di SIBI** (edition 1, 2022; tidak ada Edisi Revisi). Ketiga berkas diunduh langsung dari host resmi SIBI (`static-sc.cloudapp.web.id`) dan diverifikasi sampulnya via pdftotext (judul + kelas + tahun 2022). **Catatan edisi penting:** ketiga Buku Panduan Guru disusun berdasarkan CP 008/H/KR/2022 (pendahulu 046/H/KR/2025) — struktur empat elemen dan isi materinya selaras dengan CP 046; bila ada perbedaan redaksi, **CP 046/H/KR/2025 yang dipakai** sebagai jangkar utama skill ini.
- **Buku vs contoh ATP Panduan — dipakai ATP untuk kelas, buku untuk urutan (lihat _tidak_pasti semester-map.json):** contoh ATP Fase F menempatkan pengemasan di Kelas XII, tetapi pengemasan komoditas (ikan hidup, kangkung, vacuum bag) juga dibahas di Buku Panduan Guru XI Unit 1 KP 3 — dipakai ATP (pengemasan sebagai materi usaha = XII) dengan catatan Unit XI sebagai pengantar komoditas. **"Harga pokok produksi dan Break Even Point" tidak punya Unit khusus di Buku XII** (0 kemunculan di BG XII; BEP justru muncul di BG X Unit II KP 4 dan Unit III KP 5) — TP dipakai dari Panduan Materi 6 Fase F dan CP. **"Layanan pelanggan" dan "kepuasan pelanggan" 0 kemunculan di ketiga BG** — TP dipakai dari CP Fase F butir 3–4 dan Panduan. **"Standar produk" 0 kemunculan harfiah di BG XI** — isi dari Panduan Materi 3 Fase F.

**Sub-materi bertanda 'Tidak ada Unit khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Panduan Guru — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Unit/Bab yang tidak ada.

### 1.6 Pemetaan sub-materi ke Unit Buku Panduan Guru

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Unit/KP Buku Panduan Guru Kelas X–XII yang membahasnya, agar guru langsung tahu unit dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Unit yang sebenarnya, dua kunci lain berisi penanda "Tidak ada Unit khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen. Nomor dan judul Unit mengikuti daftar isi buku (X: 3 Unit; XI: 2 Unit; XII: 2 Unit). Buku Panduan Guru memakai "Unit" dan "Kegiatan Pembelajaran (KP)", bukan "Bab" — rujukan di dokumen memakai istilah buku itu sendiri.

| Materi | Sub-materi | Kelas | Unit Buku Panduan Guru |
|---|---|---|---|
| MAT-01 Keragaman teknik budi daya | Keragaman teknik budi daya tanaman pangan | X | BG X Unit I — Budi Daya Tanaman Pangan dan Pemanfaatan Limbahnya |
| MAT-01 Keragaman teknik budi daya | Keragaman teknik budi daya ikan konsumsi air tawar | X | BG X Unit II — Budi Daya Ikan Konsumsi Air Tawar |
| MAT-01 Keragaman teknik budi daya | Keragaman teknik budi daya ternak | X | BG X Unit III — Pemanfaatan Limbah Budi Daya Ternak |
| MAT-01 Keragaman teknik budi daya | Pemilihan teknik budi daya sesuai potensi wilayah dan nilai ekonomis | X | BG X Unit I–III |
| MAT-02 Rencana kegiatan budi daya | Analisis kebutuhan pasar dan potensi sumber daya yang tersedia | X | BG X Unit I KP 2; Unit II KP 2 |
| MAT-02 Rencana kegiatan budi daya | Komponen rencana kegiatan budi daya | X | Tidak ada Unit khusus — dari Panduan Tabel 4 |
| MAT-02 Rencana kegiatan budi daya | Penyusunan rencana kegiatan budi daya dan analisis kelayakannya | X | BG X Unit III KP 3; KP 5 |
| MAT-03 Praktek budi daya | Praktik budi daya tanaman pangan | X | BG X Unit I KP 3 |
| MAT-03 Praktek budi daya | Praktik budi daya ikan konsumsi air tawar | X | BG X Unit II KP 3 |
| MAT-03 Praktek budi daya | Praktik budi daya ternak unggas dan pemanfaatan limbah | X | BG X Unit III KP 4 |
| MAT-03 Praktek budi daya | Pengemasan produk budi daya yang menarik | X | BG X Unit II KP 3; Unit I KP 3 |
| MAT-03 Praktek budi daya | Evaluasi dan refleksi proses serta produk budi daya bernilai ekonomis | X | BG X Unit III KP 6 |
| MAT-04 Peluang usaha | Potensi internal usaha budi daya | XI | BG XI Unit 1 KP 1 |
| MAT-04 Peluang usaha | Potensi eksternal usaha budi daya | XI | BG XI Unit 1 KP 1 |
| MAT-04 Peluang usaha | Analisis peluang usaha produk budi daya | XI | BG XI Unit 1 KP 1 |
| MAT-04 Peluang usaha | Peluang usaha budi daya sesuai wilayah tempat tinggal | XI | BG XI Unit 1 KP 1 |
| MAT-05 Proposal usaha | Pengertian, tujuan, dan komponen proposal usaha sederhana | XI | BG XI Unit 1 KP 2 |
| MAT-05 Proposal usaha | Analisis pasar dan kebutuhan konsumen dalam proposal usaha | XI | BG XI Unit 1 KP 2 |
| MAT-05 Proposal usaha | Aspek produksi, teknologi, dan ekosistem dalam proposal usaha | XI | BG XI Unit 1 KP 2 |
| MAT-05 Proposal usaha | Aspek keuangan, strategi pemasaran, dan penyusunan proposal usaha | XI | BG XI Unit 1 KP 2 |
| MAT-06 Strategi produksi dan standar produk | Strategi produksi budi daya | XI | BG XI Unit 1 KP 3 |
| MAT-06 Strategi produksi dan standar produk | Kriteria standar produk budi daya | XI | BG XI Unit 1 KP 3 |
| MAT-06 Strategi produksi dan standar produk | Penyusunan strategi produksi dan standar produk dalam tabel monitoring | XI | BG XI Unit 1 KP 3 |
| MAT-07 Kegiatan produksi dan pengendalian mutu | Persiapan dan pelaksanaan kegiatan produksi budi daya | XI | BG XI Unit 2 KP 1 |
| MAT-07 Kegiatan produksi dan pengendalian mutu | Panen dan pascapanen produk budi daya | XI | BG XI Unit 2 KP 1 |
| MAT-07 Kegiatan produksi dan pengendalian mutu | Pengendalian mutu produk budi daya | XI | BG XI Unit 2 KP 1 |
| MAT-08 Pengemasan produk budi daya | Fungsi dan jenis kemasan produk budi daya | XII | BG XII Unit 1 KP 3; Unit 2 KP 1 |
| MAT-08 Pengemasan produk budi daya | Kemasan kreatif, inovatif, dan ramah lingkungan | XII | BG XII Unit 2 KP 1 |
| MAT-08 Pengemasan produk budi daya | Pembuatan kemasan produk budi daya sesuai rencana proposal | XII | BG XII Unit 1 KP 3 |
| MAT-09 Pemasaran dan layanan pelanggan | Strategi pemasaran produk budi daya | XII | BG XII Unit 2 KP 1 |
| MAT-09 Pemasaran dan layanan pelanggan | Harga pokok produksi dan Break Even Point | XII | Tidak ada Unit khusus — dari Panduan Materi 6 Fase F |
| MAT-09 Pemasaran dan layanan pelanggan | Layanan pelanggan dan penanganan keluhan | XII | Tidak ada Unit khusus — dari CP Fase F butir 3 dan Panduan |
| MAT-09 Pemasaran dan layanan pelanggan | Penjualan, pencatatan hasil penjualan, dan evaluasi pemasaran | XII | BG XII Unit 2 KP 1 |
| MAT-10 Evaluasi dan refleksi | Evaluasi proses dan produk budi daya | XII | BG XII Unit 2 KP 2 |
| MAT-10 Evaluasi dan refleksi | Evaluasi kepuasan pelanggan | XII | Tidak ada Unit khusus — dari CP Fase F butir 4 dan Panduan |
| MAT-10 Evaluasi dan refleksi | Refleksi dan perbaikan berkelanjutan | XII | BG XII Unit 2 KP 2 |

Catatan:

- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Unit yang sebenarnya (kolom "Kelas" pada tabel di atas). Di Langkah 2 alur chat, tiap sub-materi ditulis dengan kelas dan Unit-nya, mis. "(Kelas X Unit I — Budi Daya Tanaman Pangan dan Pemanfaatan Limbahnya)".
- **MAT-08 terbelah dua semester** (Fungsi dan jenis kemasan + Pembuatan kemasan di Ganjil, Kemasan kreatif di Genap) — lihat `references/semester-map.json` `_tidak_pasti`.
- **Unit gabungan.** Buku X Unit III memuat perencanaan, praktik, rencana wirausaha, dan evaluasi ternak sekaligus; Buku XI Unit 1 KP 1 memuat seluruh analisis potensi internal dan eksternal; Buku XI Unit 1 KP 2 memuat seluruh komponen proposal usaha; Buku XII Unit 2 KP 1 memuat strategi pemasaran, pengemasan, dan penjualan sekaligus — karena itu beberapa sub-materi merujuk ke Unit/KP yang sama, dengan bagian yang berbeda.

## 1.7 KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR (Modul 3.1 & 3.2)

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM) Prakarya dan Kewirausahaan (Budi Daya).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Pilihlah prinsip ini ketika... |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu tentang cara kerja budi daya (curiosity). | **Aktivitas kelas menuntut:**<br>- Eksplorasi mandiri teknik budi daya, perumusan pertanyaan tentang pertumbuhan tanaman/ternak/ikan, atau penyusunan hipotesis (mis. pengaruh jenis pupuk terhadap pertumbuhan kangkung).<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi praktik budi daya.<br>- Mendengarkan penjelasan teman dengan asertif saat presentasi hasil pengamatan budi daya. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid (berkebun di pekarangan, harga sayur di pasar).<br>2. Menghubungkan konsep budi daya dengan isu nyata lokal, nasional, atau global (ketahanan pangan, limbah pertanian, kemandirian ekonomi keluarga).<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas (petani, pedagang, peternak setempat). | **Aktivitas kelas menuntut:**<br>- Praktik budi daya dengan bahan sekitar (budikdamber, mulsa, kompos dari limbah ternak) atau investigasi isu nyata (pengolahan limbah pertanian, fluktuasi harga hasil panen).<br>- Menjawab tantangan riil dunia usaha (misal: berperan sebagai wirausahawan budi daya — menyusun proposal usaha, menghitung HPP dan BEP untuk pasar lokal). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Aktivitas kelas menuntut:**<br>- Praktik langsung menanam, merawat, dan memanen tanaman/ternak/ikan (motorik/kinestetik).<br>- Permainan peran (simulasi layanan pelanggan dan penanganan keluhan, bazar sekolah).<br>- Pembuatan produk kreatif berkelompok (kemasan kreatif dari besek/bioplastik, poster/banner pemasaran, video promosi hasil panen, pameran hasil panen *Gallery Walk*).<br>- Kunjungan ke kebun/peternakan lokal dan diskusi interaktif dengan pelaku budi daya. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Prakarya Budi Daya |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena budi daya di sekitar (tanaman di pekarangan, harga sayur di pasar).<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan budi daya dari berbagai sumber (buku, petani, pedagang).<br>4. Murid mengorganisasikan informasi dasar budi daya secara mandiri. | - *"Amati kebun sekolah ini. Tanaman apa saja yang tumbuh subur di sini, dan menurut kalian mengapa?"*<br>- *"Mari kita identifikasi faktor-faktor apa saja yang memengaruhi pertumbuhan kangkung di budikdamber."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep budi daya ke dalam situasi nyata (lahan sempit, modal terbatas).<br>2. Melakukan praktik budi daya dan penyelidikan (pengamatan pertumbuhan, uji perlakuan pupuk/pakan/media tanam).<br>3. Berpikir kritis mengolah data budi daya (tabel pertumbuhan, data harga pasar, perhitungan HPP dan BEP) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk budi daya orisinal (kemasan kreatif, proposal usaha). | - *"Gunakan data harga pasar minggu ini untuk menghitung HPP dan titik impas usaha budikdamber kelompok kalian!"*<br>- *"Rancanglah kemasan kreatif dari bahan ramah lingkungan untuk hasil panen kelompok kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses produksi kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial (wirausaha jujur, ramah lingkungan, zero waste).<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat dan pelanggan. | - *"Berdasarkan masukan pelanggan di bazar tadi, perbaikilah desain kemasan dan strategi harga produk kalian!"*<br>- *"Tuliskan komitmen kalian untuk mengelola limbah budi daya di rumah secara berkelanjutan, lalu tempelkan di Papan Komitmen Kelas!"* |

---

### C. DECISION LOGIC MATRIX: PENENTUAN KOMBINASI UNTUK AI
AI harus mengikuti rumus pemetaan kombinasi ini berdasarkan sintaks pembelajaran (khususnya **Inquiry Learning** dan **Problem-Based Learning**):

```
┌──────────────────────────────────────────────┐
│                  SINTAKS 1                   │
│      Orientasi & Perumusan Masalah           │
└──────────────────────┬───────────────────────┘
                       ▼
         [ MEMAHAMI ] & [ BERKESADARAN ]
         - Memantik keingintahuan alami (mis. mengapa hasil panen tetangga lebih baik)
         - Menghubungkan isu autentik (harga sayur di pasar, limbah ternak di lingkungan)
         - Membangun fokus emosional awal

┌──────────────────────────────────────────────┐
│                  SINTAKS 2-4                 │
│  Penyelidikan / Praktik Budi Daya / Olah Data│
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Praktik menanam, merawat, dan memanen tanaman/ternak/ikan
         - Uji perlakuan kolaboratif (pupuk, pakan, media tanam)
         - Mencatat data pertumbuhan dan menghitung HPP/BEP
         - Menemukan pola budi daya (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi mutu produk budi daya dan kepuasan pelanggan
         - Analisis 5 Why atas kegagalan budi daya
         - Penilaian diri & Metakognisi
         - Menanamkan nilai etika wirausaha & komitmen berkelanjutan
```

---

## 2. MASTER PROMPT 1: GENERATE TP (TUJUAN PEMBELAJARAN)

Aturan merumuskan TP Prakarya (Budi Daya) (ikuti pola TP di `references/tp-cache.json`):

1. 3–5 TP per sub-materi, berjenjang (scaffolding). Jumlah TP mengikuti keluasan dan kedalaman sub-materi — 3 TP untuk sub-materi yang fokus tunggal, 4 TP bila ada dua aspek/kompetensi berbeda yang tidak tertampung 3 TP. Jangan menambah TP hanya demi variasi: tiap TP tambahan harus menutup celah kompetensi nyata dari CP.
   - **TP1 — Memahami:** menjelaskan / mengidentifikasi / membandingkan — murid memahami konsep dan mengenali objek budi dayanya.
   - **TP2 — Mengaplikasi:** menentukan / menyusun / melaksanakan / menghitung — murid memakai konsep pada praktik dan prosedur budi daya.
   - **TP3 — Menganalisis/Merefleksi:** menganalisis / mengevaluasi / merefleksikan — murid menilai, membandingkan, dan menafsirkan hasil.
   - **TP4 — Aspek tambahan + masalah kontekstual:** aspek kedua sub-materi dan TP penutup berupa penyelesaian masalah kontekstual (mis. solusi produk tidak terjual, alternatif bila strategi tidak sesuai target).
2. Format baku satu kalimat: `Murid [mampu] + kata kerja operasional + lingkup materi + melalui + keterampilan proses/konteks.` Panjang kisaran 14–25 kata. Semua TP diawali "Murid" dan **wajib mengandung kata "melalui"**.
3. Kata kerja operasional (KKO) utamakan C4–C6 (menganalisis, mengevaluasi, merancang, menyusun) dengan fondasi C2–C3 di TP1; kata kerja baku elemen (lihat §1.3) harus muncul sesuai elemennya.
4. Klausa "melalui ..." memakai proses budi daya, bukan proses sains murni: pengamatan lingkungan sekitar, pengamatan kegiatan budi daya, studi literatur, analisis contoh kasus, diskusi kelompok, telaah literatur, kerja kelompok, kerja proyek kelompok, praktik langsung, pengamatan dan pengukuran langsung, presentasi kelompok, refleksi atas praktik, wawancara dengan pelaku budi daya, wawancara dengan peternak setempat, survei harga dan kebutuhan konsumen, perhitungan biaya dan harga jual, simulasi skenario, analisis 5 Why.
5. TP tidak memisahkan aspek kognitif dan proses — keduanya menyatu dalam satu kalimat. TP harus sesuai CP elemennya dan kedalaman Buku Panduan Guru Kelas X–XII.
6. Jangan menulis TP generik tanpa rujukan materi (nama komoditas, nama teknik, nama komponen proposal, nama kriteria standar) bila CP menyebutkannya secara spesifik.
7. TP harus selaras dengan gradasi taksonomi Pengalaman Belajar (lihat §1.7):
   - TP 1: Berorientasi pada tahap "Memahami" (C2–C4) melalui investigasi dasar.
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4–C6) melalui pemecahan masalah budi daya nyata atau kreasi aksi kewirausahaan, dengan TP terakhir menekankan refleksi dan aksi nyata.

## 3. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

### 3.1 Komponen administrasi & identitas modul

Ikuti `references/layout-standard.md`: judul "RENCANA PEMBELAJARAN" saja (tanpa topik); tabel identitas 2 kolom TANPA warna (tanpa shading dan tanpa border terlihat) dengan 7 baris berurutan — Satuan Pendidikan: [nama sekolah — jawaban Langkah 0], Mata Pelajaran: Prakarya dan Kewirausahaan (Budi Daya), Kelas / Fase ("X / Fase E" atau "XI / Fase F" / "XII / Fase F"), Alokasi Waktu ("[n] Pertemuan ( [JP] JP @ 45 Menit )"), Topik, Sub-Materi Esensial, Rujukan Buku — kolom 1 label (bold), kolom 2 nilai; tanpa baris header; tabel identifikasi 3 kolom × 8 baris — baris 0 header Komponen | Sub-komponen | Uraian — (Dimensi Profil Lulusan; Desain Pembelajaran: Tujuan Pembelajaran, Praktik Pedagogis, Kemitraan Pembelajaran, Lingkungan Pembelajaran, Pemanfaatan Digital; Asesmen Pembelajaran: Detail Asesmen — Asesmen Awal, Formatif, Sumatif).

### 3.2 Struktur utama skenario aktivitas pembelajaran

- Tabel aktivitas per pertemuan memakai TEPAT 3 kolom: **Tahap | Durasi | Detail Kegiatan** (kolom Tahap di-merge vertikal per kelompok tahap). TIDAK ada kolom "Pengalaman Belajar".
- Label pengalaman belajar (MEMAHAMI / MENGAPLIKASI / MEREFLEKSI) + prinsip (BERKESADARAN / BERMAKNA / MENGGEMBIRAKAN) ditulis bold-italic inline di awal tiap blok kegiatan, tepat di bawah baris sintaks model.
- Setiap blok kegiatan: bullet Guru dan Murid yang detail, sertakan contoh dialog instruksi guru, akhiri dengan tag dimensi italic. Bullet memakai list Word asli dengan hanging indent — lihat layout-standard.md.
- Pemetaan pengalaman belajar dan prinsip mengikuti Kerangka Teoritis di §1.7 — **Logika wajib:** Pendahuluan / Orientasi → MEMAHAMI + BERKESADARAN; Penyelidikan / Eksperimen / Praktik budi daya / Olah data → MENGAPLIKASI + BERMAKNA & MENGGEMBIRAKAN; Penutup / Evaluasi / Refleksi → MEREFLEKSI + BERKESADARAN.
- Sintaks model yang tidak muat satu pertemuan ditulis eksplisit bersambung ke pertemuan berikutnya; bila sintaks belum tuntas, lanjutkan model yang sama. JANGAN buat bagian/tabel analisa tersendiri sebelum skenario. **Catatan khusus Prakarya:** kegiatan produksi budi daya (penanaman, pemeliharaan, panen) berlangsung berminggu-minggu di luar jam pertemuan — skenario tiap pertemuan memakai kegiatan observasi, pencatatan monitoring, dan diskusi atas perkembangan objek budi daya, bukan menunggu panen selesai dalam satu pertemuan; jadwal pemeliharaan dan panen ditulis eksplisit sebagai kegiatan berkelanjutan antarpertemuan.
- Contoh konteks Prakarya Budi Daya SMA untuk kegiatan: eksplorasi teknik budi daya tanaman/ternak/ikan di lingkungan sekitar, survei pasar dan wawancara pedagang/peternak, penyusunan proposal usaha dan Business Model Canvas, praktik budikdamber dan pemanfaatan limbah ternak, penyusunan tabel monitoring strategi produksi, pembuatan kemasan kreatif dan ramah lingkungan (besek, bioplastik, QR Code), perhitungan HPP dan Break Even Point, simulasi layanan pelanggan dan penanganan keluhan, analisis 5 Why atas kegagalan budi daya.

### 3.3 Lampiran instrumen evaluasi / asesmen utuh

- **Asesmen Awal:** pertanyaan pemantik (mis. pengalaman murid membudidayakan tanaman/hewan di rumah, tebakan harga produk budi daya di pasar, pengamatan kemasan produk).
- **Asesmen Formatif:** LKPD (analisis potensi internal/eksternal, komponen proposal, perhitungan HPP dan BEP, analisis 5 Why), rubrik observasi (diskusi, praktik budi daya, presentasi), rubrik produk kreatif (kemasan, poster/banner pemasaran, proposal usaha), jurnal refleksi mandiri.
- **Asesmen Sumatif (segmen penutup pertemuan terakhir, 30–40 menit):** minimal 3 soal Pilihan Ganda Kontekstual (HOTS) berbasis studi kasus usaha budi daya/data biaya dan harga + kunci + pembahasan, ATAU minimal 2 esai studi kasus + rubrik SOLO 0–4, sesuai pilihan user di langkah 7. Proyek (proposal usaha lengkap, laporan kegiatan produksi dan pemasaran) dapat menjadi bentuk sumatif bila dipilih sebagai produk.
- Asumsi yang selalu dicantumkan: ketuntasan 75 dan komposisi nilai 40% produk + 60% tes HOTS (dapat disesuaikan).
- **Pola asesmen terintegrasi:** formatif di penutup tiap pertemuan; sumatif sebagai segmen penutup pertemuan terakhir, BUKAN pertemuan tersendiri. Aturan kata terlarang: lihat `SKILL.md` bagian Operating Rules — kata itu tidak ditulis di file skill ini dengan sengaja.

## 4. LOGIC SUGGESTION SYSTEM (generik)

- Rekomendasi model per TP berdasarkan kata kerja (lihat `SKILL.md` langkah 5): menganalisis/menyelidiki → Inquiry; memecahkan masalah nyata → PBL; menghasilkan produk/karya → PjBL; menemukan konsep/rumus → Discovery; kerja kelompok/berbagi peran → Cooperative.
- Saran profil per model: Inquiry → Penalaran Kritis + Kolaborasi; PBL → Penalaran Kritis + Komunikasi + Kewargaan; PjBL → Kreativitas + Kolaborasi + Kemandirian; Cooperative → Kolaborasi + Komunikasi.
- Saran profil/asesmen per materi tersimpan di `references/tp-cache.json` (field `suggested_profil`, `suggested_asesmen_formatif`, `suggested_asesmen_sumatif`); dimensi Penalaran Kritis dominan pada MAT-01, MAT-02, MAT-04, MAT-05, dan MAT-10; Kreativitas dan Kemandirian dominan pada materi produksi dan pengemasan (MAT-03, MAT-07, MAT-08).
- Dropdown dinamis: pilih materi → tampilkan sub-materi → otomatis tampilkan TP dari cache (3–4 TP sesuai sub-materi; jangan generate ulang).
