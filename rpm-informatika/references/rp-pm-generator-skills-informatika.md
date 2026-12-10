# RP PM GENERATOR — INFORMATIKA SMA (FASE E/F)

Panduan database dan logika pembuatan RP PM Informatika SMA Fase E (Kelas X) dan Fase F (Kelas XI–XII). Pola mengikuti skill RPM yang sudah ada; isi mengikuti CP Informatika Fase E/F (BSKAP 046/H/KR/2025 — diverifikasi langsung terhadap teks resmi, 10 Des 2026) dan Bab Buku Siswa Informatika Kelas X–XII.

Sumber data: `references/tp-cache.json` adalah SATU-SATUNYA sumber kebenaran database (materi, sub-materi, cp_target, TP, saran profil, saran asesmen). File ini TIDAK menduplikasi database — hanya berisi aturan pembuatan TP dan RP PM. **Pilihan penyimpanan saran (mengikuti pola skill Matematika SMP):** `suggested_profil`, `suggested_asesmen_formatif`, dan `suggested_asesmen_sumatif` tersimpan di `references/tp-cache.json` per materi — BUKAN di file prompt ini. File ini hanya menjelaskan cara memakainya (§5).

## 1. DATABASE FASE E/F INFORMATIKA & INTEGRASI CP

### 1.1 Tiga belas materi (Pemetaan Materi Esensial Panduan)

CP Informatika Fase E dan Fase F (BSKAP 046/H/KR/2025, diverifikasi langsung terhadap teks resmi 10 Des 2026) terdiri dari 4 elemen — Berpikir Komputasional; Literasi Digital; Analisis Data; Algoritma dan Pemrograman. **CP Fase E hanya memuat 2 elemen** (2.1 Berpikir Komputasional dan 2.2 Literasi Digital); elemen Analisis Data dan Algoritma dan Pemrograman baru muncul eksplisit pada Fase F (3.3 dan 3.4). Karena itu materi Fase E (INF-01 s.d. INF-05) diturunkan dari butir 2.1–2.2 plus elaborasi Pemetaan Panduan (Pengolahan Data dan Aspek Hukum dan Profesi adalah kelompok materi esensial Panduan Fase E), sedangkan materi Fase F (INF-06 s.d. INF-13) diturunkan dari butir 3.1–3.4 dan Pemetaan Panduan Fase F. Penomoran INF-01 s.d. INF-13 di bawah ini hanya penomoran database, bukan keharusan urutan mengajar.

| Kode | Materi | CP Fase E + Fase F (ringkas, dari 046/H/KR/2025) |
|---|---|---|
| INF-01 | Pemodelan dan Simulasi | Fase E 2.1: memahami model dan menyimulasikan dinamika Input-Process-Output dalam sebuah komputer Von Neumann, serta memahami peran sistem operasi. (Panduan: Materi 1 Fase E.) |
| INF-02 | Konsep dan Implementasi Struktur Data Dasar | Fase E 2.1: memahami konsep struktur data dan algoritma standar; menerapkan algoritma dan struktur data standar untuk menghasilkan berbagai solusi; menuliskan solusi rancangan program sederhana dalam format pseudocode yang dekat dengan bahasa komputer. (Panduan: Materi 2 Fase E.) |
| INF-03 | Komunikasi, Kolaborasi dan Keamanan Digital | Fase E 2.2: memahami penggunaan mesin pencari dengan variabel yang lebih banyak; mengetahui ekosistem periksa fakta; menggunakan cara membaca lateral; memahami pemanfaatan perangkat teknologi yang lebih beragam untuk pengolah dokumen, lembar kerja, dan presentasi; memahami konsep dan penerapan serta konfigurasi keamanan dasar untuk konektivitas jaringan; memahami pemanfaatan media digital untuk produksi dan diseminasi konten, partisipasi dan kolaborasi; menerapkan pengelolaan kata sandi dengan manajer kata sandi, autentikasi dua langkah secara sederhana, serta konfigurasi privasi dan keamanan pada akun platform digital. (Panduan: Materi 3 Fase E.) |
| INF-04 | Pengolahan Data | Fase E 2.1: menerapkan proses komputasi yang dilakukan manusia secara mandiri atau berkelompok untuk mendapatkan data yang berkualitas. (Panduan: Materi 4 Fase E — validasi, verifikasi, data cleansing.) |
| INF-05 | Aspek Hukum dan Profesi | Fase E 2.2: menghargai hak atas kekayaan intelektual, mengenal profesi bidang Informatika, memahami penerapan digitalisasi budaya Indonesia, menyaring konten negatif di dunia digital. (Panduan: Materi 5 Fase E.) |
| INF-06 | Proses Rekayasa | Fase F 3.1: memahami alur proses pengembangan program atau produk teknologi digital. (Panduan: Materi 1 Fase F.) |
| INF-07 | Strategi Algoritmik | Fase F 3.1: menganalisis persoalan yang bisa menghasilkan lebih dari satu solusi dengan beberapa strategi algoritmik, memberikan justifikasi efisiensi, kelebihan, dan keterbatasan setiap alternatif solusi; memilih dan menerapkan solusi terbaik, paling efisien, dan optimal. (Panduan: Materi 2 Fase F — Level 1.) |
| INF-08 | Struktur Data dan Pemrograman Lanjut | Fase F 3.1: merancang struktur data yang lebih kompleks dan abstrak. Fase F 3.4: memahami konsep strategi algoritmik; mengembangkan program komputer terstruktur berdasarkan strategi algoritmik yang tepat; mengembangkan, melakukan pemeliharaan, dan penyempurnaan algoritma standar ke dalam kode sumber program dengan memperhatikan kualitasnya; merancang dan mengimplementasikan program yang menggunakan struktur data kompleks dan tepat menggunakan library atau perangkat yang tersedia. (Panduan: Materi 2 Fase F — Level 2.) |
| INF-09 | Sistem dan Keamanan Jaringan Komputer | Fase F 3.1: mengenali berbagai model jaringan komputer serta mampu melakukan pengiriman data antar perangkat dalam jaringan komputer dan troubleshooting permasalahan jaringan komputer. Fase F 3.2: memahami konsep dan penerapan serta konfigurasi keamanan lanjut untuk konektivitas jaringan data lokal dan internet baik kabel maupun nirkabel; merancang kebutuhan sistem komputer sesuai kebutuhan pengguna. (Panduan: Materi 3 Fase F.) |
| INF-10 | Keamanan Siber dan Tata Kelola Data | Fase F 3.2: memahami konsep dan penerapan serta konfigurasi keamanan lanjut untuk konektivitas jaringan data lokal dan internet (pendalaman: keamanan siber, tata kelola data, komputasi awan — Panduan Materi 3 Fase F). |
| INF-11 | Literasi Informasi Lanjut | Fase F 3.2: memahami penggunaan mesin pencari untuk melakukan riset; mengevaluasi kebenaran konten menggunakan verifikasi teks, gambar, dan video; menggunakan cara membaca lateral untuk mengevaluasi informasi digital yang kompleks; mengkreasi konten digital dengan peralatan dan metode yang bervariasi. (Panduan: Materi 3 Fase F.) |
| INF-12 | Keamanan, Hukum, dan Demokrasi Digital | Fase F 3.2: memahami hukum dan perundang-undangan terkait isu digital di Indonesia; memahami pemanfaatan teknologi digital dalam demokrasi; menerapkan pengelolaan kata sandi dengan manajer kata sandi dan autentikasi dua langkah dengan beragam moda; memahami pemanfaatan platform loka pasar, perbankan digital, dompet digital beserta aspek keamanannya. (Panduan: Materi 3 Fase F.) |
| INF-13 | Pengolahan Data Bervolume Besar | Fase F 3.3: memanfaatkan sumber data yang terbuka, terpercaya, dan legal untuk mengolah data untuk pengambilan keputusan dan prediksi secara efektif, efisien, dan optimal tanpa atau dengan komputer. (Panduan: Materi 4 Fase F.) |

