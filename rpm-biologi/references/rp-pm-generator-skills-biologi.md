# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — BIOLOGI SMA FASE F
## Panduan Konfigurasi Sistem, Database Fase F Biologi, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran Biologi 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum Biologi Fase F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP Biologi Fase F dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025, Lampiran II Bagian X (teks verbatim tersimpan di `research/cp-per-mapel/cp-biologi.md`); materi BIO-01 s.d. BIO-07 mengikuti Pemetaan Materi Esensial Panduan Mata Pelajaran Biologi 2025 (hlm. 14–15); referensi bab dari Buku Siswa Biologi XI (Solihat, Rustandi, Herpiandi & Nursani, Cetakan Pertama 2022, ISBN 978-602-427-893-9 (jil. 1), xvi + 296 hlm, 8 bab) dan XII Edisi Revisi (Dewi, Shari, Purba & Susilowarno, 2022, ISBN 978-602-427-958-5 (jil. 2), x + 254 hlm, 4 bab) — daftar isi kedua buku diverifikasi dari isi buku. **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"Biologi"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. Biologi Fase F hanya Kelas XI dan XII.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 7 Materi Pokok Fase F Biologi (lihat Database di Bagian 2).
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

## 2. DATABASE UTUH FASE F BIOLOGI & INTEGRASI CP
*(Sumber Grounding: Panduan Mata Pelajaran Biologi 2025 & Analisis CP — CP dikutip verbatim dari panduan)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Struktur dan Fungsi Organel Sel",
    "sub_materi_essensial": [
      "Struktur dan Fungsi Organel Sel",
      "Pembelahan Sel (Mitosis dan Meiosis)"
    ],
    "buku": {
      "Pembelahan Sel (Mitosis dan Meiosis)": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Genetik dan Pewarisan Sifat"
        ]
      },
      "Struktur dan Fungsi Organel Sel": {
        "XI": [
          "Buku XI Bab 1 — Menjelajah Sel"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid mengaitkan hubungan antara struktur dan fungsi organel di dalam sel serta menerapkan prinsip tahapan pembelahan sel sebagai dasar pertumbuhan makhluk hidup.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kolaborasi",
      "Kesehatan",
      "Komunikasi"
    ],
    "suggested_asesmen_formatif": [
      "Rubrik Observasi Praktikum Pengamatan Sel dengan Mikroskop",
      "LKPD Analisis Keterkaitan Struktur dan Fungsi Organel"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Gangguan Fungsi Organel dan Pembelahan Sel",
      "Rubrik Proyek Komik Edukatif 'Petualangan di Dalam Sel'"
    ]
  },
  "Materi 2": {
    "topik": "Bioproses pada Sel",
    "sub_materi_essensial": [
      "Pergerakan Zat melalui Membran Sel",
      "Metabolisme dan Peran Enzim"
    ],
    "buku": {
      "Metabolisme dan Peran Enzim": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Enzim dan Metabolisme"
        ]
      },
      "Pergerakan Zat melalui Membran Sel": {
        "XI": [
          "Buku XI Bab 2 — Pergerakan Zat melalui Membran Sel"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid menerapkan prinsip-prinsip bioproses yang terjadi di dalam sel, mencakup pergerakan zat melalui membran sel serta metabolisme yang melibatkan enzim.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kesehatan",
      "Kolaborasi",
      "Kemandirian"
    ],
    "suggested_asesmen_formatif": [
      "Penilaian Kinerja Praktikum Transpor Membran (Osmosis/Difusi)",
      "LKPD Analisis Data Percobaan Enzim Katalase"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Infus Isotonik dan Gangguan Metabolisme",
      "Rubrik Infografik Proses Metabolisme Sel"
    ]
  },
  "Materi 3": {
    "topik": "Sistem Organ",
    "sub_materi_essensial": [
      "Sistem Organ pada Tumbuhan",
      "Transpor dan Pertukaran Zat pada Manusia",
      "Sistem Pertahanan Tubuh",
      "Mobilitas pada Manusia",
      "Hormon dalam Reproduksi Manusia"
    ],
    "buku": {
      "Hormon dalam Reproduksi Manusia": {
        "XI": [
          "Buku XI Bab 7 — Hormon dalam Reproduksi Manusia"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Mobilitas pada Manusia": {
        "XI": [
          "Buku XI Bab 6 — Mobilitas pada Manusia"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Sistem Organ pada Tumbuhan": {
        "XI": [
          "Buku XI Bab 3 — Proses Pengaturan pada Tumbuhan"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Sistem Pertahanan Tubuh": {
        "XI": [
          "Buku XI Bab 5 — Sistem Pertahanan Tubuh terhadap Penyakit"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Transpor dan Pertukaran Zat pada Manusia": {
        "XI": [
          "Buku XI Bab 4 — Transpor dan Pertukaran Zat pada Manusia"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid menganalisis keterkaitan antar sistem organ dalam tubuh untuk merespons stimulus internal dan eksternal.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kemandirian",
      "Kesehatan",
      "Kolaborasi"
    ],
    "suggested_asesmen_formatif": [
      "Rubrik Diskusi Keterkaitan Sistem Organ",
      "LKPD Analisis Kasus Diabetes Melitus"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Respons Sistem Organ terhadap Stimulus",
      "Rubrik Proyek Analisis Penyakit dan Pencegahannya"
    ]
  },
  "Materi 4": {
    "topik": "Pewarisan Sifat",
    "sub_materi_essensial": [
      "Sintesis Protein",
      "Hukum Mendel",
      "Pola-Pola Hereditas pada Manusia"
    ],
    "buku": {
      "Hukum Mendel": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Genetik dan Pewarisan Sifat"
        ]
      },
      "Pola-Pola Hereditas pada Manusia": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Genetik dan Pewarisan Sifat"
        ]
      },
      "Sintesis Protein": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Genetik dan Pewarisan Sifat"
        ]
      }
    },
    "cp_target": "Murid menerapkan prinsip pewarisan sifat, mencakup sintesis protein, hukum Mendel, dan pola-pola hereditas pada manusia.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kemandirian",
      "Kesehatan",
      "Kolaborasi"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Percobaan Kancing Genetika",
      "Rubrik Model Tiga Dimensi DNA / Diagram Sintesis Protein"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Analisis Persilangan Monohibrid dan Dihibrid",
      "Rubrik Analisis Studi Kasus Penyakit Keturunan"
    ]
  },
  "Materi 5": {
    "topik": "Evolusi",
    "sub_materi_essensial": [
      "Teori Evolusi dan Bukti Evolusi",
      "Mekanisme Evolusi dan Keanekaragaman Hayati"
    ],
    "buku": {
      "Mekanisme Evolusi dan Keanekaragaman Hayati": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Evolusi"
        ]
      },
      "Teori Evolusi dan Bukti Evolusi": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Evolusi"
        ]
      }
    },
    "cp_target": "Murid mengaitkan mekanisme evolusi dengan proses terjadinya keanekaragaman dan kelangsungan hidup organisme.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kemandirian",
      "Komunikasi",
      "Kolaborasi"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Bukti-Bukti Evolusi",
      "Rubrik Diskusi Mekanisme Evolusi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Resistensi Bakteri terhadap Antibiotik",
      "Rubrik Proyek Perubahan Biodiversitas dan Perubahan Iklim"
    ]
  },
  "Materi 6": {
    "topik": "Pertumbuhan dan Perkembangan",
    "sub_materi_essensial": [
      "Faktor-Faktor yang Memengaruhi Pertumbuhan dan Perkembangan",
      "Proses Pertumbuhan dan Contoh Perkembangan"
    ],
    "buku": {
      "Faktor-Faktor yang Memengaruhi Pertumbuhan dan Perkembangan": {
        "XI": [
          "Buku XI Bab 8 — Tumbuh kembang Makhluk Hidup"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Proses Pertumbuhan dan Contoh Perkembangan": {
        "XI": [
          "Buku XI Bab 8 — Tumbuh kembang Makhluk Hidup"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Murid menerapkan prinsip pertumbuhan dan perkembangan makhluk hidup.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kemandirian",
      "Kesehatan",
      "Kolaborasi"
    ],
    "suggested_asesmen_formatif": [
      "Penilaian Kinerja Praktikum Faktor Pertumbuhan (Kecambah)",
      "LKPD Analisis Grafik Pertumbuhan"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Stunting dan Gangguan Pertumbuhan",
      "Rubrik Proyek Solusi Peningkatan Produktivitas Tanaman Pangan"
    ]
  },
  "Materi 7": {
    "topik": "Bioteknologi Modern",
    "sub_materi_essensial": [
      "Karakteristik, Contoh, dan Proses Bioteknologi Modern",
      "Bioetika dalam Bioteknologi Modern"
    ],
    "buku": {
      "Bioetika dalam Bioteknologi Modern": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Inovasi Bioteknologi"
        ]
      },
      "Karakteristik, Contoh, dan Proses Bioteknologi Modern": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Inovasi Bioteknologi"
        ]
      }
    },
    "cp_target": "Murid menganalisis proses bioteknologi modern serta menerapkan bioetika dalam aplikasinya.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kreativitas",
      "Komunikasi",
      "Kolaborasi"
    ],
    "suggested_asesmen_formatif": [
      "Rubrik Diskusi Aplikasi Bioteknologi Modern",
      "LKPD Analisis Kasus Produk Bioteknologi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Analisis Studi Kasus Bioteknologi Modern",
      "Rubrik Infografik Bioetika dan Dampak Bioteknologi"
    ]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

