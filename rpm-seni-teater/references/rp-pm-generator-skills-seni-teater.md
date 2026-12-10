# RP PM GENERATOR — SENI TEATER SMA (FASE E/F)

Panduan database dan logika pembuatan RP PM Seni Teater SMA Fase E (Kelas X) dan Fase F (Kelas XI–XII). Pola mengikuti skill RPM yang sudah ada; isi mengikuti CP Seni Teater Fase E/F (BSKAP 046/H/KR/2025, Lampiran II Bagian XVIII.4 — diverifikasi langsung terhadap teks resmi, 10 Des 2026), Pemetaan Materi Esensial Panduan Mata Pelajaran Seni Teater Fase D dan E (BSKAP 2025, Revisi 3), dan isi penuh Buku Panduan Guru Seni Teater Kelas X–XII.

Sumber data: `references/tp-cache.json` adalah SATU-SATUNYA sumber kebenaran database (materi, sub-materi, cp_target, TP, saran profil, saran asesmen). File ini TIDAK menduplikasi database — hanya berisi aturan pembuatan TP dan RP PM. **Pilihan penyimpanan saran (mengikuti pola skill Matematika SMP):** `suggested_profil`, `suggested_asesmen_formatif`, dan `suggested_asesmen_sumatif` tersimpan di `references/tp-cache.json` per materi — BUKAN di file prompt ini. File ini hanya menjelaskan cara memakainya (§6).

## 1. DATABASE FASE E/F SENI TEATER & INTEGRASI CP

### 1.1 Lima materi (elemen CP Fase E/F)

CP Seni Teater Fase E dan Fase F (BSKAP 046/H/KR/2025, Lampiran II Bagian XVIII.4 — diverifikasi langsung terhadap teks resmi 10 Des 2026) terdiri dari 5 elemen — Mengalami (Experiencing); Merefleksikan (Reflection); Berpikir dan Bekerja Artistik (Thinking and Working Artistically); Menciptakan (Making/Creating); Berdampak (Impacting). **Kelima elemen dipakai sebagai materi skill ini (TEA-01 s.d. TEA-05)** — pengelompokan ini selaras dengan Pemetaan Materi Esensial Panduan, yang juga menyusun materi esensial per elemen. Penomoran elemen CP bukan urutan pembelajaran — urutan TEA-01 s.d. TEA-05 di bawah ini hanya penomoran database.

| Kode | Materi | CP Fase E + Fase F (ringkas, dari 046/H/KR/2025 Bag. XVIII.4) |
|---|---|---|
| TEA-01 | Mengalami (Experiencing) | Fase E: menginterpretasi dialog atau naskah dengan ragam teater bergenre propaganda, serta tokoh dan perwatakannya berdasar analisis karakteristik dan sosiologis untuk menunjang pesan/isu cerita secara realis. Fase F: menerapkan teknik keaktoran melalui bahasa tubuh, mimik wajah dan vokal untuk menunjukkan kepekaan terhadap persoalan sosial, dan eksplorasi komunikasi nonverbal; melakukan pengamatan mengenai ragam teknik/genre teater, ide penokohan dan peristiwa yang berasal dari karya profesional sebagai inspirasi dalam memproduksi dan menampilkan pertunjukan secara berkolaborasi dengan memanfaatkan platform digital. |
| TEA-02 | Merefleksikan (Reflection) | Fase E dan Fase F (redaksi sama): mengapresiasi dan memberikan umpan balik mengenai pesan, kualitas akting, tata artistik, teknologi, dan elaborasi genre pada suatu karya, dengan menggunakan kosakata seni teater yang tepat dan argumentasi berdasarkan teori yang dipelajari. Fase E menambahkan: menganalisis pengalaman, latar belakang, dan ingatan emosi tokoh yang diperankan atau proses eksperimen dengan ragam teknik/genre teater. |
| TEA-03 | Berpikir dan Bekerja Artistik (Thinking and Working Artistically) | Fase E: mengeksplorasi berbagai peran dan tata artistik panggung yang sesuai dengan cerita/genre yang dipertunjukkan di panggung maupun secara digital. Fase F: merancang tata artistik berdasarkan peran dan cerita untuk produksi. |
| TEA-04 | Menciptakan (Making/Creating) | Fase E: mengeksplorasi beragam peran realis, penulisan naskah orisinal, dan penyusunan cerita/alur pertunjukan yang memperlihatkan kejelasan alur dan dinamika cerita/emosi. Fase F: menciptakan peran baru, naskah orisinal, dan menyusun kembali cerita/alur pertunjukan yang memperlihatkan kejelasan alur dan dinamika cerita/emosi di panggung maupun secara digital. |
| TEA-05 | Berdampak (Impacting) | Fase E: menghasilkan naskah atau pertunjukan berdasarkan minat, pengetahuan, peristiwa aktual, pengalaman, empati, kreativitas, dan respons terhadap isu sosial dalam masyarakat. Fase F: sama, tetapi respons terhadap ragam topik yang dipilihnya, sehingga memberi dampak positif bagi dirinya dan lingkungan sekitarnya. |