Tiap materi berisi sub-materi esensial dari CP + Pemetaan Panduan + Bab Buku Siswa — total 55 sub-materi (Fase E 18, Fase F 37), masing-masing 3–4 TP sesuai keluasan dan kedalaman sub-materi — total 171 TP. Urutan sub-materi di dalam cache adalah alfabetis (seperti skill Matematika SMP); urutan pembelajaran mengikuti urutan Bab buku di §1.2.

Keputusan pemetaan yang perlu diketahui:

- **Fase E hanya punya 2 elemen CP, tetapi Panduan menguraikan 5 kelompok materi esensial.** Pemetaan Panduan Fase E mengelompokkan materi menjadi Materi 1 Pemodelan dan Simulasi, Materi 2 Konsep dan Implementasi Struktur Data Dasar, Materi 3 Komunikasi, Kolaborasi dan Keamanan Digital, Materi 4 Pengolahan Data, Materi 5 Aspek Hukum dan Profesi — kelimanya dipakai sebagai INF-01 s.d. INF-05. "Algoritma dan Pemrograman Dasar" (pseudocode, algoritma, program dalam bahasa komputer) yang disebut dalam daftar ringkas Panduan termasuk dalam elaborasi Materi 2, sehingga tidak dijadikan materi terpisah.
- **Fase F: 4 kelompok materi esensial Panduan dipecah menjadi 8 materi skill.** Elaborasi Panduan Fase F hanya menguraikan Materi 1 Proses Rekayasa, Materi 2 Strategi Algoritmik Dasar, Materi 3 Konsep Sistem dan Keamanan Jaringan Komputer, dan Materi 4 Pengolahan Data Bervolume Besar — tetapi Materi 3 memuat sangat banyak baris tabel (jaringan, keamanan lanjut, riset KA, verifikasi konten, hukum, demokrasi, kata sandi, lokapasar/perbankan/dompet digital) sehingga dipecah menjadi INF-09 (jaringan), INF-10 (keamanan siber dan tata kelola data, Kelas XII), INF-11 (literasi informasi lanjut), dan INF-12 (keamanan, hukum, dan demokrasi digital). Materi 2 dipecah menjadi INF-07 (strategi algoritmik) dan INF-08 (struktur data dan pemrograman lanjut, termasuk App Inventor dan Arduino). Pemecahan ini mengikuti baris-baris tabel Pemetaan, bukan mengarang materi baru.
- **Jumlah TP mengikuti keluasan sub-materi:** 3 TP untuk sub-materi fokus tunggal; 4 TP bila ada dua aspek/kompetensi berbeda (mis. model Von Neumann + simulasi IPO; pencarian + perbandingan efisiensi; HAKI + profesi). Tidak ada sub-materi 5 TP pada skill ini.

### 1.2 Alur pembelajaran per kelas (urutan Bab Buku Siswa — bukan ATP mengikat)

Panduan Mata Pelajaran Informatika Fase D–F (BSKAP 2025, Revisi 3, 12 Sep 2025, 146 hlm) **sudah terverifikasi** — Pemetaan Materi Esensial (hlm. 15–71) dan contoh ATP Fase E (hlm. 87–89) serta Fase F (hlm. 90–92) dibaca langsung dari teks lengkap. Pengelompokan materi skill ini selaras dengan Pemetaan: Fase E memakai 5 kelompok materi esensial Panduan; Fase F memakai 4 kelompok yang dipecah menjadi 8 materi skill (lihat §1.1). Alur di bawah ini disusun dari urutan Bab Buku Siswa; bila contoh ATP Panduan dan buku berbeda kelas (lihat _tidak_pasti di `references/semester-map.json`), dipakai buku.

- **Kelas X (Fase E, 4 bab):** Bab 1 Data, Informasi, dan Validasinya → Bab 2 Algoritma dan Struktur Data → Bab 3 Teknologi dan Budaya Digital → Bab 4 Keamanan dan Manajemen Informasi. Semester 1: Bab 1–2; Semester 2: Bab 3–4.
- **Kelas XI (Fase F, 5 bab):** Bab 1 Informasi Digital → Bab 2 Analisis Data → Bab 3 Strategi Algoritmik, Desain Struktur Data, dan Analisis Solusi → Bab 4 Pengembangan Kemampuan Berpikir Komputasional dan Implementasi Algoritma → Bab 5 Merancang Jaringan Komputer dan Konfigurasi Keamanannya. Semester 1: Bab 1–2; Semester 2: Bab 3–5.
- **Kelas XII (Fase F, 6 bab):** Bab 1 Informatika Sekarang dan Masa Depan → Bab 2 Sistem Komputer → Bab 3 Berpikir Komputasional dan Algoritma Pemrograman → Bab 4 Jaringan Komputer dan Internet → Bab 5 Dampak Sosial Informatika → Bab 6 Praktik Lintas Bidang. Semester 1: Bab 1–3; Semester 2: Bab 4–6.

