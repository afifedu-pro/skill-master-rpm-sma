# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — PJOK SMA FASE E/F
## Panduan Konfigurasi Sistem, Database Fase E/F PJOK, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran PJOK 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum PJOK Fase E/F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP PJOK Fase E dan F dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025 (Lampiran II Bagian XXI); materi PJOK-01 s.d. PJOK-04 mengikuti Pemetaan Materi Esensial Panduan Mata Pelajaran PJOK Fase A-F 2025 (hlm. 23–25) — panduan itu mencakup Fase A–F dan skill ini memakai HANYA konten Fase E/F; referensi bab dari Buku Siswa PJOK X (Cetakan pertama 2024, ISBN 978-634-00-0094-8), XI (Cetakan pertama 2024, ISBN 978-634-00-0095-5), dan XII Edisi Revisi (2025, ISBN 978-634-00-3301-4) — **isi ketiga buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi**; temuan audit: cabang olahraga adalah tema (bukan Bab), aktivitas air bersifat kondisional (tidak ada bab khusus renang), dan Bab II Buku XI dipakai bersama PJOK-01 dan PJOK-02 (lihat §1.6). **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"PJOK"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. PJOK Fase E/F mencakup Kelas X, XI, dan XII.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 4 Materi Pokok Fase E/F PJOK (lihat Database di Bagian 2).
7.  **Pilih Fokus Sub-Materi Esensial**: Dropdown dinamis (*cascading*) yang berubah otomatis berdasarkan Topik yang dipilih pada nomor 6.
8.  **Konteks Cabang Olahraga (khusus PJOK-01)**: Dropdown pilihan konteks aktivitas per RPM — permainan invasi/bola besar (sepak bola, bola basket, bola tangan), permainan net (bola voli, bulu tangkis), permainan target, atletik, bela diri pencak silat, senam lantai, gerak berirama, aktivitas air renang (kondisional: hanya bila sekolah punya akses kolam yang aman). Default: bola voli.
9.  **CP yang Ditargetkan**: Text Area non-editable (Read-Only) yang menampilkan teks deskripsi CP utuh dari database setelah Topik dipilih.
10. **Model Pembelajaran**: Dropdown Pilihan `["Inquiry Learning", "Problem-Based Learning (PBL)", "Project-Based Learning (PjBL)", "Cooperative Learning", "Discovery Learning"]`.
11. **Dimensi Profil Lulusan**: Checklist Dinamis yang otomatis memberikan tanda centang (*suggested*) berdasarkan topik, namun dapat ditambah/dikurangi secara manual oleh user. Opsi checklist bersandar pada 8 Dimensi Profil Lulusan (Permendikdasmen 13/2025):
    *   `[ ] Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa`
    *   `[ ] Kewargaan`
    *   `[ ] Penalaran Kritis`
    *   `[ ] Kreativitas`
    *   `[ ] Kolaborasi`
    *   `[ ] Kemandirian`
    *   `[ ] Kesehatan`
    *   `[ ] Komunikasi`
12. **Pilihan Asesmen**:
    *   **Formatif (Checklist Mulitple-Choice)**:
        *   `[ ] Jurnal Refleksi Mandiri`
        *   `[ ] Rubrik Observasi Kinerja Kelompok`
        *   `[ ] Rubrik Produk Kreatif (Poster/Video)`
        *   `[ ] Lembar Kerja Peserta Didik (LKPD)`
    *   **Sumatif (Checklist Multiple-Choice)**:
        *   `[ ] Pilihan Ganda Kontekstual (HOTS)`
        *   `[ ] Esai Studi Kasus Real-World (SOLO Taxonomy)`

---

