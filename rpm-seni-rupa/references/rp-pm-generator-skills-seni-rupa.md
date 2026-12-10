# RP PM GENERATOR — SENI RUPA SMA (FASE E/F)

Panduan database dan logika pembuatan RP PM Seni Rupa SMA Fase E (Kelas X) dan Fase F (Kelas XI–XII). Pola mengikuti skill RPM yang sudah ada; isi mengikuti CP Seni Rupa Fase E/F (BSKAP 046/H/KR/2025 — diverifikasi langsung terhadap teks resmi, 10 Des 2026), Pemetaan Materi Esensial Panduan Mata Pelajaran Seni Rupa Fase A–F (BSKAP 2025, Revisi 3), dan Bab Buku Panduan Guru Seni Rupa Kelas X–XII.

Sumber data: `references/tp-cache.json` adalah SATU-SATUNYA sumber kebenaran database (materi, sub-materi, cp_target, TP, saran profil, saran asesmen). File ini TIDAK menduplikasi database — hanya berisi aturan pembuatan TP dan RP PM. **Pilihan penyimpanan saran (mengikuti pola skill Matematika SMP):** `suggested_profil`, `suggested_asesmen_formatif`, dan `suggested_asesmen_sumatif` tersimpan di `references/tp-cache.json` per materi — BUKAN di file prompt ini. File ini hanya menjelaskan cara memakainya (§5).

## 1. DATABASE FASE E/F SENI RUPA & INTEGRASI CP

### 1.1 Empat belas materi (Pemetaan Materi Esensial Panduan)

CP Seni Rupa Fase E dan Fase F (BSKAP 046/H/KR/2025, Lampiran II Bagian XVIII.2 — teks verbatim di `references/cp-seni-rupa.md`) terdiri dari 5 elemen — Mengalami (Experiencing); Merefleksikan (Reflecting); Berpikir dan Bekerja Artistik (Thinking and Working Artistically); Menciptakan (Creating); Berdampak (Impacting) — yang berlaku untuk seluruh fase dengan gradasi kompetensi yang meningkat. **Materi skill ini mengikuti Pemetaan Materi Esensial Panduan Mata Pelajaran Seni Rupa Fase A–F (BSKAP 2025, Revisi 3, 121 hlm)** — 5 materi fondasi (Unsur Rupa dan Prinsip Desain; Karakteristik Alat, Bahan, dan Teknik Berkarya Seni Rupa; Jenis-jenis Karya dan Fungsi Karya Seni Rupa; Alur Berpikir Kreatif dan Proses Penciptaan Karya; Apresiasi dan Kritik Seni) dan uraian materi Fase E (hlm. 47–51) serta Fase F (hlm. 52–53) — bukan pengelompokan 5 elemen CP semata. Tiap materi skill memadukan satu materi esensial Pemetaan dengan Bab Buku Panduan Guru yang membahasnya; urutan materi mengikuti urutan Pemetaan (Fase E dahulu, lalu Fase F). Penomoran materi bukan urutan pembelajaran — urutan pembelajaran mengikuti urutan Bab buku di §1.2.

| Kode | Materi | CP Fase E / Fase F (ringkas, dari 046/H/KR/2025) | Elemen CP |
|---|---|---|---|
| RUP-01 | Unsur rupa, prinsip desain, dan gaya seni rupa | Fase E 5.1: mengeksplorasi unsur rupa dan prinsip desain dalam benda-benda di sekitar/karya seni rupa. | Mengalami |
| RUP-02 | Konsep berkarya seni rupa: design thinking | Fase E 5.3: mengeksplorasi alternatif/potensi alat dan bahan yang ada di lingkungan sekitar dan menghubungkan seni dengan kelompok atau bidang keilmuan lain dalam berkarya seni rupa. | Berpikir dan Bekerja Artistik |
| RUP-03 | Jenis-jenis karya dan fungsi karya seni rupa | Fase E 5.4: membuat karya seni rupa berdasarkan pengalaman dan/atau hasil pengamatan terhadap lingkungan sekitar, dengan mempertimbangkan fungsi, menggunakan gaya atau teknik yang dipilih. | Menciptakan |
| RUP-04 | Karakteristik alat, bahan, dan teknik berkarya seni rupa | Fase E 5.3: mengeksplorasi alternatif/potensi alat dan bahan yang ada di lingkungan sekitar dan menghubungkan seni dengan kelompok atau bidang keilmuan lain dalam berkarya seni rupa. | Berpikir dan Bekerja Artistik |
| RUP-05 | Apresiasi seni dan umpan balik | Fase E 5.2: merefleksikan penggunaan unsur rupa, prinsip desain, dan fungsi dalam karya diri sendiri dan teman sekelas menggunakan kosakata seni rupa yang sesuai. | Merefleksikan |
| RUP-06 | Karya seni rupa yang berdampak | Fase E 5.5: menghasilkan karya seni rupa untuk mengajak orang lain, merespon pengalaman sehari-hari, dan mengekspresikan perasaan atau minat. | Berdampak |
| RUP-07 | Perancangan desain komunikasi visual | Fase F 6.1: mengeksplorasi penggunaan unsur rupa dan prinsip desain dalam benda-benda di sekitar/karya seni rupa. Fase F 6.3: menganalisis potensi alat dan bahan yang ada di lingkungan sekitar dan keterhubungan seni rupa dengan kelompok atau bidang keilmuan lain dalam berkarya. | Mengalami / Berpikir dan Bekerja Artistik |
| RUP-08 | Seni rupa tradisi dua dimensi | Fase F 6.4: membuat karya seni rupa berdasarkan pengalaman dan/atau hasil pengamatan terhadap lingkungan sekitar, dengan mempertimbangkan fungsi, menggunakan gaya atau teknik yang dikuasai. | Menciptakan |
| RUP-09 | Seni rupa ekspresi personal | Fase F 6.4: membuat karya seni rupa berdasarkan pengalaman dan/atau hasil pengamatan terhadap lingkungan sekitar, dengan mempertimbangkan fungsi, menggunakan gaya atau teknik yang dikuasai. | Menciptakan |
| RUP-10 | Publikasi dan apresiasi seni rupa | Fase F 6.2: merefleksikan penggunaan unsur rupa, prinsip desain, dan fungsi dalam karya diri sendiri dan teman sekelas menggunakan kosakata seni rupa yang sesuai. | Merefleksikan |
| RUP-11 | Ekspedisi visual | Fase F 6.1: mengeksplorasi penggunaan unsur rupa dan prinsip desain dalam benda-benda di sekitar/karya seni rupa. | Mengalami |
| RUP-12 | Bercerita dengan seni rupa | Fase F 6.4: membuat karya seni rupa berdasarkan pengalaman dan/atau hasil pengamatan terhadap lingkungan sekitar, dengan mempertimbangkan fungsi, menggunakan gaya atau teknik yang dikuasai. | Menciptakan |
| RUP-13 | Seni rupa di ruang publik | Fase F 6.3: menganalisis potensi alat dan bahan yang ada di lingkungan sekitar dan keterhubungan seni rupa dengan kelompok atau bidang keilmuan lain dalam berkarya. Fase F 6.5: menghasilkan karya seni rupa untuk mengajak orang lain, merespon pengalaman sehari-hari, mengekspresikan perasaan, minat, dan/atau isu sosial dalam masyarakat. | Berpikir dan Bekerja Artistik / Berdampak |
| RUP-14 | Apresiasi dan pameran seni rupa | Fase F 6.2: merefleksikan penggunaan unsur rupa, prinsip desain, dan fungsi dalam karya diri sendiri dan teman sekelas menggunakan kosakata seni rupa yang sesuai. Fase F 6.5: menghasilkan karya seni rupa untuk mengajak orang lain, merespon pengalaman sehari-hari, mengekspresikan perasaan, minat, dan/atau isu sosial dalam masyarakat. | Merefleksikan / Berdampak |