### 1.3 Jenjang kata kerja operasional

Tidak ada tabel taksonomi tersendiri di CP Informatika; jenjang di bawah ini dirumuskan dari kata kerja CP per elemen dan jenjang Bloom:

- C2 Memahami: menjelaskan, mengidentifikasi, membedakan, menyatakan, mengenali.
- C3 Mengaplikasi: menerapkan, menggunakan, membuat, menuliskan, mengoleksi, mengimplementasikan, melakukan konfigurasi.
- C4 Menganalisis: menganalisis, membandingkan, mengevaluasi (awal), memodelkan, merancang, mendiagnosis, memverifikasi.
- C5 Mengevaluasi: mengevaluasi, menilai kevalidan, memberikan justifikasi, memilih solusi terbaik.
- C6 Mencipta: merancang, mengembangkan, mengkreasi, menyempurnakan, membangun aplikasi/produk.

Kata kerja baku per elemen sudah ada di CP: Berpikir Komputasional — memahami, menerapkan, menganalisis, memilih, merancang, mengenali; Literasi Digital — memahami, mengetahui, menggunakan, mengevaluasi, mengkreasi, menerapkan; Analisis Data — memanfaatkan, mengolah; Algoritma dan Pemrograman — memahami, mengembangkan, merancang, mengimplementasikan.

### 1.4 Konsep dan rumus kunci per materi (untuk ketepatan isi dokumen)

- Pemodelan dan Simulasi: arsitektur Von Neumann (unit input, CPU — ALU dan CU — memori, unit output); dinamika Input-Proses-Output; model lapisan bawang sistem operasi; fungsi sistem operasi (pengelolaan memori, pengelolaan proses/multitasking round robin, pengelolaan antarmuka dengan kernel hardware, pengaturan interaksi pengguna CLI/GUI, penyediaan utilitas file); jenis sistem operasi (desktop, mobile, embedded, server).
- Konsep dan Implementasi Struktur Data Dasar: struktur data list/array, tumpukan (stack), antrian (queue); algoritma pencarian sekuensial dan biner; algoritma pengurutan bubble sort, insertion sort (dan selection sort sebagai perbandingan); pseudocode, algoritma, dan program dalam bahasa komputer (tingkat rendah/menengah/tinggi; editor, compiler/interpreter, IDE).
- Komunikasi, Kolaborasi dan Keamanan Digital: cara kerja mesin pencari; ekosistem periksa fakta; membaca lateral dan membaca bermakna; perangkat lunak perkantoran (pengolah dokumen, lembar kerja, presentasi); produksi dan diseminasi konten digital; keamanan jaringan dasar (kabel dan nirkabel); pengelolaan kata sandi dengan manajer kata sandi; autentikasi dua langkah; konfigurasi privasi dan keamanan akun.
- Pengolahan Data: koleksi data (kuesioner, wawancara, web scraping, data terbuka); validasi (format, logika isi) dan verifikasi (cek fakta); data berkualitas dan GIGO (Garbage In, Garbage Out); data cleansing (menyaring, mengurutkan, memperbaiki anomali); penyajian data (tabel, diagram, infografis).
- Aspek Hukum dan Profesi: hak atas kekayaan intelektual (HAKI); Undang-Undang Nomor 28 Tahun 2014 tentang Hak Cipta; lisensi Creative Commons; profesi bidang Informatika dan sertifikasi; digitalisasi budaya Indonesia; menyaring konten negatif.
- Proses Rekayasa: alur proses pengembangan program/produk teknologi digital (perencanaan, analisis dan desain, pengembangan/koding, pengujian/debugging, peluncuran/deployment, penyempurnaan/refinement); siklus kehidupan produk.
- Strategi Algoritmik: strategi greedy, knapsack, pemrograman dinamis (dynamic programming), rekursi (dan bentuk iteratifnya); trade-off kecepatan proses vs pemakaian memori; justifikasi efisiensi, kelebihan, dan keterbatasan.
- Struktur Data dan Pemrograman Lanjut: struktur data kompleks (larik/array, karakter, string); program terstruktur dan modular; kualitas program (keterbacaan, efisiensi, kemudahan pemeliharaan); library/modul (termasuk modul AI); App Inventor (aplikasi mobile dan aplikasi kecerdasan buatan); Arduino dan bahasa C (single board computer/controller, pin digital/analog I/O, percabangan, perulangan, array, library); perangkat IoT dan robot fisik.
- Sistem dan Keamanan Jaringan Komputer: model jaringan komputer; topologi star, ring, tree, mesh; model OSI dan protokol TCP/IP; media transmisi data dan paket data; instalasi dan konfigurasi jaringan (kabel UTP, DHCP); troubleshooting; faktor dan konfigurasi keamanan jaringan; merancang kebutuhan sistem komputer.
- Keamanan Siber dan Tata Kelola Data: jenis dan metode ancaman siber; cara kerja keamanan siber; pencegahan cyber crime; tata kelola data (penguatan database, keamanan database, tata kelola akses); komputasi awan (cloud computing) dan jenis layanannya.
- Literasi Informasi Lanjut: riset dengan mesin pencari termasuk kecerdasan artifisial; verifikasi kebenaran konten teks, gambar, dan video; membaca lateral dan triangulasi sumber; mengkreasi konten digital dengan peralatan dan metode yang bervariasi.
- Keamanan, Hukum, dan Demokrasi Digital: UU ITE (termasuk Pasal 27, 28, 29) dan UU PDP; teknologi digital dalam demokrasi; pengelolaan kata sandi dengan manajer kata sandi; autentikasi dua langkah dengan beragam moda; platform loka pasar, perbankan digital, dan dompet digital beserta aspek keamanannya.
- Pengolahan Data Bervolume Besar: sumber data terbuka, terpercaya, dan legal; pengolahan data bervolume besar dengan aplikasi lembar kerja atau program (format JSON/CSV, modul Python); pengambilan keputusan dan prediksi; visualisasi data dan dashboard; big data dan kecerdasan artifisial.

