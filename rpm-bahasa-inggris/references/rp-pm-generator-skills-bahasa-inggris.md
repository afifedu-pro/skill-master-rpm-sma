# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — BAHASA INGGRIS SMA FASE E/F
## Panduan Konfigurasi Sistem, Database Fase E/F Bahasa Inggris, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran Bahasa Inggris 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum Bahasa Inggris Fase E/F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP Bahasa Inggris Fase E dan F dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025 (Lampiran II, Bagian V.1) — 3 elemen: Menyimak–Berbicara, Membaca–Memirsa, Menulis–Mempresentasikan; Fase E setara CEFR B1, Fase F setara B2. Materi ENG-01 s.d. ENG-09 mengikuti **Pemetaan Materi Esensial Panduan Mata Pelajaran Bahasa Inggris 2025 (Revisi 3, 12 Sep 2025)** — Fase E: jenis teks announcement, letter, advertisement, invitation, poster + ungkapan interpersonal (introducing; greeting, opening & closing conversation; responding; thanking; congratulating & complimenting; asking & giving opinion; agreement/disagreement; comparing and contrasting; giving, asking and refusing opinion; asking questions to clarify; justifying personal preferences) + bagian rinci teks report; Fase F: jenis teks deskripsi, prosedur, narasi, recount, report, eksposisi, argumentasi, diskusi, dan news items + bagian rinci teks deskripsi, recount, news item, narasi, eksposisi (analytical & hortatory), dan diskusi. Referensi bab dari Buku Siswa X "Work in Progress" (Hermawan, Haryanti & Suryaningsih, 2022, ISBN 978-602-244-897-6 (jil. 1), 200 hlm, 6 bab), XI "English for Change" (Astuti dkk., 2022, ISBN 978-602-427-944-8 (jil. 2), 288 hlm, 5 unit), XII "Life Today" (2022, ISBN 978-602-427-945-5 (jil. 3), 264 hlm, 4 unit) — **isi ketiga buku diverifikasi penuh dari teks lengkap, termasuk Scope and Sequence tiap buku (audit 10 Des 2026), bukan hanya daftar isi**; empat temuan audit: announcement/invitation/advertisement/personal letter tidak muncul sama sekali di ketiga buku (0 kemunculan), report text dan news item juga 0 kemunculan, dan tujuan Bab 6 X tertulis "write an expository text" padahal genre bab itu narrative (lihat §1.6). **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"Bahasa Inggris"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. Bahasa Inggris SMA mencakup Kelas X (Fase E), XI dan XII (Fase F).
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 9 Materi Pokok Fase E/F Bahasa Inggris (lihat Database di Bagian 2).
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