Tiap materi berisi sub-materi esensial dari CP + Pemetaan Panduan + Bab Buku Panduan Guru — total 38 sub-materi (Mengalami 9, Merefleksikan 6, Berpikir dan Bekerja Artistik 7, Menciptakan 8, Berdampak 8), masing-masing 3–4 TP sesuai keluasan dan kedalaman sub-materi — total 133 TP. Urutan sub-materi di dalam cache adalah alfabetis (seperti skill Matematika SMP); urutan pembelajaran mengikuti urutan Bab buku di §1.2.

**CATATAN PENTING — Panduan Teater hanya sampai Fase E.** Panduan Mata Pelajaran Seni Teater (BSKAP 2025, Revisi 3, 126 hlm) berjudul "Fase D dan E" — **tidak ada Panduan Seni Teater Fase F**. Karena itu materi Fase F skill ini TIDAK bersumber dari Panduan, melainkan langsung dari CP 046/H/KR/2025 Bagian XVIII.4 butir 6.1–6.5, contoh ATP Fase F di Panduan (hlm. 70–72, dengan kolom Kelas XI dan Kelas XII), dan ATP di Buku Panduan Guru Kelas XI dan XII. Dua celah Panduan yang perlu diketahui guru: (1) bagian Penyusunan ATP Panduan (hlm. 64–72) memuat tabel ATP Fase B, Fase C, Fase D, dan Fase F — **tabel ATP Fase E tidak ada**; (2) bagian Pemetaan Materi Esensial Fase E hanya menguraikan rinci tiga elemen pertama (a. Mengalami, b. Merefleksikan, c. Berpikir dan Bekerja Artistik) — elemen Menciptakan dan Berdampak Fase E hanya tercantum di Tabel 2 Pemetaan, tanpa uraian rinci. Detail Fase E karena itu diambil dari CP + Buku Panduan Guru Kelas X.

Keputusan pemetaan yang perlu diketahui:

- **Teknik keaktoran muncul di tiga kelas dengan kedalaman berbeda.** Kelas X Bab III: dasar olah tubuh/mimik/vokal + interpretasi naskah propaganda. Kelas XI Bab II: penerapan teknik keaktoran dalam pertunjukan monolog (ATP XI butir 8, Semester I). Kelas XII Bab 3: eksplorasi gaya — monolog, teater gerak, musikalisasi puisi, teater boneka, teater musikal. Ketiganya sub-materi terpisah dengan TP berbeda. Contoh ATP Fase F Panduan menempatkan teknik keaktoran di Kelas XI, tetapi Buku X sudah mengajarkannya di Semester II Kelas X — dipakai buku (lihat `_tidak_pasti` di `references/semester-map.json`).
- **Penulisan naskah orisinal muncul di Kelas XI dan Kelas XII.** Kelas XI Bab I: menyusun naskah orisinal berdasarkan isu sosial (lakon/monolog). Kelas XII Bab 2: menulis naskah teater orisinal — ide, alur plot, latar/tokoh/karakter, dialog, penyempurnaan naskah (naskah teater musikal). Contoh ATP Fase F Panduan menempatkan penciptaan peran baru dan penyusunan kembali cerita/alur di Kelas XI, tetapi Buku Panduan Guru mengajarkannya di kedua kelas dengan kedalaman berbeda — dipakai buku.
- **Teater propaganda tidak punya sub-bab khusus di Buku X.** CP Fase E 5.1 menuntut "ragam teater bergenre propaganda", tetapi Buku X Bab III (Studi Keaktoran) tidak punya sub-bab khusus berjudul propaganda — TP interpretasi dialog/naskah propaganda dipakai dari CP + pendalaman naskah Bab III (6 kemunculan kata "propaganda" di Buku X). Dokumen RPM TIDAK BOLEH mengarang bab yang tidak ada.
- **Apresiasi dan umpan balik muncul di tiga kelas.** Kelas X Bab IV (apresiasi karya), Kelas XI (butir ATP XI ke-14, Semester II), Kelas XII Bab 1 (apresiasi karya profesional: musikal, kabaret, teatrikalisasi puisi). Sub-materi XII Bab 1 adalah pendalaman apresiasi pada karya profesional, bukan pengulangan.
- **Jumlah TP mengikuti keluasan sub-materi:** 3 TP untuk sub-materi fokus tunggal (mis. konsep teater; eksperimen dua gaya; manajemen produksi); 4 TP bila ada dua aspek/kompetensi berbeda (mis. teknik keaktoran; tata artistik; menulis naskah); tidak ada sub-materi 5 TP pada skill ini.

### 1.2 Alur pembelajaran per kelas (urutan Bab Buku Panduan Guru — bukan ATP mengikat)

