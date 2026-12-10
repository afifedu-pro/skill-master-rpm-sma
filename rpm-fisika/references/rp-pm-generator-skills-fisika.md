# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — FISIKA SMA FASE F
## Panduan Konfigurasi Sistem, Database Fase F Fisika, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran Fisika 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum Fisika Fase F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP Fisika Fase F dikutip verbatim dari Panduan Mata Pelajaran Fisika 2025 (Pusat Kurikulum dan Pembelajaran, berdasarkan SK Kepala BSKAP No. 046/H/KR/2025); materi FIS-01 s.d. FIS-08 mengikuti Pemetaan Materi Esensial panduan itu (hlm. 13–14); referensi bab dari Buku Siswa Fisika XI (Radjawane, Tinambunan & Jono, 2022, ISBN 978-623-472-721-0 (jil. 1)) dan XII (Sarah & Suwarma, 2022, ISBN 978-623-472-722-7 (jil. 2)) — **isi kedua buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi**; dua temuan audit: cakupan Bab 3 XI untuk Dinamika Rotasi hanya sebagian, dan Prinsip Pascal tidak ada di Bab 4 XI (lihat §1.6). **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"Fisika"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. Fisika Fase F hanya Kelas XI dan XII.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 8 Materi Pokok Fase F Fisika (lihat Database di Bagian 2).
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

