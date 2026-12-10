# RP PM GENERATOR — SENI TARI SMA (FASE E/F)

Panduan database dan logika pembuatan RP PM Seni Tari SMA Fase E (Kelas X) dan Fase F (Kelas XI–XII). Pola mengikuti skill RPM yang sudah ada; isi mengikuti CP Seni Tari Fase E/F (BSKAP 046/H/KR/2025, Lampiran II Bag. XVIII.3 — diverifikasi langsung terhadap teks resmi, 10 Des 2026), Pemetaan Materi Esensial Panduan Mata Pelajaran Seni Tari Fase A–F (BSKAP 2025, Revisi 3), dan Bab/Unit Buku Panduan Guru Seni Tari Kelas X–XII.

Sumber data: `references/tp-cache.json` adalah SATU-SATUNYA sumber kebenaran database (materi, sub-materi, cp_target, TP, saran profil, saran asesmen). File ini TIDAK menduplikasi database — hanya berisi aturan pembuatan TP dan RP PM. **Pilihan penyimpanan saran (mengikuti pola skill Matematika SMA):** `suggested_profil`, `suggested_asesmen_formatif`, dan `suggested_asesmen_sumatif` tersimpan di `references/tp-cache.json` per materi — BUKAN di file prompt ini. File ini hanya menjelaskan cara memakainya (§5).

## 1. DATABASE FASE E/F SENI TARI & INTEGRASI CP

### 1.1 Enam materi (Pemetaan Materi Esensial Panduan)

CP Seni Tari Fase E dan Fase F (BSKAP 046/H/KR/2025, Lampiran II Bag. XVIII.3, diverifikasi langsung terhadap teks resmi 10 Des 2026) terdiri dari 5 elemen proses — Mengalami, Merefleksikan, Berpikir dan Bekerja Artistik, Menciptakan, Berdampak — yang merupakan **siklus proses belajar, bukan pembagian topik materi** (CP bagian C: "elemen-elemen pada capaian pembelajaran merupakan sebuah siklus dalam proses pembelajaran, bukan sebagai tahapan sehingga tidak harus berurutan"). Karena itu pengelompokan materi skill ini mengikuti **Pemetaan Materi Esensial Panduan** (Bab C), persis seperti putusan pengguna pada skill Seni Tari SMP (4 Des 2026): Fase E memiliki 3 materi, Fase F memiliki 3 materi — total 6 materi (MAT-01 s.d. MAT-06). Penomoran MAT di bawah ini hanya penomoran database, bukan keharusan urutan mengajar.

CP Fase E dan Fase F (verbatim dari 046/H/KR/2025, bagian D butir 5–6; teks lengkap cabang Seni Tari — Rasional, Tujuan, Karakteristik, CP — tersimpan di `research/cp-per-mapel/cp-seni-budaya.md` baris 423–662):

- **Fase E (Umumnya untuk Kelas X):** 5.1 Mengalami — "Menginterpretasi makna dan simbol pada tari tradisi/tari kreasi dalam bentuk karya seni pertunjukan." 5.2 Merefleksikan — "Membandingkan makna dan simbol dengan mengapresiasi tari tradisi/tari kreasi." 5.3 Berpikir dan Bekerja Artistik — "Merancang karya tari tradisi/tari kreasi secara individu maupun berkelompok." 5.4 Menciptakan — "Menata gerak tari berdasarkan makna dan simbol dari tari tradisi/tari kreasi dalam bentuk karya seni pertunjukan." 5.5 Berdampak — "Mengaktualisasikan diri melalui pertunjukan tari."
- **Fase F (Umumnya untuk Kelas XI dan XII):** 6.1 Mengalami — "Mengelaborasi tari tradisi/tari kreasi berdasarkan makna, simbol, nilai estetis dari sudut pandang aspek seni sesuai dengan pengalaman dan wawasan." 6.2 Merefleksikan — "Mengevaluasi hasil penciptaan karya tari dengan mengapresiasi nilai estetis tari tradisi/tari kreasi berdasarkan makna dan simbol." 6.3 Berpikir dan Bekerja Artistik — "Mengembangkan penciptaan tari tradisi/kreasi secara individu ataupun kelompok dengan manajemen pertunjukan." 6.4 Menciptakan — "Mengkomposisi tari yang terinspirasi dari hasil membandingkan berbagai pertunjukan tari tradisi/tari kreasi berdasarkan makna, simbol, nilai estetis." 6.5 Berdampak — "Memiliki karakter diri sehingga dapat mempengaruhi orang lain untuk memberikan apresiasi pertunjukan tari."

| Kode | Materi | Fase / Kelas | CP yang dicakup (ringkas, dari 046/H/KR/2025) |
|---|---|---|---|
| MAT-01 | Makna dan Simbol Tari | Fase E / X | 5.1 menginterpretasi makna dan simbol; 5.2 membandingkan makna dan simbol dengan mengapresiasi tari tradisi/tari kreasi. |
| MAT-02 | Karya Tari berdasarkan Pola Garapan | Fase E / X | 5.3 merancang karya tari tradisi/kreasi individu maupun kelompok; 5.4 menata gerak tari berdasarkan makna dan simbol dalam bentuk karya seni pertunjukan. |
| MAT-03 | Pertunjukkan Tari | Fase E / X | 5.5 mengaktualisasikan diri melalui pertunjukan tari. |
| MAT-04 | Apresiasi Nilai Estetis Tari | Fase F / XI–XII | 6.2 mengevaluasi hasil penciptaan karya tari dengan mengapresiasi nilai estetis berdasarkan makna dan simbol; 6.5 memiliki karakter diri sehingga dapat mempengaruhi orang lain untuk memberikan apresiasi pertunjukan tari. |
| MAT-05 | Komposisi Tari | Fase F / XI–XII | 6.4 mengkomposisi tari yang terinspirasi dari hasil membandingkan berbagai pertunjukan tari tradisi/kreasi berdasarkan makna, simbol, nilai estetis; 6.1 mengelaborasi tari tradisi/kreasi dari sudut pandang aspek seni. |
| MAT-06 | Manajemen Produksi | Fase F / XI | 6.3 mengembangkan penciptaan tari tradisi/kreasi secara individu ataupun kelompok dengan manajemen pertunjukan; 6.1 mengelaborasi tari tradisi/kreasi dari sudut pandang aspek seni. |