### 1.5 Catatan keselarasan dengan Buku Siswa (verifikasi 10 Des 2026)

- **Kelas X — Informatika untuk SMA/MA/SMK/MAK Kelas X (Edisi Revisi), 2023** (ISBN 978-623-118-492-4 no. jil. lengkap; 978-623-118-493-1 jil. 1 PDF; 272 hlm PDF), 4 bab: Bab 1 Data, Informasi, dan Validasinya; Bab 2 Algoritma dan Struktur Data; Bab 3 Teknologi dan Budaya Digital; Bab 4 Keamanan dan Manajemen Informasi.
- **Kelas XI — Informatika untuk SMA/MA Kelas XI (Edisi Revisi), 2024** (ISBN 978-623-118-492-4 no. jil. lengkap; 312 hlm PDF), 5 bab: Bab 1 Informasi Digital; Bab 2 Analisis Data; Bab 3 Strategi Algoritmik, Desain Struktur Data, dan Analisis Solusi; Bab 4 Pengembangan Kemampuan Berpikir Komputasional dan Implementasi Algoritma; Bab 5 Merancang Jaringan Komputer dan Konfigurasi Keamanannya.
- **Kelas XII — Informatika untuk SMA/MA Kelas XII, Cetakan pertama 2022** (Budi Permana, R. Kurweni Ukar, Dela Chaerani, Solehkun Kodir; ISBN 978-602-244-505-0 no. jil. lengkap; 978-602-427-948-6 jil. 3; xxvii + 220 hlm; PDF hasil pindaian tanpa lapisan teks — Daftar Isi dan halaman depan diverifikasi lewat OCR), 6 bab: Bab 1 Informatika Sekarang dan Masa Depan; Bab 2 Sistem Komputer; Bab 3 Berpikir Komputasional dan Algoritma Pemrograman; Bab 4 Jaringan Komputer dan Internet; Bab 5 Dampak Sosial Informatika; Bab 6 Praktik Lintas Bidang.
- **Buku XII memakai CP lama (033/H/KR/2022), bukan CP 046/2025.** Kata Pengantar Buku XII merujuk Keputusan Mendikbudristek 56/M/2022 dan CP 033/H/KR/2022; strukturnya mengikuti 5 pilar lama (Sistem Komputer, Jaringan Komputer dan Internet, Analisis Data, Algoritma dan Pemrograman, Dampak Sosial Informatika, Praktik Lintas Bidang). Karena itu pemetaan Bab XII ke CP 046 dilakukan secara tematik, bukan satu-satu: Bab 1 dipakai untuk komputasi awan serta big data dan kecerdasan artifisial (INF-10, INF-13); Bab 2–3 dipakai untuk pemrograman perangkat IoT dengan Arduino (INF-08 — CP 046 menuntut library/perangkat IoT dan robot tanpa menyebut bahasa; buku memakai bahasa C Arduino, guru dapat mengganti bahasa sesuai perangkat sekolah); Bab 4 dipakai untuk keamanan siber dan tata kelola data (INF-10 — pendalaman dari Bab 5 Buku XI); Bab 5 dipakai untuk dampak sosial informatika dan UU ITE (INF-12); Bab 6 dipakai sebagai wadah proyek peluncuran dan penyempurnaan produk (INF-06).
- **Buku XII Bab 4 mengulang sebagian materi jaringan Buku XI Bab 5** (topologi, OSI, TCP/IP). Skill ini memakainya sebagai pendalaman: XI mengajarkan model, transmisi, instalasi, troubleshooting, dan keamanan jaringan; XII mengajarkan ancaman siber, tata kelola data, dan keamanan database. TP kedua bab dibedakan kedalamannya (lihat _tidak_pasti semester-map.json).
- **Buku Panduan Guru (BG) dipakai sebagai rujukan silang, bukan sumber Bab:** BG X (Edisi Revisi 2023, 320 hlm), BG XI (Edisi Revisi 2024, 298 hlm), BG XII (Cetakan pertama 2022, 320 hlm) — ketiganya dari SIBI (static-sc). Struktur Bab BG XII sama dengan BS XII dan dipakai untuk memverifikasi isi Bab XII yang PDF-nya hasil pindaian.
- **Contoh ATP Panduan vs buku — dipakai buku (lihat _tidak_pasti semester-map.json):** contoh ATP Fase E Panduan (hlm. 87–89) menguraikan 20 TP (BK 1.1–1.7, LD 2.1–2.13) dan contoh ATP Fase F (hlm. 90–92) menguraikan 21 TP (BK 1.1–1.5, LD 2.1–2.10, AD 3.1, AP 4.1–4.5) — seluruhnya dipakai sebagai dasar TP skill ini, dipecah dan diperkaya klausa "melalui" per sub-materi. Bila ATP dan buku berbeda kelas, dipakai buku.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada. Sub-materi tanpa bab khusus pada skill ini (7 sub-materi): INF-08 "Kualitas, pemeliharaan, dan penyempurnaan program"; INF-09 "Merancang kebutuhan sistem komputer"; INF-11 "Mengkreasi konten digital dengan peralatan dan metode yang bervariasi"; INF-12 "Teknologi digital dalam demokrasi", "Pengelolaan kata sandi dan autentikasi dua langkah beragam moda", "Platform lokapasar, perbankan digital, dan dompet digital"; serta sebagian INF-05 "Digitalisasi budaya Indonesia dan menyaring konten negatif" (bagian "menyaring konten negatif" tidak punya sub-bab khusus — digitalisasi budaya ada di Buku X Bab 3).

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa Informatika Kelas X–XII yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, dua kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6" (kecuali 7 sub-materi tanpa bab khusus di atas, yang ketiganya berisi penanda itu). Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen. Nomor dan judul Bab mengikuti daftar isi buku (X: 4 bab; XI: 5 bab; XII: 6 bab).

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| INF-01 Pemodelan dan Simulasi | Model komputer Von Neumann dan dinamika Input-Proses-Output | X | Buku X Bab 3 — Teknologi dan Budaya Digital |
| INF-01 Pemodelan dan Simulasi | Sistem operasi: fungsi dan peran | X | Buku X Bab 3 — Teknologi dan Budaya Digital |
| INF-01 Pemodelan dan Simulasi | Simulasi alur Input-Proses-Output dan tugas sistem operasi | X | Buku X Bab 3 — Teknologi dan Budaya Digital |
| INF-02 Konsep dan Implementasi Struktur Data Dasar | Konsep struktur data: list, tumpukan, dan antrian | X | Buku X Bab 2 — Algoritma dan Struktur Data |
| INF-02 Konsep dan Implementasi Struktur Data Dasar | Algoritma pencarian: sekuensial dan biner | X | Buku X Bab 2 — Algoritma dan Struktur Data |
| INF-02 Konsep dan Implementasi Struktur Data Dasar | Algoritma pengurutan: bubble sort dan insertion sort | X | Buku X Bab 2 — Algoritma dan Struktur Data |
| INF-02 Konsep dan Implementasi Struktur Data Dasar | Merancang program sederhana dengan pseudocode | X | Buku X Bab 2 — Algoritma dan Struktur Data |
| INF-03 Komunikasi, Kolaborasi dan Keamanan Digital | Literasi informasi: mesin pencari dan ekosistem periksa fakta | X | Buku X Bab 1 — Data, Informasi, dan Validasinya |
| INF-03 Komunikasi, Kolaborasi dan Keamanan Digital | Membaca lateral untuk mengevaluasi informasi digital | X | Buku X Bab 1 — Data, Informasi, dan Validasinya |
| INF-03 Komunikasi, Kolaborasi dan Keamanan Digital | Perangkat teknologi digital untuk pengolah dokumen, lembar kerja, dan presentasi | X | Buku X Bab 3 — Teknologi dan Budaya Digital |
| INF-03 Komunikasi, Kolaborasi dan Keamanan Digital | Produksi dan diseminasi konten digital | X | Buku X Bab 3 — Teknologi dan Budaya Digital |
| INF-03 Komunikasi, Kolaborasi dan Keamanan Digital | Keamanan jaringan dasar dan konfigurasi privasi akun | X | Buku X Bab 4 — Keamanan dan Manajemen Informasi |
| INF-04 Pengolahan Data | Koleksi data dari berbagai sumber | X | Buku X Bab 1 — Data, Informasi, dan Validasinya |
| INF-04 Pengolahan Data | Validasi dan verifikasi data | X | Buku X Bab 1 — Data, Informasi, dan Validasinya |
| INF-04 Pengolahan Data | Pembersihan data dan penyajian data berkualitas | X | Buku X Bab 1 — Data, Informasi, dan Validasinya |
| INF-05 Aspek Hukum dan Profesi | Hak atas kekayaan intelektual | X | Buku X Bab 3 — Teknologi dan Budaya Digital |
| INF-05 Aspek Hukum dan Profesi | Profesi bidang Informatika dan sertifikasi | X | Buku X Bab 3 — Teknologi dan Budaya Digital |
| INF-05 Aspek Hukum dan Profesi | Digitalisasi budaya Indonesia dan menyaring konten negatif | X | Buku X Bab 3 — Teknologi dan Budaya Digital |
| INF-06 Proses Rekayasa | Alur proses pengembangan program dan produk teknologi digital | XI | Buku XI Bab 3 — Strategi Algoritmik, Desain Struktur Data, dan Analisis Solusi |
| INF-06 Proses Rekayasa | Perencanaan dan desain solusi | XI | Buku XI Bab 3 — Strategi Algoritmik, Desain Struktur Data, dan Analisis Solusi |
| INF-06 Proses Rekayasa | Pengembangan, pengujian, dan debugging program | XI | Buku XI Bab 3 — Strategi Algoritmik, Desain Struktur Data, dan Analisis Solusi |
| INF-06 Proses Rekayasa | Peluncuran dan penyempurnaan produk digital | XII | Buku XII Bab 6 — Praktik Lintas Bidang |
| INF-07 Strategi Algoritmik | Strategi algoritmik: rekursi | XI | Buku XI Bab 3 — Strategi Algoritmik, Desain Struktur Data, dan Analisis Solusi |
| INF-07 Strategi Algoritmik | Strategi algoritmik: greedy | XI | Buku XI Bab 3 — Strategi Algoritmik, Desain Struktur Data, dan Analisis Solusi |
| INF-07 Strategi Algoritmik | Strategi algoritmik: pemrograman dinamis dan knapsack | XI | Buku XI Bab 3 — Strategi Algoritmik, Desain Struktur Data, dan Analisis Solusi |
| INF-07 Strategi Algoritmik | Membandingkan dan memilih strategi algoritmik yang optimal | XI | Buku XI Bab 3 — Strategi Algoritmik, Desain Struktur Data, dan Analisis Solusi |
| INF-07 Strategi Algoritmik | Menerapkan strategi algoritmik pada masalah nyata | XI | Buku XI Bab 4 — Pengembangan Kemampuan Berpikir Komputasional dan Implementasi Algoritma |
| INF-08 Struktur Data dan Pemrograman Lanjut | Desain struktur data kompleks: larik, karakter, dan string | XI | Buku XI Bab 3 — Strategi Algoritmik, Desain Struktur Data, dan Analisis Solusi |
| INF-08 Struktur Data dan Pemrograman Lanjut | Program terstruktur dan modular | XI | Buku XI Bab 4 — Pengembangan Kemampuan Berpikir Komputasional dan Implementasi Algoritma |
| INF-08 Struktur Data dan Pemrograman Lanjut | Kualitas, pemeliharaan, dan penyempurnaan program | — | Tidak ada bab khusus — lihat §1.5 |
| INF-08 Struktur Data dan Pemrograman Lanjut | Pengembangan aplikasi mobile dengan App Inventor | XI | Buku XI Bab 4 — Pengembangan Kemampuan Berpikir Komputasional dan Implementasi Algoritma |
| INF-08 Struktur Data dan Pemrograman Lanjut | Pengembangan aplikasi kecerdasan buatan dengan App Inventor | XI | Buku XI Bab 4 — Pengembangan Kemampuan Berpikir Komputasional dan Implementasi Algoritma |
| INF-08 Struktur Data dan Pemrograman Lanjut | Pemrograman perangkat IoT dengan Arduino | XII | Buku XII Bab 3 — Berpikir Komputasional dan Algoritma Pemrograman |
| INF-09 Sistem dan Keamanan Jaringan Komputer | Model dan topologi jaringan komputer | XI | Buku XI Bab 5 — Merancang Jaringan Komputer dan Konfigurasi Keamanannya |
| INF-09 Sistem dan Keamanan Jaringan Komputer | Transmisi data antar perangkat dalam jaringan | XI | Buku XI Bab 5 — Merancang Jaringan Komputer dan Konfigurasi Keamanannya |
| INF-09 Sistem dan Keamanan Jaringan Komputer | Instalasi dan konfigurasi jaringan komputer | XI | Buku XI Bab 5 — Merancang Jaringan Komputer dan Konfigurasi Keamanannya |
| INF-09 Sistem dan Keamanan Jaringan Komputer | Troubleshooting permasalahan jaringan komputer | XI | Buku XI Bab 5 — Merancang Jaringan Komputer dan Konfigurasi Keamanannya |
| INF-09 Sistem dan Keamanan Jaringan Komputer | Keamanan jaringan komputer | XI | Buku XI Bab 5 — Merancang Jaringan Komputer dan Konfigurasi Keamanannya |
| INF-09 Sistem dan Keamanan Jaringan Komputer | Merancang kebutuhan sistem komputer | — | Tidak ada bab khusus — lihat §1.5 |
| INF-10 Keamanan Siber dan Tata Kelola Data | Keamanan siber: ancaman dan pencegahan cyber crime | XII | Buku XII Bab 4 — Jaringan Komputer dan Internet |
| INF-10 Keamanan Siber dan Tata Kelola Data | Tata kelola data dan keamanan database | XII | Buku XII Bab 4 — Jaringan Komputer dan Internet |
| INF-10 Keamanan Siber dan Tata Kelola Data | Komputasi awan (cloud computing) | XII | Buku XII Bab 1 — Informatika Sekarang dan Masa Depan |
| INF-11 Literasi Informasi Lanjut | Riset dengan mesin pencari termasuk kecerdasan artifisial | XI | Buku XI Bab 1 — Informasi Digital |
| INF-11 Literasi Informasi Lanjut | Verifikasi kebenaran konten teks, gambar, dan video | XI | Buku XI Bab 1 — Informasi Digital |
| INF-11 Literasi Informasi Lanjut | Membaca lateral informasi digital yang kompleks | XI | Buku XI Bab 1 — Informasi Digital |
| INF-11 Literasi Informasi Lanjut | Mengkreasi konten digital dengan peralatan dan metode yang bervariasi | — | Tidak ada bab khusus — lihat §1.5 |
| INF-12 Keamanan, Hukum, dan Demokrasi Digital | Hukum dan perundang-undangan digital: UU ITE dan UU PDP | XI | Buku XI Bab 1 — Informasi Digital |
| INF-12 Keamanan, Hukum, dan Demokrasi Digital | Dampak sosial informatika dan media sosial | XII | Buku XII Bab 5 — Dampak Sosial Informatika |
| INF-12 Keamanan, Hukum, dan Demokrasi Digital | Teknologi digital dalam demokrasi | — | Tidak ada bab khusus — lihat §1.5 |
| INF-12 Keamanan, Hukum, dan Demokrasi Digital | Pengelolaan kata sandi dan autentikasi dua langkah beragam moda | — | Tidak ada bab khusus — lihat §1.5 |
| INF-12 Keamanan, Hukum, dan Demokrasi Digital | Platform lokapasar, perbankan digital, dan dompet digital | — | Tidak ada bab khusus — lihat §1.5 |
| INF-13 Pengolahan Data Bervolume Besar | Sumber data terbuka, terpercaya, dan legal | XI | Buku XI Bab 2 — Analisis Data |
| INF-13 Pengolahan Data Bervolume Besar | Mengolah data bervolume besar dengan komputer | XI | Buku XI Bab 2 — Analisis Data |
| INF-13 Pengolahan Data Bervolume Besar | Pengambilan keputusan dan prediksi berbasis data | XI | Buku XI Bab 2 — Analisis Data |
| INF-13 Pengolahan Data Bervolume Besar | Teknologi data saat ini: big data dan kecerdasan artifisial | XII | Buku XII Bab 1 — Informatika Sekarang dan Masa Depan |

