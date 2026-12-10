# Skill Master RPM SMA — Paket Skill Pembuat Rencana Pembelajaran Mendalam (RPM) SMA

**Versi 1.0 SMA — 10 Desember 2026** (mapel pertama: Fisika Fase F — 8 materi, 31 sub-materi, 108 TP; Matematika Fase E/F — 4 materi, 20 sub-materi, 73 TP; gelombang 2: Kimia Fase F — 8 materi, 27 sub-materi, 95 TP; Biologi Fase F — 7 materi, 18 sub-materi, 72 TP; gelombang 3: Sejarah Fase F — 9 materi, 34 sub-materi, 117 TP; Sosiologi Fase F — 4 materi, 17 sub-materi, 63 TP; Ekonomi Fase F — 6 materi, 28 sub-materi, 89 TP; Geografi Fase F — 5 materi, 28 sub-materi, 109 TP; gelombang 4: IPA Fase E — 12 materi, 37 sub-materi, 111 TP; IPS Fase E — 11 materi, 37 sub-materi, 132 TP; gelombang 5: PAI dan Budi Pekerti Fase E/F — 5 materi, 32 sub-materi, 119 TP; Pendidikan Pancasila Fase E/F — 4 materi, 27 sub-materi, 89 TP; Bahasa Indonesia Fase E/F — 15 materi, 58 sub-materi, 189 TP; Bahasa Inggris Fase E/F — 9 materi, 31 sub-materi, 107 TP; PJOK Fase E/F — 4 materi, 30 sub-materi, 102 TP; gelombang 6 (FINAL Senin): Seni Rupa Fase E/F — 14 materi, 42 sub-materi, 152 TP; Seni Musik Fase E/F — 15 materi, 44 sub-materi, 140 TP; Seni Teater Fase E/F — 5 materi, 38 sub-materi, 133 TP; Seni Tari Fase E/F — 6 materi, 26 sub-materi, 82 TP; Prakarya Budi Daya Fase E/F — 10 materi, 36 sub-materi, 125 TP; Informatika Fase E/F — 13 materi, 55 sub-materi, 171 TP; Mode Instan: banyak RPM sekaligus per jenjang + semester, pemetaan semester di `references/semester-map.json`, Langkah JP tersendiri: 2 JP default / 3 JP / selang-seling)

Paket ini berisi skill pembuat RPM untuk jenjang **SMA Fase E (Kelas X) dan Fase F (Kelas XI–XII)**. Setiap skill memandu
guru membuat Rencana Pembelajaran Mendalam (RP PM) lewat chat dengan pilihan angka,
lalu menghasilkan dokumen Word (.docx) yang siap pakai di kelas.

Paket ini **generik**: tidak mengunci nama sekolah, nama guru, NIP/NIPPPK, kota, maupun
folder Drive atas nama siapa pun. Saat pertama kali dipakai, Muse menanyakan
identitas guru sekali di awal sesi (Langkah 0), lalu memakai jawaban itu untuk
semua RPM yang dibuat.

Satu-satunya pengecualian: di Langkah 0, Muse bertanya dengan santai apakah Anda teman satu sekolahnya Herwin Hamid (guru yang membagikan paket ini) — bila ya, nama sekolah otomatis SMP Negeri 6 Kendari; bila bukan, Muse menanyakan nama sekolah Anda.

**Validasi mapel saat instalasi:** bila Anda mengirim tautan tanpa menyebut mapel, Muse tidak langsung memasang semuanya — Muse wajib bertanya dulu mapel apa yang Anda ajar (lihat "Validasi mapel sebelum instalasi" di PANDUAN-GURU.md) dan hanya memasang mapel yang Anda pilih.

**Perbedaan utama dengan paket SMP:** 1 JP SMA = **45 menit** (bukan 40 menit); Fase E (Kelas X) / Fase F (Kelas XI–XII); di Kelas X, IPA dan IPS masih terpadu (bukan Fisika/Kimia/Biologi terpisah); di Fase F, IPA pecah menjadi Fisika, Kimia, Biologi dan IPS pecah menjadi Sosiologi, Ekonomi, Geografi, Antropologi (+ Sejarah sebagai mapel tersendiri).

**Pembelajaran Mendalam (Modul 3.1 + 3.2) — 10 Desember 2026 malam:** ke-21 mapel kini memakai aparatus lengkap yang sama — tabel 3 Prinsip (Berkesadaran, Bermakna, Menggembirakan), tabel 3 Pengalaman Belajar (Memahami, Mengaplikasi, Merefleksi — Bloom C1–C6 + SOLO), Decision Logic Matrix pemetaan sintaks, pentahapan TP, dan Logika wajib per tahap pertemuan. Penjelasan untuk guru ada di PANDUAN-GURU.md bagian "Hal-hal yang perlu diketahui".

## Isi paket

| Folder | Mata pelajaran | Fase | Materi | Sub-materi | TP |
|---|---|---|---|---|---|
| `rpm-fisika/` | Fisika | F (XI–XII) | 8 | 31 | 108 |
| `rpm-matematika/` | Matematika | E/F (X–XII) | 4 | 20 | 73 |
| `rpm-kimia/` | Kimia | F (XI–XII) | 8 | 27 | 95 |
| `rpm-biologi/` | Biologi | F (XI–XII) | 7 | 18 | 72 |
| `rpm-sejarah/` | Sejarah | F (XI–XII) | 9 | 34 | 117 |
| `rpm-sosiologi/` | Sosiologi | F (XI–XII) | 4 | 17 | 63 |
| `rpm-ekonomi/` | Ekonomi | F (XI–XII) | 6 | 28 | 89 |
| `rpm-geografi/` | Geografi | F (XI–XII) | 5 | 28 | 109 |
| `rpm-ipa-fase-e/` | IPA | E (X) | 12 | 37 | 111 |
| `rpm-ips-fase-e/` | IPS | E (X) | 11 | 37 | 132 |
| `rpm-pai/` | PAI dan Budi Pekerti | E/F (X–XII) | 5 | 32 | 119 |
| `rpm-pendidikan-pancasila/` | Pendidikan Pancasila | E/F (X–XII) | 4 | 27 | 89 |
| `rpm-bahasa-indonesia/` | Bahasa Indonesia | E/F (X–XII) | 15 | 58 | 189 |
| `rpm-bahasa-inggris/` | Bahasa Inggris | E/F (X–XII) | 9 | 31 | 107 |
| `rpm-pjok/` | PJOK | E/F (X–XII) | 4 | 30 | 102 |
| `rpm-seni-rupa/` | Seni Rupa | E/F (X–XII) | 14 | 42 | 152 |
| `rpm-seni-musik/` | Seni Musik | E/F (X–XII) | 15 | 44 | 140 |
| `rpm-seni-teater/` | Seni Teater | E/F (X–XII) | 5 | 38 | 133 |
| `rpm-seni-tari/` | Seni Tari | E/F (X–XII) | 6 | 26 | 82 |
| `rpm-prakarya/` | Prakarya (Budi Daya) | E/F (X–XII) | 10 | 36 | 125 |
| `rpm-informatika/` | Informatika | E/F (X–XII) | 13 | 55 | 171 |
| **Total** | **21 mapel** | | **174** | **696** | **2378** |

Semua 16 mapel peserta pelatihan Senin 14 Desember 2026 kini lengkap (PAI, Pancasila, Bahasa Indonesia, Bahasa Inggris, Matematika, Sejarah, Fisika, Kimia, Biologi, Ekonomi, Sosiologi, Geografi, Seni Budaya 4 cabang, PJOK, Prakarya, Informatika) — ditambah IPA Fase E dan IPS Fase E (Kelas X terpadu). Rumpun MIPA lengkap (Fisika, Kimia, Biologi), rumpun IPS Fase F lengkap (Sejarah, Sosiologi, Ekonomi, Geografi), Kelas X terpadu lengkap (IPA Fase E, IPS Fase E), mapel umum Fase E/F lengkap (PAI, Pancasila, Bahasa Indonesia, Bahasa Inggris, PJOK), Seni lengkap 4 cabang, Prakarya Budi Daya, dan Informatika. Belum dibuat (tanpa peserta Senin, prioritas diturunkan): Matematika Lanjutan, Bahasa Indonesia Lanjutan, Bahasa Inggris Lanjutan, Sejarah Lanjutan, Bahasa Arab.

Tiap folder skill berisi: `SKILL.md` (alur chat 7 langkah + mode cepat + mode instan),
`skill.yaml`, `references/tp-cache.json` (database materi, CP, TP, serta pemetaan Bab buku acuan), `references/semester-map.json`
(pemetaan semester tiap sub-materi untuk Mode Instan), `references/layout-standard.md`
(standar layout dokumen), `references/cek_layout.py` (skrip verifikasi layout —
dijalankan pada dokumen hasil sebelum penyerahan), dan `references/rp-pm-generator-skills-<mapel>.md`
(master prompt pembuat dokumen; saran profil/asesmen tiap materi tersimpan di dalamnya).

## Sumber materi (Fisika)