Tiap materi berisi sub-materi esensial dari CP + Bab/Unit Buku Panduan Guru — total 26 sub-materi (MAT-01 4, MAT-02 5, MAT-03 4, MAT-04 4, MAT-05 4, MAT-06 5), masing-masing 3–4 TP sesuai keluasan dan kedalaman sub-materi — total 82 TP. Urutan sub-materi di dalam cache adalah alfabetis (seperti skill Matematika SMA); urutan pembelajaran mengikuti urutan Bab/Unit buku di §1.2.

Keputusan pemetaan yang perlu diketahui:

- **Lima elemen CP TIDAK dijadikan materi.** Elemen CP (Mengalami, Merefleksikan, Berpikir dan Bekerja Artistik, Menciptakan, Berdampak) adalah tahapan proses belajar yang beririsan di semua materi — setiap sub-materi merealisasikan satu atau dua elemen yang paling dominan (dicatat di `cp_target` dan §1.6). Putusan ini mengikuti putusan pengguna 4 Des 2026 pada skill Seni Tari SMP (struktur 5 elemen dikembalikan ke materi Pemetaan pada hari yang sama).
- **Komposisi Tari adalah materi Kelas XII (bukan X).** Panduan Bab C Fase F menyatakan: "Materi komposisi tari mengalami perubahan yang awal terdapat di kelas X menjadi di kelas XII karena pada tahap ini peserta didik telah menguasai dasar-dasar gerak, elemen tari, serta pemahaman estetika yang cukup, sehingga siap untuk melangkah ke proses penciptaan karya secara utuh." Sub-materi komposisi dari Buku XII Unit 2–3 karena itu ditempatkan di Kelas XII; satu sub-materi komposisi dari Buku XI Bab 4 ("Membuat Tari Kreasi dari Hasil Membandingkan...") tetap di Kelas XI karena Bab itu adalah jembatan menuju komposisi (ATP Fase F Panduan butir 5, Kelas XI).
- **Buku XII tersusun dalam Unit, bukan Bab.** BG Kelas XII (2022) memakai "Unit Pembelajaran 1–4", bukan Bab. Rujukan buku di cache memakai kata "Unit" untuk Kelas XII ("Buku XII Unit 1 — ...") dan "Bab" untuk Kelas X–XI.
- **Jumlah TP mengikuti keluasan sub-materi:** 3 TP untuk sub-materi fokus tunggal (mis. makna tari tradisi; konsep pertunjukan tari); 4 TP bila ada dua aspek/kompetensi berbeda (mis. merancang karya tari individu dan kelompok; mengevaluasi hasil penciptaan karya tari; kritik tari); tidak ada sub-materi 5 TP pada skill ini.

### 1.2 Alur pembelajaran per kelas (urutan Bab/Unit Buku Panduan Guru — bukan ATP mengikat)

Panduan Mata Pelajaran Seni Tari Fase A–F (BSKAP 2025, Revisi 3, 12 Sep 2025, 141 hlm) **sudah terverifikasi** — Pemetaan Materi Esensial Fase E (hlm. 36–41) dan Fase F (hlm. 42–46) serta contoh ATP Fase F (hlm. 61–62) dibaca langsung dari teks lengkap. Pengelompokan materi skill ini selaras dengan Pemetaan. Alur di bawah ini disusun dari urutan Bab/Unit Buku Panduan Guru; bila contoh ATP Panduan dan buku berbeda (lihat _tidak_pasti di `references/semester-map.json`), dipakai buku.

- **Kelas X (Fase E, 5 Bab):** Bab I Makna dan Simbol pada Tari Tradisi → Bab II Apresiasi Tari Tradisi → Bab III Rancangan Karya Tari Tradisi Individu dan Kelompok → Bab IV Membuat Tari Kreasi Berdasarkan Makna dan Simbol Tari Tradisi → Bab V Membuat Pertunjukan Karya Tari. Semester 1: Bab I–II + Bab III sub-materi 1–2; Semester 2: Bab III sub-materi 3, Bab IV–V.
- **Kelas XI (Fase F, 5 Bab):** Bab 1 Merancang Pertunjukan Tari Tradisi dan Kreasi → Bab 2 Evaluasi Hasil Penciptaan Karya Tari Tradisi → Bab 3 Menciptakan Ulang Tari Kreasi Individu dengan Manajemen Pertunjukan → Bab 4 Membuat Tari Kreasi dari Hasil Membandingkan Berbagai Pertunjukan Tari Tradisi → Bab 5 Mengapresiasi Seni Pertunjukan Tari Kreasi. Semester 1: Bab 1–3; Semester 2: Bab 4–5. (Bab 1 = Semester 1 dan Bab 5 = Semester 2 dikonfirmasi contoh RPP di dalam BG XI.)
- **Kelas XII (Fase F, 4 Unit):** Unit 1 Keunikan Karya Tari Tradisi dan Kreasi dari Perspektif Seni Lain (Rupa, Musik, Drama) → Unit 2 Konsep Tari → Unit 3 Membuat Tari Kreasi dalam Bentuk Kelompok → Unit 4 Kritik Tari. Semester 1: Unit 1–2; Semester 2: Unit 3–4.

