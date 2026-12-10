# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — BAHASA INDONESIA SMA FASE E/F
## Panduan Konfigurasi Sistem, Database Fase E/F Bahasa Indonesia, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran Bahasa Indonesia 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum Bahasa Indonesia Fase E/F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP Bahasa Indonesia Fase E dan F dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025 (Lampiran II, Bagian III.1); materi BIN-01 s.d. BIN-15 mengikuti **Pemetaan Materi Esensial Panduan Mata Pelajaran Bahasa Indonesia Fase A-F dan Fase F Tingkat Lanjut 2025 (Revisi 3, 162 hlm)** — untuk Fase E: Teks Laporan Hasil Observasi Kompleks dan Teks Anekdot; untuk Fase F: Teks Berita dan Puisi — serta contoh Alur Tujuan Pembelajaran (ATP) Fase E (hlm. 94–95) dan Fase F (hlm. 96–98) di panduan yang sama; referensi bab dari Buku Siswa Kelas X (Edisi Revisi 2023, ISBN 978-623-118-376-7 (jil. 1 PDF), 320 hlm, 6 bab) dan Kelas XII (Edisi Revisi 2025, ISBN 978-634-00-3113-3, 296 hlm, 5 bab) — **isi kedua buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi**. **Kelas XI TIDAK PUNYA Buku Siswa** — tidak ada di katalog SIBI (dicek ulang 10 Des 2026 di seluruh 1.669 entri katalog); materi BIN-07 s.d. BIN-10 diajarkan dari CP/Panduan (lihat §1.6). **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"Bahasa Indonesia"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. Bahasa Indonesia Fase E untuk Kelas X, Fase F untuk Kelas XI dan XII.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 15 Materi Pokok Fase E/F Bahasa Indonesia (lihat Database di Bagian 2).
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