Isi skill Fisika disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Fisika Fase F** — dikutip verbatim dari **Panduan Mata Pelajaran Fisika 2025** (Pusat Kurikulum dan Pembelajaran; berdasarkan SK Kepala BSKAP No. 046/H/KR/2025). Teks resmi SK 046/H/KR/2025 diverifikasi langsung 10 Des 2026 — kedelapan butir CP Fase F cocok; cp_target FIS-05/FIS-06 diselaraskan ke redaksi resmi (lihat Riwayat versi).
- **Pemetaan Materi Esensial** dari Panduan Mata Pelajaran Fisika 2025 (hlm. 13–14) — 8 materi esensial menjadi FIS-01 s.d. FIS-08. Sub-materi bertanda * di Panduan (Gravitasi; Momentum; Usaha dan Energi; Dinamika Rotasi dan Kesetimbangan Benda Tegar; Elastisitas; Teori Relativitas Khusus; Inti Atom dan Radioaktivitas) adalah materi pilihan sebagai konteks pendalaman — TP-nya tetap tersedia.
- **Buku Siswa** resmi Kemendikdasmen — Kelas XI: "Fisika untuk SMA/MA Kelas XI" (Radjawane, Tinambunan & Jono, 2022, ISBN 978-623-472-721-0 (jil. 1), 7 bab); Kelas XII: "Fisika untuk SMA/MA Kelas XII" (Sarah & Suwarma, 2022, ISBN 978-623-472-722-7 (jil. 2), 9 bab; 5 bab semester 1 + 4 bab semester 2 menurut prakata). Daftar isi kedua buku diverifikasi dari isi buku. Catatan ISBN: nomor 978-623-472-725-8 yang beredar di sebagian sumber adalah ISBN Buku Panduan Guru XII, bukan Buku Siswa.
- **Kinematika pindah ke Fase E** — Panduan Fisika 2025 (hlm. 14): materi kinematika sudah dipindahkan ke Fase E; di Fase F, sub-materi Vektor, Gerak Lurus, Gerak Parabola, dan Gerak Melingkar adalah penguatan Fase E — diajarkan di Kelas XI hanya bila murid belum menguasainya di Kelas X. (Dikonfirmasi teks resmi 046/H/KR/2025: CP IPA Fase E memuat "menganalisis gerak dua dimensi".)

## Sumber materi (Matematika)

Isi skill Matematika disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Matematika Fase E dan Fase F** — dikutip dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (bagian IV.1; Fase E butir 5.1–5.4, Fase F butir 6.1–6.4), diverifikasi langsung 10 Des 2026. Kutipan lengkap tersimpan di `research/cp-046-matematika-fase-e-f.md`. **Pengukuran tidak memiliki butir** pada Fase E maupun Fase F — MAT-03 dicadangkan kosong.
- **Buku Siswa** resmi Kemendikdasmen — Kelas X: "Matematika untuk SMA/MA/SMK/MAK Kelas X" (Edisi Revisi 2023, 7 bab); Kelas XI: "Matematika untuk SMA-MA-SMK-MAK Kelas XI" (Edisi Revisi 2024, ISBN 978-623-388-329-0, 4 bab); Kelas XII: "Matematika untuk SMA/MA/SMK/MAK Kelas XII" (Edisi Revisi 2025, 4 bab).
- **Yang BUKAN bagian skill wajib ini:** **Matriks** dan **Kalkulus** adalah materi **Matematika Tingkat Lanjut** (CP 046/H/KR/2025 bagian IV.2; kutipan di `research/cp-046-matematika-tingkat-lanjut-fase-f.md`) — skill terpisah yang direncanakan. **Sistem persamaan linear tiga variabel (SPLTV)** tidak ada di CP 046 — sub-materinya ditandai **(Pengayaan)** dan diajarkan dari Buku X Bab 4.

TP (Tujuan Pembelajaran) berjumlah 3–5 per sub-materi, hasil analisa keluasan
sub-materi — bukan angka tetap. Rekomendasi jumlah pertemuan sama dengan jumlah
TP (1 pertemuan per TP).

## Sumber materi (Kimia)

Isi skill Kimia disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Kimia Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian IX; 2 elemen: Pemahaman Kimia dan Keterampilan Proses — Keterampilan Proses bukan TP terpisah), diverifikasi langsung 10 Des 2026.
- **Pemetaan Materi Esensial** dari Panduan Mata Pelajaran Kimia 2025 (Tabel 2, hlm. 15–16) — 8 materi esensial menjadi KIM-01 s.d. KIM-08. Tidak ada sub-materi bertanda * (pilihan/pendalaman) di Pemetaan Kimia — semua sub-materi adalah esensial.
- **Buku Siswa** resmi Kemendikdasmen — Kelas XI: "Kimia untuk SMA/MA Kelas XI" (Ramli, Saridewi, Budhi & Suhendar, Cetakan Pertama 2022, ISBN 978-602-427-923-3 (jil. 1), 7 bab); Kelas XII: "Kimia untuk SMA/MA Kelas XII" (Yuliani, Dianhar & Suhendar, 2022, ISBN 978-602-427-968-4 (jil. 2), 4 bab).
- **Dua perpindahan fase menurut Panduan Kimia 2025 (hlm. 16):** stoikiometri pindah seluruhnya ke Fase E (Bab III Buku XI tidak dipakai di skill ini); struktur atom pindah dari Fase E ke Fase F. **Hidrokarbon di Kelas XII** mengikuti contoh ATP Panduan (Tabel 3, hlm. 64–65) — bukan Buku XI Bab IV; pembagian kelas mengikuti ATP: XI = KIM-01 s.d. KIM-05, XII = KIM-06 s.d. KIM-08.

## Sumber materi (Biologi)

Isi skill Biologi disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Biologi Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian X; 2 elemen: Pemahaman Biologi dan Keterampilan Proses — Keterampilan Proses bukan TP terpisah), diverifikasi langsung 10 Des 2026.
- **Pemetaan Materi Esensial** dari Panduan Mata Pelajaran Biologi 2025 (hlm. 14–15) — 7 materi esensial menjadi BIO-01 s.d. BIO-07. Tidak ada sub-materi bertanda * (pilihan/pendalaman) di Pemetaan Biologi — semua sub-materi adalah esensial.
- **Buku Siswa** resmi Kemendikdasmen — Kelas XI: "Biologi untuk SMA/MA Kelas XI" (Solihat, Rustandi, Herpiandi & Nursani, Cetakan Pertama 2022, ISBN 978-602-427-893-9 (jil. 1), 8 bab); Kelas XII: "Biologi untuk SMA/MA Kelas XII (Edisi Revisi)" (Dewi, Shari, Purba & Susilowarno, 2022, ISBN 978-602-427-958-5 (jil. 2), 4 bab).
- **Bioteknologi pindah dari Fase E ke Fase F** menurut Panduan Biologi 2025 (hlm. 15). **Kelas mengikuti Buku Siswa, bukan contoh ATP:** Pembelahan Sel, Enzim, Metabolisme, dan Sintesis Protein di Kelas XII (Buku XII Bab 1–2) dan Pertumbuhan–Perkembangan di Kelas XI (Buku XI Bab 8) — kelima sub-materi itu ditandai tidak pasti di `semester-map.json` untuk konfirmasi ke ATP sekolah.

## Sumber materi (Sejarah)

Isi skill Sejarah disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Sejarah Fase F** — dikutip dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian XIII.1), diverifikasi langsung 10 Des 2026. CP hanya punya satu butir Pemahaman Konsep yang berisi kesembilan topik; `cp_target` tiap materi disusun dari fragmen-fragmen verbatim butir itu (frasa topik persis seperti di CP), didokumentasikan di SKILL.md dan master prompt.
- **Pemetaan Materi Esensial** dari Panduan Mata Pelajaran Sejarah dan Sejarah Tingkat Lanjut Fase F 2025 (hlm. 29) — 9 lingkup materi reguler menjadi SEJ-01 s.d. SEJ-09, identik dengan 9 topik butir Pemahaman Konsep CP. Skill memakai pemisahan Pemetaan (9 materi); contoh ATP Panduan (hlm. 68) hanya punya 8 butir (perlawanan + pergerakan digabung). Hanya bagian reguler Panduan yang dipakai — bukan Sejarah Tingkat Lanjut. Keanehan berkas resmi: header hlm. 3 salah tertulis "Panduan Mata Pelajaran Bahasa Jerman".
- **Buku Siswa** resmi Kemendikdasmen — Kelas XI: "Sejarah untuk SMA-MA-SMK-MAK Kelas XI (Edisi Revisi)" (2024, SIBI id 3966, 4 bab); Kelas XII: "Sejarah untuk SMA-MA Kelas XII" (2022, SIBI id 2472, 4 bab). Tidak ada Edisi Revisi Buku Siswa Sejarah XII di katalog SIBI — buku XII 2022 adalah edisi Kurmer yang berlaku. **Seluruh 34 sub-materi punya bab khusus** — tidak ada sub-materi tanpa bab buku.

## Sumber materi (Sosiologi)