Contoh ATP Fase F Panduan (hlm. 61–62) menempatkan di **Kelas XI**: memahami tari tradisi/kreasi dari sudut pandang aspek seni; mengelaborasi tari tradisi/kreasi berdasarkan makna, simbol, nilai estetis; mengembangkan penciptaan tari tradisi/kreasi secara individu ataupun kelompok; merancang manajemen pertunjukan; membuat tari yang terinspirasi dari hasil membandingkan berbagai pertunjukan tari tradisi/kreasi — dan di **Kelas XII**: mengkomposisikan tari yang terinspirasi dari hasil membandingkan berbagai pertunjukan tari tradisi/kreasi; mengapresiasi nilai estetis tari tradisi/kreasi berdasarkan makna dan simbol; mengevaluasi penciptaan karya tari; memiliki karakter diri sehingga dapat mempengaruhi orang lain untuk memberikan apresiasi pertunjukan tari. Pemetaan skill ini selaras dengan pembagian kelas ATP tersebut (MAT-04 sub-materi evaluasi di XI Bab 2 dan kritik di XII Unit 4; MAT-05 komposisi di XII Unit 2–3).

### 1.3 Jenjang kata kerja operasional

Kata kerja dirumuskan dari kata kerja CP per elemen dan jenjang Bloom:

- C2 Memahami: menjelaskan, mengidentifikasi, membandingkan, membedakan, menyatakan, mengklasifikasikan.
- C3 Mengaplikasi: menentukan, membuat, menyusun, menampilkan, melaksanakan, menerapkan, meragakan.
- C4 Menganalisis: menganalisis, membandingkan antar-pertunjukan, menginterpretasi, mengeksplorasi, mengimprovisasi.
- C5 Mengevaluasi: mengevaluasi, mengapresiasi, mengkritik, menilai kekuatan dan kelemahan, memilah.
- C6 Mencipta: merancang, mengomposisikan, menciptakan, merumuskan konsep, menyusun proposal, mengembangkan.

Kata kerja baku per elemen CP: Mengalami — menginterpretasi, mengelaborasi, mengamati; Merefleksikan — membandingkan, mengapresiasi, mengevaluasi, mengukur hasil pencapaian; Berpikir dan Bekerja Artistik — meragakan, merancang, mengembangkan; Menciptakan — meniru, mengembangkan, merangkai, membuat, menata, mengomposisikan; Berdampak — mengaktualisasikan diri, mempengaruhi orang lain, mengapresiasi.

### 1.4 Konsep dan istilah kunci per materi (untuk ketepatan isi dokumen)

- Makna dan Simbol Tari: makna tari (pesan, gagasan, emosi yang disampaikan penari/koreografer); simbol tari (elemen yang menyampaikan makna — gerak, rias, busana, musik/iringan, properti); apresiasi tari (tahapan deskripsi, interpretasi, analisis, evaluasi); tari tradisi vs tari kreasi.
- Karya Tari berdasarkan Pola Garapan: pola garapan (menentukan ide dan konsep, menemukan latar belakang tarian, eksplorasi gerak); unsur utama tari (gerak, ruang, waktu, tenaga; gerak di tempat dan berpindah); unsur pendukung tari (musik, properti, tata rias, tata busana, panggung); eksplorasi, improvisasi, evaluasi gerak; komposisi gerak tari; desain lantai dan desain level.
- Pertunjukkan Tari: pertunjukan tari (rangkaian gerak sebagai media ekspresi, komunikasi, hiburan yang disajikan kepada publik); tema pertunjukan; kepanitiaan dan jadwal persiapan; dekorasi, setting, tata cahaya; jenis panggung; promosi pertunjukan; etika penampil dan penonton.
- Apresiasi Nilai Estetis Tari: nilai estetis (bentuk indrawi dan isi yang mengungkapkan nilai kehidupan); kritik tari (pengertian, tujuan, tahapan kritik); apresiasi seni pertunjukan (konsep, fungsi, tujuan, aspek); evaluasi karya tari (deskripsi, interpretasi, analisis, evaluasi); keunikan tari tradisi dan kreasi dari perspektif seni lain (rupa, musik, drama).
- Komposisi Tari: komposisi tari (cara menyusun, merancang, mengatur gerakan tari agar harmonis, estetis, bermakna); tahapan membuat tari kreasi (observasi, eksplorasi, improvisasi, forming); konsep tari kreasi baru (proposal karya tari); stilisasi ragam gerak; penyusunan ragam gerak menjadi rangkaian tarian.
- Manajemen Produksi: manajemen produksi/pertunjukan tari (perencanaan, pengorganisasian, pengarahan/pelaksanaan, pengendalian/evaluasi — Soedarsono 1999); manajemen artistik dan non-artistik; rancangan proposal pertunjukan; pengemasan pertunjukan; mencipta ulang tari kreasi (mengamati, meniru, mengembangkan).

### 1.5 Catatan keselarasan dengan Buku Panduan Guru (verifikasi 10 Des 2026)

**Buku Siswa Seni Tari Kurikulum Merdeka TIDAK ADA.** Verifikasi lewat API katalog SIBI resmi `api.buku.cloudapp.web.id/api/catalogue/getPenggerakTextBooks?title=Tari&limit=50` (10 Des 2026): 12 hasil, SEMUANYA Buku Panduan Guru Seni Tari (SD I–VI, SMP VII–IX, SMA X–XII), 0 Buku Siswa — sama seperti temuan skill Seni Tari SMP (4 Des 2026). Rujukan skill ini = **Buku Panduan Guru (BG) per kelas, pemetaan memakai Bab/Unit** — persis pola SMP Seni Tari dan Prakarya.