## 2. DATABASE UTUH FASE F FISIKA & INTEGRASI CP
*(Sumber Grounding: Panduan Mata Pelajaran Fisika 2025 & Analisis CP — CP dikutip verbatim dari panduan)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Hubungan Gerak dan Gaya",
    "sub_materi_essensial": [
      "Vektor",
      "Gerak Lurus",
      "Gerak Parabola",
      "Gerak Melingkar",
      "Hukum Newton & Jenis Gaya",
      "Momentum & Impuls",
      "Usaha & Energi",
      "Dinamika Rotasi & Kesetimbangan Benda Tegar",
      "Gravitasi",
      "Elastisitas"
    ],
    "buku": {
      "Vektor": {
        "XI": ["Buku XI Bab 1 — Vektor"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gerak Lurus": {
        "XI": ["Buku XI Bab 2 — Kinematika"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gerak Parabola": {
        "XI": ["Buku XI Bab 2 — Kinematika"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gerak Melingkar": {
        "XI": ["Buku XI Bab 2 — Kinematika"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Hukum Newton & Jenis Gaya": {
        "XI": ["Buku XI Bab 3 — Dinamika Gerak Partikel"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Momentum & Impuls": {
        "XI": ["Buku XI Bab 3 — Dinamika Gerak Partikel"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Usaha & Energi": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Dinamika Rotasi & Kesetimbangan Benda Tegar": {
        "XI": ["Buku XI Bab 3 — Dinamika Gerak Partikel (§D Gerak Rotasi: momen gaya & momen inersia saja; momentum sudut & kesetimbangan benda tegar tidak ada bagian khusus — dari CP/Panduan)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gravitasi": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Elastisitas": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid menganalisis hubungan gerak dan gaya serta pemanfaatannya untuk menjelaskan fenomena alam, desain, atau rekayasa struktur.",
    "suggested_profil": ["Penalaran Kritis", "Kolaborasi", "Komunikasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["Penilaian Kinerja Praktikum Hukum Newton", "Lembar Kerja Analisis Diagram Benda Bebas"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Gerak dan Gaya", "Rubrik Proyek Miniatur Jembatan"]
  },
  "Materi 2": {
    "topik": "Fluida",
    "sub_materi_essensial": [
      "Fluida Statis",
      "Fluida Dinamis"
    ],
    "buku": {
      "Fluida Statis": {
        "XI": ["Buku XI Bab 4 — Fluida"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Fluida Dinamis": {
        "XI": ["Buku XI Bab 4 — Fluida"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid membuat karya yang menunjukkan penerapan hukum fluida dalam kehidupan sehari-hari.",
    "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kolaborasi", "Komunikasi"],
    "suggested_asesmen_formatif": ["Penilaian Kinerja Praktikum Fluida", "Lembar Kerja Analisis Data Aliran"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Penerapan Hukum Fluida", "Rubrik Karya Penerapan Hukum Fluida"]
  },
  "Materi 3": {
    "topik": "Kalor dan Termodinamika",
    "sub_materi_essensial": [
      "Suhu & Kalor",
      "Perpindahan Kalor",
      "Gas Ideal & Hukum Termodinamika",
      "Mesin Kalor & Pompa Kalor"
    ],
    "buku": {
      "Suhu & Kalor": {
        "XI": ["Buku XI Bab 6 — Kalor"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Perpindahan Kalor": {
        "XI": ["Buku XI Bab 6 — Kalor"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gas Ideal & Hukum Termodinamika": {
        "XI": ["Buku XI Bab 7 — Termodinamika"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Mesin Kalor & Pompa Kalor": {
        "XI": ["Buku XI Bab 7 — Termodinamika"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid menganalisis konsep kalor dan termodinamika serta penerapannya untuk mengidentifikasi fenomena perubahan iklim.",
    "suggested_profil": ["Penalaran Kritis", "Kewargaan", "Komunikasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["Laporan Kerja Ilmiah Eksperimen Kalor", "Lembar Kerja Analisis Data Perubahan Iklim"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Efisiensi Mesin Kalor", "Rubrik Kampanye Efisiensi Energi"]
  },
  "Materi 4": {
    "topik": "Gelombang",
    "sub_materi_essensial": [
      "Getaran",
      "Gelombang",
      "Gelombang Bunyi",
      "Gelombang Cahaya"
    ],
    "buku": {
      "Getaran": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gelombang": {
        "XI": ["Buku XI Bab 5 — Gelombang, Bunyi dan Cahaya"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gelombang Bunyi": {
        "XI": ["Buku XI Bab 5 — Gelombang, Bunyi dan Cahaya"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gelombang Cahaya": {
        "XI": ["Buku XI Bab 5 — Gelombang, Bunyi dan Cahaya"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid menganalisis gejala gelombang dan penerapannya dalam kehidupan sehari-hari.",
    "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kolaborasi", "Komunikasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Penyelidikan Gelombang", "Observasi Praktikum Efek Doppler"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Sifat Gelombang dan Bunyi", "Rubrik Proyek Alat Musik Sederhana"]
  },
  "Materi 5": {
    "topik": "Rangkaian Listrik",
    "sub_materi_essensial": [
      "Listrik Statis",
      "Listrik Arus Searah"
    ],
    "buku": {
      "Listrik Statis": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 1 — Listrik Statis"]
      },
      "Listrik Arus Searah": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 2 — Listrik Arus Searah"]
      }
    },
    "cp_target": "Murid mengevaluasi rangkaian listrik.",
    "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Kolaborasi", "Kesehatan"],
    "suggested_asesmen_formatif": ["Penilaian Kinerja Pembuatan Rangkaian Listrik", "Lembar Kerja Analisis Rangkaian"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Rangkaian Listrik Rumah", "Rubrik Proyek Miniatur Instalasi Listrik"]
  },
  "Materi 6": {
    "topik": "Fenomena Elektromagnetik",
    "sub_materi_essensial": [
      "Kemagnetan",
      "Induksi Elektromagnetik",
      "Arus Bolak-Balik",
      "Gelombang Elektromagnetik"
    ],
    "buku": {
      "Kemagnetan": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 3 — Kemagnetan"]
      },
      "Induksi Elektromagnetik": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 3 — Kemagnetan"]
      },
      "Arus Bolak-Balik": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 4 — Arus Bolak-Balik"]
      },
      "Gelombang Elektromagnetik": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 5 — Gelombang Elektromagnetik"]
      }
    },
    "cp_target": "Murid menganalisis fenomena elektromagnetik.",
    "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kolaborasi", "Komunikasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Penyelidikan Induksi Elektromagnetik", "Observasi Praktikum Motor Listrik"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Fenomena Elektromagnetik", "Rubrik Proyek Generator Sederhana"]
  },
  "Materi 7": {
    "topik": "Teori Dasar Fisika Modern",
    "sub_materi_essensial": [
      "Relativitas",
      "Gejala Kuantum",
      "Fisika Inti dan Radioaktivitas"
    ],
    "buku": {
      "Relativitas": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 7 — Relativitas"]
      },
      "Gejala Kuantum": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 8 — Gejala Kuantum"]
      },
      "Fisika Inti dan Radioaktivitas": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 9 — Fisika Inti dan Radioaktivitas"]
      }
    },
    "cp_target": "Murid menganalisis teori dasar fisika modern dan pengaruhnya terhadap perkembangan teknologi.",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Data Peluruhan", "Diskusi Reflektif Teori Relativitas"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Fisika Modern", "Rubrik Esai Dampak Teknologi Nuklir"]
  },
  "Materi 8": {
    "topik": "Teori Dasar Digital",
    "sub_materi_essensial": [
      "Sistem Elektronika",
      "Gerbang Logika"
    ],
    "buku": {
      "Sistem Elektronika": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 6 — Pengantar Instrumentasi Digital"]
      },
      "Gerbang Logika": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 6 — Pengantar Instrumentasi Digital"]
      }
    },
    "cp_target": "Murid menerapkan teori dasar digital dalam kehidupan sehari-hari.",
    "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kolaborasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["Penilaian Kinerja Rangkaian Gerbang Logika", "Lembar Kerja Tabel Kebenaran"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Sistem Digital", "Rubrik Proyek Rangkaian Digital Sederhana"]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

Buku yang dipakai:
- Kelas XI — "Fisika untuk SMA/MA Kelas XI" (Marianna Magdalena Radjawane, Alvius Tinambunan, Suntar Jono; Cetakan Pertama 2022; ISBN 978-623-472-721-0 (jil. 1); 226 hlm; 7 bab).
- Kelas XII — "Fisika untuk SMA/MA Kelas XII" (Lia Laela Sarah, Irma Rahma Suwarma; 2022; ISBN 978-623-472-722-7 (jil. 2); 228 hlm; 9 bab; 5 bab semester 1 + 4 bab semester 2 menurut prakata buku). Catatan ISBN: nomor 978-623-472-725-8 yang beredar di sebagian sumber adalah ISBN Buku Panduan Guru XII, bukan Buku Siswa.

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| FIS-01 Hubungan Gerak dan Gaya | Vektor (penguatan Fase E) | XI | Buku XI Bab 1 — Vektor |
| FIS-01 Hubungan Gerak dan Gaya | Gerak Lurus (penguatan Fase E) | XI | Buku XI Bab 2 — Kinematika |
| FIS-01 Hubungan Gerak dan Gaya | Gerak Parabola (penguatan Fase E) | XI | Buku XI Bab 2 — Kinematika |
| FIS-01 Hubungan Gerak dan Gaya | Gerak Melingkar (penguatan Fase E) | XI | Buku XI Bab 2 — Kinematika |
| FIS-01 Hubungan Gerak dan Gaya | Hukum Newton & Jenis Gaya | XI | Buku XI Bab 3 — Dinamika Gerak Partikel |
| FIS-01 Hubungan Gerak dan Gaya | Momentum & Impuls (pilihan — pendalaman) | XI | Buku XI Bab 3 — Dinamika Gerak Partikel |
| FIS-01 Hubungan Gerak dan Gaya | Usaha & Energi (pilihan — pendalaman) | XI | Tidak ada bab khusus — lihat §1.6 |
| FIS-01 Hubungan Gerak dan Gaya | Dinamika Rotasi & Kesetimbangan Benda Tegar (pilihan — pendalaman) | XI | Buku XI Bab 3 — Dinamika Gerak Partikel (§D Gerak Rotasi: momen gaya & momen inersia saja; momentum sudut & kesetimbangan benda tegar tidak ada bagian khusus — dari CP/Panduan) |
| FIS-01 Hubungan Gerak dan Gaya | Gravitasi (pilihan — pendalaman) | XI | Tidak ada bab khusus — lihat §1.6 |
| FIS-01 Hubungan Gerak dan Gaya | Elastisitas (pilihan — pendalaman) | XI | Tidak ada bab khusus — lihat §1.6 |
| FIS-02 Fluida | Fluida Statis | XI | Buku XI Bab 4 — Fluida |
| FIS-02 Fluida | Fluida Dinamis | XI | Buku XI Bab 4 — Fluida |
| FIS-03 Kalor dan Termodinamika | Suhu & Kalor | XI | Buku XI Bab 6 — Kalor |
| FIS-03 Kalor dan Termodinamika | Perpindahan Kalor | XI | Buku XI Bab 6 — Kalor |
| FIS-03 Kalor dan Termodinamika | Gas Ideal & Hukum Termodinamika | XI | Buku XI Bab 7 — Termodinamika |
| FIS-03 Kalor dan Termodinamika | Mesin Kalor & Pompa Kalor | XI | Buku XI Bab 7 — Termodinamika |
| FIS-04 Gelombang | Getaran | XI | Tidak ada bab khusus — lihat §1.6 |
| FIS-04 Gelombang | Gelombang | XI | Buku XI Bab 5 — Gelombang, Bunyi dan Cahaya |
| FIS-04 Gelombang | Gelombang Bunyi | XI | Buku XI Bab 5 — Gelombang, Bunyi dan Cahaya |
| FIS-04 Gelombang | Gelombang Cahaya | XI | Buku XI Bab 5 — Gelombang, Bunyi dan Cahaya |
| FIS-05 Rangkaian Listrik | Listrik Statis | XII | Buku XII Bab 1 — Listrik Statis |
| FIS-05 Rangkaian Listrik | Listrik Arus Searah | XII | Buku XII Bab 2 — Listrik Arus Searah |
| FIS-06 Fenomena Elektromagnetik | Kemagnetan | XII | Buku XII Bab 3 — Kemagnetan |
| FIS-06 Fenomena Elektromagnetik | Induksi Elektromagnetik | XII | Buku XII Bab 3 — Kemagnetan |
| FIS-06 Fenomena Elektromagnetik | Arus Bolak-Balik | XII | Buku XII Bab 4 — Arus Bolak-Balik |
| FIS-06 Fenomena Elektromagnetik | Gelombang Elektromagnetik | XII | Buku XII Bab 5 — Gelombang Elektromagnetik |
| FIS-07 Teori Dasar Fisika Modern | Relativitas (pilihan — pendalaman) | XII | Buku XII Bab 7 — Relativitas |
| FIS-07 Teori Dasar Fisika Modern | Gejala Kuantum | XII | Buku XII Bab 8 — Gejala Kuantum |
| FIS-07 Teori Dasar Fisika Modern | Fisika Inti dan Radioaktivitas (pilihan — pendalaman) | XII | Buku XII Bab 9 — Fisika Inti dan Radioaktivitas |
| FIS-08 Teori Dasar Digital | Sistem Elektronika | XII | Buku XII Bab 6 — Pengantar Instrumentasi Digital |
| FIS-08 Teori Dasar Digital | Gerbang Logika | XII | Buku XII Bab 6 — Pengantar Instrumentasi Digital |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas).
- **Penguatan Fase E (FIS-01):** Vektor, Gerak Lurus, Gerak Parabola, Gerak Melingkar — menurut Panduan Fisika 2025 (hlm. 14), materi kinematika sudah dipindahkan ke Fase E; di Fase F keempat sub-materi ini diajarkan hanya bila murid belum menguasainya di Kelas X (gerak dua dimensi sudah dikenalkan di CP IPA Fase E 2025). Bila sudah dikuasai, dilewati.
- **Pilihan — pendalaman (bertanda * di Pemetaan Materi Esensial Panduan):** Gravitasi, Momentum, Usaha dan Energi, Dinamika Rotasi dan Kesetimbangan Benda Tegar, Elastisitas, Teori Relativitas Khusus, Inti Atom dan Radioaktivitas — dipakai pendidik sebagai konteks pendalaman materi; TP-nya tetap tersedia di cache.
- **Sub-materi tanpa bab khusus:** Usaha & Energi, Gravitasi, Elastisitas, Getaran — tidak ada bab khusus di Buku Siswa XI/XII; TP-nya dirancang dari CP/Panduan sebagai materi ajar (keputusan yang sama seperti pola SMP).
- **Cakupan bab sebagian (Dinamika Rotasi & Kesetimbangan Benda Tegar):** Bab 3 XI §D Gerak Rotasi hanya membahas momen gaya & momen inersia; "momentum sudut" tidak muncul sama sekali di Buku XI dan "kesetimbangan benda tegar" tidak ada bagiannya (yang ada hanya kesetimbangan termal, Bab 6). TP tentang momentum sudut & syarat kesetimbangan benda tegar diajarkan dari CP/Panduan sebagai pendalaman — jangan klaim bab itu mengajarkan seluruh sub-materi.
- **Prinsip Pascal tidak ada di Buku XI Bab 4:** contoh perencanaan Panduan Fisika 2025 (hlm. 46–49) memakai Prinsip Pascal sebagai sub-topik Fluida, tetapi isi Bab 4 hanya memuat tekanan hidrostatis, Prinsip Archimedes, tegangan permukaan, dan viskositas. Cache tidak mengklaim Pascal di mana pun; bila guru mengikuti contoh Panduan, materi Pascal diambil dari luar Buku Siswa.
- **Nama sub-materi mengikuti Panduan, nama bab mengikuti buku:** "Listrik Arus Searah" (Panduan: Listrik Dinamis); "Pengantar Instrumentasi Digital" (daftar isi buku mencetak singkat "PENGANTAR"); "Induksi Elektromagnetik" merujuk Bab 3 XII (GGL Induksi, Generator, Induktansi dan Transformator); "Gejala Kuantum" mencakup dualisme gelombang-partikel (foton, efek fotolistrik) sesuai Panduan.

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu ilmiah (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan ilmiah, atau penyusunan hipotesis.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan hening cipta, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep fisika dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksperimen dengan alat sekitar, pemodelan fisik, atau investigasi isu sosial-ekologis (misalnya perubahan iklim, krisis energi, atau keselamatan berkendara).<br>- Menjawab tantangan riil dunia profesional (misal: berperan sebagai insinyur energi atau perancang instalasi listrik). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi fisik, praktikum motorik, atau permainan peran (role-play).<br>- Pembuatan produk kreatif berkelompok (poster digital Canva, video Reels pendek, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Fisika |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan fisis dari berbagai sumber.<br>4. Murid mengorganisasikan informasi sains dasar secara mandiri. | - *"Amati video roket air ini. Apa yang kalian rasakan? Mengapa roket itu bisa meluncur setinggi itu?"*<br>- *"Mari kita identifikasi variabel-variabel apa saja yang memengaruhi jarak henti sebuah mobil."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep fisika ke dalam situasi fisis baru atau nyata.<br>2. Melakukan praktik eksperimental pemecahan masalah / penyelidikan ilmiah.<br>3. Berpikir kritis mengolah data eksperimen (tabel/grafik) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan data tegangan dan arus rangkaian ini untuk memodelkan cara kerja instalasi listrik rumah kalian!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 aksi praktis menghemat emisi listrik rumah kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen fisik pada postermu!"*<br>- *"Tuliskan komitmen harian kalian untuk menekan emisi karbon rumah di selembar daun kertas, lalu gantungkan di Pohon Komitmen Kelas!"* |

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
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui pemecahan masalah fisis nyata atau kreasi aksi sosial-ekologis, dengan TP terakhir menekankan refleksi dan aksi nyata.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: Fisika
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
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD eksperimen kontekstual lengkap dengan identitas kelompok, petunjuk praktikum, alur pengumpulan data, tabel pengamatan fisis, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan manipulasi alat sains).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk fisis murid mencakup akurasi fisika sains, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis data/grafik riil atau studi kasus sosial-ekologis, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis fisis yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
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
import databaseFisika from './fisika_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databaseFisika[topikKey]) {
      setProfilCentang(databaseFisika[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databaseFisika).map((key) => (
          <option key={key} value={key}>{databaseFisika[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databaseFisika[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databaseFisika[selectedTopik].cp_target : ''} rows="3" />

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
    Mata Pelajaran: Fisika SMA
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