Buku Panduan Guru adalah rujukan utama karena **tidak ada Buku Siswa Seni Teater SMA Kurikulum Merdeka** di katalog SIBI — yang ada hanya Buku Panduan Guru per cabang per kelas (lihat §1.5). Alur di bawah ini disusun dari urutan Bab Buku Panduan Guru; bila contoh ATP Panduan dan buku berbeda kelas (lihat `_tidak_pasti` di `references/semester-map.json`), dipakai buku.

- **Kelas X (Fase E, 4 bab):** Bab I Selisik Teater → Bab II Menciptakan Lakon → Bab III Studi Keaktoran → Bab IV Mempersiapkan Pementasan. Semester 1: Bab I–II; Semester 2: Bab III–IV (sesuai ATP Buku X).
- **Kelas XI (Fase F, 4 bab):** Bab I Lakon → Bab II Mementaskan Monolog → Bab III Teater Tradisional Indonesia → Bab IV Teater Kontemporer. Semester 1: Bab I–II (butir ATP 1–8); Semester 2: Bab III–IV (butir ATP 9–14).
- **Kelas XII (Fase F, 4 bab):** Bab 1 Mengapresiasi Seni Teater → Bab 2 Menulis Naskah Teater → Bab 3 Teknik Pemeranan melalui Eksplorasi Pementasan Teater → Bab 4 Memproduksi Pementasan Teater Musikal. Semester 1: Bab 1–2; Semester 2: Bab 3–4 (asumsi urutan Bab — ATP Buku XII tidak membagi semester, lihat `_tidak_pasti`).

### 1.3 Jenjang kata kerja operasional

Tidak ada tabel taksonomi tersendiri di CP Seni Teater; jenjang di bawah ini dirumuskan dari kata kerja CP per elemen dan jenjang Bloom:

- C2 Memahami: menjelaskan, mengidentifikasi, membedakan, menyatakan.
- C3 Mengaplikasi: menerapkan, melakukan, menyusun, menggunakan, memainkan.
- C4 Menganalisis: menganalisis, membandingkan, menginterpretasi, mengevaluasi.
- C5 Mengevaluasi: mengevaluasi, menilai, mengapresiasi, memberikan umpan balik.
- C6 Mencipta: menciptakan, merancang, menulis naskah, memproduksi, mementaskan.

Kata kerja baku per elemen sudah ada di CP: Mengalami — menginterpretasi, menerapkan, melakukan pengamatan; Merefleksikan — mengapresiasi, memberikan umpan balik, menganalisis; Berpikir dan Bekerja Artistik — mengeksplorasi, merancang; Menciptakan — menciptakan, menyusun, menulis; Berdampak — menghasilkan, menyajikan, mementaskan.

### 1.4 Konsep dan istilah kunci per materi (untuk ketepatan isi dokumen)

- Mengalami: teater sebagai cermin kehidupan/masyarakat; perkembangan teater (Yunani Kuno, teater modern); drama vs teater; teater propaganda; unsur keaktoran (unsur luar, unsur dalam, kecerdasan aktor); olah tubuh, olah mimik wajah, olah vokal, teknik pernapasan; analisis tokoh isiologis (fisik), psikologis (watak), sosiologis (hubungan sosial); teater tradisional Indonesia (lenong, ruang keakraban, cerita unik, akting berani malu, spontanitas); teater Barat (teater fisik, teater Brecht); teater kontemporer; teater musikal, teater kabaret, teatrikalisasi puisi; repertoar.
- Merefleksikan: kosakata seni teater (penyutradaraan, kostum, lighting, tata artistik); apresiasi pertunjukan; umpan balik konstruktif; elaborasi genre; analisis pengalaman dan ingatan emosi tokoh; isu sosial dalam cerita; evaluasi proses berkarya.
- Berpikir dan Bekerja Artistik: tata artistik panggung (tata panggung, tata cahaya, tata busana, tata rias, tata suara/musik, properti, multimedia); tim artistik dan tim produksi; manajemen produksi; desain produksi pementasan; maket/miniatur panggung; konsep pertunjukan; setting, kostum, properti; platform digital dan live streaming.
- Menciptakan: sinopsis lakon; struktur lakon (struktur dan tekstur); jenis lakon; kerangka lakon; dramatic reading (pembacaan dramatik); naskah orisinal; ide dan tema; kerangka dan alur plot; latar, tokoh, dan karakter; dialog; struktur dramatik (teori Gustav Freytag); eksperimen dua gaya seni teater; monolog; teater gerak; musikalisasi puisi; teater boneka.
- Berdampak: karya teater tentang isu sosial (perundungan, kenakalan remaja, bahaya narkoba, kemiskinan, bencana alam); pementasan di lingkungan sekolah dan masyarakat; respons audiens; nilai-nilai budaya; teater musikal (mengolah ide kreatif, merancang karya, menata elemen pertunjukan, mengemas pertunjukan, uji coba, pementasan karya).

### 1.5 Catatan keselarasan dengan Buku Panduan Guru (verifikasi 10 Des 2026)