Catatan:

- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas). Di Langkah 2 alur chat, tiap sub-materi ditulis dengan kelas dan Bab-nya, mis. "(Kelas X Bab 2 — Algoritma dan Struktur Data)".
- **Bab gabungan.** Buku X Bab 1 memuat pencarian, koleksi data, periksa fakta, dan evaluasi data sekaligus; Buku X Bab 3 memuat sistem komputer, perangkat lunak perkantoran, budaya digital, HAKI, dan profesi sekaligus; Buku XI Bab 1 memuat mesin pencari, membaca lateral, dan UU ITE sekaligus; Buku XI Bab 3 memuat alur proses, strategi algoritmik, dan desain struktur data sekaligus; Buku XI Bab 4 memuat penerapan strategi algoritmik, App Inventor mobile, dan App Inventor AI sekaligus — karena itu beberapa sub-materi merujuk ke bab yang sama, dengan bagian yang berbeda.

## 2. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### 2A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu ilmiah (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan, atau penyusunan hipotesis/algoritma.<br>- Penilaian diri (*self-assessment*), metakognisi, debugging mandiri, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan hening cipta, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep informatika dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Proyek aplikasi nyata, simulasi unplugged, atau investigasi isu sosial-ekologis/digital (misalnya hoaks, keamanan akun, atau dampak kecerdasan buatan).<br>- Menjawab tantangan riil dunia profesional (misal: berperan sebagai pengembang aplikasi, auditor keamanan jaringan, atau analis data). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi unplugged, permainan kartu pencarian/pengurutan, atau debugging kolaboratif.<br>- Pembuatan produk kreatif berkelompok (aplikasi App Inventor, konten digital, dashboard data, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### 2B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Informatika |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan informatika dari berbagai sumber.<br>4. Murid mengorganisasikan informasi dasar secara mandiri. | - *"Amati dua tumpukan kartu ini. Mengapa mencari satu kartu di tumpukan yang sudah terurut terasa lebih cepat daripada di tumpukan acak?"*<br>- *"Mari kita identifikasi variabel apa saja yang memengaruhi jumlah langkah pencarian biner."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep informatika ke dalam situasi baru atau nyata.<br>2. Melakukan praktik pemrograman / penyelidikan pemecahan masalah.<br>3. Berpikir kritis mengolah data (tabel/grafik) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk digital orisinal. | - *"Gunakan data langkah pencarian kelompok kalian untuk memodelkan kapan pencarian biner mengalahkan pencarian sekuensial!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 kebiasaan aman menjaga kata sandi!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen pada poster kampanye keamanan digitalmu!"*<br>- *"Tuliskan komitmen harian kalian menjaga privasi akun di selembar kartu, lalu tempelkan di Papan Komitmen Digital Kelas!"* |