Isi skill Sosiologi disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Sosiologi Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian XVI), diverifikasi langsung 10 Des 2026. CP Fase F merumuskan satu kompetensi terpadu; tiap materi mengutip klausanya.
- **Pemetaan Materi Esensial** dari Panduan Mata Pelajaran Sosiologi Fase F 2025 (hlm. 14) — 4 materi esensial (masing-masing 2 sub-materi a/b) menjadi SOS-01 s.d. SOS-04, dirincikan jadi 17 sub-materi mengikuti topik-topik Panduan dan bab-bab Buku Siswa. Pembagian kelas mengikuti contoh ATP Panduan (hlm. 42): XI = masalah sosial, pemberdayaan, konflik, integrasi; XII = kelompok sosial, kesetaraan, perubahan sosial, globalisasi.
- **Buku Siswa** resmi Kemendikdasmen — Kelas XI: "Sosiologi untuk SMA/MA Kelas XI (Edisi Revisi)" (Pratiwi & Purwasih, 2024, ISBN 978-623-388-481-5, 3 bab); Kelas XII: "Sosiologi untuk SMA/MA Kelas XII" (Purwasih & Pratiwi, Cetakan Pertama 2022, ISBN 978-602-427-973-8, 4 bab). Tidak ada Edisi Revisi Buku XII — 2022 adalah edisi yang berlaku.
- **Kelas buku vs kelas ajar (SOS-03):** kesetaraan & harmoni multikultural diajarkan di Kelas XII per ATP, tetapi babnya (Buku XI Bab 3 "Membangun Harmoni Sosial") ada di Buku XI — ditampilkan "(Kelas XII — Buku XI Bab 3 — …)".

## Sumber materi (Ekonomi)

Isi skill Ekonomi disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Ekonomi Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian XV), diverifikasi langsung 10 Des 2026.
- **Pemetaan Materi Esensial** dari Panduan Mata Pelajaran Ekonomi 2025 (hlm. 15–16) — 6 materi esensial menjadi EKO-01 s.d. EKO-06. Pembagian kelas mengikuti ATP Panduan (hlm. 56–58): Kelas XI = ATP 1–13 (EKO-01 s.d. EKO-04), Kelas XII = ATP 14–19 (EKO-05, EKO-06).
- **Buku Siswa** resmi Kemendikdasmen — Kelas XI: "Ekonomi untuk SMA/MA Kelas XI (Edisi Revisi)" (Nurjanah & Fitriani, 2024, ISBN 978-623-388-196-8, SIBI id 3696, 4 bab); Kelas XII: "Ekonomi untuk SMA/MA Kelas XII" (Cetakan Pertama 2022, ISBN 978-602-427-972-1, 4 bab). Tidak ada Edisi Revisi Buku XII di katalog SIBI — 2022 adalah edisi yang berlaku.
- **EKO-01 & EKO-04 seluruhnya di Kelas XI** per ATP, padahal Buku XII Bab 1 dan Bab 3 mengulang materi yang sama — diperlakukan sebagai pendalaman di XII. **Sub-materi tanpa bagian khusus** (TP dari CP/Panduan): Interaksi antarpasar (XI); Sistem serta alat pembayaran internasional (XII); Siklus akuntansi (XII — Buku XII Bab 4 hanya persamaan dasar + laporan keuangan).

## Sumber materi (Geografi)

Isi skill Geografi disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Geografi Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian XIV), diverifikasi langsung 10 Des 2026.
- **Pemetaan Materi Esensial** dari Panduan Mata Pelajaran Geografi 2025 (Gambar 2, hlm. 16; uraian hlm. 17–32) — 5 materi esensial menjadi GEO-01 s.d. GEO-05, diturunkan dari 33 topik Panduan dipadankan dengan bab Buku Siswa. Urutan materi mengikuti contoh ATP Panduan (hlm. 45–46).
- **Buku Siswa** resmi Kemendikdasmen — Kelas XI: "Geografi untuk SMA/MA Kelas XI (Edisi Revisi)" (Handoyo & Maulia, Edisi Revisi 2024, ISBN 978-623-388-192-0, 4 bab); Kelas XII: "Geografi untuk SMA/MA Kelas XII" (Handoyo, Cetakan Pertama 2022, ISBN 978-602-244-845-7 / 978-602-427-914-1, SIBI id 2436, 3 bab). Tidak ada Edisi Revisi Buku XII — 2022 adalah edisi yang berlaku.
- **Sub-materi tanpa bab khusus** (TP dari CP/Panduan): Bonus Demografi dan Transisi Demografi; bagian dari Tata Kota/Permukiman Kumuh; Komoditas Unggulan dan Geopolitik Perbatasan. Beberapa konsep hanya disebut sepintas di buku (rantai makanan, kawasan lindung, polusi; "green city" dan teori pusat-pinggiran tidak muncul sebagai istilah) — tercatat di master prompt §1.6 dan `_tidak_pasti` semester-map.

## Sumber materi (IPA Fase E)

Isi skill IPA Fase E disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) IPA Fase E** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian VII, baris 5524–5800 teks lengkap 046; blok Fase E baris 5738–5800), diverifikasi langsung 10 Des 2026. Pecahan CP tersimpan di `research/cp-per-mapel/cp-ipa-fase-e.md`.
- **Panduan Mata Pelajaran IPA Fase D dan E 2025** (BSKAP, Revisi 3, 16 Sep 2025, 133 hlm) — ditemukan saat pembangunan gelombang 4 (tidak tercakup dalam pencarian langkah 2 karena IPA terpadu bukan bagian dari 20 mapel fokus); Pemetaan Materi Esensial (Materi 15–25, hlm. 36–58) menjadi IPA-01 s.d. IPA-11. Berkas diambil dari mirror publik atas berkas resmi BSKAP yang sama dan diverifikasi identik (sampul BSKAP, penyusun, kutipan CP cocok verbatim dengan 046). Keanehan berkas resmi: sampul tertulis "SMA/MA/Paket C Kelas XI dan XII" padahal isinya Fase D dan E (Fase E = Kelas X).
- **Buku Siswa** resmi Kemendikdasmen — Kelas X: "Ilmu Pengetahuan Alam untuk SMA/MA Kelas X (Edisi Revisi)" (Krisdianti, Tjahjadarmawan & Puspaningsih, 2023, ISBN 978-623-118-461-0, SIBI id 3277, 320 hlm, 8 bab). Isi penuh buku diekstrak dan diselaraskan (bukan hanya daftar isi).
- **Sub-materi tanpa bab khusus** (TP dari CP/Panduan): Gerak Dua Dimensi (IPA-09 — "gerak dua dimensi"/"gerak parabola" 0 kemunculan di buku); Stoikiometri (konsep mol, penyetaraan, pereaksi pembatas 0 kemunculan di Bab 4); Tata Nama Senyawa; Piramida Ekologi; Metode Ilmiah (buku memakai istilah "kerja ilmiah"). **Kimia Hijau (IPA-12) hanya ada di buku** (Bab 5) — tidak ada di CP 046 maupun Pemetaan Panduan; dicantumkan dan ditandai dapat dilewati. Bab 8 (Perubahan Iklim) adalah unit inkuiri terpadu menurut Petunjuk Penggunaan buku (hlm. xii).
- **Pembagian semester belum pasti:** kata "semester" tidak pernah muncul di buku; pemetaan mengikuti urutan bab (Bab 1–4 Ganjil / Bab 5–8 Genap). Urutan contoh ATP Panduan berbeda dengan urutan bab — bila sekolah mengikuti ATP, IPA-01/03/04/05 pindah ke Ganjil dan IPA-06/07 ke Genap; tercatat di `_tidak_pasti` semester-map.
- **Irisan dengan skill Fisika:** skill Fisika sudah memuat penguatan Fase E (Vektor, Gerak Lurus, Gerak Parabola, Gerak Melingkar + stoikiometri); skill IPA Fase E adalah mapel terpadu Kelas X yang lengkap — keduanya tidak saling mengubah.

## Sumber materi (IPS Fase E)

Isi skill IPS Fase E disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) IPS Fase E** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian XII, baris 6738–7064 teks lengkap 046; blok Fase E saja — blok Fase D baris 6944–7008 dihapus), diverifikasi langsung 10 Des 2026. Pecahan CP tersimpan di `research/cp-per-mapel/cp-ips-fase-e.md`.
- **Panduan Mata Pelajaran Ilmu Pengetahuan Sosial (IPS) Fase D dan E 2025** (BSKAP, Revisi 3, 12 Sep 2025, 137 hlm) — ditemukan saat pembangunan gelombang 4 (tidak tercakup dalam pencarian langkah 2 karena IPS terpadu bukan bagian dari 20 mapel fokus). Berkas diambil dari mirror publik atas berkas resmi BSKAP yang sama dan diverifikasi terhadap teks resmi yang terindeks (judul, penyusun, Pemetaan hlm. 16–17, ATP hlm. 83–85 cocok); disarankan verifikasi md5 silang dengan berkas resmi saat ada akses. 11 materi = 11 butir ATP Fase E (hlm. 83–85) yang menguraikan 9 baris Pemetaan Materi Esensial (hlm. 16–17) — baris 1 diurai jadi IPS-01 + IPS-02, baris 8 diurai jadi IPS-09 + IPS-10.
- **Buku Siswa** resmi Kemendikdasmen — Kelas X: "Ilmu Pengetahuan Sosial untuk SMA/MA Kelas X (Edisi Revisi)" (Oktaiana, Jaya & Satria, 2023, ISBN 978-623-118-469-6, SIBI id 3285, 320 hlm, 4 bab). Isi penuh buku diekstrak dan diselaraskan (bukan hanya daftar isi).
- **Tidak ada sub-materi tanpa bab khusus** di IPS Fase E — seluruh 37 sub-materi merujuk satu Bab yang sebenarnya. Catatan audit: Bab II C terbagi dua materi (metode → IPS-10, alat geospasial → IPS-02); penomoran Bab IV E melompat §E.2 → §E.4 → §E.5 (tidak ada §E.3; "Pasar Modal" anak-bagian §E.2).
- **Pembagian semester belum pasti:** buku tidak menyatakan semester secara eksplisit; pemetaan mengikuti urutan bab (Bab 1–2 Ganjil / Bab 3–4 Genap). Dua materi terbelah antar semester (IPS-01 dan IPS-03) — apakah satu materi harus utuh dalam satu semester perlu konfirmasi ATP sekolah; tercatat di `_tidak_pasti` semester-map.