- **Tidak ada Buku Siswa Seni Teater SMA Kurikulum Merdeka.** Katalog SIBI (`api.buku.cloudapp.web.id/katalog/books`, 1.669 entri, diakses 10 Des 2026) tidak memuat satu pun Buku Siswa Seni Teater SMA — yang ada hanya Buku Panduan Guru per kelas (SIBI id 3347 Kelas X, 3689 Kelas XI, 3993 Kelas XII). Karena itu seluruh rujukan bab skill ini memakai Buku Panduan Guru, mengikuti pola SMP Seni Tari. Seri K13 lama tidak dipakai karena bukan Kurikulum Merdeka.
- **Kelas X — Panduan Guru Seni Teater untuk SMA/MA/SMK/MAK Kelas X (Edisi Revisi)** (E. Sumadiningrat, Rahmah Purwahida; 2023; 264 hlm PDF), 4 bab: Bab I Selisik Teater; Bab II Menciptakan Lakon; Bab III Studi Keaktoran; Bab IV Mempersiapkan Pementasan. ATP Buku X membagi Semester I (Bab I–II) dan Semester II (Bab III–IV).
- **Kelas XI — Panduan Guru Seni Teater untuk SMA/MA Kelas XI (Edisi Revisi)** (Muhamad Habib, Intan Sari Ramdhani; 2024; 248 hlm PDF), 4 bab: Bab I Lakon; Bab II Mementaskan Monolog; Bab III Teater Tradisional Indonesia; Bab IV Teater Kontemporer. ATP Buku XI membagi Semester I (butir 1–8) dan Semester II (butir 9–14).
- **Kelas XII — Panduan Guru Seni Teater untuk SMA/MA Kelas XII (Edisi Revisi)** (Rano Sumarno, Muhamad Habib; 2025; 320 hlm PDF), 4 bab: Bab 1 Mengapresiasi Seni Teater; Bab 2 Menulis Naskah Teater; Bab 3 Teknik Pemeranan melalui Eksplorasi Pementasan Teater; Bab 4 Memproduksi Pementasan Teater Musikal. ATP Buku XII tidak membagi semester — penugasan semester mengikuti urutan Bab (Bab 1–2 Ganjil, Bab 3–4 Genap) sebagai asumsi awal.
- **Panduan Mata Pelajaran Seni Teater Fase D dan E** (BSKAP 2025, Revisi 3, 126 hlm) — judulnya menegaskan cakupan Fase D dan E saja; **tidak ada Panduan Seni Teater Fase F**. Pemetaan Materi Esensial (hlm. 16–21) dan contoh ATP Fase D (hlm. 67–69) serta Fase F (hlm. 70–72) dibaca langsung dari teks lengkap. Perbedaan yang perlu diketahui guru: contoh ATP Fase F Panduan menempatkan teknik keaktoran dan penciptaan peran baru/naskah orisinal di Kelas XI, tetapi Buku Panduan Guru mengajarkan teknik keaktoran di Kelas X Bab III, Kelas XI Bab II, dan Kelas XII Bab 3, serta penulisan naskah orisinal di Kelas XI Bab I dan Kelas XII Bab 2 — dipakai buku.
- **Buku vs contoh ATP Panduan — dipakai buku (lihat `_tidak_pasti` semester-map.json):** ATP Buku X mencampur butir CP Fase E dan Fase F dalam satu tabel Kelas X (mis. 1.1 teknik keaktoran, 1.3 pengamatan genre, 4.2 eksperimen dua gaya, 4.3 perancang/pelaksana/pelakon — semuanya butir CP Fase F menurut 046 — diajarkan di Kelas X). Ini bukan kesalahan buku: Buku X memakai CP Fase E yang diperkaya butir Fase F sebagai pengantar. Skill ini mengikuti pembagian kelas buku, bukan pembagian fase CP secara kaku.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Panduan Guru — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada. Pada versi ini **semua 38 sub-materi punya bab khusus** (tidak ada lagi sub-materi tanpa bab — teater propaganda mendapat tempat di Bab III Buku X lewat pendalaman naskah, koreksi 10 Des 2026); penanda "Tidak ada bab khusus" tetap dipertahankan sebagai aturan bila revisi buku/CP mendatang mengubah keadaan.

### 1.6 Pemetaan sub-materi ke Bab Buku Panduan Guru

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Panduan Guru Seni Teater Kelas X–XII yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, dua kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Pada versi ini **semua 38 sub-materi punya bab khusus**; penanda "Tidak ada bab khusus" tetap dipertahankan sebagai aturan bila revisi buku/CP mendatang mengubah keadaan. Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen. Nomor dan judul Bab mengikuti daftar isi buku (X: Bab I–IV; XI: Bab I–IV; XII: Bab 1–4).