## 2. DATABASE UTUH FASE E/F BAHASA INDONESIA & INTEGRASI CP
*(Sumber Grounding: Panduan Mata Pelajaran Bahasa Indonesia 2025 & Analisis CP — CP dikutip verbatim dari SK 046)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Teks Laporan Hasil Observasi",
    "sub_materi_essensial": [
      "Membandingkan Informasi dalam Teks Laporan Hasil Observasi",
      "Makna Kata dan Informasi Faktual dalam Teks Laporan Hasil Observasi",
      "Kaidah Kebahasaan Teks Laporan Hasil Observasi",
      "Menulis dan Mempresentasikan Teks Laporan Hasil Observasi"
    ],
    "buku": {
      "Membandingkan Informasi dalam Teks Laporan Hasil Observasi": {
        "X": [
          "Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Makna Kata dan Informasi Faktual dalam Teks Laporan Hasil Observasi": {
        "X": [
          "Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Kaidah Kebahasaan Teks Laporan Hasil Observasi": {
        "X": [
          "Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menulis dan Mempresentasikan Teks Laporan Hasil Observasi": {
        "X": [
          "Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi gagasan, pandangan, arahan, dan/atau pesan dari teks laporan hasil observasi berbentuk teks aural dan teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat; menulis gagasan, pandangan, arahan, pesan, dan/atau imajinasi dalam teks laporan hasil observasi secara logis, kritis, dan kreatif; serta mempresentasikan hasil observasi secara sistematis, kritis, dan/atau kreatif.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kreativitas",
      "Komunikasi"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Teks Laporan Hasil Observasi",
      "Observasi Presentasi Laporan Hasil Observasi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Teks Laporan Hasil Observasi",
      "Rubrik Produk Teks Laporan Hasil Observasi dan Presentasi"
    ]
  },
  "Materi 2": {
    "topik": "Teks Anekdot dan Teks Eksposisi",
    "sub_materi_essensial": [
      "Menyimak dan Mengevaluasi Teks Anekdot",
      "Kritik Sosial dan Kaidah Bahasa dalam Teks Anekdot",
      "Menulis Teks Eksposisi Hasil Penelitian Sederhana",
      "Mengubah Teks Anekdot menjadi Komik dan Menampilkan Lawakan Tunggal"
    ],
    "buku": {
      "Menyimak dan Mengevaluasi Teks Anekdot": {
        "X": [
          "Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Kritik Sosial dan Kaidah Bahasa dalam Teks Anekdot": {
        "X": [
          "Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menulis Teks Eksposisi Hasil Penelitian Sederhana": {
        "X": [
          "Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Mengubah Teks Anekdot menjadi Komik dan Menampilkan Lawakan Tunggal": {
        "X": [
          "Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi gagasan, pandangan, arahan, dan/atau pesan dari teks anekdot dan teks eksposisi berbentuk teks aural dan teks visual dan/atau audiovisual; menulis gagasan, pandangan, dan/atau pesan dalam teks eksposisi hasil penelitian sederhana secara logis, kritis, dan kreatif; serta mempresentasikan kritik sosial secara kreatif melalui monolog, dialog, dan/atau gelar wicara.",
    "suggested_profil": [
      "Kreativitas",
      "Komunikasi",
      "Penalaran Kritis"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Teks Anekdot",
      "Observasi Penampilan Lawakan Tunggal"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Teks Anekdot dan Eksposisi",
      "Rubrik Produk Teks Eksposisi dan Komik Potongan"
    ]
  },
  "Materi 3": {
    "topik": "Hikayat dan Cerpen",
    "sub_materi_essensial": [
      "Mengidentifikasi Ide dan Makna Kata dalam Teks Hikayat",
      "Karakterisasi, Plot, dan Nilai dalam Hikayat dan Cerpen",
      "Menulis Cerpen Berdasarkan Nilai dalam Hikayat",
      "Mempresentasikan Cerpen dengan Media yang Tepat"
    ],
    "buku": {
      "Mengidentifikasi Ide dan Makna Kata dalam Teks Hikayat": {
        "X": [
          "Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Karakterisasi, Plot, dan Nilai dalam Hikayat dan Cerpen": {
        "X": [
          "Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menulis Cerpen Berdasarkan Nilai dalam Hikayat": {
        "X": [
          "Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Mempresentasikan Cerpen dengan Media yang Tepat": {
        "X": [
          "Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi unsur intrinsik dan ekstrinsik teks sastra (hikayat dan cerpen) berbentuk teks aural dan teks visual dan/atau audiovisual; menulis gagasan, pandangan, dan/atau imajinasi dalam bentuk cerpen secara logis, kritis, dan kreatif; serta mempresentasikan cerita pendek secara kreatif.",
    "suggested_profil": [
      "Kreativitas",
      "Penalaran Kritis",
      "Komunikasi",
      "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Hikayat dan Cerpen",
      "Observasi Diskusi Nilai Cerita"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Hikayat dan Cerpen",
      "Rubrik Produk Cerpen dan Presentasi"
    ]
  },
  "Materi 4": {
    "topik": "Teks Negosiasi",
    "sub_materi_essensial": [
      "Menyimak Kritis Teks Negosiasi",
      "Menilai Informasi dan Membandingkan Isi Teks Negosiasi",
      "Unsur Kebahasaan Teks Negosiasi",
      "Menulis dan Mempresentasikan Teks Negosiasi"
    ],
    "buku": {
      "Menyimak Kritis Teks Negosiasi": {
        "X": [
          "Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menilai Informasi dan Membandingkan Isi Teks Negosiasi": {
        "X": [
          "Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Unsur Kebahasaan Teks Negosiasi": {
        "X": [
          "Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menulis dan Mempresentasikan Teks Negosiasi": {
        "X": [
          "Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi gagasan, pandangan, arahan, dan/atau pesan dari teks negosiasi berbentuk teks aural dan teks visual dan/atau audiovisual; menulis gagasan, pandangan, dan/atau pesan dalam teks negosiasi secara logis, kritis, dan kreatif; serta mempresentasikan teks negosiasi secara sistematis, kritis, dan/atau kreatif.",
    "suggested_profil": [
      "Komunikasi",
      "Kolaborasi",
      "Penalaran Kritis"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Teks Negosiasi",
      "Observasi Simulasi Negosiasi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Teks Negosiasi",
      "Rubrik Produk Teks Negosiasi dan Presentasi"
    ]
  },
  "Materi 5": {
    "topik": "Teks Biografi",
    "sub_materi_essensial": [
      "Menafsirkan Ide Pokok dan Ide Penjelas dalam Teks Biografi",
      "Menginterpretasi Isi Teks Rekon dan Biografi",
      "Tanda Baca, Kata Serapan, dan Unsur Kebahasaan Teks Biografi",
      "Menulis dan Mempresentasikan Teks Biografi"
    ],
    "buku": {
      "Menafsirkan Ide Pokok dan Ide Penjelas dalam Teks Biografi": {
        "X": [
          "Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menginterpretasi Isi Teks Rekon dan Biografi": {
        "X": [
          "Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Tanda Baca, Kata Serapan, dan Unsur Kebahasaan Teks Biografi": {
        "X": [
          "Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menulis dan Mempresentasikan Teks Biografi": {
        "X": [
          "Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi gagasan, pandangan, arahan, dan/atau pesan dari teks biografi dan teks rekon berbentuk teks aural dan teks visual dan/atau audiovisual; menulis gagasan, pandangan, dan/atau imajinasi dalam teks biografi secara logis, kritis, dan kreatif; serta mempresentasikan teks biografi secara sistematis, kritis, dan/atau kreatif.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Komunikasi",
      "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Teks Biografi",
      "Observasi Presentasi Biografi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Teks Biografi dan Rekon",
      "Rubrik Produk Teks Biografi dan Presentasi"
    ]
  },
  "Materi 6": {
    "topik": "Puisi, Teks Diskusi, dan Resensi",
    "sub_materi_essensial": [
      "Mengidentifikasi Diksi dalam Teks Puisi",
      "Pendapat Pro/Kontra dalam Teks Diskusi dan Efektivitas Puisi",
      "Tema dan Suasana dalam Teks Puisi",
      "Menulis Resensi dan Menyajikan Puisi"
    ],
    "buku": {
      "Mengidentifikasi Diksi dalam Teks Puisi": {
        "X": [
          "Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Pendapat Pro/Kontra dalam Teks Diskusi dan Efektivitas Puisi": {
        "X": [
          "Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Tema dan Suasana dalam Teks Puisi": {
        "X": [
          "Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menulis Resensi dan Menyajikan Puisi": {
        "X": [
          "Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi unsur intrinsik dan ekstrinsik teks sastra (puisi) dan teks diskusi berbentuk teks aural dan teks visual dan/atau audiovisual; menulis gagasan, pandangan, dan/atau imajinasi dalam bentuk puisi dan resensi secara logis, kritis, dan kreatif; serta menyajikan puisi secara kreatif dan menarik.",
    "suggested_profil": [
      "Kreativitas",
      "Penalaran Kritis",
      "Komunikasi"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Puisi dan Teks Diskusi",
      "Observasi Pembacaan Puisi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Puisi, Diskusi, dan Resensi",
      "Rubrik Produk Resensi dan Musikalisasi Puisi"
    ]
  },
  "Materi 7": {
    "topik": "Teks Berita",
    "sub_materi_essensial": [
      "Mengevaluasi Isi dan Pesan Teks Berita Media Sosial",
      "Struktur dan Ciri Kebahasaan Teks Berita",
      "Menulis Teks Berita",
      "Memublikasikan Teks Berita di Media Sosial"
    ],
    "buku": {
      "Mengevaluasi Isi dan Pesan Teks Berita Media Sosial": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Struktur dan Ciri Kebahasaan Teks Berita": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menulis Teks Berita": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Memublikasikan Teks Berita di Media Sosial": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari teks berita berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan dari teks berita; serta menulis gagasan, pandangan, imajinasi, dan/atau pengetahuan metakognisi dalam teks berita secara logis, kritis, dan kreatif dan memublikasikannya di media cetak, elektronik, dan/atau digital.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Komunikasi",
      "Kewargaan",
      "Kreativitas"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Teks Berita",
      "Observasi Diskusi Kredibilitas Berita"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Teks Berita dan Hoaks",
      "Rubrik Produk Teks Berita dan Publikasi Media Sosial"
    ]
  },
  "Materi 8": {
    "topik": "Puisi",
    "sub_materi_essensial": [
      "Menganalisis Struktur dan Gaya Bahasa Puisi",
      "Menginterpretasi Makna dan Pesan Puisi",
      "Menulis dan Memublikasikan Puisi Reflektif"
    ],
    "buku": {
      "Menganalisis Struktur dan Gaya Bahasa Puisi": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menginterpretasi Makna dan Pesan Puisi": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menulis dan Memublikasikan Puisi Reflektif": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid mengapresiasi teks sastra (puisi) berbentuk teks aural dan teks visual dan/atau audiovisual; merefleksi gagasan dan pandangan berdasarkan kaidah logika berpikir; serta menulis gagasan, pandangan, imajinasi, dan/atau pengetahuan metakognisi dalam bentuk puisi secara logis, kritis, dan kreatif dan menyajikan karya sastra secara kreatif dan menarik.",
    "suggested_profil": [
      "Kreativitas",
      "Penalaran Kritis",
      "Komunikasi"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Puisi",
      "Observasi Diskusi Apresiasi Puisi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Apresiasi Puisi",
      "Rubrik Produk Puisi Reflektif dan Publikasi"
    ]
  },
  "Materi 9": {
    "topik": "Teks Argumentasi, Opini, dan Ulasan Kritis",
    "sub_materi_essensial": [
      "Mengevaluasi Gagasan dalam Teks Argumentasi",
      "Struktur dan Ciri Kebahasaan Teks Argumentasi",
      "Menulis Teks Argumentasi dan Opini",
      "Menulis Ulasan Kritis"
    ],
    "buku": {
      "Mengevaluasi Gagasan dalam Teks Argumentasi": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Struktur dan Ciri Kebahasaan Teks Argumentasi": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menulis Teks Argumentasi dan Opini": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menulis Ulasan Kritis": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari berbagai tipe teks berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan; mempertahankan hasil penelitian dengan argumentasi; serta menulis gagasan, pandangan, imajinasi, dan/atau pengetahuan metakognisi dalam teks argumentasi secara logis, kritis, dan kreatif.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Komunikasi",
      "Kewargaan"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Teks Argumentasi",
      "Observasi Debat dan Diskusi Argumentatif"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Teks Argumentasi dan Opini",
      "Rubrik Produk Teks Argumentasi dan Ulasan Kritis"
    ]
  },
  "Materi 10": {
    "topik": "Teks Naratif",
    "sub_materi_essensial": [
      "Mengevaluasi Gagasan dalam Teks Naratif",
      "Struktur dan Ciri Kebahasaan Teks Naratif",
      "Menulis dan Mempresentasikan Teks Naratif Reflektif"
    ],
    "buku": {
      "Mengevaluasi Gagasan dalam Teks Naratif": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Struktur dan Ciri Kebahasaan Teks Naratif": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menulis dan Mempresentasikan Teks Naratif Reflektif": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi gagasan, perasaan, pandangan, arahan, dan/atau pesan dari teks naratif berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan; serta menulis gagasan, pandangan, dan/atau imajinasi dalam teks naratif secara logis, kritis, dan kreatif.",
    "suggested_profil": [
      "Kreativitas",
      "Penalaran Kritis",
      "Komunikasi"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Teks Naratif",
      "Observasi Diskusi Cerita"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Teks Naratif",
      "Rubrik Produk Teks Naratif Reflektif dan Presentasi"
    ]
  },
  "Materi 11": {
    "topik": "Surat Resmi",
    "sub_materi_essensial": [
      "Mengevaluasi Isi Rekaman Surat Resmi yang Disimak",
      "Mengevaluasi Pesan Tersurat dan Tersirat dari Surat Resmi",
      "Struktur dan Penggunaan Bahasa pada Surat Resmi",
      "Menulis, Membalas, dan Memublikasikan Surat Resmi"
    ],
    "buku": {
      "Mengevaluasi Isi Rekaman Surat Resmi yang Disimak": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi)"
        ]
      },
      "Mengevaluasi Pesan Tersurat dan Tersirat dari Surat Resmi": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi)"
        ]
      },
      "Struktur dan Penggunaan Bahasa pada Surat Resmi": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi)"
        ]
      },
      "Menulis, Membalas, dan Memublikasikan Surat Resmi": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi)"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari surat resmi berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; menulis gagasan, pandangan, dan/atau pesan dalam surat resmi secara logis, kritis, dan kreatif; serta mempresentasikan dan membalas surat resmi melalui media yang tepat.",
    "suggested_profil": [
      "Komunikasi",
      "Penalaran Kritis",
      "Kewargaan"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Surat Resmi",
      "Observasi Presentasi Telaah Surat"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Surat Resmi",
      "Rubrik Produk Surat Resmi dan Balasan Elektronik"
    ]
  },
  "Materi 12": {
    "topik": "Teks Prosedur Kompleks",
    "sub_materi_essensial": [
      "Mengungkapkan Kembali Informasi dari Teks Prosedur Kompleks",
      "Memahami dan Melakukan Instruksi pada Teks Prosedur Kompleks",
      "Merefleksi Gagasan dan Pandangan dari Teks Prosedur",
      "Mendemonstrasikan dan Memproduksi Video Tutorial"
    ],
    "buku": {
      "Mengungkapkan Kembali Informasi dari Teks Prosedur Kompleks": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks)"
        ]
      },
      "Memahami dan Melakukan Instruksi pada Teks Prosedur Kompleks": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks)"
        ]
      },
      "Merefleksi Gagasan dan Pandangan dari Teks Prosedur": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks)"
        ]
      },
      "Mendemonstrasikan dan Memproduksi Video Tutorial": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks)"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari teks prosedur kompleks berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan; serta menulis gagasan, pandangan, dan/atau pesan dalam teks prosedur kompleks secara logis, kritis, dan kreatif.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kreativitas",
      "Komunikasi",
      "Kemandirian"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Teks Prosedur Kompleks",
      "Observasi Praktik Mengikuti Prosedur"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Teks Prosedur Kompleks",
      "Rubrik Produk Video Tutorial dan Demonstrasi"
    ]
  },
  "Materi 13": {
    "topik": "Novel",
    "sub_materi_essensial": [
      "Memahami Cara Pandang Pengarang dalam Novel",
      "Perwatakan Tokoh dan Pengembangan Alur dalam Novel",
      "Mendiskusikan Pesan dalam Novel",
      "Menulis dan Menyajikan Novel"
    ],
    "buku": {
      "Memahami Cara Pandang Pengarang dalam Novel": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel)"
        ]
      },
      "Perwatakan Tokoh dan Pengembangan Alur dalam Novel": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel)"
        ]
      },
      "Mendiskusikan Pesan dalam Novel": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel)"
        ]
      },
      "Menulis dan Menyajikan Novel": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel)"
        ]
      }
    },
    "cp_target": "Murid mengapresiasi teks sastra (novel) berbentuk teks aural dan teks visual dan/atau audiovisual; mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari novel untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; serta menyajikan karya sastra secara kreatif dan menarik dan menulis gagasan, pandangan, dan/atau imajinasi dalam novel secara logis, kritis, dan kreatif.",
    "suggested_profil": [
      "Kreativitas",
      "Penalaran Kritis",
      "Komunikasi",
      "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Novel",
      "Observasi Diskusi Pesan Novel"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Apresiasi Novel",
      "Rubrik Produk Kerangka Novel dan Publikasi Buku"
    ]
  },
  "Materi 14": {
    "topik": "Teks Eksplanasi Kompleks",
    "sub_materi_essensial": [
      "Memahami Informasi Teks Eksplanasi Kompleks secara Implisit",
      "Mengevaluasi Gagasan dalam Teks Eksplanasi Kompleks",
      "Struktur, Gaya Bahasa, dan Akurasi Data Teks Eksplanasi Kompleks",
      "Mempresentasikan dan Menulis Teks Eksplanasi Kompleks"
    ],
    "buku": {
      "Memahami Informasi Teks Eksplanasi Kompleks secara Implisit": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks)"
        ]
      },
      "Mengevaluasi Gagasan dalam Teks Eksplanasi Kompleks": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks)"
        ]
      },
      "Struktur, Gaya Bahasa, dan Akurasi Data Teks Eksplanasi Kompleks": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks)"
        ]
      },
      "Mempresentasikan dan Menulis Teks Eksplanasi Kompleks": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks)"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari teks eksplanasi kompleks berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan; serta menulis gagasan, pandangan, dan/atau pengetahuan metakognisi dalam teks eksplanasi kompleks secara logis, kritis, dan kreatif.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Komunikasi",
      "Kewargaan"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Teks Eksplanasi Kompleks",
      "Observasi Presentasi Eksplanasi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Teks Eksplanasi Kompleks",
      "Rubrik Produk Teks Eksplanasi dan Presentasi"
    ]
  },
  "Materi 15": {
    "topik": "Teks Esai",
    "sub_materi_essensial": [
      "Menyimak Pembacaan Teks Esai tentang Kearifan Lokal",
      "Mengidentifikasi Fakta, Opini, dan Asumsi dalam Teks Esai",
      "Merefleksi Gagasan dan Pandangan dari Teks Esai",
      "Mempresentasikan dan Menulis Teks Esai"
    ],
    "buku": {
      "Menyimak Pembacaan Teks Esai tentang Kearifan Lokal": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai)"
        ]
      },
      "Mengidentifikasi Fakta, Opini, dan Asumsi dalam Teks Esai": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai)"
        ]
      },
      "Merefleksi Gagasan dan Pandangan dari Teks Esai": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai)"
        ]
      },
      "Mempresentasikan dan Menulis Teks Esai": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai)"
        ]
      }
    },
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari teks esai berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan; serta menulis gagasan, pandangan, dan/atau imajinasi dalam teks esai secara logis, kritis, dan kreatif.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Komunikasi",
      "Kewargaan",
      "Kreativitas"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Teks Esai",
      "Observasi Diskusi Kearifan Lokal"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Tertulis Teks Esai",
      "Rubrik Produk Teks Esai dan Presentasi"
    ]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

