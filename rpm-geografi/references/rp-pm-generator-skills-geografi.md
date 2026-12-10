# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — GEOGRAFI SMA FASE F
## Panduan Konfigurasi Sistem, Database Fase F Geografi, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran Geografi 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum Geografi Fase F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP Geografi Fase F dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025 (Lampiran II, Bagian XIV); materi GEO-01 s.d. GEO-05 mengikuti Pemetaan Materi Esensial Panduan Mata Pelajaran Geografi 2025 (Pusat Kurikulum dan Pembelajaran, Revisi 3, 12 Sep 2025, hlm. 14–32); referensi bab dari Buku Siswa Geografi XI (Handoyo & Maulia, Edisi Revisi 2024, ISBN 978-623-388-192-0 (jil. 1 PDF)) dan XII (Handoyo, Cetakan Pertama 2022, ISBN 978-602-427-914-1 (jil. 2)) — **isi kedua buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi**; delapan temuan audit (bonus demografi, permukiman kumuh, rantai makanan, kawasan lindung, geopolitik/komoditas unggulan, polusi, green city, teori pusat-pinggiran) dicatat di §1.6. **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"Geografi"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. Geografi Fase F hanya Kelas XI dan XII.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 8 Materi Pokok Fase F Geografi (lihat Database di Bagian 2).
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