| Materi | Sub-materi | Kelas | Bab Buku Panduan Guru |
|---|---|---|---|
| TEA-01 Mengalami | Konsep teater dan perkembangannya | X | Buku X Bab I — Selisik Teater |
| TEA-01 Mengalami | Pengamatan dan eksperimen ragam teknik dan genre teater | X | Buku X Bab I — Selisik Teater |
| TEA-01 Mengalami | Teknik keaktoran: olah tubuh, mimik wajah, dan vokal | X | Buku X Bab III — Studi Keaktoran |
| TEA-01 Mengalami | Menginterpretasi dialog dan naskah teater propaganda | X | Buku X Bab III — Studi Keaktoran |
| TEA-01 Mengalami | Analisis tokoh dan perwatakan berdasarkan isiologis, psikologis, dan sosiologis | X | Buku X Bab III — Studi Keaktoran |
| TEA-01 Mengalami | Menggunakan teknik keaktoran dalam pertunjukan monolog | XI | Buku XI Bab II — Mementaskan Monolog |
| TEA-01 Mengalami | Teater tradisional Indonesia | XI | Buku XI Bab III — Teater Tradisional Indonesia |
| TEA-01 Mengalami | Teater kontemporer: perpaduan teater Barat dan tradisional | XI | Buku XI Bab IV — Teater Kontemporer |
| TEA-01 Mengalami | Pengamatan karya teater profesional dan ragam bentuk teater | XII | Buku XII Bab 1 — Mengapresiasi Seni Teater |
| TEA-02 Merefleksikan | Menganalisis pengalaman dan emosi tokoh dalam lakon | X | Buku X Bab II — Menciptakan Lakon |
| TEA-02 Merefleksikan | Mengapresiasi dan memberikan umpan balik atas karya teater | X | Buku X Bab IV — Mempersiapkan Pementasan |
| TEA-02 Merefleksikan | Analisis isu sosial dalam cerita dan penokohan | XI | Buku XI Bab I — Lakon |
| TEA-02 Merefleksikan | Menganalisis pengalaman dan emosi tokoh dalam teater tradisional | XI | Buku XI Bab III — Teater Tradisional Indonesia |
| TEA-02 Merefleksikan | Mengevaluasi proses berkarya pementasan teater kontemporer | XI | Buku XI Bab IV — Teater Kontemporer |
| TEA-02 Merefleksikan | Mengapresiasi dan memberikan umpan balik atas pertunjukan teater | XII | Buku XII Bab 1 — Mengapresiasi Seni Teater |
| TEA-03 Berpikir dan Bekerja Artistik | Mengeksplorasi proses perancangan dan produksi pertunjukan teater | X | Buku X Bab IV — Mempersiapkan Pementasan |
| TEA-03 Berpikir dan Bekerja Artistik | Tata artistik panggung: panggung, cahaya, busana, rias, dan suara | X | Buku X Bab IV — Mempersiapkan Pementasan |
| TEA-03 Berpikir dan Bekerja Artistik | Merancang produksi pertunjukan teater monolog | XI | Buku XI Bab II — Mementaskan Monolog |
| TEA-03 Berpikir dan Bekerja Artistik | Manajemen produksi teater: tim artistik dan tim produksi | XI | Buku XI Bab II — Mementaskan Monolog |
| TEA-03 Berpikir dan Bekerja Artistik | Merancang konsep pertunjukan teater kontemporer | XI | Buku XI Bab IV — Teater Kontemporer |
| TEA-03 Berpikir dan Bekerja Artistik | Merancang tata artistik berdasarkan peran dan cerita untuk produksi | XII | Buku XII Bab 4 — Memproduksi Pementasan Teater Musikal |
| TEA-03 Berpikir dan Bekerja Artistik | Produksi pertunjukan teater secara kolaboratif dengan teknologi digital | XII | Buku XII Bab 4 — Memproduksi Pementasan Teater Musikal |
| TEA-04 Menciptakan | Eksperimen menggabungkan dua gaya seni teater | X | Buku X Bab I — Selisik Teater |
| TEA-04 Menciptakan | Menyusun sinopsis lakon berbasis riset masyarakat | X | Buku X Bab I — Selisik Teater |
| TEA-04 Menciptakan | Struktur dan jenis lakon | X | Buku X Bab II — Menciptakan Lakon |
| TEA-04 Menciptakan | Membuat lakon utuh: kerangka dan tekstur cerita | X | Buku X Bab II — Menciptakan Lakon |
| TEA-04 Menciptakan | Menyusun naskah orisinal berdasarkan isu sosial | XI | Buku XI Bab I — Lakon |
| TEA-04 Menciptakan | Menciptakan berbagai peran dalam pertunjukan monolog | XI | Buku XI Bab II — Mementaskan Monolog |
| TEA-04 Menciptakan | Menulis naskah teater orisinal: ide, alur, tokoh, dan dialog | XII | Buku XII Bab 2 — Menulis Naskah Teater |
| TEA-04 Menciptakan | Teknik pemeranan melalui eksplorasi pementasan teater | XII | Buku XII Bab 3 — Teknik Pemeranan melalui Eksplorasi Pementasan Teater |
| TEA-05 Berdampak | Menghasilkan karya teater (naskah/lakon) tentang isu sosial | X | Buku X Bab II — Menciptakan Lakon |
| TEA-05 Berdampak | Mementaskan lakon di lingkungan sekolah dan masyarakat | X | Buku X Bab IV — Mempersiapkan Pementasan |
| TEA-05 Berdampak | Menghasilkan naskah/lakon teater monolog tentang isu sosial | XI | Buku XI Bab I — Lakon |
| TEA-05 Berdampak | Mementaskan monolog | XI | Buku XI Bab II — Mementaskan Monolog |
| TEA-05 Berdampak | Mementaskan teater tradisional Indonesia | XI | Buku XI Bab III — Teater Tradisional Indonesia |
| TEA-05 Berdampak | Mementaskan teater kontemporer | XI | Buku XI Bab IV — Teater Kontemporer |
| TEA-05 Berdampak | Menampilkan repertoar teater musikal | XII | Buku XII Bab 1 — Mengapresiasi Seni Teater |
| TEA-05 Berdampak | Memproduksi dan mementaskan teater musikal | XII | Buku XII Bab 4 — Memproduksi Pementasan Teater Musikal |