Buku yang dipakai:
- Kelas X — "Bahasa Indonesia untuk SMA/SMK/MA/MAK Kelas X (Edisi Revisi)" (2023; ISBN 978-623-118-376-7 (jil. 1 PDF); 320 hlm; 6 bab).
- Kelas XI — **TIDAK ADA Buku Siswa.** Katalog SIBI (buku.kemendikdasmen.go.id/katalog) dicek ulang 10 Des 2026 di seluruh 1.669 entri: tidak ada Buku Siswa Bahasa Indonesia Kelas XI Kurikulum Merdeka. Yang ada untuk XI hanyalah Bahasa Indonesia Tingkat Lanjut (skill terpisah), Buku Audio BIN SMA Kelas 11 (audio, bukan Buku Siswa), dan Buku Guru K13 XI. Materi BIN-07 s.d. BIN-10 diajarkan dari CP 046 + Panduan (Pemetaan Materi Esensial Fase F dan contoh ATP Fase F).
- Kelas XII — "Bahasa Indonesia untuk SMA/MA/SMK/MAK Kelas XII (Edisi Revisi)" (2025; ISBN 978-634-00-3113-3; 296 hlm; 5 bab).

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| BIN-01 Teks Laporan Hasil Observasi | Membandingkan Informasi dalam Teks Laporan Hasil Observasi | X | Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi) |
| BIN-01 Teks Laporan Hasil Observasi | Makna Kata dan Informasi Faktual dalam Teks Laporan Hasil Observasi | X | Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi) |
| BIN-01 Teks Laporan Hasil Observasi | Kaidah Kebahasaan Teks Laporan Hasil Observasi | X | Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi) |
| BIN-01 Teks Laporan Hasil Observasi | Menulis dan Mempresentasikan Teks Laporan Hasil Observasi | X | Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi) |
| BIN-02 Teks Anekdot dan Teks Eksposisi | Menyimak dan Mengevaluasi Teks Anekdot | X | Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi) |
| BIN-02 Teks Anekdot dan Teks Eksposisi | Kritik Sosial dan Kaidah Bahasa dalam Teks Anekdot | X | Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi) |
| BIN-02 Teks Anekdot dan Teks Eksposisi | Menulis Teks Eksposisi Hasil Penelitian Sederhana | X | Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi) |
| BIN-02 Teks Anekdot dan Teks Eksposisi | Mengubah Teks Anekdot menjadi Komik dan Menampilkan Lawakan Tunggal | X | Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi) |
| BIN-03 Hikayat dan Cerpen | Mengidentifikasi Ide dan Makna Kata dalam Teks Hikayat | X | Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen) |
| BIN-03 Hikayat dan Cerpen | Karakterisasi, Plot, dan Nilai dalam Hikayat dan Cerpen | X | Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen) |
| BIN-03 Hikayat dan Cerpen | Menulis Cerpen Berdasarkan Nilai dalam Hikayat | X | Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen) |
| BIN-03 Hikayat dan Cerpen | Mempresentasikan Cerpen dengan Media yang Tepat | X | Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen) |
| BIN-04 Teks Negosiasi | Menyimak Kritis Teks Negosiasi | X | Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi) |
| BIN-04 Teks Negosiasi | Menilai Informasi dan Membandingkan Isi Teks Negosiasi | X | Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi) |
| BIN-04 Teks Negosiasi | Unsur Kebahasaan Teks Negosiasi | X | Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi) |
| BIN-04 Teks Negosiasi | Menulis dan Mempresentasikan Teks Negosiasi | X | Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi) |
| BIN-05 Teks Biografi | Menafsirkan Ide Pokok dan Ide Penjelas dalam Teks Biografi | X | Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi) |
| BIN-05 Teks Biografi | Menginterpretasi Isi Teks Rekon dan Biografi | X | Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi) |
| BIN-05 Teks Biografi | Tanda Baca, Kata Serapan, dan Unsur Kebahasaan Teks Biografi | X | Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi) |
| BIN-05 Teks Biografi | Menulis dan Mempresentasikan Teks Biografi | X | Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi) |
| BIN-06 Puisi, Teks Diskusi, dan Resensi | Mengidentifikasi Diksi dalam Teks Puisi | X | Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi) |
| BIN-06 Puisi, Teks Diskusi, dan Resensi | Pendapat Pro/Kontra dalam Teks Diskusi dan Efektivitas Puisi | X | Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi) |
| BIN-06 Puisi, Teks Diskusi, dan Resensi | Tema dan Suasana dalam Teks Puisi | X | Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi) |
| BIN-06 Puisi, Teks Diskusi, dan Resensi | Menulis Resensi dan Menyajikan Puisi | X | Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi) |
| BIN-07 Teks Berita | Mengevaluasi Isi dan Pesan Teks Berita Media Sosial | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-07 Teks Berita | Struktur dan Ciri Kebahasaan Teks Berita | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-07 Teks Berita | Menulis Teks Berita | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-07 Teks Berita | Memublikasikan Teks Berita di Media Sosial | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-08 Puisi | Menganalisis Struktur dan Gaya Bahasa Puisi | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-08 Puisi | Menginterpretasi Makna dan Pesan Puisi | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-08 Puisi | Menulis dan Memublikasikan Puisi Reflektif | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-09 Teks Argumentasi, Opini, dan Ulasan Kritis | Mengevaluasi Gagasan dalam Teks Argumentasi | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-09 Teks Argumentasi, Opini, dan Ulasan Kritis | Struktur dan Ciri Kebahasaan Teks Argumentasi | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-09 Teks Argumentasi, Opini, dan Ulasan Kritis | Menulis Teks Argumentasi dan Opini | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-09 Teks Argumentasi, Opini, dan Ulasan Kritis | Menulis Ulasan Kritis | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-10 Teks Naratif | Mengevaluasi Gagasan dalam Teks Naratif | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-10 Teks Naratif | Struktur dan Ciri Kebahasaan Teks Naratif | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-10 Teks Naratif | Menulis dan Mempresentasikan Teks Naratif Reflektif | XI | Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6) |
| BIN-11 Surat Resmi | Mengevaluasi Isi Rekaman Surat Resmi yang Disimak | XII | Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi) |
| BIN-11 Surat Resmi | Mengevaluasi Pesan Tersurat dan Tersirat dari Surat Resmi | XII | Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi) |
| BIN-11 Surat Resmi | Struktur dan Penggunaan Bahasa pada Surat Resmi | XII | Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi) |
| BIN-11 Surat Resmi | Menulis, Membalas, dan Memublikasikan Surat Resmi | XII | Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi) |
| BIN-12 Teks Prosedur Kompleks | Mengungkapkan Kembali Informasi dari Teks Prosedur Kompleks | XII | Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks) |
| BIN-12 Teks Prosedur Kompleks | Memahami dan Melakukan Instruksi pada Teks Prosedur Kompleks | XII | Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks) |
| BIN-12 Teks Prosedur Kompleks | Merefleksi Gagasan dan Pandangan dari Teks Prosedur | XII | Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks) |
| BIN-12 Teks Prosedur Kompleks | Mendemonstrasikan dan Memproduksi Video Tutorial | XII | Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks) |
| BIN-13 Novel | Memahami Cara Pandang Pengarang dalam Novel | XII | Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel) |
| BIN-13 Novel | Perwatakan Tokoh dan Pengembangan Alur dalam Novel | XII | Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel) |
| BIN-13 Novel | Mendiskusikan Pesan dalam Novel | XII | Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel) |
| BIN-13 Novel | Menulis dan Menyajikan Novel | XII | Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel) |
| BIN-14 Teks Eksplanasi Kompleks | Memahami Informasi Teks Eksplanasi Kompleks secara Implisit | XII | Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks) |
| BIN-14 Teks Eksplanasi Kompleks | Mengevaluasi Gagasan dalam Teks Eksplanasi Kompleks | XII | Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks) |
| BIN-14 Teks Eksplanasi Kompleks | Struktur, Gaya Bahasa, dan Akurasi Data Teks Eksplanasi Kompleks | XII | Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks) |
| BIN-14 Teks Eksplanasi Kompleks | Mempresentasikan dan Menulis Teks Eksplanasi Kompleks | XII | Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks) |
| BIN-15 Teks Esai | Menyimak Pembacaan Teks Esai tentang Kearifan Lokal | XII | Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai) |
| BIN-15 Teks Esai | Mengidentifikasi Fakta, Opini, dan Asumsi dalam Teks Esai | XII | Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai) |
| BIN-15 Teks Esai | Merefleksi Gagasan dan Pandangan dari Teks Esai | XII | Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai) |
| BIN-15 Teks Esai | Mempresentasikan dan Menulis Teks Esai | XII | Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai) |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas).
- **Materi mengikuti Pemetaan Materi Esensial Panduan, bukan elemen CP:** elemen CP Bahasa Indonesia (Menyimak; Membaca dan Memirsa; Berbicara dan Mempresentasikan; Menulis) adalah keterampilan berbahasa, bukan topik ajar — tiap teks dipelajari lewat keempat elemen itu sekaligus. Karena itu materi disusun per jenis teks mengikuti Pemetaan Panduan dan bab Buku Siswa.
- **Kelas XI tanpa buku (BIN-07 s.d. BIN-10):** Teks Berita ditetapkan di Kelas XI dari contoh perencanaan Pembelajaran Mendalam Panduan (hlm. 129, "Fase F/Kelas XI — Menulis Takarir: Mengupas Isu dan Menumbuhkan Empati", 7 Pertemuan x 2 JP, teks berita media sosial) dan Pemetaan Fase F butir a; Puisi dari Pemetaan Fase F butir b; Teks Argumentasi, Opini, dan Ulasan Kritis dari contoh ATP Fase F Panduan (butir 2, 4, 5 pada daftar Kelas XI); Teks Naratif dari contoh ATP Fase F Panduan (butir 5 pada daftar Kelas XI). Keempat penetapan kelas ini dicatat di `_tidak_pasti` di `references/semester-map.json`.
- **Teks Eksposisi hanya satu bagian dalam Bab II:** tidak ada materi eksposisi tersendiri di Pemetaan Fase E; sub-materi "Menulis Teks Eksposisi Hasil Penelitian Sederhana" tetap dipakai karena Bab II Buku X mengajarkannya (§E) sebagai bahan menyampaikan kritik sosial.
- **Nama sub-materi mengikuti buku, nama bab mengikuti buku:** "Buku X Bab I — Mengungkap Fakta Alam Secara Objektif" (buku memakai angka Romawi I–VI); "Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan" (buku memakai angka Arab 1–5).
- **Pemetaan semester (lihat `references/semester-map.json`):** Kelas X Bab I–III Ganjil / Bab IV–VI Genap; Kelas XII Bab 1–2 Ganjil / Bab 3–5 Genap; Kelas XI BIN-07, BIN-08 Ganjil / BIN-09, BIN-10 Genap. Tidak satu pun buku menyatakan pembagian semester secara eksplisit — pemetaan mengikuti urutan bab dan dicatat di `_tidak_pasti`.

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan, atau penyusunan hipotesis tentang teks.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan menyimak dengan saksama, membaca intensif, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep bahasa dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Menulis teks berdasarkan pengamatan/penelitian di lingkungan sekitar (laporan observasi, berita, eksposisi).<br>- Menjawab tantangan riil dunia nyata (misal: berperan sebagai jurnalis warga, negosiator, atau penulis resensi).<br>- Mengaitkan nilai cerita (hikayat, cerpen, novel, biografi) dengan kehidupan murid. |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Penampilan lisan (lawakan tunggal, musikalisasi puisi, pembacaan cerpen/novel, gelar wicara).<br>- Pembuatan produk kreatif berkelompok (komik potongan, video tutorial, video gerak henti, poster pengumuman, buku antologi kelas).<br>- Diskusi interaktif, debat, dan permainan peran (simulasi negosiasi). |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Bahasa Indonesia |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat teks atau fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan kebahasaan dari berbagai sumber.<br>4. Murid mengorganisasikan informasi teks secara mandiri. | - *"Bacalah teks anekdot ini. Kritik apa yang disampaikan penulis dengan cara yang lucu?"*<br>- *"Amati dua teks laporan observasi ini. Informasi mana yang lebih akurat, dan mengapa?"* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep kebahasaan ke dalam teks baru atau situasi nyata.<br>2. Melakukan praktik berbahasa: menulis, menyunting, dan mempresentasikan teks.<br>3. Berpikir kritis mengolah informasi teks menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk teks orisinal. | - *"Gunakan data pengamatan kalian untuk menulis laporan hasil observasi yang objektif!"*<br>- *"Tuliskan berita tentang peristiwa di sekolah kalian, lalu publikasikan di media sosial sekolah!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk teks, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat telaah sejawat, perbaikilah kelemahan argumen pada teks eksposisimu!"*<br>- *"Tuliskan komitmen kalian untuk tidak menyebarkan berita yang belum terverifikasi!"* |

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
│    Penyelidikan / Membaca / Menulis          │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Analisis teks dan telaah kebahasaan
         - Menulis dan menyunting teks
         - Menemukan pola teks (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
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
   b. Lingkup Materi: Fokus pada sub-materi esensial yang dipilih.
   c. Kontekstualisasi/Keterampilan Proses: Cara murid mencapai kompetensi tersebut (misalnya melalui analisis teks, telaah sejawat, diskusi kelompok, penulisan dan penyuntingan teks, atau publikasi karya).
3. TP harus selaras dengan gradasi taksonomi Pembalaman Belajar:
   - TP 1: Berorientasi pada tahap "Memahami" (C2-C4) melalui analisis teks dasar.
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui penulisan teks, pemecahan masalah berbahasa nyata, atau kreasi karya, dengan TP terakhir menekankan refleksi dan publikasi karya.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: Bahasa Indonesia
- Kelas: {Kelas} (ditentukan oleh sub-materi yang dipilih — lihat §1.6; bukan pilihan bebas)
- Jumlah Sesi/Pertemuan: {Jumlah_Pertemuan}
- Alokasi Waktu per Sesi: {JP_per_Sesi} (1 JP = 45 menit)
- Topik Utama: {Topik}
- Sub-Materi Esensial: {Sub_Materi}
- Rujukan Buku: {Rujukan_Buku} (Bab kelas terpilih dari §1.6; bila tidak ada bab khusus, tulis "[Kelas X — tidak ada bab khusus]", "[Kelas XI — tidak ada bab khusus]", atau "[Kelas XII — tidak ada bab khusus]" — JANGAN mengarang Bab yang tidak ada)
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

### 3. LAMPIRAN INSTRUMEN EVALUASI / ASESMEN UTUH
Hasilkan lampiran instrumen asesmen lengkap (tanpa template kosong atau instruksi "guru membuat soal sendiri"). Sediakan instrumen nyata sesuai pilihan checklist user:
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD analisis/penulisan teks lengkap dengan identitas kelompok, petunjuk kerja, contoh teks untuk dianalisis, tabel pengamatan ciri teks, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan analisis teks).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk berbahasa murid mencakup akurasi isi dan struktur teks, kekuatan pesan, dan estetika penyajian.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis teks autentik (kutipan teks laporan observasi, berita, anekdot, atau puisi) atau studi kasus kebahasaan, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
5.  **Jika "Esai Studi Kasus Real-World (SOLO Taxonomy)" dicentang**: Buatkan minimal 2 soal esai berbasis masalah berbahasa atau isu nyata (misal: hoaks di media sosial, kritik sosial, kearifan lokal), lengkap dengan Rubrik Penilaian Gradasi Kompetensi berskala 0-4 menggunakan indikator SOLO Taxonomy (Prestructural, Unistructural, Multistructural, Relational, Extended Abstract) sesuai panduan Modul 3.2.
6.  **Jika "Jurnal Refleksi Mandiri" dicentang**: Sediakan lembar penilaian diri metakognitif (self-assessment) berbasis pertanyaan panduan reflektif (misalnya "sekarang saya paham bahwa...", "tantangan terbesar saya adalah...", "komitmen nyata saya sebagai pembaca/penulis yang bertanggung jawab adalah...").