Tiap materi berisi sub-materi esensial dari CP + Pemetaan Panduan + Bab Buku Panduan Guru — total 42 sub-materi (Fase E 18, Fase F 24), masing-masing 3–4 TP sesuai keluasan sub-materi — total 152 TP. Urutan sub-materi di dalam cache adalah alfabetis (seperti skill Matematika SMP); urutan pembelajaran mengikuti urutan Bab buku di §1.2.

Keputusan pemetaan yang perlu diketahui:

- **Unsur rupa dan prinsip desain muncul dua kali (Fase E dan Fase F) dengan kedalaman berbeda.** Fase E (RUP-01, Kelas X Bab I): mengeksplorasi dan mengidentifikasi unsur rupa, prinsip desain, dan gaya seni rupa. Fase F (RUP-07, Kelas XI Bab I; RUP-11, Kelas XII Bab I): menganalisis penerapan unsur dan prinsip desain dalam karya dan membandingkan efektivitasnya pada berbagai objek visual. Keduanya sub-materi terpisah dengan TP berbeda.
- **Apresiasi muncul tiga kali dengan gradasi berbeda.** Fase E (RUP-05, Kelas X Bab V): bercerita tentang karya dan memberi/menerima umpan balik. Fase F Kelas XI (RUP-10, Bab IV): publikasi dan apresiasi lewat pameran dengan tahapan apresiasi. Fase F Kelas XII (RUP-14, Bab IV): apresiasi dan pameran dengan kritik seni menurut Chapman, Feldman, dan Soedarso. Ketiganya sub-materi terpisah dengan TP berbeda.
- **Fungsi karya seni rupa tidak punya Bab khusus.** Sub-materi RUP-03 "Fungsi karya seni rupa" (murni, terapan, media baru) hanya diuraikan di Pemetaan Materi Esensial Panduan (hlm. 21–23) — TP dipakai dari CP Fase E 5.4 + Pemetaan Panduan (lihat §1.5–§1.6).
- **Bab II Buku X diajarkan di semester dua, bukan di awal.** Buku X sendiri menempatkan Bab II (design thinking) di semester dua SETELAH materi pembuatan karya (hlm. 57), sedangkan Bab III di awal semester dua (hlm. 86) — semester-map mengikuti petunjuk semester eksplisit buku itu, bukan urutan nomor Bab.
- **Penomoran TP ATP Fase E di Buku X beririsan antar bab.** Bab III TP 12–14, Bab V TP 14–15, Bab IV TP 15–20, Bab VI TP 21–22 (total 22 TP, padahal Panduan Umum hlm. 12 menyebut "dari 21 tujuan pembelajaran") — pemetaan sub-materi ke Bab mengikuti judul dan pokok materi tiap Bab, bukan nomor TP-nya.
- **Jumlah TP mengikuti keluasan sub-materi:** 3 TP untuk sub-materi fokus tunggal; 4 TP bila ada dua aspek/kompetensi berbeda (mis. mengidentifikasi + menerapkan; dua dimensi + tiga dimensi; merancang + melaksanakan); tidak ada sub-materi 5 TP pada skill ini.

### 1.2 Alur pembelajaran per kelas (urutan Bab Buku Panduan Guru — bukan ATP mengikat)

Panduan Mata Pelajaran Seni Rupa Fase A–F (BSKAP 2025, Revisi 3, 121 hlm) **sudah terverifikasi** 10 Des 2026 — Pemetaan Materi Esensial (hlm. 15–28) dan uraian materi Fase E (hlm. 47–51) serta Fase F (hlm. 52–53) dibaca langsung dari teks lengkap. **Panduan ini memuat contoh ATP jenjang SMA Fase F (hlm. 71–72)** — 13 butir ATP dengan pembagian Kelas XI butir 1–6 dan Kelas XII butir 7–13 — tetapi TANPA pembagian semester; penempatan semester Kelas XI/XII mengikuti urutan Bab buku dan seluruhnya dicatat tidak pasti di `references/semester-map.json` `_tidak_pasti`. Alur di bawah ini disusun dari urutan Bab Buku Panduan Guru; bila contoh ATP di dalam buku dan Bab buku berbeda kelas, dipakai buku.