Catatan:

- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas). Di Langkah 2 alur chat, tiap sub-materi ditulis dengan kelas dan Bab-nya, mis. "(Kelas X Bab I — Selisik Teater)".
- **Bab yang sama memuat beberapa sub-materi.** Buku X Bab I memuat konsep teater, pengamatan/eksperimen genre, eksperimen dua gaya, dan sinopsis lakon; Buku X Bab III memuat teknik keaktoran, interpretasi naskah propaganda, dan analisis tokoh; Buku XI Bab II memuat teknik keaktoran monolog, perancangan produksi, manajemen produksi, penciptaan peran, dan pementasan monolog; Buku XII Bab 4 memuat perancangan tata artistik, produksi kolaboratif digital, dan pementasan teater musikal — karena itu beberapa sub-materi merujuk ke bab yang sama, dengan bagian yang berbeda.
- **Penomoran Bab mengikuti buku masing-masing:** Buku X dan XI memakai angka Romawi (Bab I–IV); Buku XII memakai angka Arab (Bab 1–4). Jangan menyeragamkan.

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Pemanasan teater: latihan konsentrasi, olah pernapasan, dan relaksasi emosi sebelum tampil.<br>- Perumusan pertanyaan tentang tokoh, pesan, dan isu dalam lakon.<br>- Penilaian diri (*self-assessment*) atas latihan pemeranan atau pengisian jurnal refleksi proses berkarya.<br>- Mendengarkan umpan balik teman dengan asertif saat apresiasi pementasan. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep teater dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Pementasan tentang isu sosial nyata (misalnya perundungan, bahaya narkoba, kemiskinan, atau bencana alam).<br>- Riset dan observasi masyarakat untuk menyusun sinopsis lakon.<br>- Menjawab tantangan riil dunia pertunjukan (misal: berperan sebagai sutradara, aktor, atau tim artistik dalam produksi pementasan sekolah). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Permainan teater, improvisasi, permainan peran (role-play), atau dramatic reading.<br>- Pembuatan karya kreatif berkelompok (naskah orisinal, poster pertunjukan, video pementasan, pameran kelas *Gallery Walk*).<br>- Pementasan di kelas/sekolah dan apresiasi karya teman secara interaktif. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Seni Teater |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat cuplikan pertunjukan atau adegan yang menarik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan teater dari berbagai sumber (naskah, pertunjukan, buku panduan).<br>4. Murid mengorganisasikan informasi dasar seni teater secara mandiri. | - *"Saksikan cuplikan monolog ini. Apa yang kalian rasakan dari tokohnya? Mengapa ia berbicara seperti itu?"*<br>- *"Mari kita identifikasi unsur luar dan unsur dalam tokoh dalam naskah ini."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep teater ke dalam situasi pementasan baru atau nyata.<br>2. Melakukan praktik latihan keaktoran, improvisasi, dan penyelidikan pemeranan.<br>3. Berpikir kritis mengolah data pengamatan latihan (tabel observasi, catatan adegan) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa karya teater orisinal (naskah, pementasan). | - *"Gunakan teknik olah tubuh, mimik wajah, dan vokal untuk memainkan tokoh ini dalam adegan latihan kalian!"*<br>- *"Rancanglah tata cahaya dan tata busana untuk adegan ini, lalu ujikan dalam latihan pementasan kelompok kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan pementasan, naskah, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial (misalnya empati pada isu sosial dalam lakon).<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan umpan balik temanmu saat apresiasi, perbaikilah kelemahan penokohan dalam adeganmu!"*<br>- *"Tuliskan komitmen berkaryamu: satu hal yang akan kau perbaiki dari aktingmu minggu depan, lalu tempelkan di Papan Refleksi Kelas!"* |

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
         - Memantik keingintahuan lewat cuplikan pertunjukan
         - Menghubungkan isu sosial autentik dalam lakon
         - Membangun fokus emosional awal sebelum berlatih