Aturan layout yang mengikat (lihat `references/layout-standard.md`): ukuran kertas F4 (210 × 330 mm); gunakan kata "Murid"; tiap kelompok daftar memakai numId Word baru sendiri dengan restart dari 1; dan patuhi aturan kata terlarang di SKILL.md bagian Pola asesmen terintegrasi.

Seluruh dokumen harus ditulis menggunakan bahasa Indonesia yang baik, baku, profesional, dan menginspirasi bagi guru pembaca.
```

---

## 6. CONTOH IMPLEMENTASI INTEGRASI CODEBASE (FRONTEND REACT & BACKEND API)

### A. Contoh Logika Dropdown Dinamis (React.js):
```javascript
import React, { useState } from 'react';
import databaseBahasaIndonesia from './bahasa_indonesia_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databaseBahasaIndonesia[topikKey]) {
      setProfilCentang(databaseBahasaIndonesia[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databaseBahasaIndonesia).map((key) => (
          <option key={key} value={key}>{databaseBahasaIndonesia[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databaseBahasaIndonesia[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databaseBahasaIndonesia[selectedTopik].cp_target : ''} rows="3" />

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
    - Tahap Penyelidikan / Analisis Teks / Menulis wajib memicu Pengalaman "MENGAPLIKASI" dan Prinsip "BERMAKNA" serta "MENGGEMBIRAKAN" melalui aktivitas interaktif.
    - Tahap Penutup / Evaluasi / Refleksi Diri wajib memicu Pengalaman "MEREFLEKSI" dan Prinsip "BERKESADARAN" melalui evaluasi diri, metakognisi, dan komitmen moral pribadi murid.
  `;

  const userPrompt = `
    Buatkan modul RP PM lengkap dengan data parameter berikut:
    Satuan Pendidikan: ${sekolah}
    Mata Pelajaran: Bahasa Indonesia SMA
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