## Sumber materi (PAI dan Budi Pekerti)

Isi skill PAI dan Budi Pekerti disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) PAI Fase E dan Fase F** — dikutip verbatim dari **Lampiran I Keputusan Kepala BKPDM No. 020 Tahun 2026** (amandemen atas SK Kepala BSKAP No. 046/H/KR/2025; amandemen mengubah CP PAI). Pecahan CP tersimpan di `research/cp-per-mapel/cp-pai.md`.
- **Skill ini khusus Islam:** berkas CP yang dipecah hanya memuat Islam (bagian 1.1 Lampiran I); CP lima agama lain (1.2 dst.) ada di Lampiran I amandemen tetapi belum disalin — mengikuti preseden skill PAI SMP (juga Islam saja). Lima materi = 5 elemen CP Islam (Al-Qur'an Hadis, Akidah, Akhlak, Fikih, Sejarah Peradaban Islam). SKILL.md menyatakan eksplisit jangan mencampur materi agama lain; guru agama lain butuh skill tersendiri (CP-nya perlu disalin dari Lampiran I + Buku Siswanya dicari).
- **Tidak ada Buku Panduan Mata Pelajaran PAI** dalam seri 2025 — skill dibangun dari CP + Buku Siswa (pola yang sama seperti PAI SMP).
- **Buku Siswa** resmi Kemendikdasmen — Kelas X: "Pendidikan Agama Islam dan Budi Pekerti untuk SMA/SMK Kelas X" (2021, cet. 1, ISBN 978-602-244-546-3, 344 hlm); Kelas XI: (2021, cet. 1, ISBN 978-602-244-684-2, 376 hlm); Kelas XII: (2022, cet. 1, ISBN 978-602-244-677-4, 376 hlm — salinan mirror Zenodo, terverifikasi identik dengan edisi resmi). Tidak ada Edisi Revisi Kurikulum Merdeka untuk ketiganya di katalog SIBI (dicek 10 Des 2026). Isi penuh ketiga buku diekstrak dan diselaraskan (bukan hanya daftar isi).
- **Sub-materi tanpa bab khusus** (TP dari CP): "Sumber Hukum Islam dan Wakaf" (X) dan "Ekonomi Syariah dan Wakaf" (XII) — CP menuntut wakaf tetapi tidak ada bab khusus di buku mana pun ("wakaf" hanya disebut sepintas); dokumen tidak mengarang Bab yang tidak ada.
- **Pembagian semester belum pasti:** pola Buku X (Bab 1–5 Ganjil / Bab 6–10 Genap) dipakai untuk XI dan XII; prakata Buku XI/XII tidak menyatakan pembagian semester — konfirmasi ke ATP sekolah; tercatat di `_tidak_pasti` semester-map.

## Sumber materi (Pendidikan Pancasila)

Isi skill Pendidikan Pancasila disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Pendidikan Pancasila Fase E dan Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian II), diverifikasi langsung 10 Des 2026. Pecahan CP tersimpan di `research/cp-per-mapel/cp-pendidikan-pancasila.md`.
- **Panduan Mata Pelajaran Pendidikan Pancasila Fase A-F 2025** (BSKAP, Revisi 3, 12 Sep 2025, 203 hlm) — dokumen mencakup Fase A–F, skill memakai **hanya konten Fase E/F**; materi mengikuti Pemetaan Materi Esensial Panduan (4 elemen CP).
- **Buku Siswa** resmi Kemendikdasmen — Kelas X: Edisi Revisi 2023 (ISBN 978-623-194-603-4); Kelas XI: Cetakan Pertama 2023 (ISBN 978-623-194-623-2) — **tidak ada Edisi Revisi XI di katalog SIBI, jadi ini sudah yang terbaru**; Kelas XII: Edisi Revisi 2023 (ISBN 978-623-194-624-9). Isi penuh ketiga buku diekstrak dan diselaraskan (bukan hanya daftar isi).
- **Sub-materi tanpa bab khusus:** "Makna Kesatuan Pancasila dengan UUD NRI Tahun 1945" (XI) — frasa "kesatuan Pancasila" tidak muncul di Buku XI maupun XII; TP dari CP/Panduan.
- **Tiga benturan kelas ATP Panduan vs bab buku — diputuskan mengikuti bab buku:** ATHG + Solusi ATHG dan Potensi Konflik (ATP: XII, bab khusus hanya di Buku XI); Peran Lembaga-Lembaga Negara (ATP: XI, bab khusus hanya di Buku XII Bab 6).
- **Pembagian semester belum pasti:** tidak satu pun prakata buku menyatakan pembagian semester; pemetaan mengikuti urutan bab (X Bab 1–2 Ganjil / Bab 3–4 Genap; XI sama; XII Bab 1–4 Ganjil / Bab 5–7 Genap) — konfirmasi ke ATP sekolah; tercatat di `_tidak_pasti` semester-map.

## Sumber materi (Bahasa Indonesia)

Isi skill Bahasa Indonesia disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Bahasa Indonesia Fase E dan Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025**, diverifikasi langsung 10 Des 2026. Pecahan CP tersimpan di `research/cp-per-mapel/cp-bahasa-indonesia.md`.
- **Panduan Mata Pelajaran Bahasa Indonesia Fase A-F dan Fase F Tingkat Lanjut 2025** (BSKAP, Revisi 3, 16 Sep 2025, 162 hlm) — dokumen gabungan; skill memakai **hanya bagian reguler** (bukan Tingkat Lanjut). Materi mengikuti Pemetaan Materi Esensial Panduan per jenis teks (4 elemen CP adalah keterampilan berbahasa, bukan topik).
- **Buku Siswa** resmi Kemendikdasmen — Kelas X: "Bahasa Indonesia untuk SMA-SMK-MA-MAK Kelas X (Edisi Revisi)" (2023, ISBN 978-623-118-376-7, 320 hlm, 6 bab); Kelas XII: (Edisi Revisi 2025, ISBN 978-634-00-3113-3, 296 hlm, 5 bab). **Kelas XI: Buku Siswa TIDAK ADA** — tidak ada Buku Siswa BIN XI Kurikulum Merdeka di katalog SIBI (dicek ulang 10 Des 2026 di seluruh 1.669 entri katalog). Seluruh materi Kelas XI (BIN-07 s.d. BIN-10, 15 sub-materi, 47 TP) diajarkan dari CP + Panduan; tidak ada Bab yang dikarang. Bila Edisi Revisi XI terbit nanti, pemetaan XI wajib dicek ulang.
- **Pembagian semester belum pasti:** tidak satu pun buku menyatakan pembagian semester; pemetaan mengikuti urutan bab (X Bab I–III Ganjil / IV–VI Genap; XII Bab 1–2 Ganjil / Bab 3–5 Genap; XI BIN-07/08 Ganjil, BIN-09/10 Genap mengikuti urutan Pemetaan Fase F) — konfirmasi ke ATP sekolah; tercatat di `_tidak_pasti` semester-map.

## Sumber materi (Bahasa Inggris)