- **Kelas X (Fase E, 6 Bab):** Bab I Mendalami Unsur, Prinsip, dan Gaya Seni Rupa dan Desain → Bab II Mengenal Design Thinking untuk Menemukan Gagasan dalam Berkarya → Bab III Ragam Medium Seni Rupa → Bab IV Eksperimen dengan Ragam Medium: Teknik dan Bahan → Bab V Bercerita tentang Karya untuk Mendapat Umpan Balik → Bab VI Karya yang Berbicara. Semester 1: Bab I (petunjuk eksplisit buku hlm. 20); Semester 2: Bab II–VI (petunjuk eksplisit buku hlm. 57, 86, 133, 169, 193) dan Tabel 3 ATP Buku X (hlm. 12–13). Catatan: urutan ajar Bab II tidak mengikuti nomor Bab — buku menempatkan Bab II di semester dua setelah materi pembuatan karya.
- **Kelas XI (Fase F, 4 Bab):** Bab I Perancangan Desain Komunikasi Visual → Bab II Seni Rupa Tradisi Dua Dimensi → Bab III Seni Rupa Ekspresi Personal → Bab IV Publikasi dan Apresiasi Seni Rupa. Semester 1: Bab I–II; Semester 2: Bab III–IV (asumsi urutan Bab — lihat _tidak_pasti). Contoh ATP Fase F Panduan (hlm. 71) untuk Kelas XI: (1) menganalisis bagaimana unsur rupa dan prinsip desain diterapkan dalam karya seni rupa; (2) menyimpulkan kelebihan, kekurangan, dan potensi pengembangan dari karya yang dianalisis; (3) mengidentifikasi potensi alat dan bahan yang ada di lingkungan sekitar; (4) menerapkan potensi alat dan bahan yang ada di lingkungan sekitar; (5) menghasilkan karya seni rupa berdasarkan pengalaman dan/atau hasil pengamatan terhadap lingkungan sekitar; (6) mengidentifikasi isu atau pengalaman pribadi yang relevan untuk diangkat dalam karya seni rupa.
- **Kelas XII (Fase F, 4 Bab):** Bab I Ekspedisi Visual → Bab II Bercerita dengan Seni Rupa → Bab III Seni Rupa di Ruang Publik → Bab IV Apresiasi dan Pameran Seni Rupa. Semester 1: Bab I–II; Semester 2: Bab III–IV (asumsi urutan Bab — lihat _tidak_pasti). Contoh ATP Fase F Panduan (hlm. 71–72) untuk Kelas XII: (7) membandingkan efektivitas penggunaan unsur dan prinsip desain pada berbagai objek visual; (8) merefleksikan proses dan hasil karya sebagai bentuk tanggapan terhadap lingkungan sekitar; (9) mengapresiasi karya diri sendiri dan teman sekelas menggunakan argumen yang kuat dan kosakata seni rupa yang sesuai; (10) memecahkan masalah di lingkungan sekitar melalui kolaborasi dengan kelompok atau bidang keilmuan lain menjadi sebuah karya seni rupa; (11) menerapkan hasil pertimbangan fungsi dalam karya seni rupa; (12) menerapkan gaya atau teknik seni rupa yang sesuai dengan sumber daya yang dimiliki; (13) menerapkan bentuk, media, dan teknik visual yang sesuai untuk menyampaikan pesan secara efektif.

### 1.3 Jenjang kata kerja operasional

Kata kerja CP per elemen (dirumuskan dari redaksi CP 046/H/KR/2025 XVIII.2):

- Mengalami: mengeksplorasi, mengidentifikasi, menjelaskan, membandingkan, menganalisis.
- Merefleksikan: merefleksikan, mengapresiasi, memberi dan menerima umpan balik, menyimpulkan.
- Berpikir dan Bekerja Artistik: mengeksplorasi, menghubungkan, menyusun gagasan, menganalisis potensi, memecahkan masalah.
- Menciptakan: membuat, menghasilkan, menciptakan, menerapkan, mendemonstrasikan, merancang.
- Berdampak: menghasilkan, mengajak, merespon, mengekspresikan, mengembangkan, menyimpulkan makna.

Jenjang Bloom yang dipakai di TP: C2 Memahami (mengidentifikasi, menjelaskan, membedakan); C3 Mengaplikasi (menerapkan, mendemonstrasikan, membuat, menyajikan, mendokumentasikan); C4 Menganalisis (menganalisis, membandingkan, mengklasifikasikan, mengategorikan); C5 Mengevaluasi (mengevaluasi, mengapresiasi, mengkritik, merefleksikan, menyimpulkan); C6 Mencipta (menciptakan, merancang, mengombinasikan, memanipulasi).

### 1.4 Konsep dan istilah kunci per materi (untuk ketepatan isi dokumen)

- Unsur rupa: garis, bentuk, warna, tekstur, ruang, gelap-terang; prinsip desain: kesatuan, keseimbangan, irama, penekanan, proporsi; gaya seni rupa dan klasifikasi seni; rendisi (tafsiran atas karya seniman ternama).
- Design thinking: empati, definisi masalah, ideasi, prototipe, pengujian; alur berpikir kreatif: tahap persiapan/pencarian gagasan, elaborasi/pengembangan gagasan, mewujudkan gagasan; sketsa awal, prototipe.
- Jenis dan fungsi karya: karya dua dimensi (dwimatra: lukisan, seni cetak, ragam hias) dan tiga dimensi (trimatra: patung, kriya keramik, kriya bambu); fungsi murni, terapan, dan media baru; teknik lukis, cetak tinggi, ragam hias (ikat celup/jumputan).
- Alat, bahan, teknik: alat (tak habis pakai: menggambar, melukis, memotong, membentuk, melubangi) dan bahan (habis pakai: menggambar, melukis, mewarnai, menempel/merekat, membentuk); eksperimen: rekonstruksi, dekonstruksi, manipulasi bahan, kombinasi bahan/teknik; bahan alami dan buatan; pewarna alami dan mordant (fiksatif).
- Apresiasi dan kritik: struktur presentasi karya, kosakata seni rupa, umpan balik (spesifik, membangun, terbuka); tahapan apresiasi (menyebutkan dan mendeskripsikan fakta, menganalisis fakta, menafsirkan bukti, menilai karya, pertimbangan dasar); kritik seni menurut Chapman (induktif, deduktif, empatik, interaktif), Feldman (deskripsi, analisis formal, interpretasi, evaluasi), Soedarso SP (aplikatif, problematik, historis); ulasan karya.
- DKV dan tradisi: dasar perancangan seni rupa, unsur dan prinsip perancangan, poster ilustrasi, laporan karya; ragam hias, ornamen geometri dan organis, desain pola/prototipe, batik (mencanting, pewarnaan colet dan gradasi).
- Ekspresi personal dan pameran: nirmana dua dimensi, lukisan (cat air, akrilik), patung (resin, kayu, logam, bahan bekas); manajemen pameran (administrasi, kepanitiaan), penataan karya dan ruang pameran (jarak display, aransemen, label karya, sirkulasi pengunjung), pamflet dan katalog pameran.
- Ekspedisi dan ilustrasi: ekspedisi visual (pengamatan langsung, dokumentasi foto, sketsa, catatan lapangan); ilustrasi naratif (buku bergambar/picture book, komik, reliefboard), rincian kasar cerita (storyboard), teknik menggambar ilustrasi.
- Ruang publik: mural, poster, dekorasi ruang publik; kolaborasi lintas bidang (IPA, IPS, Bahasa Indonesia, PPKn, kewirausahaan, sejarah dan budaya lokal); komunitas di lingkungan sekitar.