---

### 2C. DECISION LOGIC MATRIX: PENENTUAN KOMBINASI UNTUK AI
AI harus mengikuti rumus pemetaan kombinasi ini berdasarkan sintaks pembelajaran (khususnya **Inquiry Learning** dan **Problem-Based Learning**):

```
┌──────────────────────────────────────────────┐
│                  SINTAKS 1                   │
│      Orientasi & Perumusan Masalah           │
└──────────────────────┬───────────────────────┘
                       ▼
         [ MEMAHAMI ] & [ BERKESADARAN ]
         - Memantik keingintahuan alami (mis. mengapa pencarian di data acak lambat?)
         - Menghubungkan isu autentik (hoaks, kebocoran data, jejak digital)
         - Membangun fokus emosional awal

┌──────────────────────────────────────────────┐
│                  SINTAKS 2-4                 │
│   Penyelidikan / Praktik Pemrograman / Olah Data │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Simulasi unplugged pencarian dan pengurutan
         - Praktik pemrograman dan debugging kolaboratif
         - Menemukan pola efisiensi (Aha! Moment — pertumbuhan logaritmik)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
         [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi kode program dan solusi kelompok
         - Penilaian diri & Metakognisi
         - Menanamkan etika digital & komitmen moral
```

---

## 3. MASTER PROMPT 1: GENERATE TP (TUJUAN PEMBELAJARAN)

