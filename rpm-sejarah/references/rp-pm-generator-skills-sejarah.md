# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — SEJARAH SMA FASE F
## Panduan Konfigurasi Sistem, Database Fase F Sejarah, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran Sejarah 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum Sejarah Fase F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP Sejarah Fase F dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025 (Lampiran II, Bagian XIII.1) — berkas `research/cp-per-mapel/cp-sejarah.md`; materi SEJ-01 s.d. SEJ-09 mengikuti Pemetaan Materi Esensial Panduan Mata Pelajaran Sejarah dan Sejarah Tingkat Lanjut Fase F 2025 (hlm. 29) dan deskripsi materi hlm. 33–35; cp_target tiap materi disusun dari fragmen-fragmen verbatim butir Pemahaman Konsep CP (CP Fase F hanya punya satu butir Pemahaman Konsep yang memuat kesembilan topik): awalan "Menjelaskan sejarah pada" + frasa topik materi itu persis seperti tertulis di CP + klausa proses dan klausa evaluasi dari butir yang sama, dirangkai dengan ";"; referensi bab dari Buku Siswa Sejarah XI (Safitry, Utami & Sulistyo, Edisi Revisi 2024, ISBN 978-623-388-489-1 (jil. 1 PDF)) dan XII (Safitry, Utami & Ratmanto, 2022, ISBN 978-602-427-965-3 (jil. 3)) — **isi kedua buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi**; temuan audit (sidang PPKI, perlawanan Aceh, istilah 'romusha', Tragedi Trisakti) lihat §1.6. **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"Sejarah"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. Sejarah Fase F hanya Kelas XI dan XII.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 9 Materi Pokok Fase F Sejarah (lihat Database di Bagian 2).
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