### 1.5 Catatan keselarasan dengan Buku Panduan Guru (verifikasi 10 Des 2026)

- **Kelas X — Panduan Guru Seni Rupa untuk SMA/MA/SMK/MAK Kelas X (Edisi Revisi), 2023** (Mira Balya Amriasih, Marda Yuantika Haninggarjati; ISBN 978-623-118-400-9 jil. 1 PDF; 248 hlm PDF; SIBI id 3351), 6 Bab: Bab I Mendalami Unsur, Prinsip, dan Gaya Seni Rupa dan Desain (TP 1–5 ATP Fase E; semester pertama, ~9 JP); Bab II Mengenal Design Thinking untuk Menemukan Gagasan dalam Berkarya (TP 7–11; semester dua setelah materi pembuatan karya, 7 JP); Bab III Ragam Medium Seni Rupa (TP 12–14; awal semester dua, 18 JP; pokok: definisi dan ragam karya dua dimensi, teknik lukis, cetak, ragam hias); Bab IV Eksperimen dengan Ragam Medium: Teknik dan Bahan (TP 15–20; semester dua, 7 JP; pokok: eksperimen teknik dan bahan, manipulasi, rekonstruksi/dekonstruksi, kombinasi); Bab V Bercerita tentang Karya untuk Mendapat Umpan Balik (TP 14–15; semester dua, 10 JP; pokok: struktur presentasi karya, memberi dan menerima umpan balik); Bab VI Karya yang Berbicara (TP 21–22; semester dua; pokok: mencari referensi karya bermakna terkait isu/lingkungan/fenomena, menentukan karya yang bermakna bagi diri dan lingkungan). Panduan Umum buku ini (hlm. 12–13) memuat Tabel 3 ATP Fase E dengan pembagian Semester Ganjil/Genap — dipakai sebagai jangkar penempatan semester Kelas X (lihat §1.2).
- **Kelas XI — Panduan Guru Seni Rupa untuk SMA/MA Kelas XI (Edisi Revisi), 2024** (Dedy Prabowo, Cholis Mahardhika; ISBN 978-623-388-170-8 jil. 2 PDF; 264 hlm PDF; SIBI id 3687), 4 Bab: Bab I Perancangan Desain Komunikasi Visual (dasar perancangan seni rupa, design thinking, membuat poster ilustrasi, laporan; bidang penunjang: sains, matematika, teknologi informasi, sosial-budaya); Bab II Seni Rupa Tradisi Dua Dimensi (ragam hias, ornamen geometri dan organis, desain pola/prototipe, batik: mencanting, pewarnaan colet dan gradasi); Bab III Seni Rupa Ekspresi Personal (dua dimensi: bahan/alat/teknik, menggambar, nirmana dua dimensi, lukisan; tiga dimensi: patung; publikasi); Bab IV Publikasi dan Apresiasi Seni Rupa (manajemen administrasi pameran, penataan karya dan ruang pameran, publikasi pameran; apresiasi: tahapan menyebutkan dan mendeskripsikan fakta, menganalisis fakta, menafsirkan bukti, menilai karya, pertimbangan dasar). Panduan Umum buku ini (hlm. 9–10) memuat Tujuan Pembelajaran per Fase dan Alur Tujuan Pembelajaran Fase F — dipakai sebagai jangkar pembagian kelas Fase F (lihat §1.2).
- **Kelas XII — Panduan Guru Seni Rupa untuk SMA/MA Kelas XII (Edisi Revisi), 2025** (Ridhani Pangestuti, Dessy Rachma Waryanti; ISBN 978-634-00-3297-0 jil. 3 PDF; 280 hlm PDF; SIBI id 3937), 4 Bab: Bab I Ekspedisi Visual (mengidentifikasi unsur rupa pada objek nyata lewat pengamatan langsung dan dokumentasi foto, menggambar sketsa, menyajikan hasil pengamatan); Bab II Bercerita dengan Seni Rupa (ilustrasi naratif: buku bergambar dan komik; teknik dan alat menggambar ilustrasi; proses kreatif membuat buku bergambar, komik, atau reliefboard); Bab III Seni Rupa di Ruang Publik (definisi, peran, dan fungsi seni rupa di ruang publik; jenis: mural, poster, dekorasi; potensi alat dan bahan dari lingkungan; kolaborasi lintas bidang; proyek dan komunitas); Bab IV Apresiasi dan Pameran Seni Rupa (apresiasi: kritik Chapman, Feldman, Soedarso; pameran: konsep, tujuan, jenis, praktik persiapan/pelaksanaan/evaluasi; 12 JP untuk satu Bab). Panduan Umum buku ini (hlm. 11–14) memuat Alur Tujuan Pembelajaran Fase F (13 butir, sama dengan contoh ATP Panduan hlm. 71–72) — dipakai sebagai jangkar pembagian kelas Fase F (lihat §1.2).

Perbedaan yang perlu diketahui guru:

- **Tidak ada Buku Siswa Seni Rupa SMA Kurikulum Merdeka** (katalog SIBI dicek 10 Des 2026: 1.669 entri; yang ada hanya Buku Panduan Guru X, XI, XII — pola sama seperti SMP Seni Tari). Rujukan buku di skill ini adalah Buku Panduan Guru per kelas; dokumen RPM merujuk "Buku Panduan Guru" sebagai rujukan, bukan Buku Siswa.
- **Ketiga Buku Panduan Guru adalah Edisi Revisi** — X (2023), XI (2024), XII (2025) — dan ketiganya cocok dengan judul katalog SIBI (id 3351, 3687, 3937); tidak ada selisih edisi seperti yang pernah terjadi pada Seni Musik Kelas XII.
- **"Fungsi karya seni rupa" 0 Bab khusus.** Sub-materi RUP-03 "Fungsi karya seni rupa" merujuk Pemetaan Materi Esensial Panduan (hlm. 21–23: murni, terapan, media baru) — TP dipakai dari CP Fase E 5.4 dan Pemetaan Panduan; dokumen RPM TIDAK BOLEH mengarang Bab fungsi karya yang tidak ada.
- **Penomoran TP ATP Fase E beririsan antar bab di Buku X.** Bab III TP 12–14, Bab V TP 14–15, Bab IV TP 15–20, Bab VI TP 21–22 (total 22 TP, padahal Panduan Umum hlm. 12 menyebut "dari 21 tujuan pembelajaran") — pemetaan sub-materi ke Bab mengikuti judul dan pokok materi tiap Bab, bukan nomor TP-nya (lihat _tidak_pasti semester-map.json).

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Panduan Guru — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada. Pada versi ini SATU sub-materi tanpa bab khusus di kelas mana pun: RUP-03 "Fungsi karya seni rupa" (Kelas X; Pemetaan Panduan hlm. 21–23).

### 1.6 Pemetaan sub-materi ke Bab Buku Panduan Guru

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Panduan Guru Seni Rupa Kelas X–XII yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya (atau tidak satu pun bila tanpa bab khusus — RUP-03 "Fungsi karya seni rupa"), dua kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen. Nomor dan judul Bab mengikuti daftar isi buku (X: 6 Bab; XI: 4 Bab; XII: 4 Bab).

| Materi | Sub-materi | Kelas | Bab Buku Panduan Guru |
|---|---|---|---|
| RUP-01 Unsur rupa, prinsip desain, dan gaya seni rupa | Unsur rupa | X | Buku X Bab I — Mendalami Unsur, Prinsip, dan Gaya Seni Rupa dan Desain |
| RUP-01 Unsur rupa, prinsip desain, dan gaya seni rupa | Prinsip desain | X | Buku X Bab I — Mendalami Unsur, Prinsip, dan Gaya Seni Rupa dan Desain |
| RUP-01 Unsur rupa, prinsip desain, dan gaya seni rupa | Gaya seni rupa dan klasifikasi seni | X | Buku X Bab I — Mendalami Unsur, Prinsip, dan Gaya Seni Rupa dan Desain |
| RUP-02 Konsep berkarya: design thinking | Konsep dan tahapan design thinking | X | Buku X Bab II — Mengenal Design Thinking untuk Menemukan Gagasan dalam Berkarya |
| RUP-02 Konsep berkarya: design thinking | Menemukan gagasan dari isu dan pengalaman | X | Buku X Bab II — Mengenal Design Thinking untuk Menemukan Gagasan dalam Berkarya |
| RUP-02 Konsep berkarya: design thinking | Menyusun gagasan secara kolaboratif | X | Buku X Bab II — Mengenal Design Thinking untuk Menemukan Gagasan dalam Berkarya |
| RUP-03 Jenis-jenis karya dan fungsi karya | Karya seni rupa dua dimensi | X | Buku X Bab III — Ragam Medium Seni Rupa |
| RUP-03 Jenis-jenis karya dan fungsi karya | Teknik lukis, cetak, dan ragam hias | X | Buku X Bab III — Ragam Medium Seni Rupa |
| RUP-03 Jenis-jenis karya dan fungsi karya | Fungsi karya seni rupa | X | Tidak ada bab khusus — lihat §1.6 |
| RUP-04 Karakteristik alat, bahan, dan teknik | Potensi alat dan bahan di lingkungan sekitar | X | Buku X Bab IV — Eksperimen dengan Ragam Medium: Teknik dan Bahan |
| RUP-04 Karakteristik alat, bahan, dan teknik | Eksperimen teknik dan bahan dua dimensi | X | Buku X Bab IV — Eksperimen dengan Ragam Medium: Teknik dan Bahan |
| RUP-04 Karakteristik alat, bahan, dan teknik | Manipulasi dan kombinasi bahan/teknik | X | Buku X Bab IV — Eksperimen dengan Ragam Medium: Teknik dan Bahan |
| RUP-05 Apresiasi seni dan umpan balik | Struktur presentasi karya | X | Buku X Bab V — Bercerita tentang Karya untuk Mendapat Umpan Balik |
| RUP-05 Apresiasi seni dan umpan balik | Memberi dan menerima umpan balik | X | Buku X Bab V — Bercerita tentang Karya untuk Mendapat Umpan Balik |
| RUP-05 Apresiasi seni dan umpan balik | Merefleksikan karya diri sendiri dan teman sekelas | X | Buku X Bab V — Bercerita tentang Karya untuk Mendapat Umpan Balik |
| RUP-06 Karya seni rupa yang berdampak | Karya yang berbicara: pesan dari isu dan pengalaman | X | Buku X Bab VI — Karya yang Berbicara |
| RUP-06 Karya seni rupa yang berdampak | Kritik seni dan ulasan karya | X | Buku X Bab VI — Karya yang Berbicara |
| RUP-06 Karya seni rupa yang berdampak | Makna karya bagi diri dan lingkungan sekitar | X | Buku X Bab VI — Karya yang Berbicara |
| RUP-07 Perancangan desain komunikasi visual | Unsur rupa dan prinsip perancangan desain | XI | Buku XI Bab I — Perancangan Desain Komunikasi Visual |
| RUP-07 Perancangan desain komunikasi visual | Design thinking untuk perancangan poster | XI | Buku XI Bab I — Perancangan Desain Komunikasi Visual |
| RUP-07 Perancangan desain komunikasi visual | Membuat poster ilustrasi dan laporan karya | XI | Buku XI Bab I — Perancangan Desain Komunikasi Visual |
| RUP-08 Seni rupa tradisi dua dimensi | Ragam hias dan ornamen geometri serta organis | XI | Buku XI Bab II — Seni Rupa Tradisi Dua Dimensi |
| RUP-08 Seni rupa tradisi dua dimensi | Merancang motif dan desain pola | XI | Buku XI Bab II — Seni Rupa Tradisi Dua Dimensi |
| RUP-08 Seni rupa tradisi dua dimensi | Batik: mencanting dan pewarnaan | XI | Buku XI Bab II — Seni Rupa Tradisi Dua Dimensi |
| RUP-09 Seni rupa ekspresi personal | Ekspresi personal dua dimensi: menggambar dan nirmana | XI | Buku XI Bab III — Seni Rupa Ekspresi Personal |
| RUP-09 Seni rupa ekspresi personal | Ekspresi personal tiga dimensi: patung | XI | Buku XI Bab III — Seni Rupa Ekspresi Personal |
| RUP-09 Seni rupa ekspresi personal | Mengeksplorasi alat, bahan, dan teknik ekspresi personal | XI | Buku XI Bab III — Seni Rupa Ekspresi Personal |
| RUP-10 Publikasi dan apresiasi seni rupa | Manajemen pameran seni rupa | XI | Buku XI Bab IV — Publikasi dan Apresiasi Seni Rupa |
| RUP-10 Publikasi dan apresiasi seni rupa | Penataan karya dan ruang pameran | XI | Buku XI Bab IV — Publikasi dan Apresiasi Seni Rupa |
| RUP-10 Publikasi dan apresiasi seni rupa | Apresiasi dan penilaian karya seni rupa | XI | Buku XI Bab IV — Publikasi dan Apresiasi Seni Rupa |
| RUP-11 Ekspedisi visual | Mengamati unsur rupa pada objek di lingkungan sekitar | XII | Buku XII Bab I — Ekspedisi Visual |
| RUP-11 Ekspedisi visual | Mendokumentasi dan membuat sketsa pengamatan | XII | Buku XII Bab I — Ekspedisi Visual |
| RUP-11 Ekspedisi visual | Menyajikan dan menanggapi hasil pengamatan visual | XII | Buku XII Bab I — Ekspedisi Visual |
| RUP-12 Bercerita dengan seni rupa | Ilustrasi naratif: buku bergambar dan komik | XII | Buku XII Bab II — Bercerita dengan Seni Rupa |
| RUP-12 Bercerita dengan seni rupa | Teknik dan alat menggambar ilustrasi | XII | Buku XII Bab II — Bercerita dengan Seni Rupa |
| RUP-12 Bercerita dengan seni rupa | Menciptakan buku bergambar, komik, atau reliefboard | XII | Buku XII Bab II — Bercerita dengan Seni Rupa |
| RUP-13 Seni rupa di ruang publik | Jenis dan fungsi seni rupa di ruang publik | XII | Buku XII Bab III — Seni Rupa di Ruang Publik |
| RUP-13 Seni rupa di ruang publik | Potensi alat dan bahan dari lingkungan sekitar | XII | Buku XII Bab III — Seni Rupa di Ruang Publik |
| RUP-13 Seni rupa di ruang publik | Kolaborasi dan proyek seni rupa ruang publik | XII | Buku XII Bab III — Seni Rupa di Ruang Publik |
| RUP-14 Apresiasi dan pameran seni rupa | Kritik seni: Chapman, Feldman, dan Soedarso | XII | Buku XII Bab IV — Apresiasi dan Pameran Seni Rupa |
| RUP-14 Apresiasi dan pameran seni rupa | Merancang dan melaksanakan pameran seni rupa | XII | Buku XII Bab IV — Apresiasi dan Pameran Seni Rupa |
| RUP-14 Apresiasi dan pameran seni rupa | Merefleksikan karya dengan kosakata seni rupa yang tepat | XII | Buku XII Bab IV — Apresiasi dan Pameran Seni Rupa |