- **Kelas X — Panduan Guru Seni Tari untuk SMA/SMK/MA/MAK Kelas X (Edisi Revisi), 2023** (Gelora Riksa Pradani & Farhan Apriadhi Ghazaly; ISBN 978-623-118-430-6 no. jil. lengkap, 978-623-118-431-3 jil. 1; SIBI id 3297; 304 hlm PDF), 5 Bab: Bab I Makna dan Simbol pada Tari Tradisi (9 JP, 3 pertemuan); Bab II Apresiasi Tari Tradisi (12 JP, 4 pertemuan); Bab III Rancangan Karya Tari Tradisi Individu dan Kelompok (15 JP, 5 pertemuan); Bab IV Membuat Tari Kreasi Berdasarkan Makna dan Simbol Tari Tradisi (9 JP, 3 pertemuan); Bab V Membuat Pertunjukan Karya Tari (12 JP, 4 pertemuan).
- **Kelas XI — Panduan Guru Seni Tari untuk SMA/MA Kelas XI (Edisi Revisi), 2024** (Eny Kusumastuti & Milasari; ISBN 978-623-118-430-6 no. jil. lengkap, 978-623-388-176-0 jil. 2; SIBI id 3688; 320 hlm PDF), 5 Bab: Bab 1 Merancang Pertunjukan Tari Tradisi dan Kreasi (10 JP, 5 pertemuan); Bab 2 Evaluasi Hasil Penciptaan Karya Tari Tradisi (6 JP, 3 kegiatan); Bab 3 Menciptakan Ulang Tari Kreasi Individu dengan Manajemen Pertunjukan (8 JP, 4 pertemuan); Bab 4 Membuat Tari Kreasi dari Hasil Membandingkan Berbagai Pertunjukan Tari Tradisi (17 JP, 5 kegiatan); Bab 5 Mengapresiasi Seni Pertunjukan Tari Kreasi (4 JP, 2 pertemuan). Memuat Tabel 4 Alur Tujuan Pembelajaran Selama Satu Tahun (hlm. 10–14) dan contoh RPP yang mengonfirmasi Bab 1 = Semester 1 dan Bab 5 = Semester 2.
- **Kelas XII — Buku Panduan Guru Seni Tari untuk SMA/MA Kelas XII, 2022** (Cicilia Ika Rahayu Nita & Laili Khoirun Nisak; ISBN 978-602-244-430-5 no. jil. lengkap, 978-602-244-766-5 jil. 3; SIBI id 2210; 168 hlm PDF), 4 Unit (bukan Bab): Unit 1 Keunikan Karya Tari Tradisi dan Kreasi dari Perspektif Seni Lain (Rupa, Musik, Drama) (2 pertemuan); Unit 2 Konsep Tari (4 pertemuan menurut kepala unit; deskripsi unit menulis "dirancang untuk 2 pertemuan" — kontradiksi di dalam buku sendiri, lihat _tidak_pasti); Unit 3 Membuat Tari Kreasi dalam Bentuk Kelompok (5 pertemuan); Unit 4 Kritik Tari (3 pertemuan). **Tidak ada Edisi Revisi untuk Kelas XII di SIBI** (hanya edisi 2022 ini) — dipakai apa adanya karena tidak ada edisi yang lebih baru; cek ulang katalog SIBI 10 Des 2026.

Perbedaan yang perlu diketahui guru:

- **Label elemen di BG X tidak konsisten dengan CP.** TP Bab 1 dilabeli "elemen merefleksikan" dan TP Bab 3 ("merancang karya tari tradisi") dilabeli "elemen mengalami", padahal merancang adalah Berpikir dan Bekerja Artistik (CP Fase E 5.3). Pemetaan skill ini mengikuti CP 046/H/KR/2025 sebagai jangkar utama, bukan label elemen di BG X.
- **Komposisi Tari pindah dari X ke XII** (Panduan Bab C Fase F) — lihat §1.1. Guru yang memakai BG X edisi lama yang masih menempatkan komposisi di Kelas X dapat mengganti konten/jenis tari yang dikomposisikan (saran Panduan: komposisi tari tematik, analisis koreografi karya, atau penciptaan karya tari berbasis isu sosial/budaya lokal).
- **Unit 2 BG XII: alokasi pertemuan bertentangan di dalam buku.** Kepala unit menulis "Rekomendasi Alokasi Waktu: 4 pertemuan", tetapi deskripsi unit menulis "Unit pembelajaran 2 dirancang untuk 2 pertemuan". Skill ini memakai 4 pertemuan (kepala unit) untuk perkiraan beban; guru dipersilakan menyesuaikan.
- **BG XII adalah buku 2022 (pra-Revisi).** Struktur dan istilahnya lebih lama dari BG X/XI Edisi Revisi (mis. "Unit Pembelajaran" bukan "Bab", dan tujuan pembelajarannya ditulis per unit tanpa tabel ATP tahunan). Isinya tetap selaras dengan CP Fase F 6.1–6.5.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Panduan Guru — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab/Unit yang tidak ada. Pada versi ini **semua 26 sub-materi punya Bab/Unit khusus** di kelasnya; penanda "Tidak ada bab khusus" tetap dipertahankan sebagai aturan bila revisi buku/CP mendatang mengubah keadaan.

### 1.6 Pemetaan sub-materi ke Bab/Unit Buku Panduan Guru

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab/Unit Buku Panduan Guru Kelas X–XII yang membahasnya, agar guru langsung tahu bab/unit dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab/Unit yang sebenarnya, dua kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Pada versi ini **semua 26 sub-materi punya Bab/Unit khusus**; penanda "Tidak ada bab khusus" tetap dipertahankan sebagai aturan bila revisi buku/CP mendatang mengubah keadaan. Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen. Nomor dan judul Bab/Unit mengikuti daftar isi buku (X: 5 Bab; XI: 5 Bab; XII: 4 Unit).

