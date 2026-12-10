# RP PM GENERATOR — SENI MUSIK SMA (FASE E/F)

Panduan database dan logika pembuatan RP PM Seni Musik SMA Fase E (Kelas X) dan Fase F (Kelas XI–XII). Pola mengikuti skill RPM yang sudah ada; isi mengikuti CP Seni Musik Fase E/F (BSKAP 046/H/KR/2025 — diverifikasi langsung terhadap teks resmi, 10 Des 2026), Pemetaan Materi Esensial Panduan Mata Pelajaran Seni Musik Fase A–F (BSKAP 2025, Revisi 3), dan Bab/Unit Buku Panduan Guru Seni Musik Kelas X–XII.

Sumber data: `references/tp-cache.json` adalah SATU-SATUNYA sumber kebenaran database (materi, sub-materi, cp_target, TP, saran profil, saran asesmen). File ini TIDAK menduplikasi database — hanya berisi aturan pembuatan TP dan RP PM. **Pilihan penyimpanan saran (mengikuti pola skill Matematika SMP):** `suggested_profil`, `suggested_asesmen_formatif`, dan `suggested_asesmen_sumatif` tersimpan di `references/tp-cache.json` per materi — BUKAN di file prompt ini. File ini hanya menjelaskan cara memakainya (§6).

## 1. DATABASE FASE E/F SENI MUSIK & INTEGRASI CP

### 1.1 Lima belas materi (Pemetaan Materi Esensial Panduan)

CP Seni Musik Fase E dan Fase F (BSKAP 046/H/KR/2025, Lampiran II Bagian XVIII.1 — teks verbatim di `references/cp-seni-musik.md`) terdiri dari 5 elemen — Mengalami (Experiencing); Merefleksikan (Reflecting); Berpikir dan Bekerja Artistik (Thinking and Working Artistically); Menciptakan (Creating); Berdampak (Impacting) — yang berlaku untuk seluruh fase dengan gradasi kompetensi yang meningkat. **Materi skill ini mengikuti Pemetaan Materi Esensial Panduan Mata Pelajaran Seni Musik Fase A–F (BSKAP 2025, Revisi 3, hlm. 17–18 untuk tabel peta dan hlm. 73–88 untuk uraian Fase E/F)** — 8 materi esensial Fase E dan 7 materi esensial Fase F — bukan pengelompokan 5 elemen CP semata. Tiap materi esensial Pemetaan menjadi satu materi skill (MUS-01 s.d. MUS-15); urutan materi mengikuti urutan Pemetaan (Fase E dahulu, lalu Fase F). Penomoran materi bukan urutan pembelajaran — urutan pembelajaran mengikuti urutan Bab/Unit buku di §1.2.

| Kode | Materi | CP Fase E / Fase F (ringkas, dari 046/H/KR/2025) | Elemen CP |
|---|---|---|---|
| MUS-01 | Unsur-unsur musik (nada, irama, melodi, harmoni, timbre, tempo, dan dinamika) | Fase E 5.1: mengidentifikasi dan menjelaskan unsur-unsur musik menggunakan alat musik dengan teknologi yang sesuai dengan kondisi setempat. | Mengalami |
| MUS-02 | Genre, era, dan instrumen yang digunakan | Fase E 5.1: menganalisis musik dari berbagai genre, era, dan instrumen yang digunakan. | Mengalami |
| MUS-03 | Analisis kemampuan bermain musik dan karya musik | Fase E 5.2: menjelaskan hasil analisis kemampuan bermain musik dan karya musik diri sendiri atau orang lain, sesuai dengan teknik dan genre menggunakan istilah musik yang tepat. | Merefleksikan |
| MUS-04 | Tahapan proses praktik musik | Fase E 5.3: menjalani proses praktik musik dengan penuh kesadaran untuk perbaikan dan perkembangan keterampilan bermusik. | Berpikir dan Bekerja Artistik |
| MUS-05 | Penyajian musik nusantara | Fase E 5.3: menyajikan musik nusantara dengan penuh ekspresi. | Berpikir dan Bekerja Artistik |
| MUS-06 | Penyajian karya musik modern Indonesia | Fase E 5.3: menyajikan karya-karya musik modern Indonesia dengan interpretasi dan ekspresi yang tepat, baik secara individu maupun berkelompok. | Berpikir dan Bekerja Artistik |
| MUS-07 | Menciptakan karya musik kreasi sendiri | Fase E 5.4: menciptakan, menyajikan dan mendokumentasikan karya musik kreasi sendiri untuk mengekspresikan pengalaman pribadi maupun persoalan di masyarakat. | Menciptakan |
| MUS-08 | Dampak positif kegiatan bermusik dalam kehidupan sehari-hari | Fase E 5.5: menerapkan dampak positif dari kegiatan bermusik dalam perilaku di kehidupan sehari-hari. | Berdampak |
| MUS-09 | Unsur-unsur musik (pendalaman) | Fase F 6.1: menyimak dan mengeksplorasi unsur-unsur musik menggunakan alat musik dengan teknologi yang sesuai dengan kondisi setempat. | Mengalami |
| MUS-10 | Evaluasi karya-karya musik | Fase F 6.1: mengevaluasi karya-karya musik secara musikal dan bertanggung jawab. Fase F 6.2: menerapkan hasil evaluasi praktik bermain musik baik sendiri maupun kelompok. | Mengalami / Merefleksikan |
| MUS-11 | Kebiasaan bermusik secara mandiri atau berkolaborasi | Fase F 6.3: menjalani dan mendokumentasikan kebiasaan bermusik secara mandiri atau berkolaborasi dengan baik dan cermat. | Berpikir dan Bekerja Artistik |
| MUS-12 | Keberagaman konteks dalam praktik musik | Fase F 6.3: menunjukkan penguasaan unsur-unsur musik, pemahaman dan keterampilan bermusik, serta keberagaman konteks dalam praktik musik. | Berpikir dan Bekerja Artistik |
| MUS-13 | Ansambel musik remaja menggunakan karya musik mancanegara | Fase F 6.3: menyajikan ansambel musik remaja menggunakan karya musik mancanegara dengan teknologi yang sesuai kondisi setempat. | Berpikir dan Bekerja Artistik |
| MUS-14 | Karya kolaborasi dengan menerapkan manajemen pementasan | Fase F 6.4: menciptakan, menyajikan dan mendokumentasikan karya kolaborasi dengan menerapkan manajemen pementasan. | Menciptakan |
| MUS-15 | Penghayatan kegiatan bermusik dalam kehidupan sehari-hari | Fase F 6.5: menghayati kegiatan bermusik yang kolaboratif dan kompleks, memperluas pengalaman, meningkatkan keterampilan bermain musik, serta penerapannya dalam kehidupan sehari-hari. | Berdampak |