Catatan:

- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas) — kecuali RUP-03 "Fungsi karya seni rupa" yang tidak punya bab khusus di kelas mana pun. Di Langkah 2 alur chat, tiap sub-materi ditulis dengan kelas dan Bab-nya, mis. "(Kelas X Bab I — Mendalami Unsur, Prinsip, dan Gaya Seni Rupa dan Desain)" atau "(Kelas XII Bab III — Seni Rupa di Ruang Publik)".
- **Bab gabungan.** Buku X Bab I memuat unsur rupa, prinsip desain, dan gaya seni rupa sekaligus; Buku X Bab III memuat jenis karya dua dimensi sekaligus teknik lukis, cetak, dan ragam hias; Buku XI Bab III memuat ekspresi personal dua dimensi sekaligus tiga dimensi; Buku XII Bab IV memuat kritik seni sekaligus perancangan pameran — karena itu beberapa sub-materi merujuk ke Bab yang sama, dengan bagian yang berbeda.

## 2. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu artistik (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri unsur rupa, perumusan pertanyaan apresiasi, atau penyusunan gagasan berkarya.<br>- Penilaian diri (*self-assessment*) atas karya sendiri, metakognisi, atau pengisian jurnal refleksi proses kreatif.<br>- Kegiatan mengamati karya dengan hening dan penuh perhatian, atau mendengarkan penjelasan teman dengan asertif saat kritik karya. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep seni rupa dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksperimen dengan alat dan bahan di sekitar, eksplorasi media dan bahan lokal (bambu, tanah liat, kain perca, pewarna alami), atau penyelidikan isu sosial-ekologis lewat karya (misalnya mural kebersihan lingkungan, poster kampanye).<br>- Menjawab tantangan riil dunia profesional (misal: berperan sebagai desainer grafis, kurator pameran, atau ilustrator buku anak). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Menggambar dari alam, eksplorasi media dan bahan lokal, atau permainan peran (role-play sebagai kurator atau seniman).<br>- Pembuatan produk kreatif berkelompok (poster, mural kelas, pameran karya *Gallery Walk*).<br>- Diskusi interaktif dan kritik karya yang menyenangkan menggunakan perangkat digital/aplikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Seni Rupa |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena visual yang unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan seni rupa dari berbagai sumber.<br>4. Murid mengorganisasikan informasi dasar tentang unsur rupa dan prinsip desain secara mandiri. | - *"Amati lukisan Affandi ini. Apa yang kalian rasakan? Unsur rupa apa yang paling menonjol dan mengapa?"*<br>- *"Mari kita identifikasi unsur rupa apa saja yang tampak pada kain batik di depan kelas ini."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep seni rupa ke dalam situasi berkarya yang baru atau nyata.<br>2. Melakukan praktik berkarya / eksperimen teknik dan bahan untuk memecahkan masalah desain.<br>3. Berpikir kritis mengolah hasil pengamatan dan eksperimen (tabel pengamatan, sketsa, dokumentasi foto) menjadi pola hubungan unsur rupa dan kesan visual.<br>4. Berkolaborasi membangun solusi inovatif berupa karya seni rupa orisinal. | - *"Gunakan hasil pengamatan unsur rupa pada benda-benda di sekitar sekolah untuk merancang sketsa poster kampanye kebersihan lingkungan kalian!"*<br>- *"Rancanglah motif ragam hias dari ornamen geometri dan organis untuk kain batik kelompok kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan karya, solusi desain, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan komposisi pada sketsa kalian!"*<br>- *"Tuliskan komitmen kalian untuk terus mengamati dan mengapresiasi karya seni rupa di sekitar kalian, lalu tempelkan di Papan Komitmen Kelas!"* |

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
         - Memantik keingintahuan artistik
         - Menghubungkan isu autentik (mis. karya di ruang publik sekitar)
         - Membangun fokus emosional awal lewat pengamatan karya