| Materi | Sub-materi | Kelas | Bab/Unit Buku Panduan Guru |
|---|---|---|---|
| MAT-01 Makna dan Simbol Tari | Makna Tari Tradisi | X | Buku X Bab I — Makna dan Simbol pada Tari Tradisi |
| MAT-01 Makna dan Simbol Tari | Simbol Tari Tradisi | X | Buku X Bab I — Makna dan Simbol pada Tari Tradisi |
| MAT-01 Makna dan Simbol Tari | Membandingkan Makna dan Simbol Tari Tradisi dan Kreasi | X | Buku X Bab II — Apresiasi Tari Tradisi |
| MAT-01 Makna dan Simbol Tari | Mengapresiasi Makna dan Simbol Tari Tradisi | X | Buku X Bab II — Apresiasi Tari Tradisi |
| MAT-02 Karya Tari berdasarkan Pola Garapan | Menemukan Ide dan Menentukan Tema Karya Tari Tradisi | X | Buku X Bab III — Rancangan Karya Tari Tradisi Individu dan Kelompok |
| MAT-02 Karya Tari berdasarkan Pola Garapan | Mengeksplorasi dan Mengimprovisasi Gerak Tari Tradisi | X | Buku X Bab III — Rancangan Karya Tari Tradisi Individu dan Kelompok |
| MAT-02 Karya Tari berdasarkan Pola Garapan | Merancang Karya Tari Tradisi Individu dan Kelompok | X | Buku X Bab III — Rancangan Karya Tari Tradisi Individu dan Kelompok |
| MAT-02 Karya Tari berdasarkan Pola Garapan | Membuat Gerak Tari Kreasi Berdasarkan Makna dan Simbol Tari Tradisi | X | Buku X Bab IV — Membuat Tari Kreasi Berdasarkan Makna dan Simbol Tari Tradisi |
| MAT-02 Karya Tari berdasarkan Pola Garapan | Mengomposisikan Gerak Tari Kreasi dengan Unsur Pendukung Tari | X | Buku X Bab IV — Membuat Tari Kreasi Berdasarkan Makna dan Simbol Tari Tradisi |
| MAT-03 Pertunjukkan Tari | Menentukan Tema Pertunjukan Tari | X | Buku X Bab V — Membuat Pertunjukan Karya Tari |
| MAT-03 Pertunjukkan Tari | Menyusun Kepanitiaan dan Jadwal Pertunjukan Tari | X | Buku X Bab V — Membuat Pertunjukan Karya Tari |
| MAT-03 Pertunjukkan Tari | Dekorasi, Setting, dan Tata Cahaya Pertunjukan Tari | X | Buku X Bab V — Membuat Pertunjukan Karya Tari |
| MAT-03 Pertunjukkan Tari | Menyajikan Pertunjukan Karya Tari | X | Buku X Bab V — Membuat Pertunjukan Karya Tari |
| MAT-04 Apresiasi Nilai Estetis Tari | Mengevaluasi Hasil Penciptaan Karya Tari Tradisi | XI | Buku XI Bab 2 — Evaluasi Hasil Penciptaan Karya Tari Tradisi |
| MAT-04 Apresiasi Nilai Estetis Tari | Mengapresiasi Seni Pertunjukan Tari Kreasi | XI | Buku XI Bab 5 — Mengapresiasi Seni Pertunjukan Tari Kreasi |
| MAT-04 Apresiasi Nilai Estetis Tari | Membandingkan Makna, Simbol, dan Nilai Estetis Tari Tradisi dan Kreasi | XII | Buku XII Unit 1 — Keunikan Karya Tari Tradisi dan Kreasi dari Perspektif Seni Lain (Rupa, Musik, Drama) |
| MAT-04 Apresiasi Nilai Estetis Tari | Kritik Tari | XII | Buku XII Unit 4 — Kritik Tari |
| MAT-05 Komposisi Tari | Membuat Tari Kreasi dari Hasil Membandingkan Berbagai Pertunjukan Tari Tradisi | XI | Buku XI Bab 4 — Membuat Tari Kreasi dari Hasil Membandingkan Berbagai Pertunjukan Tari Tradisi |
| MAT-05 Komposisi Tari | Konsep Tari Kreasi Baru dalam Bentuk Kelompok | XII | Buku XII Unit 2 — Konsep Tari |
| MAT-05 Komposisi Tari | Eksplorasi dan Improvisasi Gerak Tari Kreasi | XII | Buku XII Unit 3 — Membuat Tari Kreasi dalam Bentuk Kelompok |
| MAT-05 Komposisi Tari | Menyusun dan Menampilkan Tari Kreasi dalam Bentuk Kelompok | XII | Buku XII Unit 3 — Membuat Tari Kreasi dalam Bentuk Kelompok |
| MAT-06 Manajemen Produksi | Konsep Pertunjukan Tari Tradisi dan Kreasi | XI | Buku XI Bab 1 — Merancang Pertunjukan Tari Tradisi dan Kreasi |
| MAT-06 Manajemen Produksi | Unsur dan Teknik Pertunjukan Tari | XI | Buku XI Bab 1 — Merancang Pertunjukan Tari Tradisi dan Kreasi |
| MAT-06 Manajemen Produksi | Merancang Proposal Pertunjukan Tari Tradisi dan Kreasi | XI | Buku XI Bab 1 — Merancang Pertunjukan Tari Tradisi dan Kreasi |
| MAT-06 Manajemen Produksi | Menciptakan Ulang Tari Kreasi Individu | XI | Buku XI Bab 3 — Menciptakan Ulang Tari Kreasi Individu dengan Manajemen Pertunjukan |
| MAT-06 Manajemen Produksi | Manajemen Pertunjukan Tari Kreasi | XI | Buku XI Bab 3 — Menciptakan Ulang Tari Kreasi Individu dengan Manajemen Pertunjukan |