Tiap materi berisi sub-materi esensial dari CP + Pemetaan Panduan + Bab/Unit Buku Panduan Guru — total 44 sub-materi (Fase E 24, Fase F 20), masing-masing 3–4 TP sesuai keluasan sub-materi — total 140 TP. Urutan sub-materi di dalam cache adalah alfabetis (seperti skill Matematika SMP); urutan pembelajaran mengikuti urutan Bab/Unit buku di §1.2.

Keputusan pemetaan yang perlu diketahui:

- **Unsur-unsur musik muncul dua kali (Fase E dan Fase F) dengan kedalaman berbeda.** Fase E (MUS-01, Kelas X Bab I): mengidentifikasi dan menjelaskan unsur-unsur musik serta menerapkannya saat praktik. Fase F (MUS-09, Kelas XI Bab I): menyimak dan mengeksplorasi unsur-unsur musik, menunjukkan kepekaan yang tinggi akan unsur-unsur bunyi. Keduanya sub-materi terpisah dengan TP berbeda.
- **Evaluasi karya musik terbagi Kelas XI dan Kelas XII.** Alur Tujuan Pembelajaran Fase F di Buku XI (Panduan Umum hlm. 12) menempatkan evaluasi di Kelas XII, tetapi Buku XI Bab II Mengapresiasi Musik sudah mengajarkan evaluasi karya musik di Kelas XI — dipakai buku: sub-materi "Mengapresiasi dan mengevaluasi karya musik" di Kelas XI, pendalaman kritik/ulasan dan penerapan hasil evaluasi di Kelas XII Unit 1.
- **Manajemen pementasan adalah materi Fase F, walau Buku X sudah memuatnya.** Buku X Bab IV "Manajemen Pertunjukan Musik" dipakai sebagai fondasi merancang pertunjukan pada MUS-07 Kelas X; sub-materi manajemen pementasan sebagai materi tersendiri (MUS-14) berada di Kelas XI mengikuti Pemetaan Panduan (Buku XI Bab III, Kegiatan Pembelajaran 2–4 tentang pergelaran).
- **"Nusantara" tidak punya Bab khusus.** Kata "nusantara" 0 kemunculan di Buku X Edisi Revisi 2023 — MUS-05 merujuk Buku X Bab II (musik tradisional sebagai salah satu genre) dan TP dipakai dari CP Fase E 5.3 + Pemetaan Panduan (lihat §1.5–§1.6).
- **Jumlah TP mengikuti keluasan sub-materi:** 3 TP untuk sub-materi fokus tunggal; 4 TP bila ada dua aspek/kompetensi berbeda (mis. harmoni + akor; mendokumentasikan + merefleksikan; menjalani mandiri + berkolaborasi); tidak ada sub-materi 5 TP pada skill ini.

### 1.2 Alur pembelajaran per kelas (urutan Bab/Unit Buku Panduan Guru — bukan ATP mengikat)

Panduan Mata Pelajaran Seni Musik Fase A–F (BSKAP 2025, Revisi 3, 171 hlm) **sudah terverifikasi** 10 Des 2026 — Pemetaan Materi Esensial (hlm. 17–18) dan uraian materi Fase E (hlm. 73–80) serta Fase F (hlm. 81–88) dibaca langsung dari teks lengkap. **Panduan ini TIDAK memuat contoh ATP jenjang SMA** (contoh ATP yang ada hanya Fase B SD dan Fase D SMP) — karena itu tidak ada pembanding ATP untuk penempatan semester; penempatan semester mengikuti urutan Bab/Unit buku dan seluruhnya dicatat tidak pasti di `references/semester-map.json` `_tidak_pasti`. Alur di bawah ini disusun dari urutan Bab/Unit Buku Panduan Guru; bila contoh ATP di dalam buku dan Bab buku berbeda kelas (lihat _tidak_pasti), dipakai buku.