## 2. DATABASE UTUH FASE F GEOGRAFI & INTEGRASI CP
*(Sumber Grounding: Panduan Mata Pelajaran Geografi 2025 & Analisis CP — CP dikutip verbatim dari panduan)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Keuntungan Posisi Strategis Wilayah Indonesia dalam Aspek Keruangan dan SDA",
    "sub_materi_essensial": [
      "Letak Astronomis, Geografis, dan Geologis Indonesia",
      "Poros Maritim Dunia dan Jalur Perdagangan Dunia",
      "Persebaran dan Potensi Sumber Daya Alam Indonesia",
      "Potensi Sumber Daya Perikanan Indonesia",
      "Energi Terbarukan dan Pariwisata Berkelanjutan",
      "Komoditas Unggulan dan Geopolitik Perbatasan"
    ],
    "buku": {
      "Energi Terbarukan dan Pariwisata Berkelanjutan": {
        "XI": [
          "Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§B: energi terbarukan dan pariwisata berkelanjutan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Komoditas Unggulan dan Geopolitik Perbatasan": {
        "XI": [
          "Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§B: komoditas ekspor disebut sepintas; geopolitik perbatasan tidak ada bagian khusus — dari CP/Panduan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Letak Astronomis, Geografis, dan Geologis Indonesia": {
        "XI": [
          "Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§A Letak Indonesia Secara Astronomis, Geografis, dan Geologis)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Persebaran dan Potensi Sumber Daya Alam Indonesia": {
        "XI": [
          "Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§B Potensi Sumber Daya Alam Indonesia dan Pengaruhnya terhadap Kehidupan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Poros Maritim Dunia dan Jalur Perdagangan Dunia": {
        "XI": [
          "Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§A; Poros Maritim disebut di §A dan glosarium; jalur perdagangan dibahas singkat — pendalaman dari CP/Panduan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Potensi Sumber Daya Perikanan Indonesia": {
        "XI": [
          "Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§B: potensi perikanan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Menganalisis keuntungan dari posisi strategis wilayah Indonesia dari sisi astronomis, geografis, geologis dan pemanfaatan sumber daya alam yang ada",
    "suggested_profil": [
      "Kewargaan",
      "Penalaran Kritis",
      "Kreativitas",
      "Kolaborasi"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Peta Persebaran SDA",
      "Penilaian Kinerja Proyek Peta Geospasial"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Posisi Strategis Indonesia",
      "Rubrik Proyek Peta Persebaran SDA"
    ]
  },
  "Materi 2": {
    "topik": "Pola Keanekaragaman Hayati di Indonesia dan Dunia",
    "sub_materi_essensial": [
      "Keragaman Flora dan Fauna Indonesia",
      "Sebaran Flora dan Fauna Dunia dan Indonesia",
      "Faktor-Faktor yang Mempengaruhi Sebaran Flora dan Fauna",
      "Manfaat Flora dan Fauna dan Konsep Rantai Makanan",
      "Pelestarian Flora dan Fauna dan Kawasan Lindung"
    ],
    "buku": {
      "Faktor-Faktor yang Mempengaruhi Sebaran Flora dan Fauna": {
        "XI": [
          "Buku XI Bab 2 — Keragaman Hayati Indonesia dan Dunia (§D Faktor-Faktor yang Mempengaruhi Sebaran Flora dan Fauna)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Keragaman Flora dan Fauna Indonesia": {
        "XI": [
          "Buku XI Bab 2 — Keragaman Hayati Indonesia dan Dunia (§A Keragaman Flora dan Fauna Indonesia)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Manfaat Flora dan Fauna dan Konsep Rantai Makanan": {
        "XI": [
          "Buku XI Bab 2 — Keragaman Hayati Indonesia dan Dunia (§E Manfaat Flora dan Fauna untuk Kesejahteraan; konsep rantai makanan hanya disebut sepintas — dari CP/Panduan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Pelestarian Flora dan Fauna dan Kawasan Lindung": {
        "XI": [
          "Buku XI Bab 2 — Keragaman Hayati Indonesia dan Dunia (§F Pelestarian Flora dan Fauna untuk Kesejahteraan Manusia; §G Metode Pelestarian Flora dan Fauna; kawasan lindung hanya disebut sepintas — dari CP/Panduan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Sebaran Flora dan Fauna Dunia dan Indonesia": {
        "XI": [
          "Buku XI Bab 2 — Keragaman Hayati Indonesia dan Dunia (§B Sebaran Flora Fauna Dunia dan Indonesia; §C Sebaran Flora dan Fauna di Indonesia)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Memahami pola keanekaragaman hayati Indonesia dan dunia",
    "suggested_profil": [
      "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa",
      "Kewargaan",
      "Kesehatan",
      "Penalaran Kritis"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Pemetaan Sebaran Flora dan Fauna",
      "Observasi Praktik Pembuatan Peta Keanekaragaman Hayati"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Keanekaragaman Hayati",
      "Rubrik Proyek Poster Konservasi"
    ]
  },
  "Materi 3": {
    "topik": "Dinamika Kependudukan",
    "sub_materi_essensial": [
      "Lingkungan sebagai Habitat Hidup Berkelanjutan",
      "Sebaran dan Dinamika Penduduk Indonesia",
      "Struktur Penduduk dan Piramida Penduduk",
      "Bonus Demografi dan Transisi Demografi",
      "Tata Kota, Permukiman Kumuh, dan Peningkatan Kualitas Penduduk"
    ],
    "buku": {
      "Bonus Demografi dan Transisi Demografi": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Lingkungan sebagai Habitat Hidup Berkelanjutan": {
        "XI": [
          "Buku XI Bab 3 — Lingkungan dan Kependudukan (§A Lingkungan sebagai Habitat Hidup Berkelanjutan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Sebaran dan Dinamika Penduduk Indonesia": {
        "XI": [
          "Buku XI Bab 3 — Lingkungan dan Kependudukan (§B Penduduk sebagai Sumberdaya Manusia: dinamika dan pertumbuhan penduduk)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Struktur Penduduk dan Piramida Penduduk": {
        "XI": [
          "Buku XI Bab 3 — Lingkungan dan Kependudukan (§B: komposisi dan piramida penduduk)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Tata Kota, Permukiman Kumuh, dan Peningkatan Kualitas Penduduk": {
        "XI": [
          "Buku XI Bab 3 — Lingkungan dan Kependudukan (§B: kualitas penduduk; permukiman kumuh dan tata kota tidak ada bagian khusus — dari CP/Panduan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Memahami karakteristik geografi penduduk di wilayah Indonesia",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kemandirian",
      "Komunikasi",
      "Kesehatan"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Data Kependudukan",
      "Lembar Kerja Piramida Penduduk"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Dinamika Penduduk",
      "Rubrik Proyek Simulasi Bonus Demografi"
    ]
  },
  "Materi 4": {
    "topik": "Perubahan Iklim, Kebencanaan, dan Lingkungan Hidup",
    "sub_materi_essensial": [
      "Perubahan Iklim dan Pemanasan Global",
      "Dampak Perubahan Iklim terhadap Wilayah Indonesia",
      "Permasalahan Lingkungan Hidup dan Pemantauan Polusi",
      "Jenis Bencana dan Peta Rawan Bencana",
      "Mitigasi Bencana, Sistem Peringatan Dini, dan Simulasi Evakuasi",
      "Adaptasi Perubahan Iklim, Green City, dan Kampanye Lingkungan"
    ],
    "buku": {
      "Adaptasi Perubahan Iklim, Green City, dan Kampanye Lingkungan": {
        "XI": [
          "Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (§D: adaptasi bencana; konsep green city dan kampanye tidak ada bagian khusus — dari CP/Panduan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Dampak Perubahan Iklim terhadap Wilayah Indonesia": {
        "XI": [
          "Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (§C Pengaruh Perubahan Iklim Global terhadap Wilayah Indonesia)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Jenis Bencana dan Peta Rawan Bencana": {
        "XI": [
          "Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (§D Kebencanaan, Mitigasi, dan Adaptasi Bencana: jenis-jenis bencana)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Mitigasi Bencana, Sistem Peringatan Dini, dan Simulasi Evakuasi": {
        "XI": [
          "Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (§D: mitigasi bencana, sistem peringatan dini, evakuasi)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Permasalahan Lingkungan Hidup dan Pemantauan Polusi": {
        "XI": [
          "Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (dampak terhadap lingkungan di §C; pemantauan polusi dan pengukuran kualitas lingkungan tidak ada bagian khusus — dari CP/Panduan)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Perubahan Iklim dan Pemanasan Global": {
        "XI": [
          "Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (§A Perubahan Iklim; §B Pemanasan Global sebagai Penyebab Perubahan Iklim)"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Memahami perubahan iklim, kebencanaan, dan lingkungan hidup sebagai bagian yang tak terpisahkan dari kondisi alam Indonesia",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kemandirian",
      "Komunikasi",
      "Kesehatan"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Data Iklim",
      "Observasi Simulasi Evakuasi Bencana"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Perubahan Iklim dan Kebencanaan",
      "Rubrik Proyek Peta Rawan Bencana"
    ]
  },
  "Materi 5": {
    "topik": "Kewilayahan dan Pembangunan serta Kerja Sama Antarnegara",
    "sub_materi_essensial": [
      "Konsep Wilayah dan Teori Pengembangan Wilayah",
      "Pengembangan Desa dan Kota serta Tata Ruang",
      "Pembangunan Wilayah dan Revolusi Industri 4.0",
      "Ketimpangan Pembangunan dan Kesejahteraan Penduduk",
      "Kerja Sama Antarnegara dan Geopolitik Indonesia",
      "Kerja Sama Indonesia di Kancah Internasional dan Ketahanan Wilayah"
    ],
    "buku": {
      "Kerja Sama Antarnegara dan Geopolitik Indonesia": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Dinamika Kerja Sama Antarnegara dan Pengaruhnya terhadap Ketahanan Wilayah Indonesia (§A Kerja Sama Antarnegara; §B Geopolitik Indonesia sebagai Potensi Menjalin Kerja Sama Internasional)"
        ]
      },
      "Kerja Sama Indonesia di Kancah Internasional dan Ketahanan Wilayah": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Dinamika Kerja Sama Antarnegara dan Pengaruhnya terhadap Ketahanan Wilayah Indonesia (§C Kerja Sama Indonesia dalam Kancah Internasional; §D Pengaruh Kerja Sama Antarnegara terhadap Ketahanan Wilayah)"
        ]
      },
      "Ketimpangan Pembangunan dan Kesejahteraan Penduduk": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Pembangunan Wilayah, Revolusi Industri, dan Pengaruhnya terhadap Ruang Muka Bumi dan Kesejahteraan (§C Kesejahteraan Penduduk sebagai Hasil Pembangunan; §D Pengaruh Pembangunan Wilayah dan Revolusi Industri terhadap Kesejahteraan; ketimpangan dibahas di §A dan §D)"
        ]
      },
      "Konsep Wilayah dan Teori Pengembangan Wilayah": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Pengembangan Wilayah, Tata Ruang, dan Pengaruhnya terhadap Kebahagiaan (§A Pengembangan Wilayah: teori kutub pertumbuhan, teori lokasi, teori agropolitan)"
        ]
      },
      "Pembangunan Wilayah dan Revolusi Industri 4.0": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Pembangunan Wilayah, Revolusi Industri, dan Pengaruhnya terhadap Ruang Muka Bumi dan Kesejahteraan (§A Pengertian, Paradigma, Pendekatan, dan Indikator Pembangunan; §B Revolusi Industri 4.0 dan Masyarakat 5.0)"
        ]
      },
      "Pengembangan Desa dan Kota serta Tata Ruang": {
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Pengembangan Wilayah, Tata Ruang, dan Pengaruhnya terhadap Kebahagiaan (§B Pengembangan Desa dan Kota; §C Tata Ruang dan Dinamikanya dalam Pembangunan Wilayah)"
        ]
      }
    },
    "cp_target": "Memahami kewilayahan dan pembangunan serta kerja sama antarnegara",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kreativitas",
      "Kolaborasi"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Teori Pengembangan Wilayah",
      "Diskusi Studi Kasus Ketimpangan Pembangunan"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Kerja Sama Antarnegara",
      "Rubrik Proyek Analisis Pembangunan Wilayah"
    ]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

Buku yang dipakai:
- Kelas XI — "Geografi untuk SMA/MA Kelas XI (Edisi Revisi)" (Budi Handoyo & Nisa Maulia; Edisi Revisi 2024; ISBN 978-623-388-192-0 (jil. 1 PDF); xvi, 272 hlm; 4 bab).
- Kelas XII — "Geografi untuk SMA/MA Kelas XII" (Budi Handoyo; Cetakan Pertama 2022; ISBN 978-602-244-845-7 (no. jil. lengkap) / 978-602-427-914-1 (jil. 2); xii, 276 hlm; 3 bab). Catatan edisi: tidak ada Edisi Revisi Buku XII di katalog SIBI maupun sumber lain — Cetakan Pertama 2022 adalah edisi terbaru yang tersedia.

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| GEO-01 Keuntungan Posisi Strategis Wilayah Indonesia dalam Aspek Keruangan dan SDA | Letak Astronomis, Geografis, dan Geologis Indonesia | XI | Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§A Letak Indonesia Secara Astronomis, Geografis, dan Geologis) |
| GEO-01 Keuntungan Posisi Strategis Wilayah Indonesia dalam Aspek Keruangan dan SDA | Poros Maritim Dunia dan Jalur Perdagangan Dunia | XI | Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§A; Poros Maritim disebut di §A dan glosarium; jalur perdagangan dibahas singkat — pendalaman dari CP/Panduan) |
| GEO-01 Keuntungan Posisi Strategis Wilayah Indonesia dalam Aspek Keruangan dan SDA | Persebaran dan Potensi Sumber Daya Alam Indonesia | XI | Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§B Potensi Sumber Daya Alam Indonesia dan Pengaruhnya terhadap Kehidupan) |
| GEO-01 Keuntungan Posisi Strategis Wilayah Indonesia dalam Aspek Keruangan dan SDA | Potensi Sumber Daya Perikanan Indonesia | XI | Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§B: potensi perikanan) |
| GEO-01 Keuntungan Posisi Strategis Wilayah Indonesia dalam Aspek Keruangan dan SDA | Energi Terbarukan dan Pariwisata Berkelanjutan | XI | Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§B: energi terbarukan dan pariwisata berkelanjutan) |
| GEO-01 Keuntungan Posisi Strategis Wilayah Indonesia dalam Aspek Keruangan dan SDA | Komoditas Unggulan dan Geopolitik Perbatasan | XI | Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§B: komoditas ekspor disebut sepintas; geopolitik perbatasan tidak ada bagian khusus — dari CP/Panduan) |
| GEO-02 Pola Keanekaragaman Hayati di Indonesia dan Dunia | Keragaman Flora dan Fauna Indonesia | XI | Buku XI Bab 2 — Keragaman Hayati Indonesia dan Dunia (§A Keragaman Flora dan Fauna Indonesia) |
| GEO-02 Pola Keanekaragaman Hayati di Indonesia dan Dunia | Sebaran Flora dan Fauna Dunia dan Indonesia | XI | Buku XI Bab 2 — Keragaman Hayati Indonesia dan Dunia (§B Sebaran Flora Fauna Dunia dan Indonesia; §C Sebaran Flora dan Fauna di Indonesia) |
| GEO-02 Pola Keanekaragaman Hayati di Indonesia dan Dunia | Faktor-Faktor yang Mempengaruhi Sebaran Flora dan Fauna | XI | Buku XI Bab 2 — Keragaman Hayati Indonesia dan Dunia (§D Faktor-Faktor yang Mempengaruhi Sebaran Flora dan Fauna) |
| GEO-02 Pola Keanekaragaman Hayati di Indonesia dan Dunia | Manfaat Flora dan Fauna dan Konsep Rantai Makanan | XI | Buku XI Bab 2 — Keragaman Hayati Indonesia dan Dunia (§E Manfaat Flora dan Fauna untuk Kesejahteraan; konsep rantai makanan hanya disebut sepintas — dari CP/Panduan) |
| GEO-02 Pola Keanekaragaman Hayati di Indonesia dan Dunia | Pelestarian Flora dan Fauna dan Kawasan Lindung | XI | Buku XI Bab 2 — Keragaman Hayati Indonesia dan Dunia (§F Pelestarian Flora dan Fauna untuk Kesejahteraan Manusia; §G Metode Pelestarian Flora dan Fauna; kawasan lindung hanya disebut sepintas — dari CP/Panduan) |
| GEO-03 Dinamika Kependudukan | Lingkungan sebagai Habitat Hidup Berkelanjutan | XI | Buku XI Bab 3 — Lingkungan dan Kependudukan (§A Lingkungan sebagai Habitat Hidup Berkelanjutan) |
| GEO-03 Dinamika Kependudukan | Sebaran dan Dinamika Penduduk Indonesia | XI | Buku XI Bab 3 — Lingkungan dan Kependudukan (§B Penduduk sebagai Sumberdaya Manusia: dinamika dan pertumbuhan penduduk) |
| GEO-03 Dinamika Kependudukan | Struktur Penduduk dan Piramida Penduduk | XI | Buku XI Bab 3 — Lingkungan dan Kependudukan (§B: komposisi dan piramida penduduk) |
| GEO-03 Dinamika Kependudukan | Bonus Demografi dan Transisi Demografi | XI | Tidak ada bab khusus — lihat §1.6 |
| GEO-03 Dinamika Kependudukan | Tata Kota, Permukiman Kumuh, dan Peningkatan Kualitas Penduduk | XI | Buku XI Bab 3 — Lingkungan dan Kependudukan (§B: kualitas penduduk; permukiman kumuh dan tata kota tidak ada bagian khusus — dari CP/Panduan) |
| GEO-04 Perubahan Iklim, Kebencanaan, dan Lingkungan Hidup | Perubahan Iklim dan Pemanasan Global | XI | Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (§A Perubahan Iklim; §B Pemanasan Global sebagai Penyebab Perubahan Iklim) |
| GEO-04 Perubahan Iklim, Kebencanaan, dan Lingkungan Hidup | Dampak Perubahan Iklim terhadap Wilayah Indonesia | XI | Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (§C Pengaruh Perubahan Iklim Global terhadap Wilayah Indonesia) |
| GEO-04 Perubahan Iklim, Kebencanaan, dan Lingkungan Hidup | Permasalahan Lingkungan Hidup dan Pemantauan Polusi | XI | Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (dampak terhadap lingkungan di §C; pemantauan polusi dan pengukuran kualitas lingkungan tidak ada bagian khusus — dari CP/Panduan) |
| GEO-04 Perubahan Iklim, Kebencanaan, dan Lingkungan Hidup | Jenis Bencana dan Peta Rawan Bencana | XI | Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (§D Kebencanaan, Mitigasi, dan Adaptasi Bencana: jenis-jenis bencana) |
| GEO-04 Perubahan Iklim, Kebencanaan, dan Lingkungan Hidup | Mitigasi Bencana, Sistem Peringatan Dini, dan Simulasi Evakuasi | XI | Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (§D: mitigasi bencana, sistem peringatan dini, evakuasi) |
| GEO-04 Perubahan Iklim, Kebencanaan, dan Lingkungan Hidup | Adaptasi Perubahan Iklim, Green City, dan Kampanye Lingkungan | XI | Buku XI Bab 4 — Perubahan Iklim dan Kebencanaan (§D: adaptasi bencana; konsep green city dan kampanye tidak ada bagian khusus — dari CP/Panduan) |
| GEO-05 Kewilayahan dan Pembangunan serta Kerja Sama Antarnegara | Konsep Wilayah dan Teori Pengembangan Wilayah | XII | Buku XII Bab 1 — Pengembangan Wilayah, Tata Ruang, dan Pengaruhnya terhadap Kebahagiaan (§A Pengembangan Wilayah: teori kutub pertumbuhan, teori lokasi, teori agropolitan) |
| GEO-05 Kewilayahan dan Pembangunan serta Kerja Sama Antarnegara | Pengembangan Desa dan Kota serta Tata Ruang | XII | Buku XII Bab 1 — Pengembangan Wilayah, Tata Ruang, dan Pengaruhnya terhadap Kebahagiaan (§B Pengembangan Desa dan Kota; §C Tata Ruang dan Dinamikanya dalam Pembangunan Wilayah) |
| GEO-05 Kewilayahan dan Pembangunan serta Kerja Sama Antarnegara | Pembangunan Wilayah dan Revolusi Industri 4.0 | XII | Buku XII Bab 2 — Pembangunan Wilayah, Revolusi Industri, dan Pengaruhnya terhadap Ruang Muka Bumi dan Kesejahteraan (§A Pengertian, Paradigma, Pendekatan, dan Indikator Pembangunan; §B Revolusi Industri 4.0 dan Masyarakat 5.0) |
| GEO-05 Kewilayahan dan Pembangunan serta Kerja Sama Antarnegara | Ketimpangan Pembangunan dan Kesejahteraan Penduduk | XII | Buku XII Bab 2 — Pembangunan Wilayah, Revolusi Industri, dan Pengaruhnya terhadap Ruang Muka Bumi dan Kesejahteraan (§C Kesejahteraan Penduduk sebagai Hasil Pembangunan; §D Pengaruh Pembangunan Wilayah dan Revolusi Industri terhadap Kesejahteraan; ketimpangan dibahas di §A dan §D) |
| GEO-05 Kewilayahan dan Pembangunan serta Kerja Sama Antarnegara | Kerja Sama Antarnegara dan Geopolitik Indonesia | XII | Buku XII Bab 3 — Dinamika Kerja Sama Antarnegara dan Pengaruhnya terhadap Ketahanan Wilayah Indonesia (§A Kerja Sama Antarnegara; §B Geopolitik Indonesia sebagai Potensi Menjalin Kerja Sama Internasional) |
| GEO-05 Kewilayahan dan Pembangunan serta Kerja Sama Antarnegara | Kerja Sama Indonesia di Kancah Internasional dan Ketahanan Wilayah | XII | Buku XII Bab 3 — Dinamika Kerja Sama Antarnegara dan Pengaruhnya terhadap Ketahanan Wilayah Indonesia (§C Kerja Sama Indonesia dalam Kancah Internasional; §D Pengaruh Kerja Sama Antarnegara terhadap Ketahanan Wilayah) |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas).
- **Sub-materi tanpa bab khusus:** Bonus Demografi dan Transisi Demografi — frasa "bonus demografi" dan "transisi demografi" tidak muncul sama sekali di Buku XI; TP-nya dirancang dari CP/Panduan sebagai materi ajar (keputusan yang sama seperti pola SMP).
- **Cakupan bab sebagian:** (a) Manfaat Flora dan Fauna dan Konsep Rantai Makanan — konsep rantai makanan hanya disebut sepintas satu kali di Bab 2 XI; (b) Pelestarian Flora dan Fauna dan Kawasan Lindung — "kawasan lindung" hanya disebut sepintas satu kali di Bab 2 XI; (c) Permasalahan Lingkungan Hidup dan Pemantauan Polusi — "polusi" hanya disebut sepintas di Buku XI tanpa bagian khusus, pengukuran kualitas lingkungan tidak ada bagiannya; (d) Adaptasi Perubahan Iklim, Green City, dan Kampanye Lingkungan — konsep "green city"/"kota hijau" tidak muncul sama sekali di Buku XI; (e) Tata Kota, Permukiman Kumuh, dan Peningkatan Kualitas Penduduk — "permukiman kumuh" tidak muncul sama sekali di Buku XI; (f) Komoditas Unggulan dan Geopolitik Perbatasan — "komoditas unggulan" sebagai frasa tidak muncul di Buku XI dan "geopolitik" tidak muncul sama sekali di Buku XI (dibahas di Buku XII Bab 3 §B). TP untuk bagian-bagian ini diajarkan dari CP/Panduan — jangan klaim bab itu mengajarkan seluruh sub-materi.
- **Teori pusat-pinggiran tidak ada di Buku XII:** teori pusat-pinggiran (core-periphery) yang disebut Panduan (hlm. 30) tidak muncul sebagai istilah di Buku XII; TP memakai teori itu dari CP/Panduan, sementara ketimpangan dan kesejahteraan dibahas di Bab 2 §A, §C, dan §D.
- **Nama sub-materi mengikuti Panduan, nama bab mengikuti buku:** "Dinamika Kependudukan" (Panduan: bagian "Geografi Penduduk", Gambar 2: "Dinamika Kependudukan"); "Perubahan Iklim, Kebencanaan, dan Lingkungan Hidup" (Gambar 2: "Isu Perubahan Iklim Kebencanaan dan Lingkungan Hidup"); "Kewilayahan dan Pembangunan serta Kerja Sama Antarnegara" (Gambar 2: "Konsep Kewilayahan dan Pembangunan serta Kerjasama antar negara").

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu ilmiah (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan ilmiah, atau penyusunan hipotesis.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan hening cipta, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep geografi dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksperimen dengan alat sekitar, pemodelan geospasial, atau investigasi isu sosial-ekologis (misalnya perubahan iklim, krisis energi, atau kebencanaan).<br>- Menjawab tantangan riil dunia profesional (misal: berperan sebagai perencana wilayah atau analis geospasial). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi geospasial, praktik pemetaan, atau permainan peran (role-play).<br>- Pembuatan produk kreatif berkelompok (poster digital Canva, video Reels pendek, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Geografi |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan geografis dari berbagai sumber.<br>4. Murid mengorganisasikan informasi sains dasar secara mandiri. | - *"Amati video banjir rob di pesisir ini. Apa yang kalian rasakan? Mengapa air laut bisa masuk ke permukiman?"*<br>- *"Mari kita identifikasi variabel-variabel apa saja yang memengaruhi persebaran penduduk di suatu wilayah."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep geografi ke dalam situasi geografis baru atau nyata.<br>2. Melakukan praktik eksperimental pemecahan masalah / penyelidikan ilmiah.<br>3. Berpikir kritis mengolah data eksperimen (tabel/grafik) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan data curah hujan dan kepadatan penduduk ini untuk memodelkan pola persebaran penduduk di wilayah kalian!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 aksi praktis mengurangi sampah plastik di lingkungan kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen geografis pada postermu!"*<br>- *"Tuliskan komitmen harian kalian untuk menekan emisi karbon rumah di selembar daun kertas, lalu gantungkan di Pohon Komitmen Kelas!"* |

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
         - Praktikum fisik/kinestetik
         - Uji hipotesis kolaboratif
         - Menemukan pola geografis (Aha! Moment)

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
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui pemecahan masalah geografis nyata atau kreasi aksi sosial-ekologis, dengan TP terakhir menekankan refleksi dan aksi nyata.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: Geografi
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
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD penyelidikan kontekstual lengkap dengan identitas kelompok, petunjuk praktikum, alur pengumpulan data, tabel pengamatan geografis, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan penggunaan peta dan data geospasial).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk geografis murid mencakup akurasi ilmu geografi, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis data/grafik riil atau studi kasus sosial-ekologis, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis geografis yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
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
import databaseGeografi from './geografi_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databaseGeografi[topikKey]) {
      setProfilCentang(databaseGeografi[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databaseGeografi).map((key) => (
          <option key={key} value={key}>{databaseGeografi[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databaseGeografi[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databaseGeografi[selectedTopik].cp_target : ''} rows="3" />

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
    Mata Pelajaran: Geografi SMA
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