Catatan:

- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab/Unit yang sebenarnya (kolom "Kelas" pada tabel di atas). Di Langkah 2 alur chat, tiap sub-materi ditulis dengan kelas dan Bab/Unit-nya, mis. "(Kelas X Bab I — Makna dan Simbol pada Tari Tradisi)" atau "(Kelas XII Unit 1 — Keunikan Karya Tari Tradisi dan Kreasi dari Perspektif Seni Lain (Rupa, Musik, Drama))".
- **Bab III Kelas X terbelah dua semester** (sub-materi 1–2 Ganjil, sub-materi 3 Genap) — lihat `references/semester-map.json` `_tidak_pasti`.
- **Bab/Unit gabungan.** Buku X Bab I memuat makna sekaligus simbol; Buku X Bab II memuat perbandingan sekaligus apresiasi; Buku X Bab III memuat ide, eksplorasi, dan rancangan; Buku X Bab IV memuat membuat gerak sekaligus komposisi; Buku X Bab V memuat seluruh materi pertunjukan; Buku XI Bab 1 memuat konsep, unsur, dan proposal pertunjukan; Buku XI Bab 3 memuat mencipta ulang sekaligus manajemen pertunjukan; Buku XII Unit 3 memuat eksplorasi sampai penampilan — karena itu beberapa sub-materi merujuk ke Bab/Unit yang sama, dengan bagian yang berbeda.

## 2. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR (Modul 3.1 & 3.2)

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### 2.A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu artistik (curiosity) terhadap makna, simbol, dan keindahan tari. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi gerak mandiri, perumusan pertanyaan tentang makna tari, atau penyusunan konsep karya tari.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pengalaman menari dan mengapresiasi tari.<br>- Kegiatan mengamati pertunjukan dengan penuh perhatian, pemusatan sebelum peragaan gerak, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep tari dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Pengamatan pertunjukan tari tradisi di lingkungan sekitar, eksplorasi gerak berdasarkan kehidupan sehari-hari, atau investigasi makna tari daerah sendiri.<br>- Menjawab tantangan riil dunia seni (misal: berperan sebagai koreografer, perancang pertunjukan, atau pengelola pementasan tari).<br>- Merancang proposal pertunjukan, kampanye apresiasi tari daerah, atau dokumentasi karya tari yang dipakai di kehidupan nyata. |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Peragaan gerak, latihan pola lantai dan variasi level, atau permainan eksplorasi gerak.<br>- Pembuatan produk kreatif berkelompok (karya tari kreasi, video pertunjukan, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi. |

---

### 2.B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Seni Tari |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat pertunjukan tari yang memukau.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan tari dari berbagai sumber.<br>4. Murid mengorganisasikan pengetahuan dasar tari secara mandiri. | - *"Amati video tari tradisi ini. Apa yang kalian rasakan? Pesan apa yang disampaikan gerak penari itu?"*<br>- *"Mari kita identifikasi unsur-unsur tari apa saja yang menyampaikan makna dalam pertunjukan ini."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep tari ke dalam situasi berkarya baru atau nyata.<br>2. Melakukan praktik eksplorasi gerak dan penyelidikan makna tari.<br>3. Berpikir kritis mengolah hasil pengamatan pertunjukan (catatan gerak, unsur tari) menjadi tafsiran makna.<br>4. Berkolaborasi membangun solusi inovatif berupa karya tari orisinal. | - *"Gunakan pola lantai dan variasi level yang sudah kalian pelajari untuk menyusun rangkaian gerak tari kreasi kelompok kalian!"*<br>- *"Rancanglah proposal pertunjukan tari yang menawarkan 3 cara mengajak warga sekolah mengapresiasi tari tradisi daerah kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan karya tari, pertunjukan, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan tafsiran makna pada kritik tari kalian!"*<br>- *"Tuliskan komitmen kalian untuk melestarikan tari tradisi daerah di selembar kartu, lalu tempelkan di Papan Komitmen Kelas!"* |

---

### 2.C. DECISION LOGIC MATRIX: PENENTUAN KOMBINASI UNTUK AI
AI harus mengikuti rumus pemetaan kombinasi ini berdasarkan sintaks pembelajaran (khususnya **Inquiry Learning** dan **Problem-Based Learning**):

```
┌──────────────────────────────────────────────┐
│                  SINTAKS 1                   │
│      Orientasi & Perumusan Masalah           │
└──────────────────────┬───────────────────────┘
                       ▼
         [ MEMAHAMI ] & [ BERKESADARAN ]
         - Memantik keingintahuan artistik
         - Menghubungkan isu autentik
         - Membangun fokus emosional awal
         - Contoh: menonton cuplikan tari tradisi lalu
           merumuskan pertanyaan tentang makna geraknya

┌──────────────────────────────────────────────┐
│                  SINTAKS 2-4                 │
│   Penyelidikan / Eksplorasi Gerak / Olah Data│
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Eksplorasi dan improvisasi gerak tari
         - Uji tafsiran makna secara kolaboratif
         - Menemukan pola gerak dan makna (Aha! Moment)
         - Contoh: menyusun pola lantai dan level,
           merancang proposal pertunjukan tari

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Karya Tari / Refleksi Diri     │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi proses berkarya dan pertunjukan
         - Penilaian diri & Metakognisi
         - Menanamkan nilai etika & komitmen
           melestarikan budaya
         - Contoh: mengapresiasi dan mengkritik karya
           tari teman, menulis jurnal refleksi
```