- **Kelas X (Fase E, 5 Bab):** Bab I Eksplorasi Bunyi dalam Musik → Bab II Eksplorasi Bentuk, Struktur, dan Genre Musik → Bab III Menciptakan Musik Sederhana → Bab IV Manajemen Pertunjukan Musik → Bab V Apresiasi Musik. Semester 1: Bab I–II; Semester 2: Bab III–V (asumsi urutan Bab — lihat _tidak_pasti).
- **Kelas XI (Fase F, 4 Bab):** Bab I Eksplorasi Unsur-Unsur Bunyi Musik → Bab II Mengapresiasi Musik → Bab III Menyajikan Musik → Bab IV Kreasi Musik. Semester 1: Bab I–II; Semester 2: Bab III–IV (asumsi urutan Bab — lihat _tidak_pasti). Alur Tujuan Pembelajaran Fase F Buku XI (Panduan Umum hlm. 12) untuk Kelas XI: (a) menyimak eksplorasi unsur-unsur bunyi, (b) melibatkan diri aktif pada eksplorasi, (c) menunjukkan kepekaan tinggi akan unsur-unsur bunyi, (d) menjalani kebiasaan bermusik mandiri/berkolaborasi, (e) menyajikan ansambel remaja musik mancanegara, (f) menghasilkan karya musik otentik dalam sajian musik.
- **Kelas XII (Fase F, 4 Unit):** Unit 1 Apresiasi Musik → Unit 2 Ragam Instrumen Musik → Unit 3 Komponis Indonesia → Unit 4 Pementasan Musik. Semester 1: Unit 1–2; Semester 2: Unit 3–4 (asumsi urutan Unit — lihat _tidak_pasti). Alur Tujuan Pembelajaran Fase F Buku XI (Panduan Umum hlm. 12) untuk Kelas XII: (a) menghasilkan karya musik dengan keragaman konteks, (b) mendokumentasikan kebiasaan bermusik, (c) mengevaluasi karya-karya musik, (d) memberi kesan atas hasil evaluasi, (e) mengimplementasikan hasil evaluasi.

### 1.3 Jenjang kata kerja operasional

Kata kerja CP per elemen (dirumuskan dari redaksi CP 046/H/KR/2025 XVIII.1):

- Mengalami: mengidentifikasi, menjelaskan, menganalisis, menyimak, mengeksplorasi, mengevaluasi.
- Merefleksikan: menjelaskan hasil analisis, memberi umpan balik, menerapkan hasil evaluasi.
- Berpikir dan Bekerja Artistik: menjalani, menyajikan, menunjukkan, mendokumentasikan, mengeksplorasi.
- Menciptakan: menciptakan, menyajikan, mendokumentasikan, menghasilkan, mengaransemen.
- Berdampak: menerapkan, menghayati, mengapresiasi, menunjukkan.

Jenjang Bloom yang dipakai di TP: C2 Memahami (mengidentifikasi, menjelaskan, membedakan); C3 Mengaplikasi (memainkan, menyajikan, menerapkan, mendokumentasikan); C4 Menganalisis (menganalisis, membandingkan, mengklasifikasikan, mengategorikan); C5 Mengevaluasi (mengevaluasi, mengapresiasi, mengkritik, merefleksikan); C6 Mencipta (menciptakan, merancang, mengaransemen, mengorkestrasi).

### 1.4 Konsep dan istilah kunci per materi (untuk ketepatan isi dokumen)

- Unsur-unsur musik: nada (tinggi-rendah, tangga nada diatonis dan kromatis, nilai nada sampai seperenambelasan), irama (panjang-pendek nada, pola irama), melodi (rangkaian nada), harmoni (interval, akor tri suara: mayor, minor, augmented, diminished), timbre (warna suara vokal: sopran, alto, tenor, bas; warna suara instrumen: perkusi, tiup kayu, tiup logam, gesek, petik, combo), tempo, dinamika.
- Genre dan era: genre tradisional, klasik, kontemporer, non-tradisional (pop, rock, jazz, blues, R&B, hip hop, gospel); era Medieval (Pertengahan), Renaissance (Renaisans), Baroque (Barok), Classical (Klasik), Romantic (Romantik), abad ke-20 (Modern), abad ke-21; bentuk sajian: solo, ansambel, duet, trio, kuartet, kuintet, sektet, oktet, musik masal (paduan suara).
- Analisis dan evaluasi: teknik bermain musik, genre/style, bentuk dan struktur karya, konteks budaya dan era, istilah musik yang tepat, kritik musik, ulasan musik, apresiasi musik, etika dan estetika musik.
- Praktik dan penyajian: tahapan praktik (mendengarkan/mengimitasi → menganalisis → memainkan/menghasilkan → mengelaborasi), jurnal kemajuan berpraktik musik, kebiasaan bermusik (persiapan alat, partitur, jadwal latihan, membersihkan dan merapikan alat), ansambel musik remaja, karya musik mancanegara, musik nusantara (lagu daerah, alat musik tradisi: gamelan, angklung, sasando, saluang, sampe), musik modern Indonesia (lirik religius, nasionalis, motivasi, persahabatan).
- Penciptaan dan pementasan: merancang konsep karya, menciptakan lagu sederhana, orkestrasi, aransemen (notasi angka ke notasi balok, pemberian akor pokok), mendokumentasikan karya (catatan, audio, visual), manajemen pementasan/pergelaran (tema, kepanitiaan, tugas pokok dan fungsi, Seksi Dokumentasi, proposal pertunjukan, tata kelola panggung).
- Instrumen dan penalaan: sistem penalaan instrumen Barat vs tradisi (titi laras slendro dan pelog), instrumen bernada (pitch instrument) vs tidak bernada (unpitch instrument), instrumen elektrofon (theremin, VST instrument), gitar dan cajon; komponis Indonesia era 1902–1915, 1916–1937, dan 1949–sekarang.

### 1.5 Catatan keselarasan dengan Buku Panduan Guru (verifikasi 10 Des 2026)