Isi skill Bahasa Inggris disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Bahasa Inggris Fase E dan Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025**, diverifikasi langsung 10 Des 2026. Pecahan CP tersimpan di `research/cp-per-mapel/cp-bahasa-inggris.md`.
- **Panduan Mata Pelajaran Bahasa Inggris Fase B-F dan Fase F Tingkat Lanjut 2025** (BSKAP, Revisi 3, 175 hlm) — dokumen gabungan; skill memakai **hanya bagian reguler** (bukan Tingkat Lanjut). Materi mengikuti Pemetaan Materi Esensial Panduan; pembagian kelas mengikuti contoh ATP Fase F Panduan (XI = fiksi/opini, XII = nonfiksi/argumen).
- **Buku Siswa** resmi Kemendikdasmen — Kelas X: "Work in Progress" (6 Bab; pembagian semester dinyatakan eksplisit: Bab 1–4 Semester 1, Bab 5–6 Semester 2); Kelas XI: "English for Change" (5 Unit); Kelas XII: "Life Today" (4 Unit). Ketiga buku reguler hanya ada edisi 2022 — **tidak ada Edisi Revisi** di katalog SIBI; md5 lokal cocok dengan manifest. Isi penuh ketiga buku + Scope and Sequence tiap buku diaudit (bukan hanya daftar isi).
- **Sub-materi tanpa bab khusus (10):** Teks Report, Teks News Item, Announcement, Personal Letter, Advertisement, Invitation, Opening & Closing Conversation, Congratulating & Complimenting, Thanking & Responding, Justifying Personal Preferences — kata-kata kunci itu muncul 0 kali di ketiga buku; TP dari CP/Panduan.
- **Pembagian semester belum pasti (XI/XII):** kedua buku tidak menyatakan pembagian semester (hanya Kelas X yang eksplisit); pemetaan mengikuti urutan unit (XI Unit 1–3 Ganjil / 4–5 Genap; XII Unit 1–2 Ganjil / 3–4 Genap) — konfirmasi ke ATP sekolah; tercatat di `_tidak_pasti` semester-map.

## Sumber materi (PJOK)

Isi skill PJOK disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) PJOK Fase E dan Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian XXI), diverifikasi langsung 10 Des 2026. Pecahan CP tersimpan di `research/cp-per-mapel/cp-pjok.md`.
- **Panduan Mata Pelajaran PJOK Fase A-F 2025** (BSKAP, Revisi 3, 166 hlm) — dokumen mencakup Fase A–F, skill memakai **hanya konten Fase E/F**; materi mengikuti Pemetaan Materi Esensial Panduan (hlm. 23–25). Catatan: contoh ATP Fase F di Panduan berlabel SMK saja.
- **Buku Siswa** resmi Kemendikdasmen — Kelas X: Cetakan pertama 2024 (ISBN 978-634-00-0094-8, 240 hlm, 6 Bab); Kelas XI: Cetakan pertama 2024 (ISBN 978-634-00-0095-5, 256 hlm, 6 Bab); Kelas XII: Edisi Revisi 2025 (ISBN 978-634-00-3301-4, 280 hlm, 5 Bab). Dicek langsung ke API katalog SIBI (10 Des 2026): tepat satu Buku Siswa Kurmer per kelas — tidak ada Edisi Revisi X/XI; tidak ada edisi lama yang menyelinap. Isi penuh ketiga buku diekstrak dan diselaraskan (bukan hanya daftar isi).
- **Cabang olahraga adalah tema, bukan Bab:** tiap RPM PJOK-01 memakai satu konteks cabang olahraga (default bola voli) yang dipilih guru; buku tidak menetapkan satu cabang wajib. Bab II Buku XI dipakai bersama PJOK-01 dan PJOK-02 (dibedakan sisi eksekusi vs sisi taktis).
- **Aktivitas air kondisional:** renang hanya contoh konteks di dalam bab (tidak ada bab khusus renang); RPM renang hanya bila sekolah punya akses kolam yang aman.
- **Pembagian semester belum pasti:** tidak satu pun prakata buku menyatakan pembagian semester; pemetaan mengikuti urutan bab (X Bab 1–3 Ganjil / Bab 4–6 Genap; XI Bab I–III / Bab IV–VI; XII Bab 1–3 / Bab 4–5) — konfirmasi ke ATP sekolah; tercatat di `_tidak_pasti` semester-map.

## Sumber materi (Seni Rupa)

Isi skill Seni Rupa disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Seni Rupa Fase E dan Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian XVIII.2), diverifikasi langsung 10 Des 2026. Pecahan CP per cabang tersimpan di `research/cp-per-mapel/cp-seni-budaya.md` (Rupa: baris 251–422).
- **Panduan Mata Pelajaran Seni Rupa Fase A-F 2025** (BSKAP, Revisi 3, 121 hlm) — skill memakai **hanya konten Fase E/F**; materi mengikuti Pemetaan Materi Esensial Panduan (hlm. 47–53). Contoh ATP Fase F Panduan (hlm. 71–72, 13 butir: XI 1–6 / XII 7–13) menjadi jangkar pembagian kelas Fase F.
- **Tidak ada Buku Siswa Seni Rupa SMA** Kurikulum Merdeka di katalog SIBI — rujukan bab adalah **Buku Panduan Guru** resmi Kemendikdasmen, ketiganya Edisi Revisi: Kelas X (2023, ISBN 978-623-118-400-9, 248 hlm, 6 Bab, SIBI id 3351); Kelas XI (2024, ISBN 978-623-388-170-8, 264 hlm, 4 Bab, SIBI id 3687); Kelas XII (2025, ISBN 978-634-00-3297-0, 280 hlm, 4 Bab, SIBI id 3937). Isi penuh ketiga buku + Panduan diekstrak dan diselaraskan (bukan hanya daftar isi).
- **Sub-materi tanpa bab khusus (1):** RUP-03 "Fungsi karya seni rupa" (murni/terapan/media baru) hanya ada di Pemetaan Panduan (hlm. 21–23); TP-nya tetap dipakai dari CP/Panduan dan dokumen tidak mengarang Bab yang tidak ada.
- **Pembagian semester:** Kelas X eksplisit dari buku (Bab I Ganjil; Bab II–VI Genap) + tabel ATP-nya; semester XI dan XII seluruhnya asumsi urutan Bab (Bab I–II Ganjil / III–IV Genap) — konfirmasi ke ATP sekolah Anda; tercatat di `_tidak_pasti` semester-map.

## Sumber materi (Seni Musik)

Isi skill Seni Musik disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Seni Musik Fase E dan Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian XVIII.1), diverifikasi langsung 10 Des 2026. Pecahan CP per cabang tersimpan di `research/cp-per-mapel/cp-seni-budaya.md`.
- **Panduan Mata Pelajaran Seni Musik Fase A-F 2025** (BSKAP, Revisi 3, 171 hlm) — skill memakai **hanya konten Fase E/F**; materi mengikuti Pemetaan Materi Esensial Panduan (8 materi Fase E + 7 materi Fase F), bukan pengelompokan 5 elemen CP semata. Catatan: Panduan tidak memuat contoh ATP jenjang SMA (hanya Fase B SD dan Fase D SMP).
- **Tidak ada Buku Siswa Seni Musik SMA** Kurikulum Merdeka di katalog SIBI — rujukan bab adalah **Buku Panduan Guru** resmi Kemendikdasmen: Kelas X (Edisi Revisi 2023, ISBN 978-623-118-525-9, 296 hlm, 5 Bab, SIBI id 3303); Kelas XI (Edisi Revisi 2024, 288 hlm, 4 Bab, SIBI id 3746); Kelas XII (SIBI id 3967, 4 Unit — judul katalog menulis "Edisi Revisi" tetapi berkas resmi menyatakan Cetakan pertama 2022, ISBN 978-602-244-440-4; bila Edisi Revisi XII terbit, pemetaan Unit XII wajib dicek ulang). Alur Tujuan Pembelajaran Fase F di Buku XI (hlm. 12) dipakai sebagai jangkar pembagian kelas XI vs XII.
- **Sub-materi tanpa bab khusus (1):** MUS-11 "Mendokumentasikan kebiasaan bermusik" (Kelas XII; TP dari CP Fase F 6.3 + Panduan). Buku XII memakai "Unit", bukan "Bab" — rujukan Kelas XII ditulis "Unit 1–4" di seluruh skill.
- **Pembagian semester seluruhnya belum pasti:** tidak ada sumber semester di mana pun; pemetaan memakai asumsi urutan Bab/Unit (paruh pertama Ganjil, paruh kedua Genap) — konfirmasi ke ATP sekolah Anda; tercatat di `_tidak_pasti` semester-map.

## Sumber materi (Seni Teater)

Isi skill Seni Teater disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Seni Teater Fase E dan Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian XVIII.4), diverifikasi langsung 10 Des 2026. Pecahan CP per cabang tersimpan di `research/cp-per-mapel/cp-seni-budaya.md`. Materi mengikuti 5 elemen CP (Mengalami, Merefleksikan, Berpikir dan Bekerja Artistik, Menciptakan, Berdampak), selaras dengan Pemetaan Materi Esensial Panduan.
- **Panduan Mata Pelajaran Seni Teater 2025** (BSKAP, Revisi 3, 126 hlm) — **hanya Fase D dan E; TIDAK ADA Panduan Fase F Teater.** Materi Fase F dibangun dari CP 046 butir 6.1–6.5 + contoh ATP Fase F di Panduan (hlm. 70–72, kolom Kelas XI/XII) + ATP di Buku Panduan Guru XI/XII. Dua celah Panduan dicatat di skill: tabel ATP Fase E tidak ada di Panduan, dan uraian rinci Fase E hanya untuk 3 elemen pertama — detail Fase E diambil dari CP + Buku X.
- **Tidak ada Buku Siswa Seni Teater SMA** Kurikulum Merdeka di katalog SIBI — rujukan bab adalah **Buku Panduan Guru** resmi Kemendikdasmen, ketiganya Edisi Revisi: Kelas X (2023, 264 hlm, SIBI id 3347, Bab I–IV); Kelas XI (2024, 248 hlm, SIBI id 3689, Bab I–IV); Kelas XII (2025, 320 hlm, SIBI id 3993, Bab 1–4). Isi penuh ketiga buku diekstrak dan diselaraskan (bukan hanya daftar isi).
- **Sub-materi tanpa sub-bab khusus (1):** teater propaganda (Kelas X Bab III) — CP Fase E menuntut genre propaganda tetapi Buku X tidak punya sub-bab khusus; TP dipakai dari CP + pendalaman naskah Bab III (6 kemunculan "propaganda" di Buku X); tidak ada Bab yang dikarang.
- **Pembagian semester:** X dan XI sudah pasti dari ATP buku masing-masing (X: Bab I–II Ganjil / III–IV Genap; XI: butir ATP 1–8 Ganjil / 9–14 Genap); semester Kelas XII seluruhnya asumsi urutan Bab (Bab 1–2 Ganjil / 3–4 Genap) — konfirmasi ke ATP sekolah Anda; tercatat di `_tidak_pasti` semester-map.