Buku yang dipakai:
- Kelas XI — "Biologi untuk SMA/MA Kelas XI" (Rini Solihat, Eris Rustandi, Wandi Herpiandi, Zamzam Nursani; Cetakan Pertama 2022; ISBN 978-602-427-893-9 (jil. 1); xvi + 296 hlm; 8 bab).
- Kelas XII — "Biologi untuk SMA/MA Kelas XII (Edisi Revisi)" (Shilviani Dewi, Amalia Shari, Rani Elisa Purba, Remigius Gunawan Susilowarno; 2022; ISBN 978-602-427-958-5 (jil. 2); x + 254 hlm; 4 bab). Judul Bab 8 XI dipakai "Tumbuh kembang Makhluk Hidup" (sesuai daftar isi buku); judul Bab 4 XII dipakai "Inovasi Bioteknologi" (sesuai daftar isi buku).

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| BIO-01 Struktur dan Fungsi Organel Sel | Struktur dan Fungsi Organel Sel | XI | Buku XI Bab 1 — Menjelajah Sel |
| BIO-01 Struktur dan Fungsi Organel Sel | Pembelahan Sel (Mitosis dan Meiosis) | XII | Buku XII Bab 2 — Genetik dan Pewarisan Sifat |
| BIO-02 Bioproses pada Sel | Pergerakan Zat melalui Membran Sel | XI | Buku XI Bab 2 — Pergerakan Zat melalui Membran Sel |
| BIO-02 Bioproses pada Sel | Metabolisme dan Peran Enzim | XII | Buku XII Bab 1 — Enzim dan Metabolisme |
| BIO-03 Sistem Organ | Sistem Organ pada Tumbuhan | XI | Buku XI Bab 3 — Proses Pengaturan pada Tumbuhan |
| BIO-03 Sistem Organ | Transpor dan Pertukaran Zat pada Manusia | XI | Buku XI Bab 4 — Transpor dan Pertukaran Zat pada Manusia |
| BIO-03 Sistem Organ | Sistem Pertahanan Tubuh | XI | Buku XI Bab 5 — Sistem Pertahanan Tubuh terhadap Penyakit |
| BIO-03 Sistem Organ | Mobilitas pada Manusia | XI | Buku XI Bab 6 — Mobilitas pada Manusia |
| BIO-03 Sistem Organ | Hormon dalam Reproduksi Manusia | XI | Buku XI Bab 7 — Hormon dalam Reproduksi Manusia |
| BIO-04 Pewarisan Sifat | Sintesis Protein | XII | Buku XII Bab 2 — Genetik dan Pewarisan Sifat |
| BIO-04 Pewarisan Sifat | Hukum Mendel | XII | Buku XII Bab 2 — Genetik dan Pewarisan Sifat |
| BIO-04 Pewarisan Sifat | Pola-Pola Hereditas pada Manusia | XII | Buku XII Bab 2 — Genetik dan Pewarisan Sifat |
| BIO-05 Evolusi | Teori Evolusi dan Bukti Evolusi | XII | Buku XII Bab 3 — Evolusi |
| BIO-05 Evolusi | Mekanisme Evolusi dan Keanekaragaman Hayati | XII | Buku XII Bab 3 — Evolusi |
| BIO-06 Pertumbuhan dan Perkembangan | Faktor-Faktor yang Memengaruhi Pertumbuhan dan Perkembangan | XI | Buku XI Bab 8 — Tumbuh kembang Makhluk Hidup |
| BIO-06 Pertumbuhan dan Perkembangan | Proses Pertumbuhan dan Contoh Perkembangan | XI | Buku XI Bab 8 — Tumbuh kembang Makhluk Hidup |
| BIO-07 Bioteknologi Modern | Karakteristik, Contoh, dan Proses Bioteknologi Modern | XII | Buku XII Bab 4 — Inovasi Bioteknologi |
| BIO-07 Bioteknologi Modern | Bioetika dalam Bioteknologi Modern | XII | Buku XII Bab 4 — Inovasi Bioteknologi |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas).
- **Semua sub-materi Biologi punya bab khusus:** tidak ada sub-materi Biologi yang berstatus "tidak ada bab khusus" di kelasnya — setiap sub-materi merujuk satu Bab Buku Siswa yang sebenarnya.
- **Bioteknologi pindah ke Fase F (Panduan Biologi 2025, hlm. 15, Catatan):** "Materi Bioteknologi di fase E dipindah ke fase F karena materi dasar dalam mempelajari bioteknologi ada pada fase F. Materi bioteknologi berfokus pada bioteknologi modern karena di fase D dipelajari tentang bioteknologi konvensional." Guru Fase F perlu berkoordinasi dengan guru Fase E dan melakukan asesmen awal tentang pemahaman murid mengenai bioteknologi modern.
- **Sistem Organ (BIO-03) dipecah mengikuti Buku Siswa XI:** Pemetaan Materi Esensial Panduan hanya menulis satu baris ("Keterkaitan antar sistem organ dengan fungsinya untuk merespon stimulus"), tetapi Panduan sendiri (hlm. 22) menawarkan penyajian "dimulai dari masing-masing sistem organ dengan mengkaji kaitan struktur organ dan fungsinya kemudian proses yang dilakukan pada sistem tersebut. Kemudian dilanjutkan dengan mengaitkan sistem organ tersebut dengan sistem organ lainnya dalam merespon suatu stimulus." Karena itu BIO-03 dipecah menjadi 5 sub-materi mengikuti Bab 3–7 Buku Siswa XI, dan tiap TP tetap menuntut keterkaitan antar sistem organ dalam merespons stimulus.
- **Kelas mengikuti Buku Siswa, bukan contoh ATP Panduan:** contoh ATP Panduan Biologi 2025 (hlm. 47–48) menempatkan Pembelahan Sel, karakteristik enzim, proses metabolisme, dan Sintesis Protein di Kelas XI, serta Pertumbuhan dan Perkembangan di Kelas XII — tetapi Buku Siswa menempatkan keempat materi pertama itu di Bab 1–2 Buku XII dan Pertumbuhan-Perkembangan di Bab 8 Buku XI. Peta ini mengikuti Buku Siswa (tempat babnya benar-benar ada) karena guru mengajar dari buku yang dipegang murid; contoh ATP itu sendiri berlabel "contoh inspirasi". Keempat sub-materi yang berselisih dicatat di `_tidak_pasti` di `references/semester-map.json` untuk dikonfirmasi ke ATP sekolah.
- **Tidak ada sub-materi pilihan/pendalaman bertanda *:** berbeda dengan Panduan Biologi, Pemetaan Materi Esensial Panduan Biologi 2025 tidak menandai satu pun sub-materi dengan tanda * (pilihan sebagai konteks pendalaman) — semua sub-materi di atas adalah materi esensial.
- **Nama sub-materi mengikuti Panduan, nama bab mengikuti buku:** "Metabolisme dan Peran Enzim" (Panduan: 2.2 Metabolisme; buku XII Bab 1 "Enzim dan Metabolisme"); "Pergerakan Zat melalui Membran Sel" (Panduan: 2.1 Pergerakan Zat melalui Membran Sel; buku XI Bab 2 sama); "Mekanisme Evolusi dan Keanekaragaman Hayati" mencakup dampak perubahan iklim terhadap evolusi dan penyebaran makhluk hidup (butir 11 contoh ATP Panduan, hlm. 48).

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu ilmiah (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan ilmiah, atau penyusunan hipotesis.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan hening cipta, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep biologi dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksperimen dengan alat sekitar, pemodelan biologis, atau investigasi isu sosial-ekologis (misalnya perubahan iklim, stunting, atau kelestarian keanekaragaman hayati).<br>- Menjawab tantangan riil dunia profesional (misal: berperan sebagai peneliti bioteknologi atau penyuluh kesehatan). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi biologis, praktikum laboratorium, atau permainan peran (role-play).<br>- Pembuatan produk kreatif berkelompok (poster digital Canva, video Reels pendek, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Biologi |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan biologis dari berbagai sumber.<br>4. Murid mengorganisasikan informasi sains dasar secara mandiri. | - *"Amati video jantung yang berdetak ini. Apa yang kalian rasakan? Mengapa jantung bisa memompa darah tanpa henti?"*<br>- *"Mari kita identifikasi variabel-variabel apa saja yang memengaruhi kecepatan pertumbuhan kecambah."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep biologi ke dalam situasi biologis baru atau nyata.<br>2. Melakukan praktik eksperimental pemecahan masalah / penyelidikan ilmiah.<br>3. Berpikir kritis mengolah data eksperimen (tabel/grafik) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan data denyut nadi dan tekanan darah ini untuk memodelkan cara kerja sistem peredaran darah kalian!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 aksi praktis menjaga kesehatan jantung dan pembuluh darah!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen biologis pada postermu!"*<br>- *"Tuliskan komitmen harian kalian untuk menjaga kesehatan tubuh di selembar daun kertas, lalu gantungkan di Pohon Komitmen Kelas!"* |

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
│    Penyelidikan / Eksperimen / Olah Data     │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Praktikum laboratorium/kinestetik
         - Uji hipotesis kolaboratif
         - Menemukan pola biologis (Aha! Moment)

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
3. TP harus selaras dengan gradasi taksonomi Pengalaman Belajar:
   - TP 1: Berorientasi pada tahap "Memahami" (C2-C4) melalui investigasi dasar.
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui pemecahan masalah biologis nyata atau kreasi aksi sosial-ekologis, dengan TP terakhir menekankan refleksi dan aksi nyata.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: Biologi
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
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD eksperimen kontekstual lengkap dengan identitas kelompok, petunjuk praktikum, alur pengumpulan data, tabel pengamatan biologis, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan manipulasi alat sains).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk biologis murid mencakup akurasi konsep biologi, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis data/grafik riil atau studi kasus sosial-ekologis, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis biologis yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
5.  **Jika "Esai Studi Kasus Real-World (SOLO Taxonomy)" dicentang**: Buatkan minimal 2 soal studi kasus esai berbasis masalah lingkungan atau dunia nyata, lengkap dengan Rubrik Penilaian Gradasi Kompetensi berskala 0-4 menggunakan indikator SOLO Taxonomy (Prestructural, Unistructural, Multistructural, Relational, Extended Abstract) sesuai panduan Modul 3.2.
6.  **Jika "Jurnal Refleksi Mandiri" dicentang**: Sediakan lembar penilaian diri metakognitif (self-assessment) berbasis pertanyaan panduan reflektif (misalnya "sekarang saya paham bahwa...", "tantangan terbesar saya adalah...", "komitmen nyata saya untuk melestarikan lingkungan adalah...").

Aturan layout yang mengikat (lihat `references/layout-standard.md`): ukuran kertas F4 (210 × 330 mm); gunakan kata "Murid"; tiap kelompok daftar memakai numId Word baru sendiri dengan restart dari 1; dan patuhi aturan kata terlarang di SKILL.md bagian Pola asesmen terintegrasi.

Seluruh dokumen harus ditulis menggunakan bahasa Indonesia yang baik, baku, profesional, dan menginspirasi bagi guru pembaca.
```

---

## 6. CONTOH IMPLEMENTASI INTEGRASI CODEBASE (FRONTEND REACT & BACKEND API)

### A. Contoh Logika Dropdown Dinamis (React.js):
```javascript
import React, { useState } from 'react';
import databaseBiologi from './biologi_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databaseBiologi[topikKey]) {
      setProfilCentang(databaseBiologi[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databaseBiologi).map((key) => (
          <option key={key} value={key}>{databaseBiologi[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databaseBiologi[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databaseBiologi[selectedTopik].cp_target : ''} rows="3" />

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
    - Tahap Penyelidikan / Eksperimen / Kerja Ilmiah wajib memicu Pengalaman "MENGAPLIKASI" dan Prinsip "BERMAKNA" serta "MENGGEMBIRAKAN" melalui aktivitas interaktif.
    - Tahap Penutup / Evaluasi / Refleksi Diri wajib memicu Pengalaman "MEREFLEKSI" dan Prinsip "BERKESADARAN" melalui evaluasi diri, metakognisi, dan komitmen moral pribadi murid.
  `;

  const userPrompt = `
    Buatkan modul RP PM lengkap dengan data parameter berikut:
    Satuan Pendidikan: ${sekolah}
    Mata Pelajaran: Biologi SMA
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