- **Kelas X — Panduan Guru Seni Musik untuk SMA/MA/SMK/MAK Kelas X (Edisi Revisi), 2023** (Henry Susanto Pranoto, Christy Rahma Septiani; ISBN 978-623-118-525-9 jil. 1 PDF; 296 hlm PDF; SIBI id 3303), 5 Bab: Bab I Eksplorasi Bunyi dalam Musik (4 Tujuan Pembelajaran: mengidentifikasi, menganalisis, menerapkan, mengembangkan unsur-unsur musik); Bab II Eksplorasi Bentuk, Struktur, dan Genre Musik (memahami dan mengevaluasi karya/genre/style berdasarkan bentuk, struktur, konteks budaya, dan era; memberi tanggapan dengan kosakata musik yang tepat); Bab III Menciptakan Musik Sederhana (merancang karya dan sajian, menciptakan lagu, merancang pertunjukan dengan manajemen musik dan legalitas karya, mendokumentasikan proses); Bab IV Manajemen Pertunjukan Musik (menghasilkan pertunjukan dengan teknologi, merencanakan mekanisme pertunjukan kolaboratif yang berdampak positif, mengatur pertunjukan dengan kaidah budaya dan teknologi, proposal pertunjukan); Bab V Apresiasi Musik (memahami karya yang mengembangkan karakter, merancang karya yang membangun persatuan bangsa, menganalisis dan mengapresiasi karya yang berdampak positif; Kegiatan Pembelajaran 1–4: Estetika Bunyi Musik, Estetika Musik Tradisional Indonesia, Apresiasi Musik Barat dan Musik di luar Tradisi Indonesia, Apresiasi Pementasan Karya Seni dan Pertunjukan).
- **Kelas XI — Panduan Guru Seni Musik untuk SMA/MA Kelas XI (Edisi Revisi), 2024** (Turino, A. Budiyanto; 288 hlm PDF; SIBI id 3746), 4 Bab: Bab I Eksplorasi Unsur-Unsur Bunyi Musik (menyimak dan mengeksplorasi unsur-unsur bunyi dalam musik tradisi dan musik modern; kepekaan terhadap unsur-unsur bunyi); Bab II Mengapresiasi Musik (mengevaluasi karya-karya musik secara aktif, kreatif, artistik dan bertanggung jawab; etika dan estetika musik; menerapkan hasil evaluasi); Bab III Menyajikan Musik (menjalani kebiasaan bermusik mandiri/berkolaborasi; menyajikan ansambel remaja musik mancanegara; memahami, mempersiapkan, dan melaksanakan pergelaran musik); Bab IV Kreasi Musik (menghasilkan karya musik otentik: tata cara berkarya, notasi dan akor, aransemen lagu). Panduan Umum buku ini (hlm. 10–12) memuat Tujuan Pembelajaran Per Fase dan Alur Tujuan Pembelajaran Fase F per kelas (XI dan XII) — dipakai sebagai jangkar pembagian kelas Fase F (lihat §1.2).
- **Kelas XII — Buku Panduan Guru Seni Musik untuk SMA/MA Kelas XII, 2022** (Pri Ario Damar, DJ Dimas Phetorant; ISBN 978-602-244-440-4 jil. 3; 200 hlm PDF; SIBI id 3967), 4 Unit: Unit 1 Apresiasi Musik (mengapresiasi pertunjukan yang berdampak pada karakter dan persatuan bangsa; ragam musik Indonesia; unsur dasar musik; kritik dan ulasan musik); Unit 2 Ragam Instrumen Musik (jenis dan sistem penalaan instrumen; instrumen elektrofon: theremin dan VST; bermain gitar dan cajon); Unit 3 Komponis Indonesia (komponis era 1902–1915, 1916–1937, dan 1949–sekarang; musik kontemporer); Unit 4 Pementasan Musik (mengenal panggung; tata kelola pertunjukan; perancangan pentas sederhana; Seksi Dokumentasi).

Perbedaan yang perlu diketahui guru:

- **Tidak ada Buku Siswa Seni Musik SMA Kurikulum Merdeka** (katalog SIBI dicek 10 Des 2026: 1.669 entri; yang ada hanya Buku Panduan Guru X, XI, XII — pola sama seperti SMP Seni Tari). Rujukan buku di skill ini adalah Buku Panduan Guru per kelas; dokumen RPM merujuk "Buku Panduan Guru" sebagai rujukan, bukan Buku Siswa.
- **Buku XII adalah Cetakan Pertama 2022, BUKAN Edisi Revisi** — judul katalog SIBI (id 3967) menulis "(Edisi Revisi)", tetapi berkas yang diunduh dari host resmi SIBI menyatakan "Cetakan pertama, 2022" (ISBN 978-602-244-440-4) tanpa label Edisi Revisi di sampul, dan nama berkasnya `Seni_Musik_BG_KLS_XII.pdf` (tanpa `_Rev` seperti X dan XI). Tidak ada entri Buku XII lain di katalog SIBI. Bila Edisi Revisi XII terbit, pemetaan Unit XII perlu dicek ulang (lihat _tidak_pasti semester-map.json).
- **Buku XII memakai "Unit", bukan "Bab".** Rujukan buku Kelas XII ditulis "Buku XII Unit 1 — Apresiasi Musik" dan seterusnya; jangan menulis "Bab" untuk Kelas XII.
- **"Nusantara" 0 kemunculan di Buku X.** Sub-materi MUS-05 merujuk Buku X Bab II (musik tradisional sebagai salah satu genre) — TP dipakai dari CP Fase E 5.3 dan Pemetaan Panduan; dokumen RPM TIDAK BOLEH mengarang Bab musik nusantara yang tidak ada.
- **"Tahapan proses praktik musik" tidak muncul harfiah di Buku X.** Sub-materi MUS-04 merujuk Buku X Bab I karena urutan Kegiatan Pembelajaran 1–4 Bab I (mendengarkan/mengimitasi → menganalisis → memainkan/menghasilkan → mengelaborasi) adalah tahapan praktik yang dimaksud Pemetaan Panduan.
- **Buku vs Alur Tujuan Pembelajaran di dalam Buku XI — dipakai buku (lihat _tidak_pasti semester-map.json):** Alur Fase F Buku XI menempatkan evaluasi karya musik di Kelas XII, tetapi Bab II Buku XI sudah mengajarkan evaluasi karya musik di Kelas XI. Sub-materi evaluasi dibagi dua kelas mengikuti Bab buku.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Panduan Guru — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab/Unit yang tidak ada. Pada versi ini SATU sub-materi tanpa bab khusus di kelas mana pun: MUS-11 "Mendokumentasikan kebiasaan bermusik" (Kelas XII; Alur Fase F Buku XI butir XII.b menempatkannya di Kelas XII, tetapi tidak ada Bab/Unit yang membahas dokumentasi kebiasaan latihan).

