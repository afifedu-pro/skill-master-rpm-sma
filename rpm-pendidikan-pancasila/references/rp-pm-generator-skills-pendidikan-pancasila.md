# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — PENDIDIKAN PANCASILA SMA FASE E/F
## Panduan Konfigurasi Sistem, Database Fase E/F Pendidikan Pancasila, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran Pendidikan Pancasila Fase A-F 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum Pendidikan Pancasila Fase E/F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP Pendidikan Pancasila Fase E/F dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025 (Lampiran II Bagian II); materi PAN-01 s.d. PAN-04 mengikuti Pemetaan Materi Esensial Panduan Mata Pelajaran Pendidikan Pancasila Fase A-F 2025 (Revisi 3, 12 Sep 2025), tabel Fase E (hlm. 68) dan Fase F (hlm. 74–75) — **hanya konten Fase E/F yang dipakai; Panduan ini mencakup Fase A–F, bukan khusus SMA**; referensi bab dari Buku Siswa Kelas X (Edisi Revisi 2023, ISBN 978-623-194-603-4), Kelas XI (Cetakan Pertama 2023, ISBN 978-623-194-623-2 — tidak ada Edisi Revisi di katalog SIBI), dan Kelas XII (Edisi Revisi 2023, ISBN 978-623-194-624-9) — **isi ketiga buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi**; tiga temuan audit: "Makna Kesatuan Pancasila dengan UUD NRI Tahun 1945" tidak punya bab khusus; tiga benturan kelas antara Alur Tujuan Pembelajaran Panduan (hlm. 168–169) dan bab buku (ATHG, Potensi Konflik, Peran Lembaga Negara) — skill mengikuti bab buku dan mencatat benturannya (lihat §1.6); "Kedudukan Pancasila sebagai Ideologi Negara" dijadikan sub-materi tersendiri mengikuti butir 5 ATP Panduan. **1 JP SMA = 45 menit.**

---

## 1. STRUKTUR ARSITEKTUR & ALUR DATA APLIKASI

Aplikasi RPM Generator dirancang dengan alur pengguna (*user flow*) dua tahap guna memberikan kontrol penuh kepada pendidik:

```
[Tahap 1: Input Parameter & Topik]
        │
        ▼
[Pilih Sub-Materi & Klik "Generate TP"] ──> (Memanggil Master Prompt 1: Generate TP)
        │
        ▼
[TP Hasil Generate Muncul di UI (Bisa diedit)]
        │
        ▼
[Tahap 2: Atur Model, PPP, & Jenis Asesmen]
        │
        ▼
[Klik "Buat RP Otomatis"] ──────────────────> (Memanggil Master Prompt 2: Buat RP PM)
        │
        ▼
[Modul RP PM v2 Lengkap Terbit di Kanan]
```

### Parameter Input UI Aplikasi:
1.  **Nama Sekolah (Satuan Pendidikan)**: Text Input (e.g., "SMA Negeri 1 Kendari").
2.  **Mata Pelajaran**: Terkunci otomatis pada **"Pendidikan Pancasila"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. Pendidikan Pancasila Fase E = Kelas X; Fase F = Kelas XI dan XII.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 4 Materi Pokok Fase E/F Pendidikan Pancasila (lihat Database di Bagian 2).
7.  **Pilih Fokus Sub-Materi Esensial**: Dropdown dinamis (*cascading*) yang berubah otomatis berdasarkan Topik yang dipilih pada nomor 6.
8.  **CP yang Ditargetkan**: Text Area non-editable (Read-Only) yang menampilkan teks deskripsi CP utuh dari database setelah Topik dipilih.
9.  **Model Pembelajaran**: Dropdown Pilihan `["Inquiry Learning", "Problem-Based Learning (PBL)", "Project-Based Learning (PjBL)", "Cooperative Learning", "Discovery Learning"]`.
10. **Dimensi Profil Lulusan**: Checklist Dinamis yang otomatis memberikan tanda centang (*suggested*) berdasarkan topik, namun dapat ditambah/dikurangi secara manual oleh user. Opsi checklist bersandar pada 8 Dimensi Profil Lulusan (Permendikdasmen 13/2025):
    *   `[ ] Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa`
    *   `[ ] Kewargaan`
    *   `[ ] Penalaran Kritis`
    *   `[ ] Kreativitas`
    *   `[ ] Kolaborasi`
    *   `[ ] Kemandirian`
    *   `[ ] Kesehatan`
    *   `[ ] Komunikasi`