---

## 3. MASTER PROMPT 1: GENERATE TP (TUJUAN PEMBELAJARAN)

Aturan merumuskan TP Seni Tari (ikuti pola TP di `references/tp-cache.json`):

1. 3–5 TP per sub-materi, berjenjang (scaffolding). Jumlah TP mengikuti keluasan dan kedalaman sub-materi — 3 TP untuk sub-materi yang fokus tunggal, 4 TP bila ada dua aspek/kompetensi berbeda yang tidak tertampung 3 TP. Jangan menambah TP hanya demi variasi: tiap TP tambahan harus menutup celah kompetensi nyata dari CP.
   - **TP1 — Memahami:** menjelaskan / mengidentifikasi / membandingkan — murid memahami konsep dan mengenali makna, simbol, dan unsur tari.
   - **TP2 — Mengaplikasi:** menentukan / membuat / menyusun / menampilkan — murid memakai konsep pada gerak, rancangan, dan pertunjukan.
   - **TP3 — Menganalisis/Merefleksi:** menganalisis / mengapresiasi / mengevaluasi / mengkritik — murid menilai, mengapresiasi, dan mengevaluasi karya tari.
   - **TP4 — Aspek tambahan + karya/penyajian:** aspek kedua sub-materi dan TP penutup berupa penyajian atau penulisan hasil (proposal, karya tulis, kritik, pertunjukan).
2. Format baku satu kalimat: `Murid [mampu] + kata kerja operasional + lingkup materi + melalui + keterampilan proses/konteks.` Panjang kisaran 14–25 kata. Semua TP diawali "Murid" dan **wajib mengandung kata "melalui"**.
3. Kata kerja operasional (KKO) utamakan C4–C6 (menganalisis, mengevaluasi, merancang, mengomposisikan, menciptakan) dengan fondasi C2–C3 di TP1; kata kerja baku elemen (lihat §1.3) harus muncul sesuai elemennya.
4. Klausa "melalui ..." memakai proses seni tari, bukan proses sains: pengamatan pertunjukan tari (langsung atau rekaman video), analisis video pertunjukan, diskusi kelompok, kerja kelompok, latihan gerak, peragaan gerak, penyajian kelompok, presentasi hasil, presentasi kelompok, penulisan proposal, penulisan karya tulis, penulisan esai apresiasi, penulisan kritik tari, studi pustaka, studi contoh, curah pendapat, pengamatan lingkungan, refleksi kelompok, refleksi mandiri, umpan balik teman, analisis perbandingan, analisis contoh, analisis kebutuhan pertunjukan, simulasi sederhana, perancangan visual, penyusunan linimasa kegiatan, pembagian peran, eksplorasi gerak, evaluasi gerak.
5. TP tidak memisahkan aspek kognitif dan proses — keduanya menyatu dalam satu kalimat. TP harus sesuai CP elemennya dan kedalaman Buku Panduan Guru Seni Tari Kelas X–XII.
6. Jangan menulis TP generik tanpa rujukan materi (nama unsur tari, nama tahapan, nama Bab/Unit) bila CP menyebutkannya secara spesifik.
7. TP harus selaras dengan gradasi taksonomi Pengalaman Belajar (lihat §2.B):
   - TP 1: Berorientasi pada tahap "Memahami" (C2-C4) melalui investigasi dasar — pengamatan pertunjukan tari tradisi/kreasi dan pengenalan makna, simbol, dan unsur tari.
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui eksplorasi gerak, penciptaan karya tari, dan apresiasi pertunjukan, dengan TP terakhir menekankan refleksi dan aksi nyata (mis. menyajikan karya tari atau mengampanyekan apresiasi tari daerah).

## 4. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

### 4.1 Komponen administrasi & identitas modul

Ikuti `references/layout-standard.md`: judul "RENCANA PEMBELAJARAN" saja (tanpa topik); tabel identitas 2 kolom TANPA warna (tanpa shading dan tanpa border terlihat) dengan 7 baris berurutan — Satuan Pendidikan: [nama sekolah — jawaban Langkah 0], Mata Pelajaran: Seni Tari, Kelas / Fase ("X / Fase E" atau "XI / Fase F" / "XII / Fase F"), Alokasi Waktu ("[n] Pertemuan ( [JP] JP @ 45 Menit )"), Topik, Sub-Materi Esensial, Rujukan Buku — kolom 1 label (bold), kolom 2 nilai; tanpa baris header; tabel identifikasi 3 kolom × 8 baris — baris 0 header Komponen | Sub-komponen | Uraian — (Dimensi Profil Lulusan; Desain Pembelajaran: Tujuan Pembelajaran, Praktik Pedagogis, Kemitraan Pembelajaran, Lingkungan Pembelajaran, Pemanfaatan Digital; Asesmen Pembelajaran: Detail Asesmen — Asesmen Awal, Formatif, Sumatif).

### 4.2 Struktur utama skenario aktivitas pembelajaran