### 1.6 Pemetaan sub-materi ke Bab/Unit Buku Panduan Guru

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab/Unit Buku Panduan Guru Seni Musik Kelas X–XII yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab/Unit yang sebenarnya (atau tidak satu pun bila tanpa bab khusus — MUS-11 "Mendokumentasikan kebiasaan bermusik"), dua kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen. Nomor dan judul Bab/Unit mengikuti daftar isi buku (X: 5 Bab; XI: 4 Bab; XII: 4 Unit).

| Materi | Sub-materi | Kelas | Bab/Unit Buku Panduan Guru |
|---|---|---|---|
| MUS-01 Unsur-unsur musik | Nada, irama, dan melodi | X | Buku X Bab I — Eksplorasi Bunyi dalam Musik |
| MUS-01 Unsur-unsur musik | Harmoni dan akor sederhana | X | Buku X Bab I — Eksplorasi Bunyi dalam Musik |
| MUS-01 Unsur-unsur musik | Timbre, tempo, dan dinamika | X | Buku X Bab I — Eksplorasi Bunyi dalam Musik |
| MUS-02 Genre, era, dan instrumen | Genre musik dan ciri-cirinya | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik |
| MUS-02 Genre, era, dan instrumen | Era musik: dari Medieval hingga abad ke-21 | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik |
| MUS-02 Genre, era, dan instrumen | Instrumen musik pada tiap genre dan era | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik |
| MUS-03 Analisis kemampuan bermain musik | Analisis kemampuan bermain musik | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik |
| MUS-03 Analisis kemampuan bermain musik | Analisis karya musik berdasarkan bentuk, struktur, dan konteks | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik |
| MUS-03 Analisis kemampuan bermain musik | Menanggapi sajian musik dengan istilah musik yang tepat | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik |
| MUS-04 Tahapan proses praktik musik | Mendengarkan dan mengimitasi bunyi musik | X | Buku X Bab I — Eksplorasi Bunyi dalam Musik |
| MUS-04 Tahapan proses praktik musik | Menganalisis penerapan unsur musik dalam permainan | X | Buku X Bab I — Eksplorasi Bunyi dalam Musik |
| MUS-04 Tahapan proses praktik musik | Memainkan dan mengembangkan bunyi musik | X | Buku X Bab I — Eksplorasi Bunyi dalam Musik |
| MUS-05 Penyajian musik nusantara | Musik nusantara: keragaman tradisi daerah | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik (musik tradisional sebagai salah satu genre) |
| MUS-05 Penyajian musik nusantara | Teknik penyajian musik nusantara sesuai karakteristik daerah | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik (musik tradisional sebagai salah satu genre) |
| MUS-05 Penyajian musik nusantara | Mengekspresikan diri melalui penyajian musik nusantara | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik (musik tradisional sebagai salah satu genre) |
| MUS-06 Penyajian karya musik modern Indonesia | Karya musik modern Indonesia dan pesan dalam liriknya | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik |
| MUS-06 Penyajian karya musik modern Indonesia | Menyajikan karya musik modern Indonesia secara individu dan kelompok | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik |
| MUS-06 Penyajian karya musik modern Indonesia | Interpretasi dan ekspresi dalam penyajian musik modern | X | Buku X Bab II — Eksplorasi Bentuk, Struktur, dan Genre Musik |
| MUS-07 Menciptakan karya musik kreasi sendiri | Merancang konsep karya musik kreasi sendiri | X | Buku X Bab III — Menciptakan Musik Sederhana |
| MUS-07 Menciptakan karya musik kreasi sendiri | Menciptakan lagu sederhana dan orkestrasi | X | Buku X Bab III — Menciptakan Musik Sederhana |
| MUS-07 Menciptakan karya musik kreasi sendiri | Mendokumentasikan dan menyajikan karya musik kreasi sendiri | X | Buku X Bab III — Menciptakan Musik Sederhana |
| MUS-08 Dampak positif kegiatan bermusik | Musik sebagai media olah pikir, olah hati, dan olah rasa | X | Buku X Bab V — Apresiasi Musik |
| MUS-08 Dampak positif kegiatan bermusik | Karya musik yang membangun karakter dan persatuan bangsa | X | Buku X Bab V — Apresiasi Musik |
| MUS-08 Dampak positif kegiatan bermusik | Menerapkan dampak positif bermusik dalam kehidupan sehari-hari | X | Buku X Bab V — Apresiasi Musik |
| MUS-09 Unsur-unsur musik (pendalaman) | Menyimak unsur-unsur bunyi dalam musik tradisi Indonesia | XI | Buku XI Bab I — Eksplorasi Unsur-Unsur Bunyi Musik |
| MUS-09 Unsur-unsur musik (pendalaman) | Mengeksplorasi unsur-unsur bunyi dalam musik modern | XI | Buku XI Bab I — Eksplorasi Unsur-Unsur Bunyi Musik |
| MUS-09 Unsur-unsur musik (pendalaman) | Kepekaan terhadap unsur-unsur bunyi dalam komposisi musik | XI | Buku XI Bab I — Eksplorasi Unsur-Unsur Bunyi Musik |
| MUS-10 Evaluasi karya-karya musik | Mengapresiasi dan mengevaluasi karya musik | XI | Buku XI Bab II — Mengapresiasi Musik |
| MUS-10 Evaluasi karya-karya musik | Kritik dan ulasan musik tertulis | XII | Buku XII Unit 1 — Apresiasi Musik |
| MUS-10 Evaluasi karya-karya musik | Menerapkan hasil evaluasi praktik bermusik | XII | Buku XII Unit 1 — Apresiasi Musik |
| MUS-11 Kebiasaan bermusik | Menjalani kebiasaan bermusik secara mandiri atau berkolaborasi | XI | Buku XI Bab III — Menyajikan Musik |
| MUS-11 Kebiasaan bermusik | Mendokumentasikan kebiasaan bermusik | XII | Tidak ada bab khusus — lihat §1.6 |
| MUS-12 Keberagaman konteks dalam praktik musik | Ragam instrumen musik dan sistem penalaannya | XII | Buku XII Unit 2 — Ragam Instrumen Musik |
| MUS-12 Keberagaman konteks dalam praktik musik | Ragam musik Indonesia dan konteks budayanya | XII | Buku XII Unit 1 — Apresiasi Musik |
| MUS-12 Keberagaman konteks dalam praktik musik | Praktik musik dalam beragam konteks | XII | Buku XII Unit 2 — Ragam Instrumen Musik |
| MUS-13 Ansambel musik remaja | Mengenal ansambel musik remaja dan karya musik mancanegara | XI | Buku XI Bab III — Menyajikan Musik |
| MUS-13 Ansambel musik remaja | Menyajikan ansambel musik remaja | XI | Buku XI Bab III — Menyajikan Musik |
| MUS-13 Ansambel musik remaja | Ansambel remaja dengan praktik seni lain dan teknologi | XI | Buku XI Bab III — Menyajikan Musik |
| MUS-14 Karya kolaborasi dengan manajemen pementasan | Merancang karya kolaborasi | XI | Buku XI Bab IV — Kreasi Musik |
| MUS-14 Karya kolaborasi dengan manajemen pementasan | Manajemen pementasan: pengorganisasian dan tim kerja | XI | Buku XI Bab III — Menyajikan Musik |
| MUS-14 Karya kolaborasi dengan manajemen pementasan | Menyajikan dan mendokumentasikan karya kolaborasi dalam pergelaran | XI | Buku XI Bab III — Menyajikan Musik |
| MUS-15 Penghayatan kegiatan bermusik | Etika dan estetika musik dalam kehidupan | XI | Buku XI Bab II — Mengapresiasi Musik |
| MUS-15 Penghayatan kegiatan bermusik | Menghayati kegiatan bermusik yang kolaboratif dan kompleks | XII | Buku XII Unit 1 — Apresiasi Musik |
| MUS-15 Penghayatan kegiatan bermusik | Karya komponis Indonesia dan persatuan bangsa | XII | Buku XII Unit 3 — Komponis Indonesia |

