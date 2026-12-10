# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — KIMIA SMA FASE F
## Panduan Konfigurasi Sistem, Database Fase F Kimia, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran Kimia 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum Kimia Fase F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP Kimia Fase F dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025, Lampiran II Bagian IX (ekstraksi resmi `research/cp-per-mapel/cp-kimia.md`, baris 5995–6217 teks 046, hlm. PDF 166–172); materi KIM-01 s.d. KIM-08 mengikuti Pemetaan Materi Esensial Panduan Mata Pelajaran Kimia 2025 (Tabel 2, hlm. 15–16); pembagian kelas mengikuti contoh Alur Tujuan Pembelajaran Panduan Kimia 2025 (Tabel 3, hlm. 64–65): Kelas XI = struktur atom, ikatan kimia, termokimia, laju reaksi, kesetimbangan kimia; Kelas XII = larutan, sel elektrokimia, senyawa karbon dan makromolekul; referensi bab dari Buku Siswa Kimia XI (Ramli, Saridewi, Budhi & Suhendar, Cetakan Pertama 2022, ISBN 978-602-427-923-3 (jil. 1), xiv, 226 hlm, 7 bab) dan XII (Yuliani, Dianhar & Suhendar, 2022, ISBN 978-602-427-968-4 (jil. 2), xiv, 210 hlm, 4 bab) — daftar isi kedua buku diverifikasi dari isi buku. **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"Kimia"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. Kimia Fase F hanya Kelas XI dan XII.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 8 Materi Pokok Fase F Kimia (lihat Database di Bagian 2).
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