Aturan merumuskan TP Informatika (ikuti pola TP di `references/tp-cache.json`):

1. 3–5 TP per sub-materi, berjenjang (scaffolding). Jumlah TP mengikuti keluasan dan kedalaman sub-materi — 3 TP untuk sub-materi yang fokus tunggal, 4 TP bila ada dua aspek/kompetensi berbeda yang tidak tertampung 3 TP. Jangan menambah TP hanya demi variasi: tiap TP tambahan harus menutup celah kompetensi nyata dari CP.
   - **TP1 — Memahami:** menjelaskan / mengidentifikasi / membedakan — murid memahami konsep dan mengenali objek informatikanya.
   - **TP2 — Mengaplikasi:** menerapkan / menggunakan / menuliskan / membuat — murid memakai konsep pada praktik dan prosedur.
   - **TP3 — Menganalisis/Merefleksi:** menganalisis / membandingkan / mengevaluasi — murid menilai, membandingkan, dan menafsirkan hasil.
   - **TP4 — Aspek tambahan + masalah kontekstual:** aspek kedua sub-materi dan TP penutup berupa penyelesaian masalah kontekstual atau proyek.
2. Format baku satu kalimat: `Murid [mampu] + kata kerja operasional + lingkup materi + melalui + keterampilan proses/konteks.` Panjang kisaran 14–25 kata. Semua TP diawali "Murid" dan **wajib mengandung kata "melalui"**.
3. Kata kerja operasional (KKO) utamakan C4–C6 (menganalisis, membandingkan, merancang, mengevaluasi, mengembangkan, mengkreasi) dengan fondasi C2–C3 di TP1; kata kerja baku elemen (lihat §1.3) harus muncul sesuai elemennya.
4. Klausa "melalui ..." memakai proses informatika, bukan proses sains: pengamatan diagram/demonstrasi, simulasi, diskusi kelompok, kerja kelompok, latihan soal berjenjang, latihan terbimbing, pemodelan masalah, presentasi solusi, analisis contoh, analisis kasus, analisis data, studi kasus, proyek, praktik pemrograman, praktik terbimbing, praktik pencarian, praktik penelusuran, uji coba, telaah kode, permainan peran unplugged, wawancara, penelusuran fakta, proyek cek fakta, audit sederhana, refleksi.
5. TP tidak memisahkan aspek kognitif dan proses — keduanya menyatu dalam satu kalimat. TP harus sesuai CP elemennya dan kedalaman Buku Siswa Informatika Kelas X–XII.
6. Jangan menulis TP generik tanpa rujukan materi (nama struktur data, nama algoritma, nama strategi algoritmik, nama protokol, nama undang-undang, nama perangkat) bila CP menyebutkannya secara spesifik.
7. Pentahapan TP mengikuti gradasi pengalaman belajar (Modul 3.2 — lihat §2B): TP 1 berorientasi pada tahap "Memahami" (C2–C4) melalui investigasi dasar; TP 2 s.d. TP terakhir berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4–C6) melalui pemecahan masalah informatika nyata atau kreasi produk digital, dengan TP terakhir menekankan refleksi dan aksi nyata (mis. mengevaluasi keamanan akun sendiri, kampanye literasi digital, atau penyempurnaan program).

## 4. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

### 4.1 Komponen administrasi & identitas modul