Catatan:

- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab/Unit yang sebenarnya (kolom "Kelas" pada tabel di atas) — kecuali MUS-11 "Mendokumentasikan kebiasaan bermusik" yang tidak punya bab khusus di kelas mana pun. Di Langkah 2 alur chat, tiap sub-materi ditulis dengan kelas dan Bab/Unit-nya, mis. "(Kelas X Bab I — Eksplorasi Bunyi dalam Musik)" atau "(Kelas XII Unit 1 — Apresiasi Musik)".
- **Bab/Unit gabungan.** Buku X Bab I memuat unsur-unsur musik sekaligus tahapan praktik; Buku X Bab II memuat genre, era, instrumen, analisis karya, musik nusantara, dan musik modern Indonesia; Buku XI Bab III memuat kebiasaan bermusik, ansambel remaja, dan manajemen pergelaran; Buku XII Unit 1 memuat apresiasi, ragam musik Indonesia, dan kritik/ulasan musik — karena itu beberapa sub-materi merujuk ke Bab/Unit yang sama, dengan bagian yang berbeda.

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu musikal (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi bunyi mandiri, perumusan pertanyaan tentang unsur musik, atau penyusunan rencana latihan.<br>- Penilaian diri (*self-assessment*) atas permainan alat musik sendiri, metakognisi, atau pengisian jurnal refleksi kemajuan berpraktik musik.<br>- Mendengarkan sajian teman dengan asertif, memilih lagu/repertoar beserta alasannya, atau menyusun strategi latihan sendiri. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep musik dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Menyajikan musik nusantara atau lagu daerah pada acara sekolah, mengiringi kegiatan masyarakat, atau memainkan ansambel untuk peringatan hari besar.<br>- Menjawab tantangan riil dunia musik (misal: berperan sebagai arranger lagu daerah, pengelola pementasan kelas, atau komponis lagu bertema sosial).<br>- Mengaitkan pesan lirik lagu dengan persoalan di masyarakat (persatuan bangsa, lingkungan, gotong royong). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Permainan tebak nada, tebak irama, atau tebak genre/era dari potongan lagu.<br>- Latihan ansambel dan paduan suara, penciptaan lagu sederhana, atau aransemen berkelompok.<br>- Pertunjukan kelas (mini konser), apresiasi karya teman secara interaktif, atau pembuatan produk kreatif (rekaman karya, poster pementasan). |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Seni Musik |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat potongan lagu atau sajian musik yang dikenal.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan musik dari berbagai sumber (rekaman, notasi, sajian langsung).<br>4. Murid mengorganisasikan informasi dasar tentang unsur musik secara mandiri. | - *"Dengarkan potongan lagu daerah ini. Apa yang kalian rasakan? Unsur musik apa yang paling menonjol di telinga kalian?"*<br>- *"Mari kita identifikasi nada-nada apa saja yang membentuk melodi lagu ini."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep musik ke dalam situasi bermusik baru atau nyata.<br>2. Melakukan praktik bermusik untuk memecahkan masalah / penyelidikan musikal (latihan alat musik, ansambel, aransemen).<br>3. Berpikir kritis mengolah pengamatan atas rekaman atau notasi menjadi pola hubungan antar unsur musik.<br>4. Berkolaborasi membangun karya musik orisinal (lagu, aransemen, sajian ansambel). | - *"Gunakan pola irama lagu ini untuk mengiringi lagu daerah kalian dengan alat musik ritmis yang tersedia!"*<br>- *"Rancanglah aransemen sederhana lagu ini untuk ansambel kelas kalian — siapa memegang melodi, siapa mengiringi?"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan sajian, karya, atau jalannya kerja kelompok (latihan, pertunjukan).<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara berlatihnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen pribadi/sosial (etika dan estetika bermusik).<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat pertunjukan kelas, perbaikilah bagian aransemen yang masih kurang selaras!"*<br>- *"Tuliskan komitmen latihan mingguan kalian di jurnal kemajuan bermusik, lalu tempelkan di Sudut Musik Kelas!"* |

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
         - Memantik keingintahuan musikal
           (mendengarkan potongan lagu daerah/modern,
            tebak genre/era dari cuplikan lagu)
         - Menghubungkan lagu autentik dengan
           pengalaman bermusik murid
         - Membangun fokus emosional awal

┌──────────────────────────────────────────────┐
│                  SINTAKS 2-4                 │
│    Penyelidikan / Eksperimen / Olah Data     │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Latihan alat musik / ansambel / paduan suara
         - Uji aransemen kolaboratif
         - Menemukan pola melodi & irama (Aha! Moment)
           saat mencipta lagu atau mengaransemen

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi sajian / pertunjukan kelas
           (apresiasi & kritik musik teman sejawat)
         - Penilaian diri & Metakognisi
           (jurnal kemajuan berpraktik musik)
         - Menanamkan etika & estetika musik
           serta komitmen bermusik sehari-hari
```

---

## 4. MASTER PROMPT 1: GENERATE TP (TUJUAN PEMBELAJARAN)

Aturan merumuskan TP Seni Musik (ikuti pola TP di `references/tp-cache.json`):

1. 3–5 TP per sub-materi, berjenjang (scaffolding). Jumlah TP mengikuti keluasan dan kedalaman sub-materi — 3 TP untuk sub-materi yang fokus tunggal, 4 TP bila ada dua aspek/kompetensi berbeda yang tidak tertampung 3 TP. Jangan menambah TP hanya demi variasi: tiap TP tambahan harus menutup celah kompetensi nyata dari CP.
   - **TP1 — Memahami:** mengidentifikasi / menjelaskan / membedakan — murid memahami konsep dan mengenali unsur musiknya.
   - **TP2 — Mengaplikasi:** memainkan / menyajikan / menerapkan / mendokumentasikan — murid memakai konsep pada praktik bermusik.
   - **TP3 — Menganalisis/Merefleksi:** menganalisis / membandingkan / mengevaluasi / merefleksikan — murid menilai, membandingkan, dan merefleksikan hasil.
   - **TP4 — Aspek tambahan + penciptaan/penyajian:** aspek kedua sub-materi dan TP penutup berupa penciptaan karya atau penyajian di depan kelas.
2. Pentahapan TP selaras dengan gradasi taksonomi Pengalaman Belajar (§3.B): TP 1 berorientasi pada tahap "Memahami" (C2–C4) melalui pengenalan dan penjelasan unsur musik; TP 2 s.d. TP terakhir berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4–C6) melalui praktik bermusik nyata, penyajian, atau kreasi karya; TP terakhir menekankan refleksi dan aksi nyata (mis. merefleksikan hasil sajian dan merencanakan latihan lanjutan, atau mengaitkan karya musik dengan kehidupan sehari-hari).
2. Format baku satu kalimat: `Murid [mampu] + kata kerja operasional + lingkup materi + melalui + keterampilan proses/konteks.` Panjang kisaran 14–25 kata. Semua TP diawali "Murid" dan **wajib mengandung kata "melalui"**.
3. Kata kerja operasional (KKO) utamakan C4–C6 (menganalisis, mengevaluasi, menciptakan, merancang, mengaransemen) dengan fondasi C2–C3 di TP1; kata kerja baku elemen (lihat §1.3) harus muncul sesuai elemennya.
4. Klausa "melalui ..." memakai proses bermusik, bukan proses sains: mendengarkan dan menirukan, analisis notasi, latihan alat musik, diskusi kelompok, presentasi, pengamatan penampilan, praktik bernyanyi, latihan ansambel, eksplorasi tangga nada, analisis contoh karya, kajian sumber, refleksi dan evaluasi diri, jurnal latihan, penyusunan rencana proyek, penampilan di depan kelas, musyawarah kelompok.
5. TP tidak memisahkan aspek kognitif dan proses — keduanya menyatu dalam satu kalimat. TP harus sesuai CP elemennya dan kedalaman Buku Panduan Guru Seni Musik Kelas X–XII.
6. Jangan menulis TP generik tanpa rujukan materi (nama unsur musik, nama genre/era, nama alat musik, nama komponis, nama bentuk sajian) bila CP atau buku menyebutkannya secara spesifik.

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

### 5.1 Komponen administrasi & identitas modul

Ikuti `references/layout-standard.md`: judul "RENCANA PEMBELAJARAN" saja (tanpa topik); tabel identitas 2 kolom TANPA warna (tanpa shading dan tanpa border terlihat) dengan 7 baris berurutan — Satuan Pendidikan: [nama sekolah — jawaban Langkah 0], Mata Pelajaran: Seni Musik, Kelas / Fase ("X / Fase E" atau "XI / Fase F" / "XII / Fase F"), Alokasi Waktu ("[n] Pertemuan ( [JP] JP @ 45 Menit )"), Topik, Sub-Materi Esensial, Rujukan Buku — kolom 1 label (bold), kolom 2 nilai; tanpa baris header; tabel identifikasi 3 kolom × 8 baris — baris 0 header Komponen | Sub-komponen | Uraian — (Dimensi Profil Lulusan; Desain Pembelajaran: Tujuan Pembelajaran, Praktik Pedagogis, Kemitraan Pembelajaran, Lingkungan Pembelajaran, Pemanfaatan Digital; Asesmen Pembelajaran: Detail Asesmen — Asesmen Awal, Formatif, Sumatif).

### 5.2 Struktur utama skenario aktivitas pembelajaran

- Tabel aktivitas per pertemuan memakai TEPAT 3 kolom: **Tahap | Durasi | Detail Kegiatan** (kolom Tahap di-merge vertikal per kelompok tahap). TIDAK ada kolom "Pengalaman Belajar".
- Label pengalaman belajar (MEMAHAMI / MENGAPLIKASI / MEREFLEKSI) + prinsip (BERKESADARAN / BERMAKNA / MENGGEMBIRAKAN) ditulis bold-italic inline di awal tiap blok kegiatan, tepat di bawah baris sintaks model.
- Setiap blok kegiatan: bullet Guru dan Murid yang detail, sertakan contoh dialog instruksi guru, akhiri dengan tag dimensi italic. Bullet memakai list Word asli dengan hanging indent — lihat layout-standard.md.
- Pemetaan prinsip & pengalaman belajar: ikuti Decision Logic Matrix di §3.C — label pada tiap blok kegiatan ditentukan oleh sintaks modelnya, bukan dipilih bebas.
- Logika wajib (Modul 3.1 & 3.2): Pendahuluan / Orientasi → MEMAHAMI + BERKESADARAN; Penyelidikan / Eksperimen / latihan dan olah karya → MENGAPLIKASI + BERMAKNA & MENGGEMBIRAKAN; Penutup / Evaluasi / Refleksi → MEREFLEKSI + BERKESADARAN.
- Penerapan prinsip dan pengalaman belajar mendalam harus dimasukkan secara logis, ilmiah, dan kontekstual mengikuti panduan logika pemetaan di Bagian 3.
- Sintaks model yang tidak muat satu pertemuan ditulis eksplisit bersambung ke pertemuan berikutnya; bila sintaks belum tuntas, lanjutkan model yang sama. JANGAN buat bagian/tabel analisa tersendiri sebelum skenario.
- Contoh konteks Seni Musik SMA untuk kegiatan: mendengarkan dan menirukan melodi lagu daerah dan lagu modern, eksplorasi unsur-unsur musik dengan alat musik ritmis dan melodis, analisis genre dan era musik dari contoh audio visual, latihan ansambel dan paduan suara, penciptaan lagu sederhana dan aransemen, pergelaran musik dan manajemen pementasan, apresiasi dan kritik musik, dokumentasi karya dalam jurnal dan portofolio.

### 5.3 Lampiran instrumen evaluasi / asesmen utuh

- **Asesmen Awal:** pertanyaan pemantik (mis. lagu yang sering didengar murid, pengalaman bermain alat musik, tebakan genre/era dari potongan lagu).
- **Asesmen Formatif:** LKPD (identifikasi unsur musik, analisis genre/era, analisis karya), rubrik observasi (latihan ansambel, penyajian musik, diskusi), rubrik produk kreatif (rekaman karya, poster pementasan), jurnal refleksi mandiri (jurnal kemajuan berpraktik musik).
- **Asesmen Sumatif (segmen penutup pertemuan terakhir, 30–40 menit):** minimal 3 soal Pilihan Ganda Kontekstual (HOTS) berbasis contoh lagu/karya nyata + kunci + pembahasan, ATAU minimal 2 esai studi kasus + rubrik SOLO 0–4, sesuai pilihan user di langkah 7. Produk (rekaman penyajian, karya musik kreasi, dokumentasi pementasan) dapat menjadi bentuk sumatif bila dipilih sebagai produk.
- Asumsi yang selalu dicantumkan: ketuntasan 75 dan komposisi nilai 40% produk + 60% tes HOTS (dapat disesuaikan).
- **Pola asesmen terintegrasi:** formatif di penutup tiap pertemuan; sumatif sebagai segmen penutup pertemuan terakhir, BUKAN pertemuan tersendiri. Aturan kata terlarang: lihat `SKILL.md` bagian Operating Rules — kata itu tidak ditulis di file skill ini dengan sengaja.

## 6. LOGIC SUGGESTION SYSTEM (generik)

- Rekomendasi model per TP berdasarkan kata kerja (lihat `SKILL.md` langkah 5): menganalisis/menyelidiki → Inquiry; memecahkan masalah nyata → PBL; menghasilkan produk/karya → PjBL; menemukan konsep/rumus → Discovery; kerja kelompok/berbagi peran → Cooperative.
- Saran profil per model: Inquiry → Penalaran Kritis + Kolaborasi; PBL → Penalaran Kritis + Komunikasi + Kewargaan; PjBL → Kreativitas + Kolaborasi + Kemandirian; Cooperative → Kolaborasi + Komunikasi.
- Saran profil/asesmen per materi tersimpan di `references/tp-cache.json` (field `suggested_profil`, `suggested_asesmen_formatif`, `suggested_asesmen_sumatif`); dimensi Penalaran Kritis dominan pada MUS-01, MUS-02, MUS-03, MUS-09, dan MUS-10; Kreativitas dominan pada MUS-06, MUS-07, MUS-13, dan MUS-14; Keimanan dan Ketakwaan serta Kewargaan dominan pada MUS-08 dan MUS-15.
- Dropdown dinamis: pilih materi → tampilkan sub-materi → otomatis tampilkan TP dari cache (3–4 TP sesuai sub-materi; jangan generate ulang).