┌──────────────────────────────────────────────┐
│                  SINTAKS 2-4                 │
│    Penyelidikan / Eksperimen / Olah Data     │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Latihan keaktoran: olah tubuh, mimik, vokal
         - Improvisasi, permainan peran, penulisan naskah
         - Merancang tata artistik & uji coba pementasan
         - Menemukan karakter tokoh (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Apresiasi & umpan balik atas pementasan
         - Penilaian diri & Metakognisi proses berkarya
         - Menanamkan empati & komitmen berkarya
```

---

## 4. MASTER PROMPT 1: GENERATE TP (TUJUAN PEMBELAJARAN)

Aturan merumuskan TP Seni Teater (ikuti pola TP di `references/tp-cache.json`):

1. 3–5 TP per sub-materi, berjenjang (scaffolding). Jumlah TP mengikuti keluasan dan kedalaman sub-materi — 3 TP untuk sub-materi yang fokus tunggal, 4 TP bila ada dua aspek/kompetensi berbeda yang tidak tertampung 3 TP. Jangan menambah TP hanya demi variasi: tiap TP tambahan harus menutup celah kompetensi nyata dari CP.
   - **TP1 — Memahami:** menjelaskan / mengidentifikasi / membedakan — murid memahami konsep dan mengenali objek teaternya.
   - **TP2 — Mengaplikasi:** menerapkan / melakukan / menyusun — murid memakai konsep pada latihan dan praktik.
   - **TP3 — Menganalisis/Merefleksi:** menganalisis / membandingkan / mengevaluasi / mengapresiasi — murid menilai, membandingkan, dan menafsirkan hasil.
   - **TP4 — Aspek tambahan + karya/pertunjukan:** aspek kedua sub-materi dan TP penutup berupa penyajian karya atau pementasan.
2. Format baku satu kalimat: `Murid [mampu] + kata kerja operasional + lingkup materi + melalui + keterampilan proses/konteks.` Panjang kisaran 14–25 kata. Semua TP diawali "Murid" dan **wajib mengandung kata "melalui"**.
3. Kata kerja operasional (KKO) utamakan C4–C6 (menganalisis, membandingkan, merancang, menciptakan, mengevaluasi) dengan fondasi C2–C3 di TP1; kata kerja baku elemen (lihat §1.3) harus muncul sesuai elemennya.
4. Klausa "melalui ..." memakai proses teater, bukan proses sains: diskusi kelompok, pengamatan pertunjukan, latihan pemeranan, latihan pernapasan, latihan permainan peran, improvisasi, observasi dan wawancara di masyarakat, analisis naskah, analisis bahan bacaan, analisis pertunjukan, kerja kelompok, presentasi kelompok, dramatic reading, pertunjukan di kelas atau sekolah, latihan dan revisi kelompok, penulisan tanggapan tertulis, live streaming atau rekaman video, presentasi dan miniatur panggung.
5. TP tidak memisahkan aspek kognitif dan proses — keduanya menyatu dalam satu kalimat. TP harus sesuai CP elemennya dan kedalaman Buku Panduan Guru Seni Teater Kelas X–XII.
6. Jangan menulis TP generik tanpa rujukan materi (nama teknik, nama genre, nama unsur tata artistik, nama bentuk teater) bila CP menyebutkannya secara spesifik.
7. TP harus selaras dengan gradasi taksonomi Pengalaman Belajar (§3): TP 1 berorientasi pada tahap "Memahami" (C2–C4); TP 2 s.d. TP terakhir berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4–C6) melalui pemecahan masalah nyata atau kreasi karya teater, dengan TP terakhir menekankan refleksi dan aksi nyata.

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

### 5.1 Komponen administrasi & identitas modul

Ikuti `references/layout-standard.md`: judul "RENCANA PEMBELAJARAN" saja (tanpa topik); tabel identitas 2 kolom TANPA warna (tanpa shading dan tanpa border terlihat) dengan 7 baris berurutan — Satuan Pendidikan: [nama sekolah — jawaban Langkah 0], Mata Pelajaran: Seni Teater, Kelas / Fase ("X / Fase E" atau "XI / Fase F" / "XII / Fase F"), Alokasi Waktu ("[n] Pertemuan ( [JP] JP @ 45 Menit )"), Topik, Sub-Materi Esensial, Rujukan Buku — kolom 1 label (bold), kolom 2 nilai; tanpa baris header; tabel identifikasi 3 kolom × 8 baris — baris 0 header Komponen | Sub-komponen | Uraian — (Dimensi Profil Lulusan; Desain Pembelajaran: Tujuan Pembelajaran, Praktik Pedagogis, Kemitraan Pembelajaran, Lingkungan Pembelajaran, Pemanfaatan Digital; Asesmen Pembelajaran: Detail Asesmen — Asesmen Awal, Formatif, Sumatif).

### 5.2 Struktur utama skenario aktivitas pembelajaran

- Tabel aktivitas per pertemuan memakai TEPAT 3 kolom: **Tahap | Durasi | Detail Kegiatan** (kolom Tahap di-merge vertikal per kelompok tahap). TIDAK ada kolom "Pengalaman Belajar".
- Label pengalaman belajar (MEMAHAMI / MENGAPLIKASI / MEREFLEKSI) + prinsip (BERKESADARAN / BERMAKNA / MENGGEMBIRAKAN) ditulis bold-italic inline di awal tiap blok kegiatan, tepat di bawah baris sintaks model.
- Setiap blok kegiatan: bullet Guru dan Murid yang detail, sertakan contoh dialog instruksi guru, akhiri dengan tag dimensi italic. Bullet memakai list Word asli dengan hanging indent — lihat layout-standard.md.
- Logika wajib pemetaan pengalaman dan prinsip (lihat §3 Kerangka Teoritis untuk penalaran lengkapnya — JANGAN memakai pemetaan lain): Pendahuluan → MEMAHAMI + BERKESADARAN; Penyelidikan/Eksperimen → MENGAPLIKASI + BERMAKNA & MENGGEMBIRAKAN; Penutup/Refleksi → MEREFLEKSI + BERKESADARAN. Terapkan pemetaan ini pada tiap blok kegiatan sesuai sintaks model yang dipakai.
- Sintaks model yang tidak muat satu pertemuan ditulis eksplisit bersambung ke pertemuan berikutnya; bila sintaks belum tuntas, lanjutkan model yang sama. JANGAN buat bagian/tabel analisa tersendiri sebelum skenario.
- Contoh konteks Seni Teater SMA untuk kegiatan: pemanasan teater (konsentrasi, olah pernapasan, olah tubuh, olah vokal, permainan), observasi dan wawancara masyarakat untuk riset lakon, dramatic reading, latihan pemeranan (monolog, teater gerak, teater boneka, musikalisasi puisi), perancangan tata artistik (maket panggung, desain cahaya, busana dan rias), pementasan di kelas/sekolah dan secara digital, apresiasi pertunjukan dengan kosakata seni teater.

### 5.3 Lampiran instrumen evaluasi / asesmen utuh

- **Asesmen Awal:** pertanyaan pemantik (mis. pengalaman murid menonton pertunjukan teater, teater tradisional di daerahnya, tokoh yang pernah diperankan).
- **Asesmen Formatif:** LKPD (analisis naskah, observasi pertunjukan, perancangan tata artistik), rubrik observasi (latihan pemeranan, kerja kelompok, presentasi), rubrik produk kreatif (naskah, poster pertunjukan, video), jurnal refleksi mandiri.
- **Asesmen Sumatif (segmen penutup pertemuan terakhir, 30–40 menit):** minimal 3 soal Pilihan Ganda Kontekstual (HOTS) berbasis naskah/pertunjukan + kunci + pembahasan, ATAU minimal 2 esai studi kasus + rubrik SOLO 0–4, sesuai pilihan user di langkah 7. Proyek (naskah orisinal, pementasan) dapat menjadi bentuk sumatif bila dipilih sebagai produk.
- Asumsi yang selalu dicantumkan: ketuntasan 75 dan komposisi nilai 40% produk + 60% tes HOTS (dapat disesuaikan).
- **Pola asesmen terintegrasi:** formatif di penutup tiap pertemuan; sumatif sebagai segmen penutup pertemuan terakhir, BUKAN pertemuan tersendiri. Aturan kata terlarang: lihat `SKILL.md` bagian Operating Rules — kata itu tidak ditulis di file skill ini dengan sengaja.

## 6. LOGIC SUGGESTION SYSTEM (generik)

- Rekomendasi model per TP berdasarkan kata kerja (lihat `SKILL.md` langkah 5): menganalisis/menyelidiki → Inquiry; memecahkan masalah nyata → PBL; menghasilkan produk/karya → PjBL; menemukan konsep → Discovery; kerja kelompok/berbagi peran → Cooperative.
- Saran profil per model: Inquiry → Penalaran Kritis + Kolaborasi; PBL → Penalaran Kritis + Komunikasi + Kewargaan; PjBL → Kreativitas + Kolaborasi + Kemandirian; Cooperative → Kolaborasi + Komunikasi.
- Saran profil/asesmen per materi tersimpan di `references/tp-cache.json` (field `suggested_profil`, `suggested_asesmen_formatif`, `suggested_asesmen_sumatif`); dimensi Kreativitas dominan pada TEA-03, TEA-04, dan TEA-05; Penalaran Kritis dominan pada TEA-01 dan TEA-02.
- Dropdown dinamis: pilih materi → tampilkan sub-materi → otomatis tampilkan TP dari cache (3–4 TP sesuai sub-materi; jangan generate ulang).