┌──────────────────────────────────────────────┐
│                  SINTAKS 2-4                 │
│    Penyelidikan / Eksperimen / Olah Data     │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / MENGGEMBIRAKAN ]
         - Praktik berkarya / eksperimen teknik dan bahan lokal
         - Uji gagasan desain secara kolaboratif
         - Menemukan pola unsur rupa dan prinsip desain (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
         [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi proses berkarya dan hasil karya
         - Penilaian diri & Metakognisi (jurnal proses kreatif)
         - Menanamkan nilai apresiasi & komitmen berkarya
```

---

## 3. MASTER PROMPT 1: GENERATE TP (TUJUAN PEMBELAJARAN)

Aturan merumuskan TP Seni Rupa (ikuti pola TP di `references/tp-cache.json`):

1. 3–5 TP per sub-materi, berjenjang (scaffolding). Jumlah TP mengikuti keluasan dan kedalaman sub-materi — 3 TP untuk sub-materi yang fokus tunggal, 4 TP bila ada dua aspek/kompetensi berbeda yang tidak tertampung 3 TP. Jangan menambah TP hanya demi variasi: tiap TP tambahan harus menutup celah kompetensi nyata dari CP.
   - **TP1 — Memahami:** mengidentifikasi / menjelaskan / membedakan — murid memahami konsep dan mengenali unsur rupanya.
   - **TP2 — Mengaplikasi:** menerapkan / mendemonstrasikan / membuat / menyajikan / mendokumentasikan — murid memakai konsep pada praktik berkarya.
   - **TP3 — Menganalisis/Merefleksi:** menganalisis / membandingkan / mengevaluasi / merefleksikan — murid menilai, membandingkan, dan merefleksikan hasil.
   - **TP4 — Aspek tambahan + penciptaan/penyajian:** aspek kedua sub-materi dan TP penutup berupa penciptaan karya atau penyajian di depan kelas.
2. Format baku satu kalimat: `Murid [mampu] + kata kerja operasional + lingkup materi + melalui + keterampilan proses/konteks.` Panjang kisaran 14–25 kata. Semua TP diawali "Murid" dan **wajib mengandung kata "melalui"**.
3. Kata kerja operasional (KKO) utamakan C4–C6 (menganalisis, mengevaluasi, menciptakan, merancang, mengombinasikan) dengan fondasi C2–C3 di TP1; kata kerja baku elemen (lihat §1.3) harus muncul sesuai elemennya.
4. Klausa "melalui ..." memakai proses berkarya rupa, bukan proses sains: pengamatan dan pendokumentasian foto, analisis contoh karya, diskusi kelompok, presentasi, latihan praktik, pembuatan sketsa, eksplorasi garis/bentuk/warna, pembuatan kolase dari bahan bekas, penyusunan peta klasifikasi, curah pendapat, musyawarah kelompok, pembuatan laporan analisis, praktik menggambar di lapangan, penulisan refleksi, penyusunan proposal proyek.
5. TP tidak memisahkan aspek kognitif dan proses — keduanya menyatu dalam satu kalimat. TP harus sesuai CP elemennya dan kedalaman Buku Panduan Guru Seni Rupa Kelas X–XII.
6. Jangan menulis TP generik tanpa rujukan materi (nama unsur rupa, nama prinsip desain, nama teknik, nama ornamen, nama metode kritik, nama jenis karya) bila CP atau buku menyebutkannya secara spesifik.
7. TP harus selaras dengan gradasi taksonomi Pengalaman Belajar (§2B):
   - **TP 1:** berorientasi pada tahap "Memahami" (C2–C4) melalui eksplorasi dan pengamatan dasar unsur rupa, prinsip desain, atau karya.
   - **TP 2 s.d. TP terakhir:** berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4–C6) melalui penyelidikan berkarya, eksperimen teknik dan bahan, serta penciptaan karya nyata — dengan TP terakhir menekankan refleksi dan aksi nyata (mis. merefleksikan karya dan merumuskan tindak lanjut atau karya lanjutan yang berdampak bagi lingkungan sekitar).

## 4. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

### 4.1 Komponen administrasi & identitas modul

Ikuti `references/layout-standard.md`: judul "RENCANA PEMBELAJARAN" saja (tanpa topik); tabel identitas 2 kolom TANPA warna (tanpa shading dan tanpa border terlihat) dengan 7 baris berurutan — Satuan Pendidikan: [nama sekolah — jawaban Langkah 0], Mata Pelajaran: Seni Rupa, Kelas / Fase ("X / Fase E" atau "XI / Fase F" / "XII / Fase F"), Alokasi Waktu ("[n] Pertemuan ( [JP] JP @ 45 Menit )"), Topik, Sub-Materi Esensial, Rujukan Buku — kolom 1 label (bold), kolom 2 nilai; tanpa baris header; tabel identifikasi 3 kolom × 8 baris — baris 0 header Komponen | Sub-komponen | Uraian — (Dimensi Profil Lulusan; Desain Pembelajaran: Tujuan Pembelajaran, Praktik Pedagogis, Kemitraan Pembelajaran, Lingkungan Pembelajaran, Pemanfaatan Digital; Asesmen Pembelajaran: Detail Asesmen — Asesmen Awal, Formatif, Sumatif).

### 4.2 Struktur utama skenario aktivitas pembelajaran

- Tabel aktivitas per pertemuan memakai TEPAT 3 kolom: **Tahap | Durasi | Detail Kegiatan** (kolom Tahap di-merge vertikal per kelompok tahap). TIDAK ada kolom "Pengalaman Belajar".
- Label pengalaman belajar (MEMAHAMI / MENGAPLIKASI / MEREFLEKSI) + prinsip (BERKESADARAN / BERMAKNA / MENGGEMBIRAKAN) ditulis bold-italic inline di awal tiap blok kegiatan, tepat di bawah baris sintaks model.
- Setiap blok kegiatan: bullet Guru dan Murid yang detail, sertakan contoh dialog instruksi guru, akhiri dengan tag dimensi italic. Bullet memakai list Word asli dengan hanging indent — lihat layout-standard.md.
- **Prinsip Pemetaan Pengalaman (Modul 3.2):** ikuti Kerangka Teoritis §2C — sintaks awal model → MEMAHAMI + BERKESADARAN; sintaks tengah → MENGAPLIKASI + BERMAKNA/MENGGEMBIRAKAN; sintaks akhir → MEREFLEKSI + BERKESADARAN.
- **Logika wajib (Modul 3.1 & 3.2):** Tahap Pendahuluan / Orientasi wajib memicu Pengalaman "MEMAHAMI" dan Prinsip "BERKESADARAN". Tahap Penyelidikan / Eksperimen / Praktik Berkarya wajib memicu Pengalaman "MENGAPLIKASI" dan Prinsip "BERMAKNA" serta "MENGGEMBIRAKAN" melalui aktivitas berkarya yang interaktif. Tahap Penutup / Evaluasi / Refleksi Diri wajib memicu Pengalaman "MEREFLEKSI" dan Prinsip "BERKESADARAN" melalui evaluasi karya, metakognisi, dan komitmen apresiasi murid.
- Sintaks model yang tidak muat satu pertemuan ditulis eksplisit bersambung ke pertemuan berikutnya; bila sintaks belum tuntas, lanjutkan model yang sama. JANGAN buat bagian/tabel analisa tersendiri sebelum skenario.
- Contoh konteks Seni Rupa SMA untuk kegiatan: pengamatan unsur rupa pada benda di sekitar dan dokumentasi foto, eksplorasi garis/bentuk/warna lewat sketsa dan kolase bahan bekas, analisis gaya karya seniman Indonesia dan mancanegara, design thinking untuk menemukan gagasan dari isu lingkungan, eksperimen teknik lukis/cetak/ragam hias dan manipulasi bahan, presentasi karya dengan kosakata seni rupa dan umpan balik, perancangan poster isu sosial, merancang motif ragam hias dan membatik, menggambar dan nirmana, membuat patung dari bahan sekitar, manajemen dan penataan pameran, ekspedisi visual dan sketsa lapangan, ilustrasi naratif berupa buku bergambar dan komik, proyek mural dan karya ruang publik, kritik seni dan ulasan karya.

### 4.3 Lampiran instrumen evaluasi / asesmen utuh

- **Asesmen Awal:** pertanyaan pemantik (mis. benda di sekitar yang paling menarik secara visual, pengalaman membuat karya, karya seni rupa yang pernah dilihat di ruang publik).
- **Asesmen Formatif:** LKPD (identifikasi unsur rupa, analisis gaya dan fungsi karya, analisis poster dan ilustrasi), rubrik observasi (praktik berkarya, diskusi apresiasi, kerja kelompok), rubrik produk kreatif (sketsa, kolase, poster, batik, patung, buku bergambar, mural), jurnal refleksi mandiri (jurnal proses kreatif dan ekspedisi visual).
- **Asesmen Sumatif (segmen penutup pertemuan terakhir, 30–40 menit):** minimal 3 soal Pilihan Ganda Kontekstual (HOTS) berbasis contoh karya nyata + kunci + pembahasan, ATAU minimal 2 esai studi kasus + rubrik SOLO 0–4, sesuai pilihan user di langkah 7. Produk (poster, batik, patung, buku bergambar, karya ruang publik, dokumentasi pameran) dapat menjadi bentuk sumatif bila dipilih sebagai produk.
- Asumsi yang selalu dicantumkan: ketuntasan 75 dan komposisi nilai 40% produk + 60% tes HOTS (dapat disesuaikan).
- **Pola asesmen terintegrasi:** formatif di penutup tiap pertemuan; sumatif sebagai segmen penutup pertemuan terakhir, BUKAN pertemuan tersendiri. Aturan kata terlarang: lihat `SKILL.md` bagian Operating Rules — kata itu tidak ditulis di file skill ini dengan sengaja.

## 5. LOGIC SUGGESTION SYSTEM (generik)

- Rekomendasi model per TP berdasarkan kata kerja (lihat `SKILL.md` langkah 5): menganalisis/menyelidiki → Inquiry; memecahkan masalah nyata → PBL; menghasilkan produk/karya → PjBL; menemukan konsep/unsur rupa → Discovery; kerja kelompok/berbagi peran → Cooperative.
- Saran profil per model: Inquiry → Penalaran Kritis + Kolaborasi; PBL → Penalaran Kritis + Komunikasi + Kewargaan; PjBL → Kreativitas + Kolaborasi + Kemandirian; Cooperative → Kolaborasi + Komunikasi.
- Saran profil/asesmen per materi tersimpan di `references/tp-cache.json` (field `suggested_profil`, `suggested_asesmen_formatif`, `suggested_asesmen_sumatif`); dimensi Penalaran Kritis dominan pada RUP-01, RUP-03, RUP-07, RUP-11, dan RUP-14; Kreativitas dominan pada RUP-02, RUP-04, RUP-08, RUP-09, dan RUP-12; Keimanan dan Ketakwaan serta Kewargaan dominan pada RUP-06 dan RUP-13.
- Dropdown dinamis: pilih materi → tampilkan sub-materi → otomatis tampilkan TP dari cache (3–4 TP sesuai sub-materi; jangan generate ulang).