- Tabel aktivitas per pertemuan memakai TEPAT 3 kolom: **Tahap | Durasi | Detail Kegiatan** (kolom Tahap di-merge vertikal per kelompok tahap). TIDAK ada kolom "Pengalaman Belajar".
- Label pengalaman belajar (MEMAHAMI / MENGAPLIKASI / MEREFLEKSI) + prinsip (BERKESADARAN / BERMAKNA / MENGGEMBIRAKAN) ditulis bold-italic inline di awal tiap blok kegiatan, tepat di bawah baris sintaks model.
- Setiap blok kegiatan: bullet Guru dan Murid yang detail, sertakan contoh dialog instruksi guru, akhiri dengan tag dimensi italic. Bullet memakai list Word asli dengan hanging indent — lihat layout-standard.md.
- Pemetaan prinsip dan pengalaman belajar pada tiap sintaks mengikuti Kerangka Teoritis di §2 (khususnya Decision Logic Matrix §2.C) — JANGAN memakai pemetaan lain.
- **Logika wajib dalam menentukan Prinsip Pembelajaran (Modul 3.1) dan Pengalaman Belajar (Modul 3.2):** Kegiatan Pendahuluan / Orientasi WAJIB memicu Pengalaman "MEMAHAMI" dan Prinsip "BERKESADARAN"; kegiatan Penyelidikan / Eksplorasi Gerak / Olah Data WAJIB memicu Pengalaman "MENGAPLIKASI" dan Prinsip "BERMAKNA" serta "MENGGEMBIRAKAN" melalui aktivitas interaktif; Kegiatan Penutup / Evaluasi / Refleksi Diri WAJIB memicu Pengalaman "MEREFLEKSI" dan Prinsip "BERKESADARAN" melalui evaluasi karya tari, penilaian diri, metakognisi, dan komitmen melestarikan budaya.
- Sintaks model yang tidak muat satu pertemuan ditulis eksplisit bersambung ke pertemuan berikutnya; bila sintaks belum tuntas, lanjutkan model yang sama. JANGAN buat bagian/tabel analisa tersendiri sebelum skenario.
- Contoh konteks Seni Tari SMA untuk kegiatan: pengamatan pertunjukan tari tradisi dan tari kreasi (langsung atau rekaman video); eksplorasi gerak berdasarkan makna dan simbol tari tradisi; latihan pola lantai (garis lurus, melengkung, geometris) dan variasi level (rendah, sedang, tinggi); peragaan unsur utama tari (gerak, ruang, waktu, tenaga) dan unsur pendukung tari (musik, properti, tata rias, tata busana, panggung); perancangan proposal pertunjukan tari; penyusunan kepanitiaan, jadwal, dekorasi, setting, dan tata cahaya pertunjukan; penyajian karya tari kreasi di depan kelas; apresiasi dan kritik karya tari (penilaian diri dan antarteman, tahapan deskripsi–interpretasi–analisis–evaluasi); kampanye apresiasi tari daerah; dokumentasi dan publikasi karya tari dengan media digital.

### 4.3 Lampiran instrumen evaluasi / asesmen utuh

- **Asesmen Awal:** pertanyaan pemantik (mis. pengalaman murid menonton tari tradisi di daerahnya, tari yang pernah dipelajari/ditampilkan di sekolah, lagu dan gerak tari yang dikenal dari daerah asal), kuis singkat tentang makna dan simbol tari.
- **Asesmen Formatif:** LKPD (pengamatan pertunjukan tari, perbandingan makna dan simbol tari, rancangan gerak tari kreasi, desain lantai dan level, proposal pertunjukan, kritik tari), rubrik observasi (peragaan unsur tari, latihan gerak berkelompok, kerja sama tim, penyajian, manajemen pertunjukan), rubrik produk kreatif (konsep tari kreasi, proposal pertunjukan, dokumentasi dan publikasi karya tari), jurnal refleksi mandiri (jurnal pengalaman menari dan mengapresiasi tari).
- **Asesmen Sumatif (segmen penutup pertemuan terakhir, 30–40 menit):** minimal 3 soal Pilihan Ganda Kontekstual (HOTS) berbasis studi kasus tari + kunci + pembahasan, ATAU minimal 2 esai studi kasus + rubrik SOLO 0–4, sesuai pilihan user di langkah 7. Produk (gerak tari kreasi, penyajian karya tari, konsep tari kreasi, proposal pertunjukan, kritik tari, dokumentasi karya) dapat menjadi bentuk sumatif bila dipilih — dinilai dengan rubrik kinerja (ketepatan gerak, kesesuaian konsep, kreativitas, kerja sama, manajemen pertunjukan).
- Asumsi yang selalu dicantumkan: ketuntasan 75 dan komposisi nilai 40% produk + 60% tes HOTS (dapat disesuaikan).
- **Pola asesmen terintegrasi:** formatif di penutup tiap pertemuan; sumatif sebagai segmen penutup pertemuan terakhir, BUKAN pertemuan tersendiri. Aturan kata terlarang: lihat `SKILL.md` bagian Operating Rules — kata itu tidak ditulis di file skill ini dengan sengaja.

## 5. LOGIC SUGGESTION SYSTEM (generik)

- Rekomendasi model per TP berdasarkan kata kerja (lihat `SKILL.md` langkah 5): menganalisis/menyelidiki → Inquiry; memecahkan masalah nyata → PBL; menghasilkan produk/karya → PjBL; menemukan konsep/rumus → Discovery; kerja kelompok/berbagi peran → Cooperative.
- Saran profil per model: Inquiry → Penalaran Kritis + Kolaborasi; PBL → Penalaran Kritis + Komunikasi + Kewargaan; PjBL → Kreativitas + Kolaborasi + Kemandirian; Cooperative → Kolaborasi + Komunikasi.
- Saran profil/asesmen per materi tersimpan di `references/tp-cache.json` (field `suggested_profil`, `suggested_asesmen_formatif`, `suggested_asesmen_sumatif`); dimensi Penalaran Kritis dominan pada MAT-01 dan MAT-04, Kreativitas dan Kolaborasi dominan pada MAT-02, MAT-03, dan MAT-05, Kolaborasi dan Komunikasi dominan pada MAT-06.
- Dropdown dinamis: pilih materi → tampilkan sub-materi → otomatis tampilkan TP dari cache (3–4 TP sesuai sub-materi; jangan generate ulang).