## Sumber materi (Seni Tari)

Isi skill Seni Tari disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Seni Tari Fase E dan Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian XVIII.3), diverifikasi langsung 10 Des 2026. Pecahan CP per cabang tersimpan di `research/cp-per-mapel/cp-seni-budaya.md` (baris 423–662).
- **Panduan Mata Pelajaran Seni Tari Fase A-F 2025** (BSKAP, Revisi 3, 141 hlm) — skill memakai **hanya konten Fase E/F**; materi mengikuti Pemetaan Materi Esensial Panduan, bukan 5 elemen CP (CP sendiri menyatakan elemen adalah siklus proses belajar, bukan pembagian topik — keputusan yang sama seperti skill SMP Seni Tari, 4 Des 2026). Fase E: Makna dan Simbol Tari, Karya Tari berdasarkan Pola Garapan, Pertunjukkan Tari; Fase F: Apresiasi Nilai Estetis Tari, Komposisi Tari, Manajemen Produksi. **Komposisi Tari di Kelas XII, bukan X**, sesuai catatan eksplisit Panduan (berubah dari X menjadi XII); satu sub-materi Bab 4 XI tetap di XI sebagai jembatan.
- **Tidak ada Buku Siswa Seni Tari SMA** Kurikulum Merdeka di katalog SIBI — rujukan bab adalah **Buku Panduan Guru** resmi Kemendikdasmen: Kelas X (Edisi Revisi 2023, ISBN 978-623-118-431-3, 5 Bab, 57 JP, SIBI id 3297); Kelas XI (Edisi Revisi 2024, ISBN 978-623-388-176-0, 5 Bab, 45 JP, SIBI id 3688 — tabel ATP tahunannya memastikan Bab 1 = Semester 1, Bab 5 = Semester 2); Kelas XII (2022, tanpa Edisi Revisi di SIBI, ISBN 978-602-244-766-5, **4 Unit bukan Bab**, 14 pertemuan, SIBI id 2210). Seluruh 26 sub-materi punya Bab/Unit khusus di kelasnya.
- **Pembagian semester sebagian besar asumsi:** BG X dan XII tidak memuat penanda semester; pemetaan memakai urutan Bab/Unit (paruh pertama Ganjil, paruh kedua Genap, seimbang JP) — konfirmasi ke ATP sekolah Anda; tercatat di `_tidak_pasti` semester-map. Catatan: Bab III Kelas X terbelah antar semester; Unit 3 Kelas XII dipecah menjadi dua sub-materi; BG XII Unit 2 bertentangan dengan dirinya sendiri (kepala: 4 pertemuan; uraian: 2 pertemuan) — skill memakai 4.

## Sumber materi (Prakarya — Budi Daya)

Isi skill Prakarya disusun dari dokumen resmi (Budi Daya saja, mengikuti pola SMP):

- **CP (Capaian Pembelajaran) Prakarya dan Kewirausahaan** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025**: Fase F dari Lampiran II Bagian XX.1–XX.4 (4 aspek — skill memakai **Budi Daya saja**), Fase E dari Bagian XIX.1–XX.4 Prakarya sebagai lampiran. Pecahan CP tersimpan di `research/cp-per-mapel/cp-prakarya-dan-kewirausahaan.md`.
- **Panduan Mata Pelajaran Prakarya Budi Daya Fase D-F 2025** (BSKAP, Revisi 3, 90 hlm) — skill memakai **hanya konten Fase E/F**; materi mengikuti Pemetaan Materi Esensial Panduan (6 materi) + **1 materi tambahan MAT-10 Evaluasi dan refleksi** (Kelas XII) — Pemetaan tidak memberi evaluasi materi sendiri, tetapi CP Fase F elemen 4 menuntutnya dan ATP Fase F butir 7 menempatkannya di Kelas XII.
- **Tidak ada Buku Siswa Prakarya SMA** Kurikulum Merdeka di katalog SIBI — rujukan adalah **Buku Panduan Guru Budi Daya** resmi Kemendikdasmen, satu edisi 2022 per kelas (tanpa Edisi Revisi): Kelas X (ISBN 978-602-244-901-0, 216 hlm, SIBI id 1571); Kelas XI (ISBN 978-602-427-906-6, 240 hlm, SIBI id 1832); Kelas XII (ISBN 978-602-427-907-3, 216 hlm, SIBI id 2400). Buku memakai "Unit"/"KP", bukan "Bab". Buku berbasis CP 008/H/KR/2022; CP 046/H/KR/2025 menjadi patokan bila redaksi berbeda.
- **Sub-materi tanpa unit khusus di buku (5):** Komponen rencana kegiatan budi daya (Panduan Tabel 4); Harga pokok produksi dan Break Even Point (HPP/BEP: 0 kemunculan di BG XII; BEP justru muncul di BG X); Layanan pelanggan dan penanganan keluhan (0 kemunculan di ketiga BG); Evaluasi kepuasan pelanggan (0 kemunculan); Kriteria standar produk (0 kemunculan harfiah di BG XI — isi dari Panduan Materi 3 Fase F). TP-nya tetap dipakai dari CP/Panduan dan dokumen tidak mengarang unit yang tidak ada.
- **Pembagian semester:** mengikuti urutan unit (X: Unit I–II Ganjil / Unit III Genap; XI: Unit 1 Ganjil / Unit 2 Genap; XII: Unit 1 Ganjil / Unit 2 Genap); MAT-08 terbelah antar semester — konfirmasi ke ATP sekolah Anda; tercatat di `_tidak_pasti` semester-map.

## Sumber materi (Informatika)

Isi skill Informatika disusun dari dokumen resmi:

- **CP (Capaian Pembelajaran) Informatika Fase E dan Fase F** — dikutip verbatim dari teks resmi **SK Kepala BSKAP No. 046/H/KR/2025** (Lampiran II Bagian XI, baris 6395–6737; PDF hlm. 177–186), dipecah saat gelombang 6 (10 Des 2026) ke `research/cp-per-mapel/cp-informatika.md`. Hanya Fase E/F; blok Fase D dibuang. Catatan: **Fase E hanya memuat 2 elemen** (2.1 Berpikir Komputasional, 2.2 Literasi Digital); Analisis Data dan Algoritma dan Pemrograman baru muncul eksplisit di Fase F (3.3, 3.4). Teks 046 untuk Fase F tertulis "Pada akhir Fase E" — kemungkinan salah ketik resmi, dicatat di berkas CP.
- **Panduan Mata Pelajaran Informatika Fase D-F 2025** (BSKAP, Revisi 3, 12 Sep 2025, 146 hlm) — ditemukan saat gelombang 6; materi mengikuti Pemetaan Materi Esensial Panduan (hlm. 15–71); kelompok Fase F ke-3 (Sistem dan Keamanan Jaringan) dipecah menjadi 5 materi (INF-09 s.d. INF-12 + bagian INF-13) karena baris-baris tabelnya terlalu banyak untuk satu materi.
- **Buku Siswa** resmi Kemendikdasmen: Kelas X (Edisi Revisi 2023, ISBN 978-623-118-492-4, 272 hlm, SIBI id 3893); Kelas XI (Edisi Revisi 2024, ISBN 978-623-118-492-4, 312 hlm, SIBI id 3864); Kelas XII (Cetakan pertama 2022, ISBN 978-602-244-505-0, 248 hlm, SIBI id 2439 — **PDF hasil pindai tanpa lapisan teks**; isi Bab XII tercakup penuh lewat Buku Panduan Guru XII). **Buku Panduan Guru** juga diunduh: X Edisi Revisi 2023 (SIBI id 3921), XI Edisi Revisi 2024 (SIBI id 3863), XII Cetakan pertama 2022 (SIBI id 2358). Kata Pengantar BS XII mengutip CP lama 033/H/KR/2022, bukan 046/2025 — pemetaan Bab XII ke CP 046 bersifat tematis, bukan 1:1.
- **Sub-materi tanpa bab khusus (7):** Kualitas, pemeliharaan, dan penyempurnaan program; Merancang kebutuhan sistem komputer; Mengkreasi konten digital dengan peralatan dan metode yang bervariasi; Teknologi digital dalam demokrasi; Pengelolaan kata sandi dan autentikasi dua langkah beragam moda; Platform lokapasar, perbankan digital, dan dompet digital; plus "menyaring konten negatif" (sebagian dari INF-05). TP-nya tetap dipakai dari CP/Panduan dan dokumen tidak mengarang Bab yang tidak ada.
- **Pembagian semester:** Kelas X mengikuti buku; semester XI/XII seluruhnya asumsi urutan Bab (XI Bab 1–2 Ganjil / 3–5 Genap; XII Bab 1–3 Ganjil / 4–6 Genap) — konfirmasi ke guru Informatika Senin; tercatat di `_tidak_pasti` semester-map.

