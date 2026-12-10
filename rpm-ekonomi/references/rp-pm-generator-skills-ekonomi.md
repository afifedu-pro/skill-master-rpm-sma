# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — EKONOMI SMA FASE F
## Panduan Konfigurasi Sistem, Database Fase F Ekonomi, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran Ekonomi 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum Ekonomi Fase F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP Ekonomi Fase F dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025, Lampiran II Bagian XV; materi EKO-01 s.d. EKO-06 mengikuti Pemetaan Materi Esensial Panduan Mata Pelajaran Ekonomi Fase F 2025 (hlm. 15–16); pembagian kelas mengikuti ATP Panduan (hlm. 56–58): Kelas XI = ATP 1–13 (EKO-01 s.d. EKO-04), Kelas XII = ATP 14–19 (EKO-05, EKO-06); referensi bab dari Buku Siswa Ekonomi XI (Nurjanah & Fitriani, Edisi Revisi 2024, ISBN 978-623-388-196-8 (jil. 1 PDF)) dan XII (2022, Cetakan Pertama, ISBN 978-602-427-972-1 (jil. 2)) — **isi kedua buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi**; empat temuan audit: Interaksi antarpasar, Sistem serta alat pembayaran internasional, dan Siklus akuntansi tidak punya bagian khusus di buku; Konsep uang hanya dibahas di awal §A Bab 3 XI (lihat §1.6). **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"Ekonomi"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. Ekonomi Fase F hanya Kelas XI dan XII.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 6 Materi Pokok Fase F Ekonomi (lihat Database di Bagian 2).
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