## 2. DATABASE UTUH FASE F SEJARAH & INTEGRASI CP
*(Sumber Grounding: SK 046/H/KR/2025 Lampiran II Bagian XIII.1 & Panduan Mata Pelajaran Sejarah 2025 — CP dikutip verbatim dari SK 046)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Masa Penjajahan Bangsa Barat",
    "sub_materi_essensial": [
      "Dampak Penjajahan bagi Kehidupan Bangsa Indonesia",
      "Kedatangan Bangsa Barat dan Jalur Rempah",
      "Perebutan Kekuasaan dan Monopoli Perdagangan"
    ],
    "buku": {
      "Dampak Penjajahan bagi Kehidupan Bangsa Indonesia": {
        "XI": [
          "Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§C Dampak Penjajahan di Negara Koloni)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Kedatangan Bangsa Barat dan Jalur Rempah": {
        "XI": [
          "Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§A Keterkaitan Sejarah Regional dan Global)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Perebutan Kekuasaan dan Monopoli Perdagangan": {
        "XI": [
          "Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§A.3 Kejatuhan Malaka; §B.2 Perang Antarnegara Eropa)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Menjelaskan sejarah pada Masa Penjajahan Bangsa Barat; menerapkan proses berpikir sejarah, melakukan literasi sejarah, penelitian sejarah, dan menunjukkan kesadaran sejarah melalui proses inkuiri; dan mengevaluasi nilai-nilai yang terkandung dalam sejarah untuk dapat dikontekstualisasikan dalam kehidupan masa sekarang.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kewargaan",
      "Komunikasi",
      "Kemandirian"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Sumber Sejarah Jalur Rempah dan Monopoli",
      "Jurnal Refleksi Dampak Penjajahan"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Dampak Penjajahan",
      "Rubrik Infografis Dampak Penjajahan"
    ]
  },
  "Materi 2": {
    "topik": "Perlawanan Rakyat Daerah terhadap Penjajah",
    "sub_materi_essensial": [
      "Perlawanan Rakyat Daerah setelah Abad ke-19",
      "Perlawanan Saudagar dan Penguasa Lokal Nusantara",
      "Perlawanan terhadap Kuasa Negara Kolonial sebelum Abad ke-19"
    ],
    "buku": {
      "Perlawanan Rakyat Daerah setelah Abad ke-19": {
        "XI": [
          "Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§B.3b Periode Setelah Abad Ke-19)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Perlawanan Saudagar dan Penguasa Lokal Nusantara": {
        "XI": [
          "Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§B.1 Saudagar dan Penguasa Lokal Nusantara)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Perlawanan terhadap Kuasa Negara Kolonial sebelum Abad ke-19": {
        "XI": [
          "Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§B.3a Periode Sebelum Abad Ke-19)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Menjelaskan sejarah pada Perlawanan Rakyat Daerah Terhadap Penjajah; menerapkan proses berpikir sejarah, melakukan literasi sejarah, penelitian sejarah, dan menunjukkan kesadaran sejarah melalui proses inkuiri; dan mengevaluasi nilai-nilai yang terkandung dalam sejarah untuk dapat dikontekstualisasikan dalam kehidupan masa sekarang.",
    "suggested_profil": [
      "Kewargaan",
      "Penalaran Kritis",
      "Komunikasi",
      "Kolaborasi"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Peta Perlawanan Rakyat Daerah",
      "Rubrik Observasi Diskusi Perlawanan"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Perlawanan Rakyat Daerah",
      "Rubrik Esai Reflektif Nilai Heroisme"
    ]
  },
  "Materi 3": {
    "topik": "Pergerakan Kebangsaan Indonesia",
    "sub_materi_essensial": [
      "Kebangkitan Nasionalisme Asia dan Interkoneksi",
      "Organisasi Pergerakan Nasional",
      "Sumpah Pemuda dan Akhir Masa Kolonial Belanda"
    ],
    "buku": {
      "Kebangkitan Nasionalisme Asia dan Interkoneksi": {
        "XI": [
          "Buku XI Bab 2 — Pergerakan Kebangsaan Indonesia (§A Kebangkitan Nasionalisme dan Interkoneksi Bangsa-Bangsa Asia)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Organisasi Pergerakan Nasional": {
        "XI": [
          "Buku XI Bab 2 — Pergerakan Kebangsaan Indonesia (§B.1 Kemunculan Organisasi Pergerakan Nasional; §B.2 Perang Dunia I dan Pengaruhnya di Indonesia)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Sumpah Pemuda dan Akhir Masa Kolonial Belanda": {
        "XI": [
          "Buku XI Bab 2 — Pergerakan Kebangsaan Indonesia (§B.3 Kongres Pemuda dan Kongres Perempuan; §C Akhir Masa Kolonial Belanda)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Menjelaskan sejarah pada Pergerakan Kebangsaan Indonesia; menerapkan proses berpikir sejarah, melakukan literasi sejarah, penelitian sejarah, dan menunjukkan kesadaran sejarah melalui proses inkuiri; dan mengevaluasi nilai-nilai yang terkandung dalam sejarah untuk dapat dikontekstualisasikan dalam kehidupan masa sekarang.",
    "suggested_profil": [
      "Kewargaan",
      "Penalaran Kritis",
      "Komunikasi",
      "Kreativitas"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Organisasi Pergerakan Nasional",
      "Jurnal Refleksi Sumpah Pemuda"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Sumpah Pemuda",
      "Rubrik Poster Garis Waktu Pergerakan"
    ]
  },
  "Materi 4": {
    "topik": "Pendudukan Jepang",
    "sub_materi_essensial": [
      "Dampak Pendudukan Jepang",
      "Masuknya Jepang dan Jatuhnya Hindia Belanda",
      "Strategi Bangsa Indonesia Menghadapi Tirani Jepang",
      "Transformasi Pemerintahan di Bawah Jepang"
    ],
    "buku": {
      "Dampak Pendudukan Jepang": {
        "XI": [
          "Buku XI Bab 3 — Di Bawah Tirani Jepang (§C Dampak Penjajahan Jepang)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Masuknya Jepang dan Jatuhnya Hindia Belanda": {
        "XI": [
          "Buku XI Bab 3 — Di Bawah Tirani Jepang (§A Masuknya Jepang dan Jatuhnya Hindia Belanda)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Strategi Bangsa Indonesia Menghadapi Tirani Jepang": {
        "XI": [
          "Buku XI Bab 3 — Di Bawah Tirani Jepang (§D Strategi Bangsa Indonesia Menghadapi Tirani Jepang)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Transformasi Pemerintahan di Bawah Jepang": {
        "XI": [
          "Buku XI Bab 3 — Di Bawah Tirani Jepang (§B Transformasi Pemerintahan di Bawah Penguasaan Jepang)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Menjelaskan sejarah pada Pendudukan Jepang; menerapkan proses berpikir sejarah, melakukan literasi sejarah, penelitian sejarah, dan menunjukkan kesadaran sejarah melalui proses inkuiri; dan mengevaluasi nilai-nilai yang terkandung dalam sejarah untuk dapat dikontekstualisasikan dalam kehidupan masa sekarang.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kewargaan",
      "Komunikasi",
      "Kemandirian"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Dampak Pendudukan Jepang",
      "Rubrik Observasi Diskusi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Strategi Menghadapi Pendudukan Jepang",
      "Rubrik Esai Empati Sejarah"
    ]
  },
  "Materi 5": {
    "topik": "Proklamasi Kemerdekaan Indonesia",
    "sub_materi_essensial": [
      "Kekalahan Jepang dan Janji Kemerdekaan",
      "Penyebaran Berita dan Sambutan terhadap Proklamasi",
      "Rengasdengklok dan Detik-Detik Proklamasi"
    ],
    "buku": {
      "Kekalahan Jepang dan Janji Kemerdekaan": {
        "XI": [
          "Buku XI Bab 4 — Proklamasi Kemerdekaan (§A Kekalahan-Kekalahan Jepang; §B Menuju Proklamasi Kemerdekaan — janji Koiso, BPUPKI, PPKI)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Penyebaran Berita dan Sambutan terhadap Proklamasi": {
        "XI": [
          "Buku XI Bab 4 — Proklamasi Kemerdekaan (§D Sambutan terhadap Proklamasi Kemerdekaan; sidang PPKI I–III diperdalam dari Buku XII Bab 1 §A — lihat SEJ-06)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Rengasdengklok dan Detik-Detik Proklamasi": {
        "XI": [
          "Buku XI Bab 4 — Proklamasi Kemerdekaan (§B Menuju Proklamasi Kemerdekaan; §C Detik-Detik Proklamasi)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Menjelaskan sejarah pada Proklamasi Kemerdekaan Indonesia; menerapkan proses berpikir sejarah, melakukan literasi sejarah, penelitian sejarah, dan menunjukkan kesadaran sejarah melalui proses inkuiri; dan mengevaluasi nilai-nilai yang terkandung dalam sejarah untuk dapat dikontekstualisasikan dalam kehidupan masa sekarang.",
    "suggested_profil": [
      "Kewargaan",
      "Penalaran Kritis",
      "Komunikasi",
      "Kreativitas"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Rekonstruksi Kronologi Proklamasi",
      "Jurnal Refleksi Makna Proklamasi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Proklamasi Kemerdekaan",
      "Rubrik Bermain Peran Tokoh Proklamasi"
    ]
  },
  "Materi 6": {
    "topik": "Mempertahankan Kemerdekaan Indonesia",
    "sub_materi_essensial": [
      "Pembentukan Negara dan Pemerintahan Republik Indonesia",
      "Peran Rakyat dalam Revolusi Nasional",
      "Pergolakan di Awal Revolusi",
      "Perjuangan Diplomasi dan Gerilya",
      "Perubahan dari RIS Menuju NKRI"
    ],
    "buku": {
      "Pembentukan Negara dan Pemerintahan Republik Indonesia": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Perjuangan Mempertahankan Kemerdekaan (§A Pembentukan Negara dan Pemerintahan Republik Indonesia)"
        ]
      },
      "Peran Rakyat dalam Revolusi Nasional": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Perjuangan Mempertahankan Kemerdekaan (§E Peran Rakyat dalam Revolusi Nasional)"
        ]
      },
      "Pergolakan di Awal Revolusi": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Perjuangan Mempertahankan Kemerdekaan (§B Pergolakan di Awal Revolusi)"
        ]
      },
      "Perjuangan Diplomasi dan Gerilya": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Perjuangan Mempertahankan Kemerdekaan (§C Perjuangan Diplomasi dan Gerilya)"
        ]
      },
      "Perubahan dari RIS Menuju NKRI": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Perjuangan Mempertahankan Kemerdekaan (§D Perubahan dari RIS Menuju NKRI)"
        ]
      }
    },
    "cp_target": "Menjelaskan sejarah pada Mempertahankan Kemerdekaan Indonesia; menerapkan proses berpikir sejarah, melakukan literasi sejarah, penelitian sejarah, dan menunjukkan kesadaran sejarah melalui proses inkuiri; dan mengevaluasi nilai-nilai yang terkandung dalam sejarah untuk dapat dikontekstualisasikan dalam kehidupan masa sekarang.",
    "suggested_profil": [
      "Kewargaan",
      "Penalaran Kritis",
      "Kolaborasi",
      "Komunikasi"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Perundingan Diplomasi",
      "Rubrik Observasi Debat Diplomasi vs Gerilya"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Diplomasi dan Gerilya",
      "Rubrik Infografis Garis Waktu Revolusi"
    ]
  },
  "Materi 7": {
    "topik": "Pemerintahan Sukarno",
    "sub_materi_essensial": [
      "Ancaman Disintegrasi Bangsa",
      "Indonesia di Tengah Konstelasi Perang Dingin",
      "Kekuatan Politik dan Identitas Nasional Baru",
      "Kemelut Pergantian Kekuasaan",
      "Perkembangan Sosial, Ekonomi, dan Budaya Masa Sukarno"
    ],
    "buku": {
      "Ancaman Disintegrasi Bangsa": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Demokrasi Liberal hingga Demokrasi Terpimpin (§C Ketidakseimbangan Relasi Pusat dan Daerah serta Ancaman Disintegrasi)"
        ]
      },
      "Indonesia di Tengah Konstelasi Perang Dingin": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Demokrasi Liberal hingga Demokrasi Terpimpin (§A Indonesia di Tengah Konstelasi Perang Dingin)"
        ]
      },
      "Kekuatan Politik dan Identitas Nasional Baru": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Demokrasi Liberal hingga Demokrasi Terpimpin (§B Ketersebaran Kekuatan dan Identitas Nasional Baru)"
        ]
      },
      "Kemelut Pergantian Kekuasaan": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Demokrasi Liberal hingga Demokrasi Terpimpin (§E Kemelut Pergantian Kekuasaan)"
        ]
      },
      "Perkembangan Sosial, Ekonomi, dan Budaya Masa Sukarno": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Demokrasi Liberal hingga Demokrasi Terpimpin (§D Perkembangan Sosial, Ekonomi, dan Budaya Masyarakat pada masa Sukarno)"
        ]
      }
    },
    "cp_target": "Menjelaskan sejarah pada Masa Pemerintahan Sukarno; menerapkan proses berpikir sejarah, melakukan literasi sejarah, penelitian sejarah, dan menunjukkan kesadaran sejarah melalui proses inkuiri; dan mengevaluasi nilai-nilai yang terkandung dalam sejarah untuk dapat dikontekstualisasikan dalam kehidupan masa sekarang.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kewargaan",
      "Komunikasi",
      "Kemandirian"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Ancaman Disintegrasi Bangsa",
      "Jurnal Refleksi Demokrasi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Demokrasi Terpimpin",
      "Rubrik Esai Evaluasi Masa Sukarno"
    ]
  },
  "Materi 8": {
    "topik": "Pemerintahan Suharto",
    "sub_materi_essensial": [
      "Kebijakan Politik dan Ekonomi Orde Baru",
      "Masa Akhir Pemerintahan Orde Baru",
      "Masa Transisi Menuju Orde Baru",
      "Respons dan Resistensi terhadap Orde Baru"
    ],
    "buku": {
      "Kebijakan Politik dan Ekonomi Orde Baru": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Indonesia Masa Orde Baru (§B Penguatan Negara dan Kelemahan Kebijakan Orde Baru bagi Pembangunan Masyarakat)"
        ]
      },
      "Masa Akhir Pemerintahan Orde Baru": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Indonesia Masa Orde Baru (§D Masa Akhir Pemerintahan Orde Baru)"
        ]
      },
      "Masa Transisi Menuju Orde Baru": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Indonesia Masa Orde Baru (§A Masa Transisi Menuju Orde Baru)"
        ]
      },
      "Respons dan Resistensi terhadap Orde Baru": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Indonesia Masa Orde Baru (§C Respons dan Resistensi terhadap Kebijakan Ekonomi dan Politik Pemerintahan Soeharto)"
        ]
      }
    },
    "cp_target": "Menjelaskan sejarah pada Masa Pemerintahan Suharto; menerapkan proses berpikir sejarah, melakukan literasi sejarah, penelitian sejarah, dan menunjukkan kesadaran sejarah melalui proses inkuiri; dan mengevaluasi nilai-nilai yang terkandung dalam sejarah untuk dapat dikontekstualisasikan dalam kehidupan masa sekarang.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kewargaan",
      "Komunikasi",
      "Kolaborasi"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Kebijakan Orde Baru",
      "Rubrik Observasi Diskusi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Akhir Pemerintahan Orde Baru",
      "Rubrik Esai Evaluasi Orde Baru"
    ]
  },
  "Materi 9": {
    "topik": "Reformasi",
    "sub_materi_essensial": [
      "Kebebasan Politik dan Berekspresi",
      "Latar Belakang dan Detik-Detik Reformasi 1998",
      "Reformasi Birokrasi, Pendidikan, dan Pemerintahan",
      "Reformasi Ekonomi, Infrastruktur, dan Penanganan Bencana"
    ],
    "buku": {
      "Kebebasan Politik dan Berekspresi": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Indonesia Masa Reformasi (§D Kebebasan Politik dan Berekspresi)"
        ]
      },
      "Latar Belakang dan Detik-Detik Reformasi 1998": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Indonesia Masa Reformasi (§A Reformasi: Awal Demokrasi Politik yang Terbuka)"
        ]
      },
      "Reformasi Birokrasi, Pendidikan, dan Pemerintahan": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Indonesia Masa Reformasi (§B Perluasan dan Perkembangan Akses Pendidikan; §C Reformasi Birokrasi dan BUMN)"
        ]
      },
      "Reformasi Ekonomi, Infrastruktur, dan Penanganan Bencana": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Indonesia Masa Reformasi (§E Reformasi Ekonomi dan Pembangunan Infrastruktur; §F Bencana dan Penanganannya pada era Reformasi)"
        ]
      }
    },
    "cp_target": "Menjelaskan sejarah pada Reformasi; menerapkan proses berpikir sejarah, melakukan literasi sejarah, penelitian sejarah, dan menunjukkan kesadaran sejarah melalui proses inkuiri; dan mengevaluasi nilai-nilai yang terkandung dalam sejarah untuk dapat dikontekstualisasikan dalam kehidupan masa sekarang.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kewargaan",
      "Komunikasi",
      "Kreativitas"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Capaian Reformasi",
      "Jurnal Refleksi Demokrasi Reformasi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Reformasi 1998",
      "Rubrik Proyek Rekomendasi Penguatan Demokrasi"
    ]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada. **Untuk Sejarah, seluruh 34 sub-materi punya bab khusus** — tidak ada sub-materi tanpa bab; penanda itu hanya dipakai pada kunci kelas yang bukan kelas sub-materi tersebut.