## 2. DATABASE UTUH FASE E/F PJOK & INTEGRASI CP
*(Sumber Grounding: Panduan Mata Pelajaran PJOK 2025 & Analisis CP — CP dikutip verbatim dari SK 046)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "PJOK-01": {
    "topik": "Keterampilan Gerak",
    "sub_materi_essensial": [
      "Evaluasi strategi gerak untuk optimalisasi kinerja dalam situasi menantang",
      "Keterampilan gerak dalam situasi kompleks",
      "Mendalami konsep gerak untuk optimalisasi performa gerak",
      "Mengevaluasi dampak konsep gerak terhadap penguasaan gerak",
      "Penerapan keterampilan gerak spesifik dalam berbagai situasi menantang",
      "Pengembangan strategi gerak untuk mendapatkan capaian gerak dalam kondisi menantang",
      "Pengoptimalan keterampilan gerak spesifik dalam situasi menantang",
      "Strategi gerak adaptif dalam aktivitas jasmani"
    ],
    "buku": {
      "Evaluasi strategi gerak untuk optimalisasi kinerja dalam situasi menantang": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab II — Menyempurnakan Keterampilan Taktis"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Keterampilan gerak dalam situasi kompleks": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Keterampilan Gerak"
        ]
      },
      "Mendalami konsep gerak untuk optimalisasi performa gerak": {
        "X": [
          "Buku X Bab 2 — Mendalami Konsep Gerak"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Mengevaluasi dampak konsep gerak terhadap penguasaan gerak": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab III — Mengevaluasi Dampak Konsep Gerak"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Penerapan keterampilan gerak spesifik dalam berbagai situasi menantang": {
        "X": [
          "Buku X Bab 1 — Menyempurnakan Keterampilan Gerak"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Pengembangan strategi gerak untuk mendapatkan capaian gerak dalam kondisi menantang": {
        "X": [
          "Buku X Bab 3 — Keterampilan Taktis"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Pengoptimalan keterampilan gerak spesifik dalam situasi menantang": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab I — Pengoptimalan Keterampilan Gerak"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Strategi gerak adaptif dalam aktivitas jasmani": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Strategi Gerak Adaptif dalam Aktivitas Jasmani"
        ]
      }
    },
    "cp_target": "Murid menerapkan dan mengevaluasi keterampilan gerak spesifik serta strategi gerak dalam berbagai situasi gerak yang menantang untuk meningkatkan kinerja gerak.",
    "suggested_profil": [
      "Kemandirian",
      "Penalaran Kritis",
      "Kolaborasi",
      "Kesehatan"
    ],
    "suggested_asesmen_formatif": [
      "LKPD",
      "Rubrik Observasi Kinerja Kelompok"
    ],
    "suggested_asesmen_sumatif": [
      "Pilihan Ganda Kontekstual (HOTS)",
      "Esai Studi Kasus (SOLO Taxonomy)"
    ]
  },
  "PJOK-02": {
    "topik": "Pemahaman dan Keterampilan Personal, Sosial, dan Emosional",
    "sub_materi_essensial": [
      "Evaluasi fair play dan refleksi pengaruh perilaku etis terhadap capaian aktivitas jasmani",
      "Evaluasi strategi gerak dan taktik (bertahan, menyerang, melindungi area) dalam situasi yang lebih menantang",
      "Evaluasi strategi pengambilan keputusan dalam kerja tim (kepemimpinan dan kolaborasi)",
      "Mengembangkan gaya kepemimpinan dan mengambil keputusan strategis dalam tim",
      "Mengevaluasi sikap fair play dan kolaborasi efektif dalam aktivitas kelompok",
      "Penerapan strategi pengambilan keputusan dalam kerja tim (kepemimpinan dan kolaborasi)",
      "Peragaan fair play dan evaluasi pengaruh perilaku etis terhadap capaian aktivitas jasmani",
      "Refleksi transfer strategi gerak dan taktik dalam berbagai situasi berbeda"
    ],
    "buku": {
      "Evaluasi fair play dan refleksi pengaruh perilaku etis terhadap capaian aktivitas jasmani": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab IV — Fair Play dan Perilaku Etis"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Evaluasi strategi gerak dan taktik (bertahan, menyerang, melindungi area) dalam situasi yang lebih menantang": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab II — Menyempurnakan Keterampilan Taktis"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Evaluasi strategi pengambilan keputusan dalam kerja tim (kepemimpinan dan kolaborasi)": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab II — Menyempurnakan Keterampilan Taktis (§A Menyempurnakan Pengambilan Keputusan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Mengembangkan gaya kepemimpinan dan mengambil keputusan strategis dalam tim": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Mengevaluasi Strategi Pengambilan Keputusan dalam Aktivitas Jasmani (§A–B)"
        ]
      },
      "Mengevaluasi sikap fair play dan kolaborasi efektif dalam aktivitas kelompok": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Mengevaluasi Strategi Pengambilan Keputusan dalam Aktivitas Jasmani (§C–D)"
        ]
      },
      "Penerapan strategi pengambilan keputusan dalam kerja tim (kepemimpinan dan kolaborasi)": {
        "X": [
          "Buku X Bab 5 — Perilaku Etis dalam Olahraga (§C Pengambilan Keputusan dalam Kerja Tim)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Peragaan fair play dan evaluasi pengaruh perilaku etis terhadap capaian aktivitas jasmani": {
        "X": [
          "Buku X Bab 5 — Perilaku Etis dalam Olahraga"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Refleksi transfer strategi gerak dan taktik dalam berbagai situasi berbeda": {
        "X": [
          "Buku X Bab 3 — Keterampilan Taktis"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid merefleksikan dan mengevaluasi transfer strategi gerak dan taktik, memperagakan fair play dan mengevaluasi pengaruh perilaku etis terhadap capaian aktivitas jasmani, serta menerapkan dan mengevaluasi strategi pengambilan keputusan dalam kerja tim yang mempertunjukkan keterampilan kepemimpinan dan kolaborasi.",
    "suggested_profil": [
      "Kolaborasi",
      "Komunikasi",
      "Penalaran Kritis",
      "Kewargaan"
    ],
    "suggested_asesmen_formatif": [
      "Jurnal Refleksi Mandiri",
      "Rubrik Observasi Kinerja Kelompok"
    ],
    "suggested_asesmen_sumatif": [
      "Esai Studi Kasus (SOLO Taxonomy)",
      "Pilihan Ganda Kontekstual (HOTS)"
    ]
  },
  "PJOK-03": {
    "topik": "Gaya Hidup Sehat dan Aktif secara Jasmani",
    "sub_materi_essensial": [
      "Evaluasi efektivitas strategi peningkatan kebugaran untuk kesehatan",
      "Merancang dan mengevaluasi strategi peningkatan kebugaran berdasarkan data",
      "Merancang strategi peningkatan aktivitas kebugaran untuk kesehatan",
      "Partisipasi aktivitas kebugaran dan evaluasi dampak keteraturannya pada kesehatan",
      "Partisipasi dalam aktivitas kebugaran dan evaluasi dampak keteraturannya pada kesehatan",
      "Partisipasi dalam aktivitas kebugaran dan investigasi dampak keteraturannya pada kesehatan"
    ],
    "buku": {
      "Evaluasi efektivitas strategi peningkatan kebugaran untuk kesehatan": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab V — Menjaga Kebugaran Jasmani Sehari-hari (§A–B)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Merancang dan mengevaluasi strategi peningkatan kebugaran berdasarkan data": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Kebugaran Jasmani untuk Hari Ini dan Nanti (§B–C)"
        ]
      },
      "Merancang strategi peningkatan aktivitas kebugaran untuk kesehatan": {
        "X": [
          "Buku X Bab 4 — Meningkatkan dan Menjaga Kebugaran Diri (§A–C)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Partisipasi aktivitas kebugaran dan evaluasi dampak keteraturannya pada kesehatan": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Kebugaran Jasmani untuk Hari Ini dan Nanti"
        ]
      },
      "Partisipasi dalam aktivitas kebugaran dan evaluasi dampak keteraturannya pada kesehatan": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab V — Menjaga Kebugaran Jasmani Sehari-hari"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Partisipasi dalam aktivitas kebugaran dan investigasi dampak keteraturannya pada kesehatan": {
        "X": [
          "Buku X Bab 4 — Meningkatkan dan Menjaga Kebugaran Diri (Bab 6 §D Gaya Hidup Sehat, Aktif, dan Berkelanjutan sebagai rujukan pendukung)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid berpartisipasi dalam aktivitas kebugaran, menginvestigasi dan mengevaluasi dampak partisipasi yang teratur terhadap kesehatan, serta merancang dan mengevaluasi strategi peningkatan aktivitas kebugaran untuk kesehatan.",
    "suggested_profil": [
      "Kemandirian",
      "Kesehatan",
      "Penalaran Kritis"
    ],
    "suggested_asesmen_formatif": [
      "Jurnal Refleksi Mandiri",
      "LKPD"
    ],
    "suggested_asesmen_sumatif": [
      "Pilihan Ganda Kontekstual (HOTS)",
      "Esai Studi Kasus (SOLO Taxonomy)"
    ]
  },
  "PJOK-04": {
    "topik": "Kesehatan dan Keselamatan",
    "sub_materi_essensial": [
      "Evaluasi pola makan sehat berdasarkan analisis kandungan gizi sesuai kebutuhan aktivitas jasmani",
      "Evaluasi risiko kesehatan akibat gaya hidup dan strategi pencegahan melalui aktivitas jasmani",
      "Mengadvokasi gaya hidup aktif dan sehat melalui berbagai media",
      "Mengadvokasi gaya hidup aktif dan sehat melalui media dan teknologi",
      "Mengadvokasi pola makan sehat dan bergizi seimbang kepada orang lain",
      "Mengadvokasi pola makan sehat dan bergizi seimbang sesuai kebutuhan aktivitas jasmani",
      "Praktik pertolongan pertama sesuai prosedur operasional standar (POS)",
      "Praktik tindakan penyelamatan hidup sesuai prosedur operasional standar (POS)"
    ],
    "buku": {
      "Evaluasi pola makan sehat berdasarkan analisis kandungan gizi sesuai kebutuhan aktivitas jasmani": {
        "X": [
          "Buku X Bab 6 — Kesehatan Pribadi dan Sosial (§C Makanan Sehat dan Bergizi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Evaluasi risiko kesehatan akibat gaya hidup dan strategi pencegahan melalui aktivitas jasmani": {
        "X": [
          "Buku X Bab 6 — Kesehatan Pribadi dan Sosial (§A Mengevaluasi Resiko Kesehatan)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Mengadvokasi gaya hidup aktif dan sehat melalui berbagai media": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 5 — Kesehatan dan Keselamatan dalam Aktivitas Jasmani (§A Sehat untuk Diri dan Orang Lain)"
        ]
      },
      "Mengadvokasi gaya hidup aktif dan sehat melalui media dan teknologi": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab VI — Mengadvokasi Gaya Hidup Aktif dan Sehat"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Mengadvokasi pola makan sehat dan bergizi seimbang kepada orang lain": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 5 — Kesehatan dan Keselamatan dalam Aktivitas Jasmani (§A; Proyek 2: Rencana Aktivitas Fisik dan Pola Makan Seimbang)"
        ]
      },
      "Mengadvokasi pola makan sehat dan bergizi seimbang sesuai kebutuhan aktivitas jasmani": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab VI — Mengadvokasi Gaya Hidup Aktif dan Sehat (Tujuan 3: merancang asupan makanan sehat dan bergizi seimbang)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Praktik pertolongan pertama sesuai prosedur operasional standar (POS)": {
        "X": [
          "Buku X Bab 6 — Kesehatan Pribadi dan Sosial (§B Prinsip dan Prosedur Pertolongan Pertama)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Praktik tindakan penyelamatan hidup sesuai prosedur operasional standar (POS)": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 5 — Kesehatan dan Keselamatan dalam Aktivitas Jasmani (§B–C)"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi risiko kesehatan akibat gaya hidup dan pola makan sehat berdasarkan analisis kandungan gizi, mengadvokasi gaya hidup aktif dan sehat melalui berbagai media, serta mempraktikkan pertolongan pertama dan tindakan penyelamatan hidup sesuai prosedur operasional standar (POS).",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kemandirian",
      "Kesehatan"
    ],
    "suggested_asesmen_formatif": [
      "LKPD",
      "Jurnal Refleksi Mandiri"
    ],
    "suggested_asesmen_sumatif": [
      "Pilihan Ganda Kontekstual (HOTS)",
      "Esai Studi Kasus (SOLO Taxonomy)"
    ]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

Buku yang dipakai:
- Kelas X — "Pendidikan Jasmani, Olahraga, dan Kesehatan untuk SMA/MA/SMK/MAK Kelas X" (Cetakan pertama 2024; ISBN 978-634-00-0094-8 (jil. 1 PDF); 240 hlm; 6 bab).
- Kelas XI — "Pendidikan Jasmani, Olahraga, dan Kesehatan untuk SMA/MA/SMK/MAK Kelas XI" (Cetakan pertama 2024; ISBN 978-634-00-0095-5 (jil. 2 PDF); 256 hlm; 6 bab).
- Kelas XII — "Pendidikan Jasmani, Olahraga, dan Kesehatan untuk SMA/MA/SMK/MAK Kelas XII (Edisi Revisi)" (Edisi Revisi 2025; ISBN 978-634-00-3301-4 (jil. 3 PDF); 280 hlm; 5 bab).

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| PJOK-01 Keterampilan Gerak | Penerapan keterampilan gerak spesifik dalam berbagai situasi menantang | X | Buku X Bab 1 — Menyempurnakan Keterampilan Gerak |
| PJOK-01 Keterampilan Gerak | Pengembangan strategi gerak untuk mendapatkan capaian gerak dalam kondisi menantang | X | Buku X Bab 3 — Keterampilan Taktis |
| PJOK-01 Keterampilan Gerak | Mendalami konsep gerak untuk optimalisasi performa gerak | X | Buku X Bab 2 — Mendalami Konsep Gerak |
| PJOK-01 Keterampilan Gerak | Pengoptimalan keterampilan gerak spesifik dalam situasi menantang | XI | Buku XI Bab I — Pengoptimalan Keterampilan Gerak |
| PJOK-01 Keterampilan Gerak | Evaluasi strategi gerak untuk optimalisasi kinerja dalam situasi menantang | XI | Buku XI Bab II — Menyempurnakan Keterampilan Taktis |
| PJOK-01 Keterampilan Gerak | Mengevaluasi dampak konsep gerak terhadap penguasaan gerak | XI | Buku XI Bab III — Mengevaluasi Dampak Konsep Gerak |
| PJOK-01 Keterampilan Gerak | Keterampilan gerak dalam situasi kompleks | XII | Buku XII Bab 1 — Keterampilan Gerak |
| PJOK-01 Keterampilan Gerak | Strategi gerak adaptif dalam aktivitas jasmani | XII | Buku XII Bab 2 — Strategi Gerak Adaptif dalam Aktivitas Jasmani |
| PJOK-02 Pemahaman dan Keterampilan Personal, Sosial, dan Emosional | Refleksi transfer strategi gerak dan taktik dalam berbagai situasi berbeda | X | Buku X Bab 3 — Keterampilan Taktis |
| PJOK-02 Pemahaman dan Keterampilan Personal, Sosial, dan Emosional | Peragaan fair play dan evaluasi pengaruh perilaku etis terhadap capaian aktivitas jasmani | X | Buku X Bab 5 — Perilaku Etis dalam Olahraga |
| PJOK-02 Pemahaman dan Keterampilan Personal, Sosial, dan Emosional | Penerapan strategi pengambilan keputusan dalam kerja tim (kepemimpinan dan kolaborasi) | X | Buku X Bab 5 — Perilaku Etis dalam Olahraga (§C) |
| PJOK-02 Pemahaman dan Keterampilan Personal, Sosial, dan Emosional | Evaluasi strategi gerak dan taktik (bertahan, menyerang, melindungi area) dalam situasi yang lebih menantang | XI | Buku XI Bab II — Menyempurnakan Keterampilan Taktis |
| PJOK-02 Pemahaman dan Keterampilan Personal, Sosial, dan Emosional | Evaluasi fair play dan refleksi pengaruh perilaku etis terhadap capaian aktivitas jasmani | XI | Buku XI Bab IV — Fair Play dan Perilaku Etis |
| PJOK-02 Pemahaman dan Keterampilan Personal, Sosial, dan Emosional | Evaluasi strategi pengambilan keputusan dalam kerja tim (kepemimpinan dan kolaborasi) | XI | Buku XI Bab II — Menyempurnakan Keterampilan Taktis (§A) |
| PJOK-02 Pemahaman dan Keterampilan Personal, Sosial, dan Emosional | Mengembangkan gaya kepemimpinan dan mengambil keputusan strategis dalam tim | XII | Buku XII Bab 3 — Mengevaluasi Strategi Pengambilan Keputusan dalam Aktivitas Jasmani (§A–B) |
| PJOK-02 Pemahaman dan Keterampilan Personal, Sosial, dan Emosional | Mengevaluasi sikap fair play dan kolaborasi efektif dalam aktivitas kelompok | XII | Buku XII Bab 3 — Mengevaluasi Strategi Pengambilan Keputusan dalam Aktivitas Jasmani (§C–D) |
| PJOK-03 Gaya Hidup Sehat dan Aktif secara Jasmani | Partisipasi dalam aktivitas kebugaran dan investigasi dampak keteraturannya pada kesehatan | X | Buku X Bab 4 — Meningkatkan dan Menjaga Kebugaran Diri (Bab 6 §D sebagai rujukan pendukung) |
| PJOK-03 Gaya Hidup Sehat dan Aktif secara Jasmani | Merancang strategi peningkatan aktivitas kebugaran untuk kesehatan | X | Buku X Bab 4 — Meningkatkan dan Menjaga Kebugaran Diri (§A–C) |
| PJOK-03 Gaya Hidup Sehat dan Aktif secara Jasmani | Partisipasi dalam aktivitas kebugaran dan evaluasi dampak keteraturannya pada kesehatan | XI | Buku XI Bab V — Menjaga Kebugaran Jasmani Sehari-hari |
| PJOK-03 Gaya Hidup Sehat dan Aktif secara Jasmani | Evaluasi efektivitas strategi peningkatan kebugaran untuk kesehatan | XI | Buku XI Bab V — Menjaga Kebugaran Jasmani Sehari-hari (§A–B) |
| PJOK-03 Gaya Hidup Sehat dan Aktif secara Jasmani | Partisipasi aktivitas kebugaran dan evaluasi dampak keteraturannya pada kesehatan | XII | Buku XII Bab 4 — Kebugaran Jasmani untuk Hari Ini dan Nanti |
| PJOK-03 Gaya Hidup Sehat dan Aktif secara Jasmani | Merancang dan mengevaluasi strategi peningkatan kebugaran berdasarkan data | XII | Buku XII Bab 4 — Kebugaran Jasmani untuk Hari Ini dan Nanti (§B–C) |
| PJOK-04 Kesehatan dan Keselamatan | Evaluasi risiko kesehatan akibat gaya hidup dan strategi pencegahan melalui aktivitas jasmani | X | Buku X Bab 6 — Kesehatan Pribadi dan Sosial (§A) |
| PJOK-04 Kesehatan dan Keselamatan | Evaluasi pola makan sehat berdasarkan analisis kandungan gizi sesuai kebutuhan aktivitas jasmani | X | Buku X Bab 6 — Kesehatan Pribadi dan Sosial (§C) |
| PJOK-04 Kesehatan dan Keselamatan | Praktik pertolongan pertama sesuai prosedur operasional standar (POS) | X | Buku X Bab 6 — Kesehatan Pribadi dan Sosial (§B) |
| PJOK-04 Kesehatan dan Keselamatan | Mengadvokasi gaya hidup aktif dan sehat melalui media dan teknologi | XI | Buku XI Bab VI — Mengadvokasi Gaya Hidup Aktif dan Sehat |
| PJOK-04 Kesehatan dan Keselamatan | Mengadvokasi pola makan sehat dan bergizi seimbang sesuai kebutuhan aktivitas jasmani | XI | Buku XI Bab VI — Mengadvokasi Gaya Hidup Aktif dan Sehat (Tujuan 3) |
| PJOK-04 Kesehatan dan Keselamatan | Mengadvokasi gaya hidup aktif dan sehat melalui berbagai media | XII | Buku XII Bab 5 — Kesehatan dan Keselamatan dalam Aktivitas Jasmani (§A) |
| PJOK-04 Kesehatan dan Keselamatan | Mengadvokasi pola makan sehat dan bergizi seimbang kepada orang lain | XII | Buku XII Bab 5 — Kesehatan dan Keselamatan dalam Aktivitas Jasmani (§A; Proyek 2) |
| PJOK-04 Kesehatan dan Keselamatan | Praktik tindakan penyelamatan hidup sesuai prosedur operasional standar (POS) | XII | Buku XII Bab 5 — Kesehatan dan Keselamatan dalam Aktivitas Jasmani (§B–C) |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas).
- **Cabang olahraga adalah tema, bukan Bab:** tidak ada Bab yang didedikasikan untuk satu cabang olahraga; Bab 1 X, Bab I XI, dan Bab 1 XII membahas keterampilan gerak dengan berbagai cabang sebagai contoh (bola voli, sepak bola, bola basket, bulu tangkis, pencak silat, atletik, senam, lompat jauh). Tiap RPM Keterampilan Gerak memakai SATU konteks cabang/aktivitas yang dipilih guru (default bola voli) — jangan mencampur beberapa cabang dalam satu RPM, dan jangan mengarang Bab untuk satu cabang.
- **Aktivitas air bersifat kondisional:** renang hanya muncul sebagai contoh konteks di dalam bab (Buku X Bab 1: renang gaya bebas; Buku X Bab 6: kolam renang sebagai latar skenario kedaruratan; Buku XI Bab I: jurnal latihan berenang; Buku XII Bab 1: renang gaya bebas sebagai contoh umpan balik); tidak ada bab khusus aktivitas air di ketiga buku. Bila guru memilih renang sebagai konteks, RPM hanya dibuat bila sekolah punya akses kolam yang aman — bila tidak, pilih konteks lain.
- **Bab yang dipakai bersama (Bab II Buku XI):** PJOK-01 "Evaluasi strategi gerak untuk optimalisasi kinerja dalam situasi menantang" dan PJOK-02 "Evaluasi strategi gerak dan taktik (bertahan, menyerang, melindungi area)" serta "Evaluasi strategi pengambilan keputusan dalam kerja tim" ketiganya merujuk Bab II Buku XI — PJOK-01 dari sisi eksekusi dan optimalisasi kinerja gerak, PJOK-02 dari sisi keputusan taktis menyerang/bertahan dan kerja tim. Bila ATP sekolah menggabungkannya, guru dapat memilih salah satu sebagai sub-materi utama dan memakai yang lain sebagai pendalaman.
- **Bab yang dipakai bersama (Bab 3 Buku X):** PJOK-01 "Pengembangan strategi gerak untuk mendapatkan capaian gerak dalam kondisi menantang" dan PJOK-02 "Refleksi transfer strategi gerak dan taktik dalam berbagai situasi berbeda" sama-sama merujuk Bab 3 Buku X — PJOK-01 dari sisi pengembangan strategi, PJOK-02 dari sisi refleksi transfernya.
- **Sub-materi advokasi pola makan Kelas XI:** Buku XI Bab VI memuat tujuan merancang asupan makanan sehat dan bergizi seimbang, tetapi isi babnya berfokus pada kampanye gaya hidup aktif; TP advokasi pola makan diajarkan dari CP/Panduan dengan Bab VI sebagai rujukan kampanye, bukan sebagai bab gizi yang berdiri sendiri.
- **Nama sub-materi mengikuti Panduan, nama bab mengikuti buku:** "Menyempurnakan Keterampilan Taktis" (Bab II XI); "Keterampilan Gerak dalam Situasi Kompleks" adalah §A Bab 1 XII; "Sehat untuk Diri dan Orang Lain" adalah §A Bab 5 XII.

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu dan kesadaran akan tubuh sendiri (body awareness). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan, atau penyusunan hipotesis gerak.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi latihan.<br>- Kegiatan pemanasan sadar tubuh, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep gerak dan kesehatan dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Praktik gerak di lapangan, permainan yang dimodifikasi, atau investigasi kebugaran diri.<br>- Menjawab tantangan riil (misal: berperan sebagai pelatih kebugaran, perancang kampanye hidup sehat, atau penolong pertama di sekolah).<br>- Merancang program latihan, menu sehat, atau kampanye advokasi yang dipakai di kehidupan nyata. |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Permainan kecil, pertandingan antarkelompok, atau liga kelas.<br>- Pembuatan produk kreatif berkelompok (poster kampanye, video tutorial gerak, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi pelacak kebugaran. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas PJOK |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena gerak atau kasus kesehatan.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan gerak dan kesehatan dari berbagai sumber.<br>4. Murid mengorganisasikan pengetahuan dasar secara mandiri. | - *"Amati video passing bola voli ini. Apa yang kalian rasakan? Mengapa bola itu bisa sampai tepat ke pengumpan?"*<br>- *"Mari kita identifikasi variabel-variabel apa saja yang memengaruhi keberhasilan sebuah servis."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep gerak dan kesehatan ke dalam situasi gerak baru atau nyata.<br>2. Melakukan praktik gerak dan penyelidikan kebugaran diri.<br>3. Berpikir kritis mengolah data latihan (tabel/grafik denyut jantung) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan data denyut jantung kalian untuk menentukan zona latihan yang tepat bagi tubuh kalian!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 aksi praktis hidup aktif di sekolah kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan strategi gerak, program latihan, atau kampanye yang dibuat.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen pada poster kampanye kalian!"*<br>- *"Tuliskan komitmen aktivitas fisik harian kalian di selembar kartu, lalu tempelkan di Papan Komitmen Kelas!"* |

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
│    Penyelidikan / Praktik Gerak / Olah Data  │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Praktik gerak dan permainan
         - Uji strategi secara kolaboratif
         - Menemukan pola gerak (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi strategi, program latihan, atau kampanye
         - Penilaian diri & Metakognisi
         - Menanamkan nilai etika, fair play & komitmen moral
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
   c. Kontekstualisasi/Keterampilan Proses: Cara murid mencapai kompetensi tersebut (misalnya melalui praktik gerak, permainan yang dimodifikasi, penyelidikan kebugaran diri, analisis data latihan, atau pembuatan kampanye kesehatan).
3. TP harus selaras dengan gradasi taksonomi Pembalaman Belajar:
   - TP 1: Berorientasi pada tahap "Memahami" (C2-C4) melalui investigasi dasar.
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui pemecahan masalah gerak nyata atau kreasi aksi sosial, dengan TP terakhir menekankan refleksi dan aksi nyata.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: PJOK
- Kelas: {Kelas} (ditentukan oleh sub-materi yang dipilih — lihat §1.6; bukan pilihan bebas)
- Jumlah Sesi/Pertemuan: {Jumlah_Pertemuan}
- Alokasi Waktu per Sesi: {JP_per_Sesi} (1 JP = 45 menit)
- Topik Utama: {Topik}
- Sub-Materi Esensial: {Sub_Materi}
- Konteks Cabang Olahraga: {Konteks} (khusus PJOK-01 — satu konteks per RPM; default bola voli; aktivitas air hanya bila sekolah punya akses kolam yang aman)
- Rujukan Buku: {Rujukan_Buku} (Bab kelas terpilih dari §1.6; bila tidak ada bab khusus, tulis "[Kelas X — tidak ada bab khusus]", "[Kelas XI — tidak ada bab khusus]", atau "[Kelas XII — tidak ada bab khusus]" sesuai kelasnya — JANGAN mengarang Bab yang tidak ada)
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
- Penerapan prinsip dan pengalaman belajar mendalam harus dimasukkan secara logis, ilmiah, dan kontekstual mengikuti panduan logika pemetaan di Bagian 3.
- Skenario praktik PJOK WAJIB memuat pemanasan (di Kegiatan Pendahuluan), pendinginan (di Kegiatan Penutup), dan langkah keselamatan (cek kondisi lapangan, alas kaki yang tepat, hidrasi, dan aturan berhenti bila ada murid yang cedera atau kelelahan). Jangan menuntut alat/fasilitas yang tidak dimiliki sekolah umum; aktivitas air hanya bila sekolah punya akses kolam yang aman.

### 3. LAMPIRAN INSTRUMEN EVALUASI / ASESMEN UTUH
Hasilkan lampiran instrumen asesmen lengkap (tanpa template kosong atau instruksi "guru membuat soal sendiri"). Sediakan instrumen nyata sesuai pilihan checklist user:
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD praktik/observasi gerak atau kebugaran lengkap dengan identitas kelompok, petunjuk kegiatan, alur pengumpulan data, tabel pengamatan gerak atau kebugaran, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan teknik gerak, sportivitas).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk murid mencakup akurasi isi kesehatan/gerak, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis data latihan, situasi permainan, atau studi kasus kesehatan, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
5.  **Jika "Esai Studi Kasus Real-World (SOLO Taxonomy)" dicentang**: Buatkan minimal 2 soal studi kasus esai berbasis masalah olahraga atau kesehatan di kehidupan nyata, lengkap dengan Rubrik Penilaian Gradasi Kompetensi berskala 0-4 menggunakan indikator SOLO Taxonomy (Prestructural, Unistructural, Multistructural, Relational, Extended Abstract) sesuai panduan Modul 3.2.
6.  **Jika "Jurnal Refleksi Mandiri" dicentang**: Sediakan lembar penilaian diri metakognitif (self-assessment) berbasis pertanyaan panduan reflektif (misalnya "sekarang saya paham bahwa...", "tantangan terbesar saya adalah...", "komitmen nyata saya untuk aktif bergerak adalah...").

Aturan layout yang mengikat (lihat `references/layout-standard.md`): ukuran kertas F4 (210 × 330 mm); gunakan kata "Murid"; tiap kelompok daftar memakai numId Word baru sendiri dengan restart dari 1; dan patuhi aturan kata terlarang di SKILL.md bagian Pola asesmen terintegrasi.

Seluruh dokumen harus ditulis menggunakan bahasa Indonesia yang baik, baku, profesional, dan menginspirasi bagi guru pembaca.
```

---

## 6. CONTOH IMPLEMENTASI INTEGRASI CODEBASE (FRONTEND REACT & BACKEND API)

### A. Contoh Logika Dropdown Dinamis (React.js):
```javascript
import React, { useState } from 'react';
import databasePjok from './pjok_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databasePjok[topikKey]) {
      setProfilCentang(databasePjok[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databasePjok).map((key) => (
          <option key={key} value={key}>{databasePjok[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databasePjok[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databasePjok[selectedTopik].cp_target : ''} rows="3" />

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
    sekolah, topik, sub_materi, konteks, cp_target, tp_list,
    model_pembelajaran, profil_lulusan, asesmen_formatif, asesmen_sumatif,
    jumlah_pertemuan, jp_per_sesi, kelas
  } = req.body;

  const systemInstruction = `
    Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat. Buatkan berkas RP PM utuh sesuai standar layout RPM.
    Logika wajib dalam menentukan Prinsip Pembelajaran (Modul 3.1) dan Pengalaman Belajar (Modul 3.2):
    - Tahap Pendahuluan / Orientasi wajib memicu Pengalaman "MEMAHAMI" dan Prinsip "BERKESADARAN".
    - Tahap Penyelidikan / Praktik Gerak / Kerja Kelompok wajib memicu Pengalaman "MENGAPLIKASI" dan Prinsip "BERMAKNA" serta "MENGGEMBIRAKAN" melalui aktivitas interaktif.
    - Tahap Penutup / Evaluasi / Refleksi Diri wajib memicu Pengalaman "MEREFLEKSI" dan Prinsip "BERKESADARAN" melalui evaluasi diri, metakognisi, dan komitmen moral pribadi murid.
    - Skenario praktik WAJIB memuat pemanasan, pendinginan, dan langkah keselamatan (cek lapangan, alas kaki, hidrasi).
  `;

  const userPrompt = `
    Buatkan modul RP PM lengkap dengan data parameter berikut:
    Satuan Pendidikan: ${sekolah}
    Mata Pelajaran: PJOK SMA
    Kelas: ${kelas} (ditentukan sub-materi terpilih — lihat §1.6)
    Topik Utama: ${topik}
    Sub-materi: ${sub_materi}
    Konteks Cabang Olahraga: ${konteks}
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