## 2. DATABASE UTUH FASE E/F BAHASA INGGRIS & INTEGRASI CP
*(Sumber Grounding: Panduan Mata Pelajaran Bahasa Inggris 2025 & Analisis CP — CP dikutip verbatim dari SK 046)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Teks Deskriptif",
    "sub_materi_essensial": [
      "Mendeskripsikan Atlet",
      "Mendeskripsikan Tempat"
    ],
    "buku": {
      "Mendeskripsikan Atlet": {
        "X": ["Buku X Bab 1 — Great Athletes"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Mendeskripsikan Tempat": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Buku XI Unit 2 — Love Your Environment"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid memahami dan menganalisis informasi dari teks deskriptif lisan, tulis, atau multimodal, lalu mengomunikasikan gagasan melalui teks deskriptif dengan struktur dan unsur kebahasaan yang tepat (Fase E); pada Fase F murid mengevaluasi informasi tersurat dan tersirat dari teks deskriptif dan mempresentasikannya secara multimodal.",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kreativitas", "Kemandirian"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Deskriptif", "Observasi Presentasi Deskripsi"],
    "suggested_asesmen_sumatif": ["Tes Menulis Teks Deskriptif", "Rubrik Presentasi Deskripsi"]
  },
  "Materi 2": {
    "topik": "Teks Recount",
    "sub_materi_essensial": [
      "Menceritakan Pengalaman Menonton Acara Olahraga"
    ],
    "buku": {
      "Menceritakan Pengalaman Menonton Acara Olahraga": {
        "X": ["Buku X Bab 2 — Sports Events"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid memahami alur informasi, gagasan utama, dan informasi rinci dari teks recount lisan dan tulis tentang pengalaman sehari-hari, lalu mengomunikasikan pengalamannya melalui teks recount dengan struktur dan unsur kebahasaan yang tepat (Fase E).",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kemandirian", "Kolaborasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Recount", "Jurnal Refleksi Pengalaman"],
    "suggested_asesmen_sumatif": ["Tes Menulis Teks Recount", "Rubrik Presentasi Cerita"]
  },
  "Materi 3": {
    "topik": "Teks Prosedur",
    "sub_materi_essensial": [
      "Prosedur Menjaga Kesehatan",
      "Prosedur Makan Sehat",
      "Prosedur Mengelola Keuangan Pribadi"
    ],
    "buku": {
      "Prosedur Menjaga Kesehatan": {
        "X": ["Buku X Bab 3 — Sports and Health"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Prosedur Makan Sehat": {
        "X": ["Buku X Bab 4 — Healthy Foods"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Prosedur Mengelola Keuangan Pribadi": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Buku XI Unit 5 — Personal Money Management"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid memahami dan menganalisis informasi dari teks prosedur lisan, tulis, atau multimodal, lalu mengomunikasikan gagasan melalui teks prosedur dengan struktur dan unsur kebahasaan yang tepat (Fase E); pada Fase F murid mengevaluasi informasi dari teks prosedur dan mempresentasikannya secara multimodal.",
    "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Kolaborasi", "Komunikasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Prosedur", "Observasi Demonstrasi Prosedur"],
    "suggested_asesmen_sumatif": ["Tes Menulis Teks Prosedur", "Rubrik Demonstrasi Prosedur"]
  },
  "Materi 4": {
    "topik": "Teks Naratif",
    "sub_materi_essensial": [
      "Fractured Stories",
      "Narasi tentang Tokoh Lingkungan",
      "Narasi tentang Energi Terbarukan"
    ],
    "buku": {
      "Fractured Stories": {
        "X": ["Buku X Bab 6 — Fractured Stories"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Narasi tentang Tokoh Lingkungan": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Buku XI Unit 4 — Indonesian Environmental Figures"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Narasi tentang Energi Terbarukan": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Unit 1 — Narrative Text: The Story of a Friendly Future"]
      }
    },
    "cp_target": "Murid memahami dan menganalisis informasi dari teks naratif lisan, tulis, atau multimodal, lalu mengomunikasikan gagasan melalui teks naratif dengan struktur dan unsur kebahasaan yang tepat (Fase E); pada Fase F murid mengevaluasi informasi tersurat dan tersirat dari teks naratif dan menceritakannya kembali secara multimodal.",
    "suggested_profil": ["Kreativitas", "Komunikasi", "Penalaran Kritis", "Kemandirian"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Unsur Naratif", "Jurnal Refleksi Cerita"],
    "suggested_asesmen_sumatif": ["Tes Menulis Teks Naratif", "Rubrik Bercerita"]
  },
  "Materi 5": {
    "topik": "Teks Eksposisi",
    "sub_materi_essensial": [
      "Eksposisi Analitis tentang Grafiti",
      "Eksposisi Analitis tentang Hidup Sehat",
      "Eksposisi Hortatori tentang Netiket"
    ],
    "buku": {
      "Eksposisi Analitis tentang Grafiti": {
        "X": ["Buku X Bab 5 — Graffiti"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Eksposisi Analitis tentang Hidup Sehat": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Buku XI Unit 3 — Healthy Life for a Healthy Future"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Eksposisi Hortatori tentang Netiket": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Unit 3 — Hortatory Exposition: Netiquette"]
      }
    },
    "cp_target": "Murid memahami dan menganalisis informasi dari teks eksposisi lisan, tulis, atau multimodal serta mengungkapkan dan mempertahankan pendapat, lalu mengomunikasikan gagasan melalui teks eksposisi dengan struktur dan unsur kebahasaan yang tepat dan kompleks (Fase E dan F).",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kolaborasi", "Kewargaan"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Eksposisi", "Observasi Debat"],
    "suggested_asesmen_sumatif": ["Tes Menulis Teks Eksposisi", "Rubrik Debat"]
  },
  "Materi 6": {
    "topik": "Teks Argumentatif dan Diskusi",
    "sub_materi_essensial": [
      "Teks Argumentatif tentang Uang Elektronik",
      "Teks Diskusi tentang Jejak Karbon"
    ],
    "buku": {
      "Teks Argumentatif tentang Uang Elektronik": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Unit 2 — Argumentative Text: E-Money"]
      },
      "Teks Diskusi tentang Jejak Karbon": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Unit 4 — Discussion Text: Carbon Footprints"]
      }
    },
    "cp_target": "Murid mengevaluasi informasi tersurat dan tersirat dari teks argumentatif dan diskusi tentang isu terkini, lalu mengungkapkan dan mempertahankan argumen melalui teks argumentatif dan diskusi dengan struktur dan unsur kebahasaan yang tepat dan kompleks (Fase F).",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kewargaan", "Kolaborasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Argumen", "Observasi Diskusi"],
    "suggested_asesmen_sumatif": ["Tes Menulis Teks Argumentatif/Diskusi", "Rubrik Presentasi Argumen"]
  },
  "Materi 7": {
    "topik": "Teks Report dan News Item",
    "sub_materi_essensial": [
      "Teks Report",
      "Teks News Item"
    ],
    "buku": {
      "Teks Report": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Teks News Item": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid memahami alur informasi dan menganalisis informasi tersurat dan tersirat dari teks report dan news item lisan, tulis, atau multimodal, lalu mengomunikasikan gagasan melalui teks report dan news item dengan struktur dan unsur kebahasaan yang tepat (Fase E dan F).",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kewargaan", "Kemandirian"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Report/News Item", "Jurnal Refleksi Berita"],
    "suggested_asesmen_sumatif": ["Tes Menulis Teks Report/News Item", "Rubrik Presentasi Berita"]
  },
  "Materi 8": {
    "topik": "Teks Fungsional Pendek",
    "sub_materi_essensial": [
      "Announcement",
      "Personal Letter",
      "Advertisement",
      "Invitation",
      "Poster Kampanye Kesehatan"
    ],
    "buku": {
      "Announcement": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Personal Letter": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Advertisement": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Invitation": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Poster Kampanye Kesehatan": {
        "X": ["Buku X Bab 3 — Sports and Health (proyek poster kampanye kesehatan)"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid memahami alur informasi dari teks fungsional pendek (announcement, letter, advertisement, invitation, poster) lisan, tulis, atau multimodal, lalu mengomunikasikan gagasan melalui teks fungsional pendek dengan struktur dan unsur kebahasaan yang tepat (Fase E).",
    "suggested_profil": ["Komunikasi", "Kreativitas", "Kolaborasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Fungsional", "Observasi Presentasi Teks"],
    "suggested_asesmen_sumatif": ["Tes Menulis Teks Fungsional", "Rubrik Produk Teks Fungsional"]
  },
  "Materi 9": {
    "topik": "Ungkapan Interpersonal",
    "sub_materi_essensial": [
      "Opening & Closing Conversation",
      "Congratulating & Complimenting",
      "Thanking & Responding",
      "Justifying Personal Preferences",
      "Asking & Giving Opinion",
      "Agreement & Disagreement",
      "Giving & Defending Opinion",
      "Comparing & Contrasting",
      "Asking Questions to Clarify Information",
      "Starting, Continuing & Ending a Transactional Conversation"
    ],
    "buku": {
      "Opening & Closing Conversation": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Congratulating & Complimenting": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Thanking & Responding": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Justifying Personal Preferences": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Asking & Giving Opinion": {
        "X": ["Buku X Bab 5 — Graffiti (expressions for giving opinions)"],
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Agreement & Disagreement": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Buku XI Unit 1 — Digital Literacies and My Identities"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Giving & Defending Opinion": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Buku XI Unit 3 — Healthy Life for a Healthy Future"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Comparing & Contrasting": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Buku XI Unit 5 — Personal Money Management"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Asking Questions to Clarify Information": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Buku XI Unit 1 — Digital Literacies and My Identities (subject questions)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Starting, Continuing & Ending a Transactional Conversation": {
        "X": ["Tidak ada bab khusus — lihat §1.6"],
        "XI": ["Buku XI Unit 4 — Indonesian Environmental Figures"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid memahami alur informasi dari percakapan transaksional dan menggunakan bahasa Inggris untuk mengungkapkan pendapat serta mempertahankan argumen tentang topik sehari-hari atau isu terkini (Fase E); pada Fase F murid mempertahankan argumen tentang isu terkini dengan bahasa Inggris yang tepat dan santun.",
    "suggested_profil": ["Komunikasi", "Kolaborasi", "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa", "Kemandirian"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Ungkapan", "Observasi Role Play"],
    "suggested_asesmen_sumatif": ["Tes Praktik Percakapan", "Rubrik Role Play"]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab/Unit Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab/Unit Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab/Unit yang sebenarnya, kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab/Unit yang tidak ada.

Buku yang dipakai:
- Kelas X — "Bahasa Inggris: Work in Progress untuk SMA/SMK/MA Kelas X" (Budi Hermawan, Dwi Haryanti, Nining Suryaningsih; 2022; ISBN 978-602-244-897-6 (jil. 1); 200 hlm; 6 bab; **Semester 1 = Bab 1–4, Semester 2 = Bab 5–6 dinyatakan eksplisit di buku**).
- Kelas XI — "Bahasa Inggris: English for Change untuk SMA/MA Kelas XI" (Puji Astuti dkk.; 2022; ISBN 978-602-427-944-8 (jil. 2); 288 hlm; 5 unit; tiap unit terdiri atas 6 lesson: Listening, Speaking, Reading, Viewing, Writing, Presenting).
- Kelas XII — "Bahasa Inggris: Life Today untuk SMA/MA Kelas XII" (2022; ISBN 978-602-427-945-5 (jil. 3); 264 hlm; 4 unit; tiap unit terdiri atas Did You Know?, Listening, Speaking, Reading, Viewing, Writing, Presenting, Assessment, Enrichment, Reflection).

Catatan edisi: ketiga buku reguler Bahasa Inggris TIDAK punya Edisi Revisi di katalog SIBI (hanya edisi 2022) — berkas di atas adalah yang terbaru; md5 lokal cocok dengan manifest Buku Siswa SMA. Yang berlabel Edisi Revisi hanyalah buku Bahasa Inggris Tingkat Lanjut XI — bukan bagian skill ini.

| Materi | Sub-materi | Kelas | Bab/Unit Buku Siswa |
|---|---|---|---|
| ENG-01 Teks Deskriptif | Mendeskripsikan Atlet | X | Buku X Bab 1 — Great Athletes |
| ENG-01 Teks Deskriptif | Mendeskripsikan Tempat | XI | Buku XI Unit 2 — Love Your Environment |
| ENG-02 Teks Recount | Menceritakan Pengalaman Menonton Acara Olahraga | X | Buku X Bab 2 — Sports Events |
| ENG-03 Teks Prosedur | Prosedur Menjaga Kesehatan | X | Buku X Bab 3 — Sports and Health |
| ENG-03 Teks Prosedur | Prosedur Makan Sehat | X | Buku X Bab 4 — Healthy Foods |
| ENG-03 Teks Prosedur | Prosedur Mengelola Keuangan Pribadi | XI | Buku XI Unit 5 — Personal Money Management |
| ENG-04 Teks Naratif | Fractured Stories | X | Buku X Bab 6 — Fractured Stories |
| ENG-04 Teks Naratif | Narasi tentang Tokoh Lingkungan | XI | Buku XI Unit 4 — Indonesian Environmental Figures |
| ENG-04 Teks Naratif | Narasi tentang Energi Terbarukan | XII | Buku XII Unit 1 — Narrative Text: The Story of a Friendly Future |
| ENG-05 Teks Eksposisi | Eksposisi Analitis tentang Grafiti | X | Buku X Bab 5 — Graffiti |
| ENG-05 Teks Eksposisi | Eksposisi Analitis tentang Hidup Sehat | XI | Buku XI Unit 3 — Healthy Life for a Healthy Future |
| ENG-05 Teks Eksposisi | Eksposisi Hortatori tentang Netiket | XII | Buku XII Unit 3 — Hortatory Exposition: Netiquette |
| ENG-06 Teks Argumentatif dan Diskusi | Teks Argumentatif tentang Uang Elektronik | XII | Buku XII Unit 2 — Argumentative Text: E-Money |
| ENG-06 Teks Argumentatif dan Diskusi | Teks Diskusi tentang Jejak Karbon | XII | Buku XII Unit 4 — Discussion Text: Carbon Footprints |
| ENG-07 Teks Report dan News Item | Teks Report | X | Tidak ada bab khusus — lihat §1.6 |
| ENG-07 Teks Report dan News Item | Teks News Item | XII | Tidak ada bab khusus — lihat §1.6 |
| ENG-08 Teks Fungsional Pendek | Announcement | X | Tidak ada bab khusus — lihat §1.6 |
| ENG-08 Teks Fungsional Pendek | Personal Letter | X | Tidak ada bab khusus — lihat §1.6 |
| ENG-08 Teks Fungsional Pendek | Advertisement | X | Tidak ada bab khusus — lihat §1.6 |
| ENG-08 Teks Fungsional Pendek | Invitation | X | Tidak ada bab khusus — lihat §1.6 |
| ENG-08 Teks Fungsional Pendek | Poster Kampanye Kesehatan | X | Buku X Bab 3 — Sports and Health (proyek poster kampanye kesehatan) |
| ENG-09 Ungkapan Interpersonal | Opening & Closing Conversation | X | Tidak ada bab khusus — lihat §1.6 |
| ENG-09 Ungkapan Interpersonal | Congratulating & Complimenting | X | Tidak ada bab khusus — lihat §1.6 |
| ENG-09 Ungkapan Interpersonal | Thanking & Responding | X | Tidak ada bab khusus — lihat §1.6 |
| ENG-09 Ungkapan Interpersonal | Justifying Personal Preferences | X | Tidak ada bab khusus — lihat §1.6 |
| ENG-09 Ungkapan Interpersonal | Asking & Giving Opinion | X | Buku X Bab 5 — Graffiti (expressions for giving opinions) |
| ENG-09 Ungkapan Interpersonal | Agreement & Disagreement | XI | Buku XI Unit 1 — Digital Literacies and My Identities |
| ENG-09 Ungkapan Interpersonal | Giving & Defending Opinion | XI | Buku XI Unit 3 — Healthy Life for a Healthy Future |
| ENG-09 Ungkapan Interpersonal | Comparing & Contrasting | XI | Buku XI Unit 5 — Personal Money Management |
| ENG-09 Ungkapan Interpersonal | Asking Questions to Clarify Information | XI | Buku XI Unit 1 — Digital Literacies and My Identities (subject questions) |
| ENG-09 Ungkapan Interpersonal | Starting, Continuing & Ending a Transactional Conversation | XI | Buku XI Unit 4 — Indonesian Environmental Figures |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab/Unit yang sebenarnya (kolom "Kelas" pada tabel di atas).
- **Sub-materi tanpa bab khusus (10 sub-materi):** Teks Report, Teks News Item, Announcement, Personal Letter, Advertisement, Invitation, Opening & Closing Conversation, Congratulating & Complimenting, Thanking & Responding, Justifying Personal Preferences — teks/ungkapan ini dituntut Pemetaan Materi Esensial Panduan (Fase E dan F) tetapi tidak punya bab/unit khusus di ketiga Buku Siswa; TP-nya dirancang dari CP/Panduan sebagai materi ajar (keputusan yang sama seperti pola SMP). Bukti audit teks penuh: kata "announcement", "invitation", "advertisement", dan frasa "report text"/"news item"/"news story" muncul 0 kali di ketiga buku.
- **Cakupan bab sebagian (Asking & Giving Opinion):** Scope and Sequence Buku X mencantumkan "Expressions for giving opinions" pada Bab 5 (Graffiti), tetapi ungkapan ini tidak punya bagian yang berdiri sendiri di bab itu — menyatu dengan teks ekspositori tentang grafiti. TP-nya tetap memakai Bab 5 sebagai rujukan.
- **Cakupan bab sebagian (Poster Kampanye Kesehatan):** proyek Bab 3 X adalah "Poster of health campaign"; poster tidak punya bab khusus yang berdiri sendiri — menyatu dengan teks prosedur Bab 3.
- **Kemungkinan salah tulis di Buku X Bab 6:** tujuan pembelajaran (Instructional Objectives) butir 3 tertulis "write an expository text about fractured stories", padahal genre bab ini adalah narrative text (kotak Do You Know? hlm. 130: "Narrative is a text that tells a story...") dan tujuan butir 1–2 menyebut narrative text. TP memakai narrative text sesuai genre bab.
- **Pembagian kelas mengikuti contoh ATP Fase F Panduan (hlm. 125–126):** Kelas XI = teks fiksi, mengungkapkan pendapat, mengevaluasi teks fiksi; Kelas XII = teks nonfiksi lisan, mempertahankan argumen, mengevaluasi teks nonfiksi. Karena itu teks naratif dan opini ditempatkan dominan di XI, sedangkan teks argumentatif, diskusi, dan news item di XII.
- **Nama sub-materi mengikuti Panduan, nama bab/unit mengikuti buku:** Buku X memakai "Bab" (Chapter 1–6), Buku XI dan XII memakai "Unit" (Unit 1–5 / Unit 1–4); judul bab/unit dikutip persis dari Daftar Isi buku.

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2, dipadukan dengan pengajaran berbasis teks / genre-based pedagogy)*

Pembelajaran Bahasa Inggris memakai **pendekatan pembelajaran mendalam yang diintegrasikan dengan pengajaran berbasis teks** (CP 046, Rasional): komunikasi terjadi pada tingkat teks, bukan sekadar kalimat — makna didukung konteks, fungsi sosial, struktur organisasi, dan unsur kebahasaan yang tepat. Siklus pengajaran berbasis teks (*Teaching Learning Cycle*) terdiri atas empat tahap yang WAJIB tercermin dalam skenario tiap RPM:

1. **Building Knowledge of the Field (BKoF)** — pendidik membangun pengetahuan/latar belakang murid terhadap topik dan konteks budaya teks.
2. **Modelling of the Text (MoT)** — pendidik memberi model/contoh teks sebagai acuan; murid menganalisis fungsi sosial, struktur, dan unsur kebahasaan model (sebaiknya lebih dari satu model teks).
3. **Joint Construction of the Text (JCoT)** — pendidik membimbing murid dan bersama-sama memproduksi teks, dengan pendidik sebagai *scribe*.
4. **Independent Construction of the Text (ICoT)** — murid memproduksi teks lisan/tulisan secara mandiri.

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan, atau penyusunan hipotesis tentang isi teks.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan menyimak dengan saksama, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan teks dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan teks baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Analisis teks autentik (berita, iklan, poster, media sosial) atau investigasi isu sosial-ekologis (misalnya perubahan iklim, netiket, literasi keuangan).<br>- Menjawab tantangan riil (misal: berperan sebagai jurnalis sekolah, penulis kampanye, atau debat tentang uang elektronik). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Role play, drama, atau permainan peran (percakapan transaksional, wawancara, debat).<br>- Pembuatan produk kreatif berkelompok (poster digital, video pendek, *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Bahasa Inggris |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat teks/fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan bahasa dari berbagai sumber.<br>4. Murid mengorganisasikan informasi bahasa secara mandiri. | - *"Look at this poster. What do you think it is trying to say? Who is it for?"*<br>- *"Listen to this dialogue. What expressions do the speakers use to open the conversation?"* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan struktur dan unsur kebahasaan ke dalam teks baru atau nyata.<br>2. Melakukan praktik pemecahan masalah / penyelidikan teks.<br>3. Berpikir kritis mengolah informasi teks menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Use the thesis and arguments from this text to write your own analytical exposition about healthy life!"*<br>- *"Work in groups and turn this procedure into an infographic for our class wall!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Based on your friend's feedback, revise the weakest argument in your discussion text!"*<br>- *"Write down one expression you will use this week to congratulate someone in English, and why it matters."* |

---

### C. DECISION LOGIC MATRIX: PENENTUAN KOMBINASI UNTUK AI
AI harus mengikuti rumus pemetaan kombinasi ini berdasarkan sintaks pembelajaran (khususnya **Inquiry Learning** dan **Problem-Based Learning**) dan siklus berbasis teks (BKoF–MoT–JCoT–ICoT):

```
┌──────────────────────────────────────────────┐
│                  SINTAKS 1                   │
│      Orientasi & Perumusan Masalah           │
│      (BKoF — membangun konteks teks)         │
└──────────────────────┬───────────────────────┘
                       ▼
         [ MEMAHAMI ] & [ BERKESADARAN ]
         - Memantik keingintahuan alami
         - Menghubungkan isu autentik
         - Membangun fokus emosional awal

┌──────────────────────────────────────────────┐
│                  SINTAKS 2-4                 │
│    Penyelidikan / Analisis Model Teks        │
│    (MoT — menganalisis model; JCoT —         │
│     membangun teks bersama)                  │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Analisis struktur & unsur kebahasaan
         - Produksi teks bersama secara kolaboratif
         - Menemukan pola teks (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi / Presentasi / Refleksi        │
│      (ICoT — produksi teks mandiri)          │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi proses kerja dan produk teks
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
   b. Lingkup Materi: Fokus pada sub-materi esensial yang dipilih (jenis teks dan unsur kebahasaannya).
   c. Kontekstualisasi/Keterampilan Proses: Cara murid mencapai kompetensi tersebut (misalnya melalui menyimak, membaca/memirsa teks multimodal, analisis model teks, kerja kelompok, atau produksi teks mandiri).
3. TP harus selaras dengan gradasi taksonomi Pembalaman Belajar dan siklus berbasis teks (BKoF–MoT–JCoT–ICoT):
   - TP 1: Berorientasi pada tahap "Memahami" (C2-C4) melalui identifikasi informasi dari teks lisan/tulis/multimodal.
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui analisis struktur dan unsur kebahasaan, produksi teks bersama dan mandiri, serta presentasi dan refleksi, dengan TP terakhir menekankan produksi dan presentasi teks.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: Bahasa Inggris
- Kelas: {Kelas} (ditentukan oleh sub-materi yang dipilih — lihat §1.6; bukan pilihan bebas)
- Jumlah Sesi/Pertemuan: {Jumlah_Pertemuan}
- Alokasi Waktu per Sesi: {JP_per_Sesi} (1 JP = 45 menit)
- Topik Utama: {Topik}
- Sub-Materi Esensial: {Sub_Materi}
- Rujukan Buku: {Rujukan_Buku} (Bab/Unit kelas terpilih dari §1.6; bila tidak ada bab khusus, tulis "[Kelas X — tidak ada bab khusus]", "[Kelas XI — tidak ada bab khusus]" atau "[Kelas XII — tidak ada bab khusus]" — JANGAN mengarang Bab/Unit yang tidak ada)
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
- Skenario mengikuti siklus berbasis teks (BKoF–MoT–JCoT–ICoT): pertemuan awal membangun konteks dan memodelkan teks (BKoF, MoT), pertemuan tengah membangun teks bersama (JCoT), pertemuan akhir memproduksi teks mandiri dan presentasi (ICoT). Bila sintaks model tidak muat tuntas dalam satu pertemuan, sintaksnya BERSAMBUNG ke pertemuan berikutnya dan ditulis eksplisit.

*Aturan Skenario Pembelajaran:*
- Skenario tidak boleh disingkat. Berikan contoh dialog instruksi guru yang menstimulasi proses berpikir kritis; dialog boleh memakai bahasa Inggris sederhana yang relevan dengan teks yang dipelajari, dengan terjemahan bila perlu.
- Penerapan prinsip dan pengalaman belajar mendalam harus dimasukkan secara logis, ilmiah, dan kontekstual mengikuti panduan logika pemetaan di Bagian 3.

### 3. LAMPIRAN INSTRUMEN EVALUASI / ASESMEN UTUH
Hasilkan lampiran instrumen asesmen lengkap (tanpa template kosong atau instruksi "guru membuat soal sendiri"). Sediakan instrumen nyata sesuai pilihan checklist user:
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD analisis teks kontekstual lengkap dengan identitas kelompok, petunjuk kerja, alur pengumpulan data, tabel analisis struktur dan unsur kebahasaan teks, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan penggunaan bahasa Inggris).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk murid mencakup ketepatan struktur teks, ketepatan unsur kebahasaan, kekuatan persuasi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis teks autentik atau studi kasus, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
5.  **Jika "Esai Studi Kasus Real-World (SOLO Taxonomy)" dicentang**: Buatkan minimal 2 soal esai berbasis masalah nyata, lengkap dengan Rubrik Penilaian Gradasi Kompetensi berskala 0-4 menggunakan indikator SOLO Taxonomy (Prestructural, Unistructural, Multistructural, Relational, Extended Abstract) sesuai panduan Modul 3.2.
6.  **Jika "Jurnal Refleksi Mandiri" dicentang**: Sediakan lembar penilaian diri metakognitif (self-assessment) berbasis pertanyaan panduan reflektif (misalnya "sekarang saya paham bahwa...", "tantangan terbesar saya adalah...", "komitmen nyata saya untuk memakai bahasa Inggris adalah...").

Aturan layout yang mengikat (lihat `references/layout-standard.md`): ukuran kertas F4 (210 × 330 mm); gunakan kata "Murid"; tiap kelompok daftar memakai numId Word baru sendiri dengan restart dari 1; dan patuhi aturan kata terlarang di SKILL.md bagian Pola asesmen terintegrasi.

Seluruh dokumen harus ditulis menggunakan bahasa Indonesia yang baik, baku, profesional, dan menginspirasi bagi guru pembaca.
```

---

## 6. CONTOH IMPLEMENTASI INTEGRASI CODEBASE (FRONTEND REACT & BACKEND API)

### A. Contoh Logika Dropdown Dinamis (React.js):
```javascript
import React, { useState } from 'react';
import databaseBahasaInggris from './bahasa_inggris_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databaseBahasaInggris[topikKey]) {
      setProfilCentang(databaseBahasaInggris[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databaseBahasaInggris).map((key) => (
          <option key={key} value={key}>{databaseBahasaInggris[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databaseBahasaInggris[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databaseBahasaInggris[selectedTopik].cp_target : ''} rows="3" />

      <p>Dimensi Profil Lulusan</p>
      {["Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa", "Kewargaan", "Penalaran Kritis", "Kreativitas", "Kolaborasi", "Kemandirian", "Kesehatan", "Komunikasi"].map((dimensi) => (
        <div key={dimensi}>
          <input
            type="checkbox"
            checked={profilCentang.includes(dimensi)}
            onChange={(e) => {
              if (e.target.checked) {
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
    - Tahap Penyelidikan / Analisis Model Teks wajib memicu Pengalaman "MENGAPLIKASI" dan Prinsip "BERMAKNA" serta "MENGGEMBIRAKAN" melalui aktivitas interaktif.
    - Tahap Penutup / Evaluasi / Refleksi Diri wajib memicu Pengalaman "MEREFLEKSI" dan Prinsip "BERKESADARAN" melalui evaluasi diri, metakognisi, dan komitmen moral pribadi murid.
    - Skenario mengikuti siklus berbasis teks: BKoF (membangun konteks), MoT (memodelkan teks), JCoT (membangun teks bersama), ICoT (produksi teks mandiri).
  `;

  const userPrompt = `
    Buatkan modul RP PM lengkap dengan data parameter berikut:
    Satuan Pendidikan: ${sekolah}
    Mata Pelajaran: Bahasa Inggris SMA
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
    res.status(500).json({ success: false, message: error.message });
  }
});
```