Buku yang dipakai:
- Kelas XI — "Sejarah untuk SMA/MA/SMK/MAK Kelas XI (Edisi Revisi)" (Martina Safitry, Indah Wahyu Puji Utami, Wahyu Djoko Sulistyo; Edisi Revisi 2024; ISBN 978-623-388-489-1 (jil. 1 PDF); 224 hlm; 4 bab).
- Kelas XII — "Sejarah untuk SMA/MA Kelas XII" (Martina Safitry, Indah Wahyu Puji Utami, Aan Ratmanto; Cetakan pertama 2022; ISBN 978-602-427-965-3 (jil. 3); 256 hlm; 4 bab).
- Kedua buku diverifikasi terhadap katalog resmi SIBI (api.buku.cloudapp.web.id, 1.669 entri, dicek 10 Des 2026): XI Edisi Revisi = SIBI id 3966, XII = SIBI id 2472 — **tidak ada Edisi Revisi Buku Siswa Sejarah XII di katalog**; buku XII 2022 adalah edisi Kurikulum Merdeka yang berlaku. **Isi kedua buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi** — lihat temuan audit di bawah.

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| SEJ-01 Masa Penjajahan Bangsa Barat | Dampak Penjajahan bagi Kehidupan Bangsa Indonesia | XI | Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§C Dampak Penjajahan di Negara Koloni) |
| SEJ-01 Masa Penjajahan Bangsa Barat | Kedatangan Bangsa Barat dan Jalur Rempah | XI | Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§A Keterkaitan Sejarah Regional dan Global) |
| SEJ-01 Masa Penjajahan Bangsa Barat | Perebutan Kekuasaan dan Monopoli Perdagangan | XI | Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§A.3 Kejatuhan Malaka; §B.2 Perang Antarnegara Eropa) |
| SEJ-02 Perlawanan Rakyat Daerah terhadap Penjajah | Perlawanan Rakyat Daerah setelah Abad ke-19 | XI | Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§B.3b Periode Setelah Abad Ke-19) |
| SEJ-02 Perlawanan Rakyat Daerah terhadap Penjajah | Perlawanan Saudagar dan Penguasa Lokal Nusantara | XI | Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§B.1 Saudagar dan Penguasa Lokal Nusantara) |
| SEJ-02 Perlawanan Rakyat Daerah terhadap Penjajah | Perlawanan terhadap Kuasa Negara Kolonial sebelum Abad ke-19 | XI | Buku XI Bab 1 — Kolonialisme dan Perlawanan Bangsa Indonesia (§B.3a Periode Sebelum Abad Ke-19) |
| SEJ-03 Pergerakan Kebangsaan Indonesia | Kebangkitan Nasionalisme Asia dan Interkoneksi | XI | Buku XI Bab 2 — Pergerakan Kebangsaan Indonesia (§A Kebangkitan Nasionalisme dan Interkoneksi Bangsa-Bangsa Asia) |
| SEJ-03 Pergerakan Kebangsaan Indonesia | Organisasi Pergerakan Nasional | XI | Buku XI Bab 2 — Pergerakan Kebangsaan Indonesia (§B.1 Kemunculan Organisasi Pergerakan Nasional; §B.2 Perang Dunia I dan Pengaruhnya di Indonesia) |
| SEJ-03 Pergerakan Kebangsaan Indonesia | Sumpah Pemuda dan Akhir Masa Kolonial Belanda | XI | Buku XI Bab 2 — Pergerakan Kebangsaan Indonesia (§B.3 Kongres Pemuda dan Kongres Perempuan; §C Akhir Masa Kolonial Belanda) |
| SEJ-04 Pendudukan Jepang | Dampak Pendudukan Jepang | XI | Buku XI Bab 3 — Di Bawah Tirani Jepang (§C Dampak Penjajahan Jepang) |
| SEJ-04 Pendudukan Jepang | Masuknya Jepang dan Jatuhnya Hindia Belanda | XI | Buku XI Bab 3 — Di Bawah Tirani Jepang (§A Masuknya Jepang dan Jatuhnya Hindia Belanda) |
| SEJ-04 Pendudukan Jepang | Strategi Bangsa Indonesia Menghadapi Tirani Jepang | XI | Buku XI Bab 3 — Di Bawah Tirani Jepang (§D Strategi Bangsa Indonesia Menghadapi Tirani Jepang) |
| SEJ-04 Pendudukan Jepang | Transformasi Pemerintahan di Bawah Jepang | XI | Buku XI Bab 3 — Di Bawah Tirani Jepang (§B Transformasi Pemerintahan di Bawah Penguasaan Jepang) |
| SEJ-05 Proklamasi Kemerdekaan Indonesia | Kekalahan Jepang dan Janji Kemerdekaan | XI | Buku XI Bab 4 — Proklamasi Kemerdekaan (§A Kekalahan-Kekalahan Jepang; §B Menuju Proklamasi Kemerdekaan — janji Koiso, BPUPKI, PPKI) |
| SEJ-05 Proklamasi Kemerdekaan Indonesia | Penyebaran Berita dan Sambutan terhadap Proklamasi | XI | Buku XI Bab 4 — Proklamasi Kemerdekaan (§D Sambutan terhadap Proklamasi Kemerdekaan; sidang PPKI I–III diperdalam dari Buku XII Bab 1 §A — lihat SEJ-06) |
| SEJ-05 Proklamasi Kemerdekaan Indonesia | Rengasdengklok dan Detik-Detik Proklamasi | XI | Buku XI Bab 4 — Proklamasi Kemerdekaan (§B Menuju Proklamasi Kemerdekaan; §C Detik-Detik Proklamasi) |
| SEJ-06 Mempertahankan Kemerdekaan Indonesia | Pembentukan Negara dan Pemerintahan Republik Indonesia | XII | Buku XII Bab 1 — Perjuangan Mempertahankan Kemerdekaan (§A Pembentukan Negara dan Pemerintahan Republik Indonesia) |
| SEJ-06 Mempertahankan Kemerdekaan Indonesia | Peran Rakyat dalam Revolusi Nasional | XII | Buku XII Bab 1 — Perjuangan Mempertahankan Kemerdekaan (§E Peran Rakyat dalam Revolusi Nasional) |
| SEJ-06 Mempertahankan Kemerdekaan Indonesia | Pergolakan di Awal Revolusi | XII | Buku XII Bab 1 — Perjuangan Mempertahankan Kemerdekaan (§B Pergolakan di Awal Revolusi) |
| SEJ-06 Mempertahankan Kemerdekaan Indonesia | Perjuangan Diplomasi dan Gerilya | XII | Buku XII Bab 1 — Perjuangan Mempertahankan Kemerdekaan (§C Perjuangan Diplomasi dan Gerilya) |
| SEJ-06 Mempertahankan Kemerdekaan Indonesia | Perubahan dari RIS Menuju NKRI | XII | Buku XII Bab 1 — Perjuangan Mempertahankan Kemerdekaan (§D Perubahan dari RIS Menuju NKRI) |
| SEJ-07 Pemerintahan Sukarno | Ancaman Disintegrasi Bangsa | XII | Buku XII Bab 2 — Demokrasi Liberal hingga Demokrasi Terpimpin (§C Ketidakseimbangan Relasi Pusat dan Daerah serta Ancaman Disintegrasi) |
| SEJ-07 Pemerintahan Sukarno | Indonesia di Tengah Konstelasi Perang Dingin | XII | Buku XII Bab 2 — Demokrasi Liberal hingga Demokrasi Terpimpin (§A Indonesia di Tengah Konstelasi Perang Dingin) |
| SEJ-07 Pemerintahan Sukarno | Kekuatan Politik dan Identitas Nasional Baru | XII | Buku XII Bab 2 — Demokrasi Liberal hingga Demokrasi Terpimpin (§B Ketersebaran Kekuatan dan Identitas Nasional Baru) |
| SEJ-07 Pemerintahan Sukarno | Kemelut Pergantian Kekuasaan | XII | Buku XII Bab 2 — Demokrasi Liberal hingga Demokrasi Terpimpin (§E Kemelut Pergantian Kekuasaan) |
| SEJ-07 Pemerintahan Sukarno | Perkembangan Sosial, Ekonomi, dan Budaya Masa Sukarno | XII | Buku XII Bab 2 — Demokrasi Liberal hingga Demokrasi Terpimpin (§D Perkembangan Sosial, Ekonomi, dan Budaya Masyarakat pada masa Sukarno) |
| SEJ-08 Pemerintahan Suharto | Kebijakan Politik dan Ekonomi Orde Baru | XII | Buku XII Bab 3 — Indonesia Masa Orde Baru (§B Penguatan Negara dan Kelemahan Kebijakan Orde Baru bagi Pembangunan Masyarakat) |
| SEJ-08 Pemerintahan Suharto | Masa Akhir Pemerintahan Orde Baru | XII | Buku XII Bab 3 — Indonesia Masa Orde Baru (§D Masa Akhir Pemerintahan Orde Baru) |
| SEJ-08 Pemerintahan Suharto | Masa Transisi Menuju Orde Baru | XII | Buku XII Bab 3 — Indonesia Masa Orde Baru (§A Masa Transisi Menuju Orde Baru) |
| SEJ-08 Pemerintahan Suharto | Respons dan Resistensi terhadap Orde Baru | XII | Buku XII Bab 3 — Indonesia Masa Orde Baru (§C Respons dan Resistensi terhadap Kebijakan Ekonomi dan Politik Pemerintahan Soeharto) |
| SEJ-09 Reformasi | Kebebasan Politik dan Berekspresi | XII | Buku XII Bab 4 — Indonesia Masa Reformasi (§D Kebebasan Politik dan Berekspresi) |
| SEJ-09 Reformasi | Latar Belakang dan Detik-Detik Reformasi 1998 | XII | Buku XII Bab 4 — Indonesia Masa Reformasi (§A Reformasi: Awal Demokrasi Politik yang Terbuka) |
| SEJ-09 Reformasi | Reformasi Birokrasi, Pendidikan, dan Pemerintahan | XII | Buku XII Bab 4 — Indonesia Masa Reformasi (§B Perluasan dan Perkembangan Akses Pendidikan; §C Reformasi Birokrasi dan BUMN) |
| SEJ-09 Reformasi | Reformasi Ekonomi, Infrastruktur, dan Penanganan Bencana | XII | Buku XII Bab 4 — Indonesia Masa Reformasi (§E Reformasi Ekonomi dan Pembangunan Infrastruktur; §F Bencana dan Penanganannya pada era Reformasi) |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas).
- **Pembagian semester:** Kelas XI Bab 1–2 Ganjil (SEJ-01, SEJ-02, SEJ-03), Bab 3–4 Genap (SEJ-04, SEJ-05); Kelas XII Bab 1–2 Ganjil (SEJ-06, SEJ-07), Bab 3–4 Genap (SEJ-08, SEJ-09). Tidak satu pun buku menyatakan pembagian semester secara eksplisit — pemetaan mengikuti urutan bab (lihat `references/semester-map.json`, `_tidak_pasti`).
- **Sidang PPKI I–III:** Panduan (hlm. 34) menempatkan sidang PPKI pada materi Proklamasi (SEJ-05), tetapi Buku XI Bab 4 hanya menyinggung PPKI sepintas ("belajar lebih jauh mengenai PPKI pada bab selanjutnya"); pembahasan sidang PPKI yang lengkap ada di Buku XII Bab 1 §A (SEJ-06). TP SEJ-05 tentang sidang PPKI diajarkan dengan rujukan silang itu — jangan klaim Bab 4 XI membahas sidang PPKI secara rinci.
- **Perlawanan Aceh:** Teuku Umar dan Cut Nyak Meutia tidak disebut namanya di Buku XI (Aceh hanya dibahas sebagai rival Portugis abad ke-16 dan dalam konteks monopoli); bila guru memakai contoh perlawanan Aceh, materinya diambil dari CP/Panduan dan sejarah lokal, bukan dari buku.
- **Istilah "romusha" tidak muncul sama sekali di Buku XI maupun XII** — buku memakai frasa "mobilisasi dan pengerahan tenaga kerja secara paksa" (Bab 3 §C.6); TP memakai frasa buku, bukan "romusha". Kata "ianfu" dipakai buku (6 kali, Bab 3 §C).
- **Tragedi Trisakti tidak disebut namanya di Buku XII Bab 4 §A.2** — buku hanya menulis "serangkaian peristiwa penting terjadi setiap hari sejak awal Mei" 1998; TP menyebut "rangkaian peristiwa Mei 1998" mengikuti redaksi buku.
- **Nama sub-materi mengikuti Panduan, nama bab mengikuti buku:** "Di Bawah Tirani Jepang" (judul Bab 3 XI); "Demokrasi Liberal hingga Demokrasi Terpimpin" (judul Bab 2 XII); "Indonesia Masa Orde Baru" (judul Bab 3 XII); "Indonesia Masa Reformasi" (judul Bab 4 XII).
- **Dokumen gabungan dan kekeliruan berkas resmi:** Panduan Sejarah 2025 adalah dokumen gabungan Sejarah reguler + Sejarah Tingkat Lanjut + Sejarah SMK; skill ini memakai HANYA bagian Sejarah reguler Fase F (Pemetaan hlm. 29, deskripsi materi hlm. 33–35, ATP hlm. 68). Header hlm. 3 berkas resmi salah tertulis "Panduan Mata Pelajaran Bahasa Jerman" — kekeliruan salin di berkas resmi; isi (penyusun, kata pengantar, pemetaan) semuanya Sejarah.
---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu ilmiah (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan ilmiah, atau penyusunan hipotesis.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan hening cipta, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep sejarah dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Investigasi sumber sejarah, rekonstruksi peristiwa, atau kajian isu kesejarahan (misalnya dampak penjajahan, perjuangan diplomasi, atau reformasi).<br>- Menjawab tantangan riil dunia kesejarahan (misal: berperan sebagai sejarawan muda yang menyusun pameran sejarah sekolah). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi sidang PPKI, permainan peran tokoh sejarah, atau kunjungan virtual ke museum.<br>- Pembuatan produk kreatif berkelompok (poster garis waktu Canva, video Reels pendek, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Sejarah |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan sejarah dari berbagai sumber.<br>4. Murid mengorganisasikan informasi sejarah dasar secara mandiri. | - *"Amati foto arsip ini: kerumunan murid di Stasiun Gambir menyambut kedatangan para pemuda dari Rengasdengklok. Apa yang kalian rasakan? Mengapa peristiwa ini penting?"*<br>- *"Mari kita identifikasi faktor-faktor apa saja yang mendorong lahirnya pergerakan kebangsaan Indonesia."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep sejarah ke dalam situasi kesejarahan baru atau nyata.<br>2. Melakukan penyelidikan sejarah / inkuiri (heuristik, kritik sumber, interpretasi, historiografi).<br>3. Berpikir kritis mengolah sumber sejarah menjadi pola hubungan sebab-akibat (kausalitas, kronologi, konektivitas).<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan sumber primer ini (teks Proklamasi dan berita radio) untuk merekonstruksi detik-detik Proklamasi Kemerdekaan!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 cara meneladani semangat Sumpah Pemuda di sekolah kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen sejarah pada postermu!"*<br>- *"Tuliskan komitmen harian kalian untuk menjaga persatuan di selembar daun kertas, lalu gantungkan di Pohon Komitmen Kelas!"* |

---

### C. DECISION LOGIC MATRIX: PENENTUAN KOMBINASI UNTUK AI
AI harus mengikuti rumus pemetaan kombinasi ini berdasarkan sintaks pembelajaran (khususnya **Inquiry Learning** dan **Problem-Based Learning** — untuk Sejarah, inkuiri berarti penelitian sejarah: heuristik, kritik sumber, interpretasi, historiografi):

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
│    Penyelidikan / Eksperimen / Olah Data     │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Praktikum fisik/kinestetik
         - Uji hipotesis kolaboratif
         - Menemukan pola fisis (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi proses kerja ilmiah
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
   c. Kontekstualisasi/Keterampilan Proses: Cara murid mencapai kompetensi tersebut (misalnya melalui kerja ilmiah, penyelidikan kelompok, analisis data riil, atau pembuatan solusi kreatif).
3. TP harus selaras dengan gradasi taksonomi Pembalaman Belajar:
   - TP 1: Berorientasi pada tahap "Memahami" (C2-C4) melalui investigasi dasar.
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui pemecahan masalah kesejarahan nyata atau kreasi aksi sosial, dengan TP terakhir menekankan refleksi dan aksi nyata.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: Sejarah
- Kelas: {Kelas} (ditentukan oleh sub-materi yang dipilih — lihat §1.6; bukan pilihan bebas)
- Jumlah Sesi/Pertemuan: {Jumlah_Pertemuan}
- Alokasi Waktu per Sesi: {JP_per_Sesi} (1 JP = 45 menit)
- Topik Utama: {Topik}
- Sub-Materi Esensial: {Sub_Materi}
- Rujukan Buku: {Rujukan_Buku} (Bab kelas terpilih dari §1.6; bila tidak ada bab khusus, tulis "[Kelas XI — tidak ada bab khusus]" atau "[Kelas XII — tidak ada bab khusus]" — JANGAN mengarang Bab yang tidak ada)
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
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD inkuiri sejarah lengkap dengan identitas kelompok, petunjuk kerja, alur pengumpulan sumber (heuristik), tabel analisis sumber (asal, isi, bias, koroborasi), dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan kritik sumber).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk kesejarahan murid mencakup akurasi sejarah, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis sumber sejarah atau studi kasus kesejarahan, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis kesejarahan yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
5.  **Jika "Esai Studi Kasus Real-World (SOLO Taxonomy)" dicentang**: Buatkan minimal 2 soal studi kasus esai berbasis isu kesejarahan atau dunia nyata, lengkap dengan Rubrik Penilaian Gradasi Kompetensi berskala 0-4 menggunakan indikator SOLO Taxonomy (Prestructural, Unistructural, Multistructural, Relational, Extended Abstract) sesuai panduan Modul 3.2.
6.  **Jika "Jurnal Refleksi Mandiri" dicentang**: Sediakan lembar penilaian diri metakognitif (self-assessment) berbasis pertanyaan panduan reflektif (misalnya "sekarang saya paham bahwa...", "tantangan terbesar saya adalah...", "komitmen nyata saya untuk meneladani nilai sejarah adalah...").

Aturan layout yang mengikat (lihat `references/layout-standard.md`): ukuran kertas F4 (210 × 330 mm); gunakan kata "Murid"; tiap kelompok daftar memakai numId Word baru sendiri dengan restart dari 1; dan patuhi aturan kata terlarang di SKILL.md bagian Pola asesmen terintegrasi.

Seluruh dokumen harus ditulis menggunakan bahasa Indonesia yang baik, baku, profesional, dan menginspirasi bagi guru pembaca.
```

---

## 6. CONTOH IMPLEMENTASI INTEGRASI CODEBASE (FRONTEND REACT & BACKEND API)

### A. Contoh Logika Dropdown Dinamis (React.js):
```javascript
import React, { useState } from 'react';
import databaseSejarah from './sejarah_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databaseSejarah[topikKey]) {
      setProfilCentang(databaseSejarah[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databaseSejarah).map((key) => (
          <option key={key} value={key}>{databaseSejarah[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databaseSejarah[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databaseSejarah[selectedTopik].cp_target : ''} rows="3" />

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
    - Tahap Penyelidikan / Inkuiri Sejarah / Kerja Ilmiah wajib memicu Pengalaman "MENGAPLIKASI" dan Prinsip "BERMAKNA" serta "MENGGEMBIRAKAN" melalui aktivitas interaktif.
    - Tahap Penutup / Evaluasi / Refleksi Diri wajib memicu Pengalaman "MEREFLEKSI" dan Prinsip "BERKESADARAN" melalui evaluasi diri, metakognisi, dan komitmen moral pribadi murid.
  `;

  const userPrompt = `
    Buatkan modul RP PM lengkap dengan data parameter berikut:
    Satuan Pendidikan: ${sekolah}
    Mata Pelajaran: Sejarah SMA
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