11. **Pilihan Asesmen**:
    *   **Formatif (Checklist Mulitple-Choice)**:
        *   `[ ] Jurnal Refleksi Mandiri`
        *   `[ ] Rubrik Observasi Kinerja Kelompok`
        *   `[ ] Rubrik Produk Kreatif (Poster/Video)`
        *   `[ ] Lembar Kerja Peserta Didik (LKPD)`
    *   **Sumatif (Checklist Multiple-Choice)**:
        *   `[ ] Pilihan Ganda Kontekstual (HOTS)`
        *   `[ ] Esai Studi Kasus Real-World (SOLO Taxonomy)`

---

## 2. DATABASE UTUH FASE E/F PENDIDIKAN PANCASILA & INTEGRASI CP
*(Sumber Grounding: Panduan Mata Pelajaran Pendidikan Pancasila Fase A-F 2025 & Analisis CP — CP dikutip verbatim dari SK 046/H/KR/2025)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis (ringkas — data lengkap di `references/tp-cache.json`, hash TP `9f859bee43c94b57`):

```json
{
  "PAN-01": {
    "topik": "Pancasila",
    "sub_materi_essensial": [
      "Cara Pandang Para Pendiri Negara tentang Dasar Negara",
      "Kedudukan Pancasila sebagai Dasar Negara, Pandangan Hidup Bangsa, dan Ideologi Negara",
      "Rumusan dan Keterkaitan Sila-Sila dalam Pancasila",
      "Kedudukan Pancasila sebagai Ideologi Negara",
      "Perilaku Sesuai Nilai-Nilai Pancasila sebagai Identitas Nasional dalam Kehidupan Sehari-Hari",
      "Peluang dan Tantangan Penerapan Nilai-Nilai Pancasila dalam Kehidupan Global"
    ],
    "cp_target": "Murid menganalisis cara pandang para pendiri negara tentang dasar negara dan kedudukan Pancasila sebagai dasar negara, pandangan hidup bangsa, dan ideologi negara; mendeskripsikan rumusan dan keterkaitan sila-sila dalam Pancasila; serta menganalisis peluang dan tantangan penerapan nilai-nilai Pancasila dalam kehidupan global dan membiasakan perilaku yang sesuai dengan nilai-nilai Pancasila sebagai identitas nasional.",
    "suggested_profil": ["Kewargaan", "Penalaran Kritis", "Kolaborasi", "Komunikasi"],
    "suggested_asesmen_formatif": ["LKPD", "Jurnal Refleksi Mandiri"],
    "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"]
  },
  "PAN-02": {
    "topik": "Undang-Undang Dasar Negara Republik Indonesia Tahun 1945",
    "sub_materi_essensial": [
      "Perilaku Taat Hukum berdasarkan Peraturan yang Berlaku",
      "Tata Urutan Peraturan Perundang-Undangan di Indonesia",
      "Makna Kedudukan Pancasila sebagai Sumber dari Segala Sumber Hukum Negara",
      "Periodisasi Pemberlakuan Undang-Undang Dasar di Indonesia",
      "Perubahan Undang-Undang Dasar Negara Republik Indonesia Tahun 1945",
      "Sikap Demokratis berdasarkan UUD NRI Tahun 1945 dalam Era Keterbukaan Informasi",
      "Makna Kesatuan Pancasila dengan Undang-Undang Dasar Negara Republik Indonesia Tahun 1945",
      "Kasus Pelanggaran Hak dan Pengingkaran Kewajiban Warga Negara serta Solusinya sebagai Upaya Perlindungan Hukum"
    ],
    "cp_target": "Murid menerapkan perilaku taat hukum berdasarkan peraturan yang berlaku; menganalisis tata urutan peraturan perundang-undangan dan makna kedudukan Pancasila sebagai sumber dari segala sumber hukum negara; menganalisis dinamika pemberlakuan dan perubahan UUD NRI Tahun 1945; menunjukkan sikap demokratis dalam era keterbukaan informasi; serta menganalisis kasus pelanggaran hak dan pengingkaran kewajiban warga negara dan merumuskan solusinya sebagai upaya perlindungan hukum.",
    "suggested_profil": ["Kewargaan", "Penalaran Kritis", "Komunikasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["LKPD", "Jurnal Refleksi Mandiri"],
    "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"]
  },
  "PAN-03": {
    "topik": "Bhinneka Tunggal Ika",
    "sub_materi_essensial": [
      "Makna Semboyan Bhinneka Tunggal Ika sebagai Modal Sosial",
      "Prinsip Gotong Royong sebagai Perwujudan Sistem Ekonomi Pancasila yang Inklusif dan Berkeadilan",
      "Potensi Konflik dan Solusi yang Berkeadilan terhadap Permasalahan Keberagaman di Masyarakat",
      "Kegiatan Bersama dengan Prinsip Gotong Royong dalam Praktik Hidup Sehari-Hari"
    ],
    "cp_target": "Murid menyajikan makna semboyan Bhinneka Tunggal Ika sebagai modal sosial dan memahami prinsip gotong royong sebagai perwujudan sistem ekonomi Pancasila yang inklusif dan berkeadilan; serta menganalisis potensi konflik dan memberi solusi yang berkeadilan terhadap permasalahan keberagaman di masyarakat dan merancang kegiatan bersama dengan prinsip gotong royong dalam praktik hidup sehari-hari.",
    "suggested_profil": ["Kewargaan", "Kolaborasi", "Komunikasi", "Kreativitas"],
    "suggested_asesmen_formatif": ["LKPD", "Rubrik Observasi Kinerja Kelompok"],
    "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"]
  },
  "PAN-04": {
    "topik": "Negara Kesatuan Republik Indonesia",
    "sub_materi_essensial": [
      "Peran dan Kedudukan sebagai Warga Negara Indonesia",
      "Sistem Pertahanan dan Keamanan Negara",
      "Peran Indonesia dalam Hubungan Antarnegara",
      "Nilai-Nilai Pancasila dalam Konteks Pembangunan Nasional",
      "Ancaman, Tantangan, Hambatan, dan Gangguan (ATHG) yang Dihadapi Indonesia",
      "Solusi terkait ATHG yang Dihadapi Indonesia",
      "Sistem Pemerintahan Indonesia",
      "Praktik Demokrasi Berlandaskan Pancasila dalam Kehidupan Berbangsa dan Bernegara",
      "Peran Lembaga-Lembaga Negara dalam Bidang Politik, Ekonomi, Sosial, Budaya, Pertahanan dan Keamanan"
    ],
    "cp_target": "Murid memahami peran dan kedudukannya sebagai warga negara Indonesia, sistem pertahanan dan keamanan negara, peran Indonesia dalam hubungan antarnegara, serta nilai-nilai Pancasila dalam konteks pembangunan nasional; mendemonstrasikan praktik demokrasi berlandaskan Pancasila dalam kehidupan berbangsa dan bernegara; menganalisis dan merumuskan solusi terkait ancaman, tantangan, hambatan, dan gangguan (ATHG) yang dihadapi Indonesia; serta menganalisis sistem pemerintahan Indonesia dan peran lembaga-lembaga negara dalam bidang politik, ekonomi, sosial, budaya, pertahanan dan keamanan.",
    "suggested_profil": ["Kewargaan", "Penalaran Kritis", "Kolaborasi", "Komunikasi"],
    "suggested_asesmen_formatif": ["LKPD", "Rubrik Observasi Kinerja Kelompok"],
    "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

Buku yang dipakai:
- Kelas X — "Pendidikan Pancasila untuk SMA/MA/SMK/MAK Kelas X (Edisi Revisi)" (Rochimudin, Muhamad Hari Purnomo Hadi, Nana Maulana; Cetakan Pertama 2021, Cetakan Kedua Edisi Revisi 2023; ISBN 978-623-194-603-4 (jil. 1); 256 hlm; 4 bab).
- Kelas XI — "Pendidikan Pancasila untuk SMA/MA/SMK/MAK Kelas XI" (Cetakan Pertama 2023; ISBN 978-623-194-623-2 (jil. 2 PDF); 200 hlm; 4 bab; tidak ada Edisi Revisi di katalog SIBI).
- Kelas XII — "Pendidikan Pancasila untuk SMA/MA/SMK/MAK Kelas XII (Edisi Revisi)" (Cetakan Pertama 2022, Cetakan Kedua Edisi Revisi 2023; ISBN 978-623-194-624-9 (jil. 3 PDF); 256 hlm; 7 bab).

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| PAN-01 Pancasila | Cara Pandang Para Pendiri Negara tentang Dasar Negara | X | Buku X Bab 1 — Pancasila sebagai Pemersatu Bangsa (§A–B) |
| PAN-01 Pancasila | Kedudukan Pancasila sebagai Dasar Negara, Pandangan Hidup Bangsa, dan Ideologi Negara | X | Buku X Bab 1 — Pancasila sebagai Pemersatu Bangsa (§C–D) |
| PAN-01 Pancasila | Rumusan dan Keterkaitan Sila-Sila dalam Pancasila | XI | Buku XI Bab 1 — Menjiwai Pancasila (§A–B) |
| PAN-01 Pancasila | Kedudukan Pancasila sebagai Ideologi Negara | XI | Buku XI Bab 1 — Menjiwai Pancasila (§D) |
| PAN-01 Pancasila | Perilaku Sesuai Nilai-Nilai Pancasila sebagai Identitas Nasional dalam Kehidupan Sehari-Hari | XI | Buku XI Bab 1 — Menjiwai Pancasila (§C) |
| PAN-01 Pancasila | Peluang dan Tantangan Penerapan Nilai-Nilai Pancasila dalam Kehidupan Global | XII | Buku XII Bab 2 — Ber-Pancasila dalam Kehidupan Global |
| PAN-02 UUD NRI Tahun 1945 | Perilaku Taat Hukum berdasarkan Peraturan yang Berlaku | X | Buku X Bab 2 — Membangun Budaya Taat Hukum (§A–B) |
| PAN-02 UUD NRI Tahun 1945 | Tata Urutan Peraturan Perundang-Undangan di Indonesia | X | Buku X Bab 2 — Membangun Budaya Taat Hukum (§D) |
| PAN-02 UUD NRI Tahun 1945 | Makna Kedudukan Pancasila sebagai Sumber dari Segala Sumber Hukum Negara | X | Buku X Bab 2 — Membangun Budaya Taat Hukum (§D.3) |
| PAN-02 UUD NRI Tahun 1945 | Periodisasi Pemberlakuan Undang-Undang Dasar di Indonesia | XI | Buku XI Bab 2 — Demokrasi Berdasarkan UUD NRI Tahun 1945 (§A) |
| PAN-02 UUD NRI Tahun 1945 | Perubahan Undang-Undang Dasar Negara Republik Indonesia Tahun 1945 | XI | Buku XI Bab 2 — Demokrasi Berdasarkan UUD NRI Tahun 1945 (§B) |
| PAN-02 UUD NRI Tahun 1945 | Sikap Demokratis berdasarkan UUD NRI Tahun 1945 dalam Era Keterbukaan Informasi | XI | Buku XI Bab 2 — Demokrasi Berdasarkan UUD NRI Tahun 1945 (§C) |
| PAN-02 UUD NRI Tahun 1945 | Makna Kesatuan Pancasila dengan UUD NRI Tahun 1945 | XI | Tidak ada bab khusus — lihat §1.6 |
| PAN-02 UUD NRI Tahun 1945 | Kasus Pelanggaran Hak dan Pengingkaran Kewajiban Warga Negara serta Solusinya sebagai Upaya Perlindungan Hukum | XII | Buku XII Bab 3 — Kesadaran Warga Negara dalam Menghadapi Kasus Pelanggaran Hak dan Pengingkaran Kewajiban; Buku XII Bab 4 — Generasi Solutif Mengatasi Pelanggaran Hak dan Pengingkaran Kewajiban |
| PAN-03 Bhinneka Tunggal Ika | Makna Semboyan Bhinneka Tunggal Ika sebagai Modal Sosial | X | Buku X Bab 3 — Mengelola Kebinekaan sebagai Modal Sosial Pembangunan Nasional (§A) |
| PAN-03 Bhinneka Tunggal Ika | Prinsip Gotong Royong sebagai Perwujudan Sistem Ekonomi Pancasila yang Inklusif dan Berkeadilan | X | Buku X Bab 3 — Mengelola Kebinekaan sebagai Modal Sosial Pembangunan Nasional (§B–C) |
| PAN-03 Bhinneka Tunggal Ika | Potensi Konflik dan Solusi yang Berkeadilan terhadap Permasalahan Keberagaman di Masyarakat | XI | Buku XI Bab 3 — Harmoni dalam Keberagaman (§B–D) |
| PAN-03 Bhinneka Tunggal Ika | Kegiatan Bersama dengan Prinsip Gotong Royong dalam Praktik Hidup Sehari-Hari | XII | Buku XII Bab 5 — Praktik Gotong Royong dalam Kehidupan Masyarakat Indonesia |
| PAN-04 NKRI | Peran dan Kedudukan sebagai Warga Negara Indonesia | X | Buku X Bab 4 — Menjadi Warga Negara yang Baik (§A–C) |
| PAN-04 NKRI | Sistem Pertahanan dan Keamanan Negara | X | Buku X Bab 4 — Menjadi Warga Negara yang Baik (§D) |
| PAN-04 NKRI | Peran Indonesia dalam Hubungan Antarnegara | X | Buku X Bab 4 — Menjadi Warga Negara yang Baik (§E) |
| PAN-04 NKRI | Nilai-Nilai Pancasila dalam Konteks Pembangunan Nasional | X | Buku X Bab 4 — Menjadi Warga Negara yang Baik (§F) |
| PAN-04 NKRI | Ancaman, Tantangan, Hambatan, dan Gangguan (ATHG) yang Dihadapi Indonesia | XI | Buku XI Bab 4 — Menjaga Keutuhan NKRI (§B) |
| PAN-04 NKRI | Solusi terkait ATHG yang Dihadapi Indonesia | XI | Buku XI Bab 4 — Menjaga Keutuhan NKRI (§C) |
| PAN-04 NKRI | Sistem Pemerintahan Indonesia | XI | Buku XI Bab 4 — Menjaga Keutuhan NKRI (§D–E) |
| PAN-04 NKRI | Praktik Demokrasi Berlandaskan Pancasila dalam Kehidupan Berbangsa dan Bernegara | XI | Buku XI Bab 2 — Demokrasi Berdasarkan UUD NRI Tahun 1945 (§C) |
| PAN-04 NKRI | Peran Lembaga-Lembaga Negara dalam Bidang Politik, Ekonomi, Sosial, Budaya, Pertahanan dan Keamanan | XII | Buku XII Bab 6 — Menelusur Lembaga Negara |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas).
- **Sub-materi tanpa bab khusus:** Makna Kesatuan Pancasila dengan UUD NRI Tahun 1945 (Kelas XI) — frasa "kesatuan Pancasila" tidak muncul di Buku XI maupun XII; TP-nya dirancang dari CP/Panduan (keputusan yang sama seperti pola SMP). Rujukan terdekat: Buku XI Bab 2 (dinamika pemberlakuan dan perubahan UUD) dan Buku X Bab 2 §D.3 (hubungan Pancasila dengan peraturan perundang-undangan, Fase E).
- **Benturan kelas ATP vs bab buku (dicatat di `_tidak_pasti` semester-map.json):** Alur Tujuan Pembelajaran Panduan (hlm. 168–169) menempatkan ATHG + Solusi ATHG dan Potensi Konflik di Kelas XII, serta Peran Lembaga-Lembaga Negara di Kelas XI; bab khusus ketiganya justru ada di kelas sebaliknya (ATHG dan Potensi Konflik di Buku XI Bab 4 dan Bab 3; Lembaga Negara di Buku XII Bab 6). Skill mengikuti bab buku; bila sekolah mengikuti ATP Panduan, ketiga sub-materi itu diajarkan di kelas ATP dari CP/Panduan.
- **Praktik Demokrasi (Kelas XI):** mengikuti ATP Panduan (hlm. 168, butir 4); Buku XII Bab 7 (Menjadi Pelopor Pemilih Pemula dalam Demokrasi Indonesia) membahas praktik demokrasi elektoral sebagai lanjutan dan dapat dipakai sebagai pendalaman di Kelas XII.
- **Perilaku Sesuai Nilai Pancasila sebagai Identitas Nasional (Kelas XI):** mengikuti ATP Panduan (hlm. 168, butir 2); Buku XII Bab 1 (Ber-Pancasila dalam Keseharian di Masyarakat) membahas tema yang sama sebagai pendalaman.
- **Kedudukan Pancasila sebagai Ideologi Negara (Kelas XI):** sub-materi tersendiri mengikuti butir 5 ATP Panduan (hlm. 168) dan Buku XI Bab 1 §D; bukan baris tersendiri dalam tabel Pemetaan Materi Esensial Fase F (Panduan hlm. 74–75).
- **Kasus Pelanggaran Hak (Kelas XII):** satu sub-materi memakai dua bab — Bab 3 membahas kesadaran atas kasus, Bab 4 merancang gagasan solutif; bila sekolah memisahnya, buat dua sub-materi.
- **Nama sub-materi mengikuti Panduan, nama bab mengikuti buku:** "Tata Urutan Peraturan Perundang-Undangan" (buku: "Produk dan Hierarki Peraturan Perundang-Undangan"); "Peran Lembaga-Lembaga Negara ..." mengikuti CP 6.4 (Panduan menulis "dalam bidang politik, ekonomi, sosial, budaya" tanpa "pertahanan dan keamanan" pada tabel Pemetaan Fase F, tetapi CP 6.4 memuatnya — cache memakai redaksi CP).

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan, atau penyusunan hipotesis.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan mendengarkan penjelasan teman dengan asertif dan menyampaikan pendapat secara santun. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Analisis kasus nyata (pelanggaran hak, konflik keberagaman, ATHG, hoaks).<br>- Peran sebagai warga negara (simulasi sidang, musyawarah, pemilihan umum mini, mediasi konflik).<br>- Proyek aksi nyata (kampanye, kerja bakti, portofolio pembiasaan nilai Pancasila). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi dan bermain peran (sidang BPUPK, sidang PBB, pemilihan umum mini).<br>- Pembuatan produk kreatif berkelompok (poster digital, video kampanye, infografis).<br>- Diskusi interaktif dan kegiatan gotong royong bersama. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Pendidikan Pancasila |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan dari berbagai sumber.<br>4. Murid mengorganisasikan informasi dasar secara mandiri. | - *"Amati berita tentang tawuran antarpelajar ini. Apa yang kalian rasakan? Nilai Pancasila mana yang dilanggar?"*<br>- *"Mari kita identifikasi sila-sila Pancasila apa saja yang tercermin dalam kegiatan gotong royong di kampung kalian."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep ke dalam situasi baru atau nyata.<br>2. Melakukan penyelidikan pemecahan masalah / studi kasus.<br>3. Berpikir kritis mengolah data dan fakta menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan hierarki peraturan ini untuk menilai apakah tata tertib sekolah kita sudah selaras dengan nilai Pancasila!"*<br>- *"Rancanglah kampanye digital yang menawarkan 3 aksi nyata menjaga keutuhan NKRI di era hoaks!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat presentasi, perbaikilah kelemahan argumen kalian tentang solusi konflik itu!"*<br>- *"Tuliskan komitmen harian kalian untuk berperilaku sesuai nilai Pancasila, lalu tempelkan di Pohon Komitmen Kelas!"* |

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
         - Memantik keingintahuan alami
         - Menghubungkan isu autentik
         - Membangun fokus emosional awal

┌──────────────────────────────────────────────┐
│                  SINTAKS 2-4                 │
│    Penyelidikan / Studi Kasus / Olah Data    │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Analisis kasus nyata / simulasi
         - Uji gagasan solutif kolaboratif
         - Menemukan pola nilai (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi proses kerja kelompok
         - Penilaian diri & Metakognisi
         - Menanamkan nilai etika & komitmen moral
```