## 2. DATABASE UTUH FASE F KIMIA & INTEGRASI CP
*(Sumber Grounding: Panduan Mata Pelajaran Kimia 2025 & Analisis CP — CP dikutip verbatim dari SK 046/H/KR/2025, Lampiran II Bagian IX)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Struktur Atom",
    "sub_materi_essensial": [
      "Konfigurasi Elektron menurut Model Atom Bohr dan Mekanika Kuantum",
      "Sistem Periodik Unsur",
      "Sifat Periodik Unsur"
    ],
    "buku": {
      "Konfigurasi Elektron menurut Model Atom Bohr dan Mekanika Kuantum": {
        "XI": ["Buku XI Bab 1 — Struktur Atom dan Sistem Periodik Unsur"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Sistem Periodik Unsur": {
        "XI": ["Buku XI Bab 1 — Struktur Atom dan Sistem Periodik Unsur"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Sifat Periodik Unsur": {
        "XI": ["Buku XI Bab 1 — Struktur Atom dan Sistem Periodik Unsur"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid menganalisis hubungan struktur atom dengan sistem periodik unsur.",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kemandirian", "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa"],
    "suggested_asesmen_formatif": ["Lembar Kerja Konfigurasi Elektron dan Sistem Periodik Unsur", "Observasi Diskusi Pola Sifat Periodik"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Hubungan Struktur Atom dan Sifat Unsur", "Rubrik Presentasi Tabel Periodik Unsur"]
  },
  "Materi 2": {
    "topik": "Ikatan Kimia, Bentuk Molekul, dan Gaya Intermolekuler",
    "sub_materi_essensial": [
      "Ikatan Ion",
      "Ikatan Kovalen",
      "Ikatan Logam",
      "Bentuk Molekul",
      "Gaya Intermolekuler"
    ],
    "buku": {
      "Ikatan Ion": {
        "XI": ["Buku XI Bab 2 — Ikatan Kimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Ikatan Kovalen": {
        "XI": ["Buku XI Bab 2 — Ikatan Kimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Ikatan Logam": {
        "XI": ["Buku XI Bab 2 — Ikatan Kimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Bentuk Molekul": {
        "XI": ["Buku XI Bab 2 — Ikatan Kimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gaya Intermolekuler": {
        "XI": ["Buku XI Bab 2 — Ikatan Kimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid membandingkan jenis ikatan kimia serta kaitannya dengan bentuk molekul dan gaya intermolekuler dalam memprediksi sifat fisik materi.",
    "suggested_profil": ["Penalaran Kritis", "Kolaborasi", "Komunikasi", "Kreativitas"],
    "suggested_asesmen_formatif": ["Lembar Kerja Struktur Lewis dan Bentuk Molekul", "Penilaian Kinerja Pemodelan Molekul"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Ikatan Kimia dan Sifat Materi", "Rubrik Proyek Model Molekul"]
  },
  "Materi 3": {
    "topik": "Termokimia",
    "sub_materi_essensial": [
      "Proses Endotermik dan Eksotermik",
      "Persamaan Termokimia",
      "Perubahan Entalpi Standar Reaksi Kimia"
    ],
    "buku": {
      "Proses Endotermik dan Eksotermik": {
        "XI": ["Buku XI Bab 5 — Termokimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Persamaan Termokimia": {
        "XI": ["Buku XI Bab 5 — Termokimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Perubahan Entalpi Standar Reaksi Kimia": {
        "XI": ["Buku XI Bab 5 — Termokimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid mengaitkan perubahan entalpi standar dari suatu reaksi kimia dengan sumber energi yang ada di lingkungan sekitar.",
    "suggested_profil": ["Penalaran Kritis", "Kewargaan", "Komunikasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["Laporan Praktikum Kalorimetri", "Lembar Kerja Perhitungan Perubahan Entalpi"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Bahan Bakar dan Energi", "Rubrik Proyek Kampanye Hemat Energi"]
  },
  "Materi 4": {
    "topik": "Laju Reaksi",
    "sub_materi_essensial": [
      "Laju Reaksi",
      "Faktor yang Memengaruhi Laju Reaksi",
      "Hukum Laju Reaksi"
    ],
    "buku": {
      "Laju Reaksi": {
        "XI": ["Buku XI Bab 6 — Kinetika Kimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Faktor yang Memengaruhi Laju Reaksi": {
        "XI": ["Buku XI Bab 6 — Kinetika Kimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Hukum Laju Reaksi": {
        "XI": ["Buku XI Bab 6 — Kinetika Kimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid menganalisis faktor-faktor yang mempengaruhi laju reaksi.",
    "suggested_profil": ["Penalaran Kritis", "Kolaborasi", "Komunikasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["Penilaian Kinerja Praktikum Laju Reaksi", "Lembar Kerja Analisis Data Laju Reaksi"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Faktor Laju Reaksi dalam Industri", "Rubrik Laporan Penyelidikan Laju Reaksi"]
  },
  "Materi 5": {
    "topik": "Kesetimbangan Kimia",
    "sub_materi_essensial": [
      "Kesetimbangan Dinamis",
      "Tetapan Kesetimbangan",
      "Pergeseran Kesetimbangan",
      "Kesetimbangan Asam-Basa",
      "Kesetimbangan Kelarutan"
    ],
    "buku": {
      "Kesetimbangan Dinamis": {
        "XI": ["Buku XI Bab 7 — Kesetimbangan Kimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Tetapan Kesetimbangan": {
        "XI": ["Buku XI Bab 7 — Kesetimbangan Kimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Pergeseran Kesetimbangan": {
        "XI": ["Buku XI Bab 7 — Kesetimbangan Kimia"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Kesetimbangan Asam-Basa": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Kesetimbangan Kelarutan": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid menganalisis kesetimbangan kimia dan penerapannya.",
    "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kolaborasi", "Komunikasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Perhitungan Tetapan Kesetimbangan", "Observasi Praktikum Pergeseran Kesetimbangan"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Kesetimbangan dalam Industri", "Rubrik Esai Asas Le Chatelier"]
  },
  "Materi 6": {
    "topik": "Larutan",
    "sub_materi_essensial": [
      "Daya Hantar Listrik",
      "Sifat Koligatif Larutan"
    ],
    "buku": {
      "Daya Hantar Listrik": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 2 — Elektrokimia (sub-bab A Elektrolit)"]
      },
      "Sifat Koligatif Larutan": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 1 — Larutan dan Koloid (sub-bab D Sifat Koligatif Larutan)"]
      }
    },
    "cp_target": "Murid menjelaskan daya hantar listrik dan sifat koligatif larutan.",
    "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Kolaborasi", "Kesehatan"],
    "suggested_asesmen_formatif": ["Penilaian Kinerja Praktikum Daya Hantar Listrik", "Lembar Kerja Perhitungan Sifat Koligatif"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Sifat Koligatif dalam Kehidupan Sehari-hari", "Rubrik Proyek Pembuatan Larutan"]
  },
  "Materi 7": {
    "topik": "Sel Elektrokimia",
    "sub_materi_essensial": [
      "Reaksi Redoks",
      "Sel Volta",
      "Sel Elektrolisis"
    ],
    "buku": {
      "Reaksi Redoks": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 2 — Elektrokimia (sub-bab B Reaksi Redoks)"]
      },
      "Sel Volta": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 2 — Elektrokimia (sub-bab C Sel Elektrokimia)"]
      },
      "Sel Elektrolisis": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 2 — Elektrokimia (sub-bab C Sel Elektrokimia)"]
      }
    },
    "cp_target": "Murid menjelaskan sel elektrokimia dalam kehidupan sehari-hari.",
    "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kolaborasi", "Komunikasi"],
    "suggested_asesmen_formatif": ["Penilaian Kinerja Praktikum Sel Volta", "Lembar Kerja Perhitungan Potensial Sel"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Sel Elektrokimia dalam Kehidupan Sehari-hari", "Rubrik Proyek Sel Volta Sederhana"]
  },
  "Materi 8": {
    "topik": "Senyawa Karbon dan Turunannya",
    "sub_materi_essensial": [
      "Hidrokarbon",
      "Gugus Fungsi Senyawa Organik",
      "Makromolekul"
    ],
    "buku": {
      "Hidrokarbon": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gugus Fungsi Senyawa Organik": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 3 — Gugus Fungsi dalam Senyawa Karbon"]
      },
      "Makromolekul": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 4 — Makromolekul Organik"]
      }
    },
    "cp_target": "Murid menjelaskan senyawa karbon dan makromolekul.",
    "suggested_profil": ["Penalaran Kritis", "Kewargaan", "Komunikasi", "Kreativitas"],
    "suggested_asesmen_formatif": ["Lembar Kerja Tata Nama Senyawa Organik", "Observasi Diskusi Dampak Plastik"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Senyawa Karbon dan Lingkungan", "Rubrik Proyek Kampanye Kurangi Plastik"]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

Buku yang dipakai:
- Kelas XI — "Kimia untuk SMA/MA Kelas XI" (Munasprianto Ramli, Nanda Saridewi, Tiktik Mustika Budhi, Aang Suhendar; Cetakan Pertama 2022; ISBN 978-602-427-923-3 (jil. 1); xiv, 226 hlm; 7 bab).
- Kelas XII — "Kimia untuk SMA/MA Kelas XII" (Galuh Yuliani, Hanhan Dianhar, Aang Suhendar; Cetakan Pertama 2022; ISBN 978-602-427-968-4 (jil. 2); xiv, 210 hlm; 4 bab).

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| KIM-01 Struktur Atom | Konfigurasi Elektron menurut Model Atom Bohr dan Mekanika Kuantum | XI | Buku XI Bab 1 — Struktur Atom dan Sistem Periodik Unsur |
| KIM-01 Struktur Atom | Sistem Periodik Unsur | XI | Buku XI Bab 1 — Struktur Atom dan Sistem Periodik Unsur |
| KIM-01 Struktur Atom | Sifat Periodik Unsur | XI | Buku XI Bab 1 — Struktur Atom dan Sistem Periodik Unsur |
| KIM-02 Ikatan Kimia, Bentuk Molekul, dan Gaya Intermolekuler | Ikatan Ion | XI | Buku XI Bab 2 — Ikatan Kimia |
| KIM-02 Ikatan Kimia, Bentuk Molekul, dan Gaya Intermolekuler | Ikatan Kovalen | XI | Buku XI Bab 2 — Ikatan Kimia |
| KIM-02 Ikatan Kimia, Bentuk Molekul, dan Gaya Intermolekuler | Ikatan Logam | XI | Buku XI Bab 2 — Ikatan Kimia |
| KIM-02 Ikatan Kimia, Bentuk Molekul, dan Gaya Intermolekuler | Bentuk Molekul | XI | Buku XI Bab 2 — Ikatan Kimia |
| KIM-02 Ikatan Kimia, Bentuk Molekul, dan Gaya Intermolekuler | Gaya Intermolekuler | XI | Buku XI Bab 2 — Ikatan Kimia |
| KIM-03 Termokimia | Proses Endotermik dan Eksotermik | XI | Buku XI Bab 5 — Termokimia |
| KIM-03 Termokimia | Persamaan Termokimia | XI | Buku XI Bab 5 — Termokimia |
| KIM-03 Termokimia | Perubahan Entalpi Standar Reaksi Kimia | XI | Buku XI Bab 5 — Termokimia |
| KIM-04 Laju Reaksi | Laju Reaksi | XI | Buku XI Bab 6 — Kinetika Kimia |
| KIM-04 Laju Reaksi | Faktor yang Memengaruhi Laju Reaksi | XI | Buku XI Bab 6 — Kinetika Kimia |
| KIM-04 Laju Reaksi | Hukum Laju Reaksi | XI | Buku XI Bab 6 — Kinetika Kimia |
| KIM-05 Kesetimbangan Kimia | Kesetimbangan Dinamis | XI | Buku XI Bab 7 — Kesetimbangan Kimia |
| KIM-05 Kesetimbangan Kimia | Tetapan Kesetimbangan | XI | Buku XI Bab 7 — Kesetimbangan Kimia |
| KIM-05 Kesetimbangan Kimia | Pergeseran Kesetimbangan | XI | Buku XI Bab 7 — Kesetimbangan Kimia |
| KIM-05 Kesetimbangan Kimia | Kesetimbangan Asam-Basa | XI | Tidak ada bab khusus — lihat §1.6 |
| KIM-05 Kesetimbangan Kimia | Kesetimbangan Kelarutan | XI | Tidak ada bab khusus — lihat §1.6 |
| KIM-06 Larutan | Daya Hantar Listrik | XII | Buku XII Bab 2 — Elektrokimia (sub-bab A Elektrolit) |
| KIM-06 Larutan | Sifat Koligatif Larutan | XII | Buku XII Bab 1 — Larutan dan Koloid (sub-bab D Sifat Koligatif Larutan) |
| KIM-07 Sel Elektrokimia | Reaksi Redoks | XII | Buku XII Bab 2 — Elektrokimia (sub-bab B Reaksi Redoks) |
| KIM-07 Sel Elektrokimia | Sel Volta | XII | Buku XII Bab 2 — Elektrokimia (sub-bab C Sel Elektrokimia) |
| KIM-07 Sel Elektrokimia | Sel Elektrolisis | XII | Buku XII Bab 2 — Elektrokimia (sub-bab C Sel Elektrokimia) |
| KIM-08 Senyawa Karbon dan Turunannya | Hidrokarbon | XII | Tidak ada bab khusus — lihat §1.6 |
| KIM-08 Senyawa Karbon dan Turunannya | Gugus Fungsi Senyawa Organik | XII | Buku XII Bab 3 — Gugus Fungsi dalam Senyawa Karbon |
| KIM-08 Senyawa Karbon dan Turunannya | Makromolekul | XII | Buku XII Bab 4 — Makromolekul Organik |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas). Pembagian kelas mengikuti contoh Alur Tujuan Pembelajaran Panduan Kimia 2025 (Tabel 3, hlm. 64–65): Kelas XI = ATP 1–7 (struktur atom, ikatan kimia, termokimia, laju reaksi, kesetimbangan kimia); Kelas XII = ATP 8–10 (larutan, sel elektrokimia, senyawa karbon dan makromolekul).
- **Stoikiometri pindah ke Fase E (tidak ada di skill ini):** menurut Panduan Kimia 2025 (hlm. 16, Catatan), seluruh bahasan stoikiometri kini disampaikan di Fase E, sebelum struktur atom dan ikatan kimia. Karena itu Bab III Buku Siswa XI (Stoikiometri) TIDAK dipakai di skill ini — buku 2022 itu mendahului Panduan 2025.
- **Struktur atom pindah dari Fase E ke Fase F:** menurut Panduan Kimia 2025 (hlm. 16), materi struktur atom kini langsung terkait dengan ikatan kimia dan bentuk molekul di Fase F. Pendidik di Fase F perlu berkoordinasi dengan pendidik Fase E dan melakukan asesmen awal untuk memastikan penguasaan murid terhadap stoikiometri dan struktur atom sebelum memulai KIM-01.
- **Sub-materi tanpa bab khusus:** Kesetimbangan Asam-Basa, Kesetimbangan Kelarutan, Hidrokarbon — tidak ada bab khusus di Buku Siswa kelasnya; TP-nya dirancang dari CP/Panduan sebagai materi ajar (keputusan yang sama seperti pola SMP).
- **Bahan rujukan (bukan Bab pemetaan):** Kesetimbangan Asam-Basa dan Kesetimbangan Kelarutan dibahas rinci di Buku XII Bab 1 sub-bab C (Kesetimbangan dalam Larutan) — dapat dipakai sebagai bahan rujukan untuk kedua sub-materi Kelas XI itu. Hidrokarbon dibahas di Buku XI Bab IV — dapat dipakai sebagai bahan rujukan untuk sub-materi Hidrokarbon Kelas XII. Rujukan ini TIDAK ditulis sebagai Bab pemetaan di dokumen RPM; yang ditulis di "Rujukan Buku" adalah penanda "(Kelas XI — tidak ada bab khusus)" atau "(Kelas XII — tidak ada bab khusus)".
- **Daya Hantar Listrik dirujuk ke Bab 2 XII:** pembahasan daya hantar listrik larutan elektrolit ada di Buku XII Bab 2 sub-bab A (Elektrolit), bukan di Bab 1 — karena itu pemetaannya ke Bab 2.
- **Nama sub-materi mengikuti Panduan, nama bab mengikuti buku:** "Sel Elektrokimia" (Panduan §7: "Konsep Redoks dan Sel Elektrokimia"); "Kinetika Kimia" adalah judul Bab 6 Buku XI untuk materi Laju Reaksi; "Gaya Intermolekuler" merujuk Bab 2 XI sub-bab F (Ikatan Antarmolekul); "Makromolekul" mencakup polimer, karbohidrat, protein, dan lemak sesuai Panduan §8, sedangkan benzena dan turunannya hanya pengayaan (Panduan §8) sehingga tidak menjadi sub-materi tersendiri; koloid (Buku XII Bab 1 sub-bab E) tidak masuk CP Kimia Fase F sehingga tidak menjadi sub-materi.

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu ilmiah (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan ilmiah, atau penyusunan hipotesis.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan hening cipta, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep kimia dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksperimen dengan alat sekitar, pemodelan molekul, atau investigasi isu sosial-ekologis (misalnya perubahan iklim, krisis energi, atau keselamatan bahan kimia).<br>- Menjawab tantangan riil dunia profesional (misal: berperan sebagai analis laboratorium atau perancang larutan penyangga). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi kimia, praktikum laboratorium, atau permainan peran (role-play).<br>- Pembuatan produk kreatif berkelompok (poster digital Canva, video Reels pendek, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Kimia |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan kimia dari berbagai sumber.<br>4. Murid mengorganisasikan informasi sains dasar secara mandiri. | - *"Amati perubahan warna larutan ini. Apa yang kalian rasakan? Mengapa warnanya bisa berubah seperti itu?"*<br>- *"Mari kita identifikasi variabel-variabel apa saja yang memengaruhi cepat lambatnya suatu reaksi."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep kimia ke dalam situasi kimia baru atau nyata.<br>2. Melakukan praktik eksperimental pemecahan masalah / penyelidikan ilmiah.<br>3. Berpikir kritis mengolah data eksperimen (tabel/grafik) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan data konsentrasi dan waktu reaksi ini untuk menentukan orde reaksinya!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 aksi praktis mengurangi sampah plastik di sekolah kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen kimia pada postermu!"*<br>- *"Tuliskan komitmen harian kalian untuk mengurangi penggunaan plastik sekali pakai di selembar daun kertas, lalu gantungkan di Pohon Komitmen Kelas!"* |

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
         - Praktikum kimia/laboratorium
         - Uji hipotesis kolaboratif
         - Menemukan pola kimia (Aha! Moment)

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
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui pemecahan masalah kimia nyata atau kreasi aksi sosial-ekologis, dengan TP terakhir menekankan refleksi dan aksi nyata.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: Kimia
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
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD eksperimen kontekstual lengkap dengan identitas kelompok, petunjuk praktikum, alur pengumpulan data, tabel pengamatan kimia, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan manipulasi alat laboratorium).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk kimia murid mencakup akurasi konsep kimia, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis data/grafik riil atau studi kasus sosial-ekologis, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis kimia yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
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
import databaseKimia from './kimia_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databaseKimia[topikKey]) {
      setProfilCentang(databaseKimia[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databaseKimia).map((key) => (
          <option key={key} value={key}>{databaseKimia[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databaseKimia[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databaseKimia[selectedTopik].cp_target : ''} rows="3" />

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
    Mata Pelajaran: Kimia SMA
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