## Cara instalasi (singkat)

1. Buka tautan folder Drive paket ini.
2. Pilih folder mapel yang Anda ajar (mis. `rpm-fisika`), atau salin dulu seluruh
   folder paket ini ke Drive Anda sendiri.
3. Kirim tautan folder mapel itu ke chat Muse Anda, dan minta Muse memasang
   skill-nya.
4. Muse mengunduh dan memasang file skill ke komputer virtualnya, lalu
   mengonfirmasi skill sudah aktif.

Panduan langkah demi langkah ada di `PANDUAN-GURU.md` (Tingkat 1).

## Cara pakai (singkat)

Ketik **"buatkan RPM"** di chat, jawab identitas guru sekali di awal sesi
(Langkah 0), lalu ikuti langkah-langkah dengan membalas angka: materi → sub-materi →
jumlah pertemuan → JP → model → dimensi profil → asesmen. Saat memulai, pilih modenya: **Mode Bertahap** (alur 7 langkah, satu RPM) atau **Mode Instan** (banyak RPM sekaligus untuk satu jenjang + satu semester — pilih jenjang, semester, sub-materi dari daftar, lalu JP; parameter lain otomatis dari rekomendasi skill). TP ditampilkan
otomatis setelah sub-materi dipilih, beserta kelasnya (tiap sub-materi sudah
ditetapkan satu kelas — alur 7 langkah, tanpa langkah memilih kelas).

Bisa juga **mode cepat**: kirim semua parameter sekaligus dalam satu pesan
mengikuti template di `SKILL.md` — dokumen langsung dibuat.

Hasil RPM diserahkan ganda: lampiran di chat **dan** salinan di folder Google
Drive "RPM" (default; bisa diganti di Langkah 0), lengkap dengan tautannya.

## Cara kustomisasi (singkat)

- **Identitas default** (sekolah, guru, NIP/NIPPPK, kota): jawab di Langkah 0 tiap sesi,
  atau tulis permanen di Langkah 0 pada `SKILL.md`.
- **Kop/logo sekolah**: tambahkan aturannya di `references/layout-standard.md`.
- **Ubah/tambah TP**: edit `references/tp-cache.json` (tiap TP diawali "Murid"
  dan mengandung kata "melalui"; 3–5 TP per sub-materi).
- **Mapel baru**: salin satu folder skill sebagai template, ganti isi
  `tp-cache.json` dengan CP/Pemetaan/TP mapel baru, lalu sesuaikan `SKILL.md`
  dan `skill.yaml`.

Penjelasan lengkap ada di `PANDUAN-GURU.md` (Tingkat 3).

## Catatan penting

- **Update tidak otomatis.** Bila ada versi baru paket ini, unduh dan pasang
  ulang — versi lama tidak berubah sendiri. Bila Anda sudah mengkustom skill,
  terapkan lagi kustomisasi Anda pada versi baru.
- Skill ini hanya membuat dokumen RPM. Skill pembuat soal (asesmen) tidak
  termasuk dalam paket ini.
- Dokumen RPM dibangun dengan **python-docx** (bukan alat artifact), supaya
  semua daftar memakai list Word asli dengan hanging indent sesuai standar.

## Riwayat versi