## 2. DATABASE UTUH FASE F EKONOMI & INTEGRASI CP
*(Sumber Grounding: Panduan Mata Pelajaran Ekonomi 2025 & Analisis CP — CP dikutip verbatim dari SK 046/H/KR/2025)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Pendapatan Nasional, Pertumbuhan, dan Pembangunan Ekonomi",
    "sub_materi_essensial": [
      "Siklus aliran pendapatan (circular flow model)",
      "Interaksi antarpasar",
      "Konsep dan perhitungan pendapatan nasional",
      "Konsep pertumbuhan dan pembangunan ekonomi",
      "Kesenjangan ekonomi dan kemiskinan serta solusinya",
      "Ekonomi digital dan literasi keuangan digital"
    ],
    "buku": {
      "Siklus aliran pendapatan (circular flow model)": {
        "XI": ["Buku XI Bab 1 — Pertumbuhan Ekonomi dan Kemiskinan (§A Pendapatan Nasional: Gambar 1.3 Lingkaran Pendapatan)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Interaksi antarpasar": {
        "XI": ["Tidak ada bagian khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Konsep dan perhitungan pendapatan nasional": {
        "XI": ["Buku XI Bab 1 — Pertumbuhan Ekonomi dan Kemiskinan (§A Pendapatan Nasional)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Konsep pertumbuhan dan pembangunan ekonomi": {
        "XI": ["Buku XI Bab 1 — Pertumbuhan Ekonomi dan Kemiskinan (§B Pertumbuhan Ekonomi; pembangunan ekonomi didalami di Buku XII Bab 1 §A–B)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Kesenjangan ekonomi dan kemiskinan serta solusinya": {
        "XI": ["Buku XI Bab 1 — Pertumbuhan Ekonomi dan Kemiskinan (§C Kesenjangan Ekonomi dan §D Kemiskinan)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Ekonomi digital dan literasi keuangan digital": {
        "XI": ["Buku XI Bab 1 — Pertumbuhan Ekonomi dan Kemiskinan (§E Ekonomi Digital; didalami di Buku XII Bab 1 §C Ekonomi Digital)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid memahami konsep-konsep pendapatan nasional dan pertumbuhan ekonomi serta kaitannya dengan kemiskinan, kesenjangan ekonomi, serta solusi untuk mengatasinya; serta mengidentifikasi berbagai permasalahan ekonomi dan keuangan, termasuk keterkaitan permasalahan ekonomi dengan literasi ekonomi dan keuangan digital yang terjadi di lingkungan sekitar, serta menganalisis dampak dari permasalahan ekonomi dan keuangan yang sedang terjadi berdasarkan konsep yang sudah dipelajari.",
    "suggested_profil": ["Penalaran Kritis", "Kewargaan", "Kolaborasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["Tugas Analisis Data PDB dan Pertumbuhan Ekonomi", "Lembar Kerja Analisis Kurva Lorenz"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Pendapatan Nasional dan Kemiskinan", "Rubrik Kampanye Literasi Keuangan Digital"]
  },
  "Materi 2": {
    "topik": "Ketenagakerjaan",
    "sub_materi_essensial": [
      "Konsep ketenagakerjaan",
      "Sistem Pengupahan",
      "Masalah pengangguran dan cara mengatasinya"
    ],
    "buku": {
      "Konsep ketenagakerjaan": {
        "XI": ["Buku XI Bab 2 — Ketenagakerjaan (§A Ketenagakerjaan)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Sistem Pengupahan": {
        "XI": ["Buku XI Bab 2 — Ketenagakerjaan (§C Sistem Upah)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Masalah pengangguran dan cara mengatasinya": {
        "XI": ["Buku XI Bab 2 — Ketenagakerjaan (§B Pengangguran)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid memahami konsep ketenagakerjaan dan masalahnya serta solusi untuk mengatasinya.",
    "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kolaborasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Data Ketenagakerjaan", "Observasi Diskusi Jenis Pengangguran"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Pengangguran", "Rubrik Proyek Pelatihan Keterampilan"]
  },
  "Materi 3": {
    "topik": "Uang, Inflasi, dan Kebijakan Moneter",
    "sub_materi_essensial": [
      "Konsep uang",
      "Teori permintaan dan penawaran uang",
      "Indeks harga dan perhitungannya",
      "Inflasi dan cara mengatasinya",
      "Kebijakan moneter"
    ],
    "buku": {
      "Konsep uang": {
        "XI": ["Buku XI Bab 3 — Uang, Inflasi, dan Kebijakan Moneter (§A Permintaan dan Penawaran Uang: pengertian, fungsi, dan jenis uang beredar dibahas di awal §A)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Teori permintaan dan penawaran uang": {
        "XI": ["Buku XI Bab 3 — Uang, Inflasi, dan Kebijakan Moneter (§A Permintaan dan Penawaran Uang)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Indeks harga dan perhitungannya": {
        "XI": ["Buku XI Bab 3 — Uang, Inflasi, dan Kebijakan Moneter (§B Inflasi: sub-bagian Indeks Harga)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Inflasi dan cara mengatasinya": {
        "XI": ["Buku XI Bab 3 — Uang, Inflasi, dan Kebijakan Moneter (§B Inflasi)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Kebijakan moneter": {
        "XI": ["Buku XI Bab 3 — Uang, Inflasi, dan Kebijakan Moneter (§C Kebijakan Moneter)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid memahami konsep uang dan peredaran uang serta kaitannya dengan inflasi dan kebijakan moneter.",
    "suggested_profil": ["Penalaran Kritis", "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa", "Kolaborasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["Lembar Kerja Perhitungan Indeks Harga", "Observasi Praktik Simulasi Kebijakan Moneter"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Inflasi", "Rubrik Esai Kebijakan Moneter"]
  },
  "Materi 4": {
    "topik": "Kebijakan Fiskal, Anggaran Negara dan Daerah, dan Perpajakan",
    "sub_materi_essensial": [
      "APBN dan APBD",
      "Kebijakan fiskal",
      "Konsep perpajakan",
      "Sistem perpajakan di Indonesia"
    ],
    "buku": {
      "APBN dan APBD": {
        "XI": ["Buku XI Bab 4 — APBN, APBD, dan Kebijakan Fiskal (§A APBN dan §B APBD; didalami di Buku XII Bab 3 §A–B)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Kebijakan fiskal": {
        "XI": ["Buku XI Bab 4 — APBN, APBD, dan Kebijakan Fiskal (§D Kebijakan Fiskal)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Konsep perpajakan": {
        "XI": ["Buku XI Bab 4 — APBN, APBD, dan Kebijakan Fiskal (§C Perpajakan; didalami di Buku XII Bab 3 §C Perpajakan)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Sistem perpajakan di Indonesia": {
        "XI": ["Buku XI Bab 4 — APBN, APBD, dan Kebijakan Fiskal (§C Perpajakan: jenis pajak pusat dan daerah, pajak langsung dan tidak langsung)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid memahami konsep kebijakan fiskal, fungsi anggaran negara dan daerah, dan perpajakan.",
    "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Komunikasi", "Kewargaan"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis APBN/APBD", "Simulasi Penghitungan Pajak"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Kebijakan Fiskal", "Rubrik Proyek Anggaran Desa"]
  },
  "Materi 5": {
    "topik": "Ekonomi Internasional",
    "sub_materi_essensial": [
      "Konsep ekonomi internasional",
      "Konsep perdagangan internasional",
      "Kebijakan perdagangan internasional",
      "Sistem serta alat pembayaran internasional",
      "Neraca pembayaran internasional",
      "Kerjasama dan kebijakan ekonomi internasional"
    ],
    "buku": {
      "Konsep ekonomi internasional": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 2 — Ekonomi Internasional (§A Konsep dan Manfaat Perdagangan Internasional)"]
      },
      "Konsep perdagangan internasional": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 2 — Ekonomi Internasional (§A–C Konsep, Faktor Pendorong dan Penghambat, Teori Perdagangan Internasional)"]
      },
      "Kebijakan perdagangan internasional": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 2 — Ekonomi Internasional (§D Kebijakan Perdagangan Internasional)"]
      },
      "Sistem serta alat pembayaran internasional": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bagian khusus — lihat §1.6 (devisa dibahas di Bab 2 §E Neraca Pembayaran)"]
      },
      "Neraca pembayaran internasional": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 2 — Ekonomi Internasional (§E Neraca Pembayaran)"]
      },
      "Kerjasama dan kebijakan ekonomi internasional": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 2 — Ekonomi Internasional (§F Kerja Sama Ekonomi Internasional)"]
      }
    },
    "cp_target": "Murid memahami konsep ekonomi internasional dan masalahnya.",
    "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Komunikasi", "Kewargaan"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Neraca Pembayaran", "Observasi Debat Proteksi vs Perdagangan Bebas"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Perdagangan Internasional", "Rubrik Proyek Strategi Ekspor"]
  },
  "Materi 6": {
    "topik": "Konsep Akuntansi Keuangan Dasar dalam konteks menilai kondisi keuangan unit usaha",
    "sub_materi_essensial": [
      "Konsep akuntansi keuangan dasar",
      "Persamaan dasar akuntansi",
      "Siklus akuntansi",
      "Analisis laporan keuangan unit usaha"
    ],
    "buku": {
      "Konsep akuntansi keuangan dasar": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 4 — Akuntansi (§A Persamaan Dasar Akuntansi: pengantar akuntansi)"]
      },
      "Persamaan dasar akuntansi": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 4 — Akuntansi (§A Persamaan Dasar Akuntansi)"]
      },
      "Siklus akuntansi": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bagian khusus — lihat §1.6 (Bab 4 hanya memuat persamaan dasar akuntansi dan laporan keuangan; jurnal, buku besar, neraca saldo, dan jurnal penyesuaian tidak ada bagiannya)"]
      },
      "Analisis laporan keuangan unit usaha": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 4 — Akuntansi (§B Laporan Keuangan)"]
      }
    },
    "cp_target": "Murid memahami konsep akuntansi keuangan dasar dalam konteks menilai kondisi keuangan unit usaha (persamaan dasar akuntansi, siklus akuntansi dan laporan keuangan).",
    "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Komunikasi", "Kolaborasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Transaksi Persamaan Dasar Akuntansi", "Penilaian Kinerja Penyusunan Laporan Keuangan"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Analisis Laporan Keuangan", "Rubrik Proyek Laporan Keuangan Kantin Sekolah"]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

Buku yang dipakai:
- Kelas XI — "Ekonomi untuk SMA/MA Kelas XI (Edisi Revisi)" (Aisyah Nurjanah & Yeni Fitriani; Edisi Revisi 2024; ISBN 978-623-388-196-8 (jil. 1 PDF); 216 hlm; 4 bab).
- Kelas XII — "Ekonomi untuk SMA/MA Kelas XII" (2022; Cetakan Pertama; ISBN 978-602-427-972-1 (jil. 2); 232 hlm; 4 bab). Catatan edisi: tidak ada Edisi Revisi Ekonomi XII di katalog SIBI; buku 2022 ini adalah edisi terbaru yang tersedia.

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| EKO-01 Pendapatan Nasional, Pertumbuhan, dan Pembangunan Ekonomi | Siklus aliran pendapatan (circular flow model) | XI | Buku XI Bab 1 — Pertumbuhan Ekonomi dan Kemiskinan (§A Pendapatan Nasional: Gambar 1.3 Lingkaran Pendapatan) |
| EKO-01 Pendapatan Nasional, Pertumbuhan, dan Pembangunan Ekonomi | Interaksi antarpasar | XI | Tidak ada bagian khusus — lihat §1.6 |
| EKO-01 Pendapatan Nasional, Pertumbuhan, dan Pembangunan Ekonomi | Konsep dan perhitungan pendapatan nasional | XI | Buku XI Bab 1 — Pertumbuhan Ekonomi dan Kemiskinan (§A Pendapatan Nasional) |
| EKO-01 Pendapatan Nasional, Pertumbuhan, dan Pembangunan Ekonomi | Konsep pertumbuhan dan pembangunan ekonomi | XI | Buku XI Bab 1 — Pertumbuhan Ekonomi dan Kemiskinan (§B Pertumbuhan Ekonomi; pembangunan ekonomi didalami di Buku XII Bab 1 §A–B) |
| EKO-01 Pendapatan Nasional, Pertumbuhan, dan Pembangunan Ekonomi | Kesenjangan ekonomi dan kemiskinan serta solusinya | XI | Buku XI Bab 1 — Pertumbuhan Ekonomi dan Kemiskinan (§C Kesenjangan Ekonomi dan §D Kemiskinan) |
| EKO-01 Pendapatan Nasional, Pertumbuhan, dan Pembangunan Ekonomi | Ekonomi digital dan literasi keuangan digital | XI | Buku XI Bab 1 — Pertumbuhan Ekonomi dan Kemiskinan (§E Ekonomi Digital; didalami di Buku XII Bab 1 §C) |
| EKO-02 Ketenagakerjaan | Konsep ketenagakerjaan | XI | Buku XI Bab 2 — Ketenagakerjaan (§A Ketenagakerjaan) |
| EKO-02 Ketenagakerjaan | Sistem Pengupahan | XI | Buku XI Bab 2 — Ketenagakerjaan (§C Sistem Upah) |
| EKO-02 Ketenagakerjaan | Masalah pengangguran dan cara mengatasinya | XI | Buku XI Bab 2 — Ketenagakerjaan (§B Pengangguran) |
| EKO-03 Uang, Inflasi, dan Kebijakan Moneter | Konsep uang | XI | Buku XI Bab 3 — Uang, Inflasi, dan Kebijakan Moneter (§A Permintaan dan Penawaran Uang: pengertian, fungsi, dan jenis uang beredar dibahas di awal §A) |
| EKO-03 Uang, Inflasi, dan Kebijakan Moneter | Teori permintaan dan penawaran uang | XI | Buku XI Bab 3 — Uang, Inflasi, dan Kebijakan Moneter (§A Permintaan dan Penawaran Uang) |
| EKO-03 Uang, Inflasi, dan Kebijakan Moneter | Indeks harga dan perhitungannya | XI | Buku XI Bab 3 — Uang, Inflasi, dan Kebijakan Moneter (§B Inflasi: sub-bagian Indeks Harga) |
| EKO-03 Uang, Inflasi, dan Kebijakan Moneter | Inflasi dan cara mengatasinya | XI | Buku XI Bab 3 — Uang, Inflasi, dan Kebijakan Moneter (§B Inflasi) |
| EKO-03 Uang, Inflasi, dan Kebijakan Moneter | Kebijakan moneter | XI | Buku XI Bab 3 — Uang, Inflasi, dan Kebijakan Moneter (§C Kebijakan Moneter) |
| EKO-04 Kebijakan Fiskal, Anggaran Negara dan Daerah, dan Perpajakan | APBN dan APBD | XI | Buku XI Bab 4 — APBN, APBD, dan Kebijakan Fiskal (§A APBN dan §B APBD; didalami di Buku XII Bab 3 §A–B) |
| EKO-04 Kebijakan Fiskal, Anggaran Negara dan Daerah, dan Perpajakan | Kebijakan fiskal | XI | Buku XI Bab 4 — APBN, APBD, dan Kebijakan Fiskal (§D Kebijakan Fiskal) |
| EKO-04 Kebijakan Fiskal, Anggaran Negara dan Daerah, dan Perpajakan | Konsep perpajakan | XI | Buku XI Bab 4 — APBN, APBD, dan Kebijakan Fiskal (§C Perpajakan; didalami di Buku XII Bab 3 §C) |
| EKO-04 Kebijakan Fiskal, Anggaran Negara dan Daerah, dan Perpajakan | Sistem perpajakan di Indonesia | XI | Buku XI Bab 4 — APBN, APBD, dan Kebijakan Fiskal (§C Perpajakan: jenis pajak pusat dan daerah, pajak langsung dan tidak langsung) |
| EKO-05 Ekonomi Internasional | Konsep ekonomi internasional | XII | Buku XII Bab 2 — Ekonomi Internasional (§A Konsep dan Manfaat Perdagangan Internasional) |
| EKO-05 Ekonomi Internasional | Konsep perdagangan internasional | XII | Buku XII Bab 2 — Ekonomi Internasional (§A–C Konsep, Faktor Pendorong dan Penghambat, Teori Perdagangan Internasional) |
| EKO-05 Ekonomi Internasional | Kebijakan perdagangan internasional | XII | Buku XII Bab 2 — Ekonomi Internasional (§D Kebijakan Perdagangan Internasional) |
| EKO-05 Ekonomi Internasional | Sistem serta alat pembayaran internasional | XII | Tidak ada bagian khusus — lihat §1.6 |
| EKO-05 Ekonomi Internasional | Neraca pembayaran internasional | XII | Buku XII Bab 2 — Ekonomi Internasional (§E Neraca Pembayaran) |
| EKO-05 Ekonomi Internasional | Kerjasama dan kebijakan ekonomi internasional | XII | Buku XII Bab 2 — Ekonomi Internasional (§F Kerja Sama Ekonomi Internasional) |
| EKO-06 Konsep Akuntansi Keuangan Dasar | Konsep akuntansi keuangan dasar | XII | Buku XII Bab 4 — Akuntansi (§A Persamaan Dasar Akuntansi: pengantar akuntansi) |
| EKO-06 Konsep Akuntansi Keuangan Dasar | Persamaan dasar akuntansi | XII | Buku XII Bab 4 — Akuntansi (§A Persamaan Dasar Akuntansi) |
| EKO-06 Konsep Akuntansi Keuangan Dasar | Siklus akuntansi | XII | Tidak ada bagian khusus — lihat §1.6 |
| EKO-06 Konsep Akuntansi Keuangan Dasar | Analisis laporan keuangan unit usaha | XII | Buku XII Bab 4 — Akuntansi (§B Laporan Keuangan) |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas).
- **Pembagian kelas mengikuti ATP Panduan (hlm. 56–58):** Kelas XI = ATP 1–13 (EKO-01 s.d. EKO-04); Kelas XII = ATP 14–19 (EKO-05, EKO-06). EKO-01 dan EKO-04 seluruhnya di Kelas XI meskipun Buku XII Bab 1 dan Bab 3 mengulang materi yang sama — kedua bab XII itu berfungsi sebagai pendalaman (bila sekolah mengajarkan materi itu di Kelas XII, pemetaan perlu diperbaiki; lihat `_tidak_pasti` di `references/semester-map.json`).
- **Sub-materi tanpa bagian khusus:** Interaksi antarpasar; Sistem serta alat pembayaran internasional; Siklus akuntansi — tidak ada bagian khusus di Buku Siswa; TP-nya dirancang dari CP/Panduan sebagai materi ajar (keputusan yang sama seperti pola SMP).
- **Konsep uang:** tidak ada sub-bab khusus "Konsep uang" di Buku XI Bab 3 — pengertian, fungsi, dan jenis uang beredar dibahas di awal §A Permintaan dan Penawaran Uang; TP merujuk ke §A itu.
- **Siklus akuntansi:** Buku XII Bab 4 hanya memuat §A Persamaan Dasar Akuntansi dan §B Laporan Keuangan; jurnal, buku besar, neraca saldo, dan jurnal penyesuaian tidak ada bagiannya — hanya disebut sebagai materi tautan pengayaan "Ayat Jurnal Penyesuaian" di akhir buku.
- **Nama sub-materi mengikuti Panduan, dengan dua penyesuaian yang dicatat:** "Kesenjangan ekonomi dan kemiskinan serta solusinya" memperluas butir Panduan ("Kesenjangan ekonomi dan solusinya") karena CP 046 dan ATP menyebut kemiskinan dan Buku XI Bab 1 memisahkan §C dan §D; "Analisis laporan keuangan unit usaha" dipersingkat dari butir Panduan yang panjang (cakupan unit usaha kecil — warung, kantin sekolah — dan besar — firma, CV, PT, koperasi — tetap tercakup dalam TP).
- **Nama bab mengikuti buku:** "Pertumbuhan Ekonomi dan Kemiskinan" (Bab 1 XI); "Uang, Inflasi, dan Kebijakan Moneter" (Bab 3 XI); "APBN, APBD, dan Kebijakan Fiskal" (Bab 4 XI); "Pertumbuhan dan Pembangunan Ekonomi" (Bab 1 XII); "Ekonomi Internasional" (Bab 2 XII); "APBN dan APBD" (Bab 3 XII); "Akuntansi" (Bab 4 XII).

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu ilmiah (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan, atau penyusunan hipotesis.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan hening cipta, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep ekonomi dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Analisis data ekonomi riil (BPS, Bank Indonesia, APBN), pemodelan anggaran, atau investigasi isu sosial-ekonomi (misalnya kemiskinan, pengangguran, atau inflasi).<br>- Menjawab tantangan riil dunia profesional (misal: berperan sebagai analis kebijakan fiskal atau perencana keuangan keluarga). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi ekonomi, permainan peran (role-play), atau permainan edukatif (misalnya simulasi pasar atau simulasi kebijakan moneter).<br>- Pembuatan produk kreatif berkelompok (poster digital Canva, video Reels pendek, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Ekonomi |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan ekonomi dari berbagai sumber.<br>4. Murid mengorganisasikan informasi ekonomi dasar secara mandiri. | - *"Amati infografis PDB triwulan ini. Apa yang kalian rasakan? Mengapa pertumbuhan ekonomi bisa naik tetapi kemiskinan tetap ada?"*<br>- *"Mari kita identifikasi variabel-variabel apa saja yang memengaruhi harga barang di pasar."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep ekonomi ke dalam situasi ekonomi baru atau nyata.<br>2. Melakukan praktik pemecahan masalah / penyelidikan berbasis data.<br>3. Berpikir kritis mengolah data ekonomi (tabel/grafik) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan data inflasi dan suku bunga ini untuk memodelkan kebijakan moneter yang tepat!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 aksi praktis mengelola keuangan digital dengan aman!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen ekonomi pada postermu!"*<br>- *"Tuliskan komitmen harian kalian untuk mengelola uang jajan secara bijak di selembar daun kertas, lalu gantungkan di Pohon Komitmen Kelas!"* |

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
         - Praktik analisis data ekonomi
         - Uji hipotesis kolaboratif
         - Menemukan pola ekonomi (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi proses kerja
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
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui pemecahan masalah ekonomi nyata atau kreasi aksi sosial-ekonomi, dengan TP terakhir menekankan refleksi dan aksi nyata.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: Ekonomi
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
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD analisis data ekonomi kontekstual lengkap dengan identitas kelompok, petunjuk kegiatan, alur pengumpulan data, tabel pengamatan ekonomi, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan analisis data ekonomi).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk murid mencakup akurasi konsep ekonomi, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis data/grafik riil atau studi kasus sosial-ekonomi, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
5.  **Jika "Esai Studi Kasus Real-World (SOLO Taxonomy)" dicentang**: Buatkan minimal 2 soal studi kasus esai berbasis masalah ekonomi atau dunia nyata, lengkap dengan Rubrik Penilaian Gradasi Kompetensi berskala 0-4 menggunakan indikator SOLO Taxonomy (Prestructural, Unistructural, Multistructural, Relational, Extended Abstract) sesuai panduan Modul 3.2.
6.  **Jika "Jurnal Refleksi Mandiri" dicentang**: Sediakan lembar penilaian diri metakognitif (self-assessment) berbasis pertanyaan panduan reflektif (misalnya "sekarang saya paham bahwa...", "tantangan terbesar saya adalah...", "komitmen nyata saya untuk mengelola keuangan secara bijak adalah...").

Aturan layout yang mengikat (lihat `references/layout-standard.md`): ukuran kertas F4 (210 × 330 mm); gunakan kata "Murid"; tiap kelompok daftar memakai numId Word baru sendiri dengan restart dari 1; dan patuhi aturan kata terlarang di SKILL.md bagian Pola asesmen terintegrasi.

Seluruh dokumen harus ditulis menggunakan bahasa Indonesia yang baik, baku, profesional, dan menginspirasi bagi guru pembaca.
```

---

## 6. CONTOH IMPLEMENTASI INTEGRASI CODEBASE (FRONTEND REACT & BACKEND API)

### A. Contoh Logika Dropdown Dinamis (React.js):
```javascript
import React, { useState } from 'react';
import databaseEkonomi from './ekonomi_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databaseEkonomi[topikKey]) {
      setProfilCentang(databaseEkonomi[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databaseEkonomi).map((key) => (
          <option key={key} value={key}>{databaseEkonomi[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databaseEkonomi[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databaseEkonomi[selectedTopik].cp_target : ''} rows="3" />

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
    Mata Pelajaran: Ekonomi SMA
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