---

## 4. MASTER PROMPT 1: GENERATE TP (TUJUAN PEMBELAJARAN)

```text
[SYSTEM INSTRUCTION: GENERATE TP]
Anda adalah AI Ahli Kurikulum Merdeka yang bertugas mem-breakdown Capaian Pembelajaran (CP) menjadi Tujuan Pembelajaran (TP) yang terstruktur dan mendalam sesuai kerangka kerja Pembelajaran Mendalam (Deep Learning).

INPUT PARAMETER YANG DIBERIKAN USER:
- Topik/CP Terintegrasi: {Topik}
- Capaian Pembelajaran (CP): {CP_Target}
- Sub-Materi Esensial: {Sub_Materi_Esensial}

ATURAN GENERATE TP:
1. Hasilkan 3–5 Tujuan Pembelajaran (TP) yang saling berjenjang (scaffolding). Jumlahnya ditentukan dari keluasan dan kedalaman sub-materi: 3 untuk sub-materi yang fokus/sempit, 4 bila mencakup dua aspek atau kompetensi berbeda, 5 bila luas/kompleks.
2. Setiap TP wajib memuat tiga unsur Kurikulum Merdeka secara eksplisit:
   a. Kompetensi: Kata kerja operasional (KKO) yang dapat diukur (Utamakan KKO tingkat analisis C4, evaluasi C5, atau kreasi C6).
   b. Lingkup Materi: Fokus pada sub-materi esensial yang dipilih.
   c. Kontekstualisasi/Keterampilan Proses: Cara murid mencapai kompetensi tersebut (misalnya melalui studi kasus, diskusi kelompok, simulasi sidang, analisis berita aktual, atau pembuatan solusi kreatif).
3. TP harus selaras dengan gradasi taksonomi Pembalaman Belajar:
   - TP 1: Berorientasi pada tahap "Memahami" (C2-C4) melalui investigasi dasar.
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui pemecahan masalah nyata atau kreasi aksi sosial, dengan TP terakhir menekankan refleksi dan aksi nyata.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
5. Setiap TP WAJIB diawali kata "Murid" dan WAJIB mengandung kata "melalui".
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: Pendidikan Pancasila
- Kelas: {Kelas} (ditentukan oleh sub-materi yang dipilih — lihat §1.6; bukan pilihan bebas)
- Jumlah Sesi/Pertemuan: {Jumlah_Pertemuan}
- Alokasi Waktu per Sesi: {JP_per_Sesi} (1 JP = 45 menit)
- Topik Utama: {Topik}
- Sub-Materi Esensial: {Sub_Materi}
- Rujukan Buku: {Rujukan_Buku} (Bab kelas terpilih dari §1.6; bila tidak ada bab khusus, tulis "[Kelas XI — tidak ada bab khusus]" — JANGAN mengarang Bab yang tidak ada)
- CP Sasaran: {CP_Target}
- Tujuan Pembelajaran (TP): {TP_List}
- Model Pembelajaran: {Model_Pembelajaran}
- Dimensi Profil Lulusan terpilih: {Profil_Lulusan_List}
- Asesmen Formatif terpilih: {Asesmen_Formatif_List}
- Asesmen Sumatif terpilih: {Asesmen_Sumatif_List}

STRUKTUR DOKUMEN RP PM YANG HARUS DIGENERATE:

### 1. KOMPONEN ADMINISTRASI & IDENTITAS MODUL
- Judul dokumen cukup "RENCANA PEMBELAJARAN" saja (tanpa topik). Tuliskan tabel identitas 2 kolom TANPA warna (tanpa shading dan tanpa border terlihat) dengan 7 baris berurutan — Satuan Pendidikan, Mata Pelajaran, Kelas / Fase, Alokasi Waktu, Topik, Sub-Materi Esensial, Rujukan Buku — kolom 1 label (bold), kolom 2 nilai; tanpa baris header. (CP dan daftar TP ada di tabel identifikasi, bukan di tabel identitas.)
- Setelah tabel identitas, tulis tabel identifikasi TEPAT 8 baris × 3 kolom dengan baris header "Komponen | Sub-komponen | Uraian": baris 1 Dimensi Profil Lulusan (cantumkan kedelapan dimensi — yang dipilih bertanda ✅, yang tidak ☐, tanpa nomor); baris 2–6 Desain Pembelajaran (Tujuan Pembelajaran, Praktik Pedagogis, Kemitraan Pembelajaran, Lingkungan Pembelajaran, Pemanfaatan Digital), kolom pertama di-merge vertikal menaungi baris 2–6; baris 7 Detail Asesmen (Asesmen Awal, Asesmen Formatif, Asesmen Sumatif).
- Cantumkan Target Profil Lulusan yang dipilih user beserta penjelasan singkat bagaimana profil tersebut dibangun secara nyata dalam pembelajaran.

### 2. STRUKTUR UTAMA SKENARIO AKTIVITAS PEMBELAJARAN (Tabel Berkolom)
Skenario aktivitas harus dibagi secara rinci untuk setiap pertemuan. Setiap pertemuan memiliki Kegiatan Pendahuluan, Inti, dan Penutup. Sajikan skenario tiap pertemuan dalam SATU tabel aktivitas TEPAT 3 kolom — "Tahap" | "Durasi" | "Detail Kegiatan" — sesuai standar layout RPM dan integrasi Modul 3.1 & 3.2:
- Kolom 1 "Tahap": nama tahap (Kegiatan Pendahuluan / Kegiatan Inti / Kegiatan Penutup) ditulis SEKALI di sel pertama kelompok tahap, lalu sel-selnya di-merge vertikal — JANGAN menulis nama tahap di setiap baris.
- Kolom 2 "Durasi": alokasi menit tiap baris sintaks; total menit tiap pertemuan = JP × 45 menit.
- Kolom 3 "Detail Kegiatan": baris sintaks model pembelajaran yang dipilih, diikuti label pengalaman belajar (MEMAHAMI / MENGAPLIKASI / MEREFLEKSI) dan prinsip pembelajaran mendalam (BERKESADARAN / BERMAKNA / MENGGEMBIRAKAN) yang ditulis bold-italic inline tepat di bawah baris sintaks, lalu butir Guru dan Murid sebagai BULLET list (bukan number list) yang detail beserta contoh dialog instruksi guru, dan diakhiri tag dimensi italic. TIDAK ada kolom "Pengalaman Belajar" atau "Prinsip" tersendiri, dan JANGAN buat bagian/tabel analisa tersendiri sebelum skenario — hasil analisa hanya tercermin di dalam skenario tiap pertemuan.

*Aturan Skenario Pembelajaran:*
- Skenario tidak boleh disingkat. Berikan contoh dialog instruksi guru yang menstimulasi proses berpikir kritis.
- Penerapan prinsip dan pengalaman belajar mendalam harus dimasukkan secara logis dan kontekstual mengikuti panduan logika pemetaan di Bagian 3.

### 3. LAMPIRAN INSTRUMEN EVALUASI / ASESMEN UTUH
Hasilkan lampiran instrumen asesmen lengkap (tanpa template kosong atau instruksi "guru membuat soal sendiri"). Sediakan instrumen nyata sesuai pilihan checklist user:
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD studi kasus kontekstual lengkap dengan identitas kelompok, petunjuk kegiatan, alur pengumpulan data/fakta, tabel analisis kasus, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan analisis kasus, keberanian menyampaikan pendapat).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk murid mencakup akurasi konsep kewarganegaraan, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis studi kasus nyata atau berita aktual, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
5.  **Jika "Esai Studi Kasus Real-World (SOLO Taxonomy)" dicentang**: Buatkan minimal 2 soal studi kasus esai berbasis masalah kehidupan berbangsa dan bernegara, lengkap dengan Rubrik Penilaian Gradasi Kompetensi berskala 0-4 menggunakan indikator SOLO Taxonomy (Prestructural, Unistructural, Multistructural, Relational, Extended Abstract) sesuai panduan Modul 3.2.
6.  **Jika "Jurnal Refleksi Mandiri" dicentang**: Sediakan lembar penilaian diri metakognitif (self-assessment) berbasis pertanyaan panduan reflektif (misalnya "sekarang saya paham bahwa...", "tantangan terbesar saya adalah...", "komitmen nyata saya sebagai warga negara yang baik adalah...").

Aturan layout yang mengikat (lihat `references/layout-standard.md`): ukuran kertas F4 (210 × 330 mm); gunakan kata "Murid"; tiap kelompok daftar memakai numId Word baru sendiri dengan restart dari 1; dan patuhi aturan kata terlarang di SKILL.md bagian Pola asesmen terintegrasi.

Seluruh dokumen harus ditulis menggunakan bahasa Indonesia yang baik, baku, profesional, dan menginspirasi bagi guru pembaca.
```