- **1.0 SMA — 10 Desember 2026:** Paket SMA dimulai. Fisika (Fase F, Kelas XI–XII) sebagai mapel pertama: 8 materi, 31 sub-materi, 108 TP; Matematika (Fase E/F, Kelas X–XII): 4 materi, 20 sub-materi, 73 TP; alur 7 langkah + mode cepat + Mode Instan (Jenjang → Semester → pilih dari daftar → Langkah JP tersendiri: 2 JP default / 3 JP / selang-seling); 1 JP = 45 menit; materi mengikuti Pemetaan Materi Esensial Panduan Fisika 2025; sub-materi penguatan Fase E (Vektor & Kinematika) dan sub-materi pilihan pendalaman (*) ditandai di Langkah 2.
- **10 Desember 2026 (malam) — Verifikasi CP 046/H/KR/2025 selesai ("cek-046" ditutup):** teks resmi SK 046/H/KR/2025 dan amandemen BKPDM 020/2026 dibuka langsung. Fisika: kedelapan butir CP Fase F cocok; cp_target FIS-05/FIS-06 diselaraskan ke redaksi resmi (tanpa tambahan frasa); hash TP tetap `0f4173cabc2d8ece`. Matematika: cp_target MAT-02/MAT-04/MAT-05 diselaraskan ke redaksi 046; sub-materi "Matriks dan operasinya" beserta 4 TP-nya dipindahkan ke skill Matematika Tingkat Lanjut (benih di `research/matriks-untuk-tingkat-lanjut.md`); SPLTV ditandai (Pengayaan); total 77 → **73 TP**, 21 → **20 sub-materi**, hash baru **`d6340345bcafa629`**. Amandemen BKPDM 020/2026 hanya mengubah CP PAI — Fisika/Matematika tidak tersentuh; skill PAI SMA nanti wajib memakai BKPDM 020/2026 Lampiran I. Kutipan resmi tersimpan di `research/cp-046-*.md`.
- **10 Desember 2026 — Gelombang 2: Kimia + Biologi (rumpun MIPA lengkap):** Kimia (Fase F, Kelas XI–XII): 8 materi, 27 sub-materi, 95 TP, hash `0d5c67dfea8db838`; Biologi (Fase F, Kelas XI–XII): 7 materi, 18 sub-materi, 72 TP, hash `773a93675af6c567`. Materi mengikuti Pemetaan Materi Esensial Panduan masing-masing (Kimia Tabel 2 hlm. 15–16; Biologi hlm. 14–15); tidak ada sub-materi pilihan (*) di kedua mapel. Kimia: stoikiometri pindah ke Fase E, struktur atom pindah ke Fase F, Hidrokarbon di Kelas XII mengikuti ATP Panduan (bukan Buku XI Bab IV). Biologi: Bioteknologi pindah dari Fase E ke Fase F; kelas mengikuti Buku Siswa (bukan contoh ATP) untuk Pembelahan Sel, Enzim/Metabolisme, Sintesis Protein (XII) dan Pertumbuhan–Perkembangan (XI). Total paket kini **4 mapel, 27 materi, 96 sub-materi, 348 TP**.
- **10 Desember 2026 — Penyelarasan ulang (re-alignment) keempat mapel terhadap isi penuh Buku Siswa + Panduan + CP:** keempat skill diaudit ulang terhadap teks lengkap Buku Siswa (bukan hanya daftar isi), Pemetaan Materi Esensial Panduan, dan CP 046. **Matematika berubah:** build awal memakai Buku XI Cetakan Pertama 2021 (3 bab); yang benar Edisi Revisi 2024 (4 bab) — Statistika kini Bab 1 (bukan Bab 3), Transformasi Fungsi Bab 3 (bukan tanpa bab khusus), Lingkaran Bab 4 (bukan Bab 2); sub-materi "luas juring" dihapus (0 kemunculan di buku dan CP — Pengukuran hanya Fase D); TP peluang bersyarat (Buku X) dan determinan SPLTV dibersihkan; pemetaan semester XI dibalik mengikuti urutan Bab yang benar. Hitungan tetap 4 materi / 20 sub-materi / 73 TP, hash baru **`bef50c60ee16ef2f`** (sebelumnya `d6340345bcafa629`). **Fisika, Kimia, Biologi: TP tidak berubah** (hash tetap `0f4173cabc2d8ece`, `0d5c67dfea8db838`, `773a93675af6c567`) — hanya perbaikan dokumentasi: Fisika (cakupan Bab 3 XI untuk Dinamika Rotasi hanya momen gaya & momen inersia; Prinsip Pascal tidak ada di Bab 4 XI), Kimia (penjelasan semester XI diperbaiki Bab 1–2 Ganjil; bukti Hidrokarbon/asam-basa/daya hantar dilengkapi di `_tidak_pasti`), Biologi (kelima konflik kelas vs contoh ATP dikonfirmasi dari isi bab). Total paket tetap **4 mapel, 27 materi, 96 sub-materi, 348 TP**. Ekstrak teks penuh tersimpan di `research/extracts-<mapel>/`. Keempat sample RPM lolos `cek_layout.py` ("SEMUA CEK LOLOS").
- **10 Desember 2026 — Gelombang 3: Sejarah + Sosiologi + Ekonomi + Geografi (rumpun IPS Fase F lengkap):** Sejarah (Fase F, Kelas XI–XII): 9 materi, 34 sub-materi, 117 TP, hash `190a13cd16fdd379`; Sosiologi (Fase F): 4 materi, 17 sub-materi, 63 TP, hash `04fdab3cf36b3349`; Ekonomi (Fase F): 6 materi, 28 sub-materi, 89 TP, hash `147b7dafafe5c9a4`; Geografi (Fase F): 5 materi, 28 sub-materi, 109 TP, hash `0b89d8e619e78675`. Keempat skill dibangun dari teks penuh Buku Siswa (bukan hanya daftar isi) + Pemetaan Materi Esensial Panduan + CP 046 sebagai patokan utama, mengikuti aturan penyelarasan yang ditetapkan setelah kasus edisi lama Matematika. Edisi buku dicek ke katalog SIBI: Sejarah XI Edisi Revisi 2024 (XII 2022, tanpa Revisi); Sosiologi XI Edisi Revisi 2024 (XII 2022, tanpa Revisi); Ekonomi XI Edisi Revisi 2024 (XII 2022, tanpa Revisi); Geografi XI Edisi Revisi 2024 (XII 2022, tanpa Revisi). Sejarah: hanya bagian reguler Panduan gabungan yang dipakai (bukan Sejarah Tingkat Lanjut); seluruh 34 sub-materi punya bab khusus. Sosiologi: SOS-03 diajarkan di XII per ATP tetapi babnya di Buku XI Bab 3. Ekonomi: EKO-01 & EKO-04 seluruhnya di XI per ATP; 3 sub-materi tanpa bagian khusus di buku. Geografi: 3 sub-materi tanpa bab khusus; beberapa konsep hanya disebut sepintas di buku. Pembagian semester keempat mapel mengikuti urutan bab dan seluruhnya ditandai tidak pasti di `_tidak_pasti` semester-map. Total paket kini **8 mapel, 51 materi, 203 sub-materi, 726 TP**. Keempat sample RPM lolos `cek_layout.py` ("SEMUA CEK LOLOS").
- **10 Desember 2026 — Gelombang 4: IPA Fase E + IPS Fase E (Kelas X terpadu):** IPA Fase E (Kelas X): 12 materi, 37 sub-materi, 111 TP, hash `d407a8fb61a235a2`; IPS Fase E (Kelas X): 11 materi, 37 sub-materi, 132 TP, hash `5691f2371cd1ec1b`. Kedua skill dibangun dari teks penuh Buku Siswa + CP 046 sebagai patokan utama. **Koreksi penting:** Panduan Mata Pelajaran ternyata ADA untuk kedua mapel terpadu ini — Panduan IPA Fase D dan E 2025 (Revisi 3, 133 hlm) dan Panduan IPS Fase D dan E 2025 (Revisi 3, 137 hlm) — keduanya ditemukan saat gelombang 4 karena tidak tercakup dalam 20 mapel fokus langkah 2 (jadi catatan langkah 2 "hanya PAI yang hilang" perlu dikoreksi: yang benar-benar tanpa Panduan hanya PAI). CP dipecah dari teks lengkap 046 (IPA Bagian VII baris 5524–5800; IPS Bagian XII baris 6738–7064) ke `research/cp-per-mapel/cp-ipa-fase-e.md` dan `cp-ips-fase-e.md`. IPA: materi mengikuti Pemetaan Panduan (Materi 15–25); Gerak Dua Dimensi dan Stoikiometri tanpa bab khusus; Kimia Hijau hanya ada di buku (ditandai dapat dilewati); semester mengikuti urutan bab, urutan contoh ATP berbeda. IPS: 11 materi = 11 butir ATP Fase E yang menguraikan 9 baris Pemetaan; seluruh 37 sub-materi punya bab khusus; dua materi terbelah antar semester (IPS-01, IPS-03). Total paket kini **10 mapel, 74 materi, 277 sub-materi, 969 TP**. Kedua sample RPM lolos `cek_layout.py` ("SEMUA CEK LOLOS").
- **10 Desember 2026 — Gelombang 5: PAI + Pendidikan Pancasila + Bahasa Indonesia + Bahasa Inggris + PJOK (mapel umum Fase E/F lengkap):** PAI dan Budi Pekerti (Fase E/F, Kelas X–XII): 5 materi, 32 sub-materi, 119 TP, hash `5b4979c596b08caf`; Pendidikan Pancasila (Fase E/F): 4 materi, 27 sub-materi, 89 TP, hash `9f859bee43c94b57`; Bahasa Indonesia (Fase E/F): 15 materi, 58 sub-materi, 189 TP, hash `9c1813f1eeb8e5ed`; Bahasa Inggris (Fase E/F): 9 materi, 31 sub-materi, 107 TP, hash `4d91d8a0f5fecb6e`; PJOK (Fase E/F): 4 materi, 30 sub-materi, 102 TP, hash `09b55968874efae3`. Kelima skill dibangun dari teks penuh Buku Siswa (bukan hanya daftar isi) + Pemetaan Materi Esensial Panduan + CP 046 sebagai patokan utama; edisi buku dicek ke katalog SIBI. **PAI khusus Islam** (berkas CP yang dipecah hanya memuat Islam 1.1; CP agama lain belum disalin — guru agama lain butuh skill tersendiri) dan **tanpa Panduan** (dibangun dari CP + Buku Siswa). **BIN XI: Buku Siswa tidak ada** di SIBI (dicek ulang seluruh 1.669 entri katalog) — seluruh materi XI (15 sub-materi, 47 TP) dari CP + Panduan. Pancasila: XI Cetakan Pertama 2023 adalah edisi terbaru (tidak ada Revisi XI); 3 benturan kelas ATP vs bab buku diputuskan mengikuti bab buku. ENG: 10 sub-materi tanpa bab khusus (report/news item, announcement, dsb. — 0 kemunculan di buku). PJOK: cabang olahraga adalah tema (bukan Bab); aktivitas air kondisional pada fasilitas kolam. Pembagian semester kelima mapel mengikuti urutan bab/unit dan seluruhnya ditandai tidak pasti di `_tidak_pasti` semester-map. Total paket kini **15 mapel, 111 materi, 455 sub-materi, 1575 TP**. Kelima sample RPM lolos `cek_layout.py` ("SEMUA CEK LOLOS").
- **10 Desember 2026 — Gelombang 6 (FINAL Senin): Seni Rupa + Seni Musik + Seni Teater + Seni Tari + Prakarya Budi Daya + Informatika (16 mapel peserta Senin lengkap):** Seni Rupa (Fase E/F): 14 materi, 42 sub-materi, 152 TP, hash `130b9c0decd6b05c`; Seni Musik (Fase E/F): 15 materi, 44 sub-materi, 140 TP, hash `a60a0a7bff4fc954`; Seni Teater (Fase E/F): 5 materi, 38 sub-materi, 133 TP, hash `f0aa701224f01510`; Seni Tari (Fase E/F): 6 materi, 26 sub-materi, 82 TP, hash `d8939db9b05d2c84`; Prakarya Budi Daya (Fase E/F): 10 materi, 36 sub-materi, 125 TP, hash `4cf31cb59bd2177a`; Informatika (Fase E/F): 13 materi, 55 sub-materi, 171 TP, hash `3e33266e0aba9eb1`. Keenam skill dibangun dari teks penuh buku + Pemetaan Materi Esensial Panduan + CP 046 sebagai patokan utama; edisi buku dicek ke katalog SIBI. **Seni: tidak ada Buku Siswa SMA** untuk satu pun cabang — rujukan bab adalah Buku Panduan Guru per cabang per kelas (ketiganya ditemukan lengkap di SIBI; Seni Tari XII 2022 tanpa Revisi; Seni Musik XII Cetakan pertama 2022 walau judul katalog menulis "Edisi Revisi"). **Seni Teater: Panduan hanya Fase D dan E** — Fase F dari CP 6.1–6.5 + contoh ATP Fase F. **Prakarya: Budi Daya saja** (pola SMP); MAT-10 Evaluasi ditambahkan di luar 6 materi Pemetaan karena CP Fase F elemen 4 menuntutnya. **Informatika: sumber dikumpulkan saat gelombang 6** — CP dipecah dari 046 Bagian XI (baris 6395–6737; PDF hlm. 177–186), Panduan Informatika Fase D-F 2025 Revisi 3 (146 hlm) ditemukan, Buku Siswa X/XI Revisi + XII Cetakan pertama 2022 (PDF pindai tanpa teks; isi tercakup lewat BG XII) + ketiga Buku Panduan Guru. Pembagian semester keenam mapel mengikuti urutan bab/unit dan sebagian besar ditandai tidak pasti di `_tidak_pasti` semester-map. Total paket kini **21 mapel, 174 materi, 696 sub-materi, 2378 TP** — seluruh 16 mapel peserta pelatihan Senin 14 Desember 2026 sudah ada skill-nya, ditambah IPA Fase E dan IPS Fase E. Keenam sample RPM lolos `cek_layout.py` ("SEMUA CEK LOLOS").