Ikuti `references/layout-standard.md`: judul "RENCANA PEMBELAJARAN" saja (tanpa topik); tabel identitas 2 kolom TANPA warna (tanpa shading dan tanpa border terlihat) dengan 7 baris berurutan — Satuan Pendidikan: [nama sekolah — jawaban Langkah 0], Mata Pelajaran: Informatika, Kelas / Fase ("X / Fase E" atau "XI / Fase F" / "XII / Fase F"), Alokasi Waktu ("[n] Pertemuan ( [JP] JP @ 45 Menit )"), Topik, Sub-Materi Esensial, Rujukan Buku — kolom 1 label (bold), kolom 2 nilai; tanpa baris header; tabel identifikasi 3 kolom × 8 baris — baris 0 header Komponen | Sub-komponen | Uraian — (Dimensi Profil Lulusan; Desain Pembelajaran: Tujuan Pembelajaran, Praktik Pedagogis, Kemitraan Pembelajaran, Lingkungan Pembelajaran, Pemanfaatan Digital; Asesmen Pembelajaran: Detail Asesmen — Asesmen Awal, Formatif, Sumatif).

### 4.2 Struktur utama skenario aktivitas pembelajaran

- Tabel aktivitas per pertemuan memakai TEPAT 3 kolom: **Tahap | Durasi | Detail Kegiatan** (kolom Tahap di-merge vertikal per kelompok tahap). TIDAK ada kolom "Pengalaman Belajar".
- Label pengalaman belajar (MEMAHAMI / MENGAPLIKASI / MEREFLEKSI) + prinsip (BERKESADARAN / BERMAKNA / MENGGEMBIRAKAN) ditulis bold-italic inline di awal tiap blok kegiatan, tepat di bawah baris sintaks model.
- Setiap blok kegiatan: bullet Guru dan Murid yang detail, sertakan contoh dialog instruksi guru, akhiri dengan tag dimensi italic. Bullet memakai list Word asli dengan hanging indent — lihat layout-standard.md.
- Pemetaan prinsip dan pengalaman belajar mengikuti Kerangka Teoritis di §2 (khususnya Decision Logic Matrix §2C) — JANGAN memakai pemetaan generik di luar bagian itu: sintaks awal model → MEMAHAMI + BERKESADARAN; sintaks tengah → MENGAPLIKASI + BERMAKNA/MENGGEMBIRAKAN; sintaks akhir → MEREFLEKSI + BERKESADARAN.
- **Logika wajib (Modul 3.1 & 3.2):** Pendahuluan/Orientasi → MEMAHAMI + BERKESADARAN; Penyelidikan/Praktik pemrograman/Olah data → MENGAPLIKASI + BERMAKNA & MENGGEMBIRAKAN; Penutup/Evaluasi/Refleksi → MEREFLEKSI + BERKESADARAN.
- Sintaks model yang tidak muat satu pertemuan ditulis eksplisit bersambung ke pertemuan berikutnya; bila sintaks belum tuntas, lanjutkan model yang sama. JANGAN buat bagian/tabel analisa tersendiri sebelum skenario.
- Contoh konteks Informatika SMA untuk kegiatan: simulasi unplugged alur Input-Proses-Output dan multitasking sistem operasi, eksplorasi struktur data dan algoritma pencarian/pengurutan dengan kartu dan permainan, penulisan pseudocode dan praktik pemrograman (Python, App Inventor, Arduino C), proyek cek fakta dengan membaca lateral, pengolahan dan pembersihan data nyata (data sekolah, data BMKG, data deforestasi) dengan lembar kerja, analisis kasus UU ITE dan keamanan akun, perancangan dan konfigurasi jaringan komputer sekolah, pengembangan aplikasi mobile dan aplikasi kecerdasan buatan, proyek produk digital mengikuti alur proses rekayasa.

### 4.3 Lampiran instrumen evaluasi / asesmen utuh

- **Asesmen Awal:** pertanyaan pemantik (mis. pengalaman murid memakai mesin pencari, soal cerita sehari-hari tentang antrean dan tumpukan, tebakan pola rekursif).
- **Asesmen Formatif:** LKPD (soal berjenjang, penulisan pseudocode, analisis kasus keamanan dan hukum digital), rubrik observasi (diskusi, praktik pemrograman, praktik konfigurasi jaringan, presentasi), rubrik produk kreatif (aplikasi, konten digital, dashboard data), jurnal refleksi mandiri.
- **Asesmen Sumatif (segmen penutup pertemuan terakhir, 30–40 menit):** minimal 3 soal Pilihan Ganda Kontekstual (HOTS) berbasis studi kasus/data/kode program nyata + kunci + pembahasan, ATAU minimal 2 esai studi kasus + rubrik SOLO 0–4, sesuai pilihan user di langkah 7. Proyek (aplikasi, laporan analisis data, audit keamanan jaringan) dapat menjadi bentuk sumatif bila dipilih sebagai produk.
- Asumsi yang selalu dicantumkan: ketuntasan 75 dan komposisi nilai 40% produk + 60% tes HOTS (dapat disesuaikan).
- **Pola asesmen terintegrasi:** formatif di penutup tiap pertemuan; sumatif sebagai segmen penutup pertemuan terakhir, BUKAN pertemuan tersendiri. Aturan kata terlarang: lihat `SKILL.md` bagian Operating Rules — kata itu tidak ditulis di file skill ini dengan sengaja.

## 5. LOGIC SUGGESTION SYSTEM (generik)

- Rekomendasi model per TP berdasarkan kata kerja (lihat `SKILL.md` langkah 5): menganalisis/menyelidiki → Inquiry; memecahkan masalah nyata → PBL; menghasilkan produk/karya → PjBL; menemukan konsep/rumus → Discovery; kerja kelompok/berbagi peran → Cooperative.
- Saran profil per model: Inquiry → Penalaran Kritis + Kolaborasi; PBL → Penalaran Kritis + Komunikasi + Kewargaan; PjBL → Kreativitas + Kolaborasi + Kemandirian; Cooperative → Kolaborasi + Komunikasi.
- Saran profil/asesmen per materi tersimpan di `references/tp-cache.json` (field `suggested_profil`, `suggested_asesmen_formatif`, `suggested_asesmen_sumatif`); dimensi Penalaran Kritis dominan pada INF-01, INF-02, INF-04, INF-07, INF-09, INF-11, dan INF-13.
- Dropdown dinamis: pilih materi → tampilkan sub-materi → otomatis tampilkan TP dari cache (3–4 TP sesuai sub-materi; jangan generate ulang).