---

## 6. CONTOH IMPLEMENTASI INTEGRASI CODEBASE (FRONTEND REACT & BACKEND API)

### A. Contoh Logika Dropdown Dinamis (React.js):
```javascript
import React, { useState } from 'react';
import databasePancasila from './pendidikan_pancasila_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databasePancasila[topikKey]) {
      setProfilCentang(databasePancasila[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databasePancasila).map((key) => (
          <option key={key} value={key}>{databasePancasila[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databasePancasila[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databasePancasila[selectedTopik].cp_target : ''} rows="3" />

      <p>Dimensi Profil Lulusan</p>
      {["Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa", "Kewargaan", "Penalaran Kritis", "Kreativitas", "Kolaborasi", "Kemandirian", "Kesehatan", "Komunikasi"].map((dimensi) => (
        <div key={dimensi}>
          <input
            type="checkbox"
            checked={profilCentang.includes(dimensi)}
            onChange={(e) => {
              if (e.checked) {
                setProfilCentang([...profilCentang, dimensi]);
              } else {
                setProfilCentang(profilCentang.filter(p => p !== dimensi));
              }
            }}
          />
          <span>{dimensi}</span>
        </div>
      ))}
    </div>
  );
}
```

### B. Contoh Integrasi Payload API Request (Node.js/Express & Gemini SDK):
```javascript
const express = require('express');
const { GoogleGenAI } = require('@google/generative-ai');
const app = express();
app.use(express.json());

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

app.post('/api/generate-rpm', async (req, res) => {
  const {
    sekolah, topik, sub_materi, cp_target, tp_list,
    model_pembelajaran, profil_lulusan, asesmen_formatif, asesmen_sumatif,
    jumlah_pertemuan, jp_per_sesi, kelas
  } = req.body;

  const systemInstruction = `
    Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat. Buatkan berkas RP PM utuh sesuai standar layout RPM.
    Logika wajib dalam menentukan Prinsip Pembelajaran (Modul 3.1) dan Pengalaman Belajar (Modul 3.2):
    - Tahap Pendahuluan / Orientasi wajib memicu Pengalaman "MEMAHAMI" dan Prinsip "BERKESADARAN".
    - Tahap Penyelidikan / Studi Kasus / Kerja Kelompok wajib memicu Pengalaman "MENGAPLIKASI" dan Prinsip "BERMAKNA" serta "MENGGEMBIRAKAN" melalui aktivitas interaktif.
    - Tahap Penutup / Evaluasi / Refleksi Diri wajib memicu Pengalaman "MEREFLEKSI" dan Prinsip "BERKESADARAN" melalui evaluasi diri, metakognisi, dan komitmen moral pribadi murid.
  `;

  const userPrompt = `
    Buatkan modul RP PM lengkap dengan data parameter berikut:
    Satuan Pendidikan: ${sekolah}
    Mata Pelajaran: Pendidikan Pancasila SMA
    Kelas: ${kelas} (ditentukan sub-materi terpilih — lihat §1.6)
    Topik Utama: ${topik}
    Sub-materi: ${sub_materi}
    Capaian Pembelajaran: ${cp_target}
    Tujuan Pembelajaran (TP): ${tp_list.join(', ')}
    Model Pembelajaran: ${model_pembelajaran}
    Dimensi Profil Lulusan: ${profil_lulusan.join(', ')}
    Asesmen Formatif: ${asesmen_formatif.join(', ')}
    Asesmen Sumatif: ${asesmen_sumatif.join(', ')}
    Pertemuan: ${jumlah_pertemuan} Sesi, Alokasi waktu: ${jp_per_sesi} (1 JP = 45 menit)
  `;

  try {
    const model = ai.getGenerativeModel({ model: "gemini-1.5-pro", systemInstruction });
    const result = await model.generateContent(userPrompt);
    res.json({ success: true, markdown_output: result.response.text });
  } catch (error) {
    res.json({ success: false, message: error.message });
  }
});
```
