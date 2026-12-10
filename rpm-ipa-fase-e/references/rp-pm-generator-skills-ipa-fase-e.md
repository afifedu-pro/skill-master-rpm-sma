# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — IPA SMA FASE E
## Panduan Konfigurasi Sistem, Database Fase E IPA, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran IPA Fase D dan E 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum IPA Fase E, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP IPA Fase E dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025 (Lampiran II, Bagian VII, baris 5524–5800 `cp046-full.txt`; lihat `~/workspace/skill-sma-master/research/cp-per-mapel/cp-ipa-fase-e.md`); materi IPA-01 s.d. IPA-11 mengikuti **Pemetaan Materi Esensial Panduan Mata Pelajaran IPA Fase D dan E 2025** (Pusat Kurikulum dan Pembelajaran, Revisi 3, 16 Sep 2025, hlm. 36–58 — Materi 15–25); IPA-12 Kimia Hijau adalah materi dari Buku Siswa Bab 5 yang tidak tercantum dalam CP 046 maupun Pemetaan Panduan (lihat §1.6). Kutipan CP Fase E di Panduan (hlm. 9–10) cocok verbatim dengan redaksi 046. Referensi bab dari Buku Siswa IPA Kelas X (Krisdianti, Tjahjadarmawan & Puspaningsih, Edisi Revisi 2023, ISBN 978-623-118-461-0 (jil. 1), 320 hlm, 8 bab) — **isi buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi**; temuan audit: Gerak Dua Dimensi tidak punya bab sama sekali di buku; konsep mol, penyetaraan persamaan reaksi, dan pereaksi pembatas tidak ada di Bab 4; tata nama senyawa tidak ada di Bab 3; piramida ekologi tidak ada di Bab 6 (lihat §1.6). **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"IPA"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. IPA Fase E hanya Kelas X.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 12 Materi Pokok Fase E IPA (lihat Database di Bagian 2).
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

## 2. DATABASE UTUH FASE E IPA & INTEGRASI CP
*(Sumber Grounding: Panduan Mata Pelajaran IPA Fase D dan E 2025 & Analisis CP — CP dikutip verbatim dari SK 046)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Keanekaragaman Hayati",
    "sub_materi_essensial": [
      "Sistem Pengklasifikasian dan Sistem Takson",
      "Peranan dan Pelestarian Keanekaragaman Hayati"
    ],
    "buku": {
      "Sistem Pengklasifikasian dan Sistem Takson": {
        "X": ["Buku X Bab 6 — Keanekaragaman Makhluk Hidup, Interaksi dan Peranannya di Alam (§B Klasifikasi Makhluk Hidup)"]
      },
      "Peranan dan Pelestarian Keanekaragaman Hayati": {
        "X": ["Buku X Bab 6 — Keanekaragaman Makhluk Hidup, Interaksi dan Peranannya di Alam (§A Keanekaragaman Hayati)"]
      }
    },
    "cp_target": "Murid menerapkan prinsip klasifikasi dan strategi pelestarian keanekaragaman hayati.",
    "suggested_profil": ["Kewargaan", "Penalaran Kritis", "Kreativitas"],
    "suggested_asesmen_formatif": ["Laporan Observasi Keanekaragaman Hayati", "Rubrik Diskusi Klasifikasi"],
    "suggested_asesmen_sumatif": ["Rubrik Proses dan Produk Projek Pelestarian Spesies", "Tes Tertulis Klasifikasi dan Pelestarian"]
  },
  "Materi 2": {
    "topik": "Virus",
    "sub_materi_essensial": [
      "Karakteristik Virus",
      "Reproduksi Virus",
      "Peranan Virus dalam Kehidupan",
      "Pencegahan Penyebaran Virus"
    ],
    "buku": {
      "Karakteristik Virus": {
        "X": ["Buku X Bab 2 — Virus dan Peranannya (§A Apakah Itu Virus?)"]
      },
      "Reproduksi Virus": {
        "X": ["Buku X Bab 2 — Virus dan Peranannya (§B Bagaimana Virus Bereproduksi?)"]
      },
      "Peranan Virus dalam Kehidupan": {
        "X": ["Buku X Bab 2 — Virus dan Peranannya (§C Peranan Virus)"]
      },
      "Pencegahan Penyebaran Virus": {
        "X": ["Buku X Bab 2 — Virus dan Peranannya (§D Cara Mencegah Penyebaran Virus)"]
      }
    },
    "cp_target": "Murid mendeskripsikan peranan virus dalam kehidupan.",
    "suggested_profil": ["Kesehatan", "Penalaran Kritis", "Kreativitas"],
    "suggested_asesmen_formatif": ["Rubrik LKPD Struktur Virus", "Rubrik Diskusi Peranan Virus", "Laporan Wawancara Tenaga Kesehatan"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Virus dan Peranannya", "Rubrik Poster Kampanye Pencegahan Penyakit Virus"]
  },
  "Materi 3": {
    "topik": "Bakteri",
    "sub_materi_essensial": [
      "Karakteristik Bakteri",
      "Peranan Bakteri dalam Kehidupan"
    ],
    "buku": {
      "Karakteristik Bakteri": {
        "X": ["Buku X Bab 6 — Keanekaragaman Makhluk Hidup, Interaksi dan Peranannya di Alam (§C Bakteri)"]
      },
      "Peranan Bakteri dalam Kehidupan": {
        "X": ["Buku X Bab 6 — Keanekaragaman Makhluk Hidup, Interaksi dan Peranannya di Alam (§C Bakteri)"]
      }
    },
    "cp_target": "Murid mendeskripsikan peranan bakteri dalam kehidupan.",
    "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kemandirian"],
    "suggested_asesmen_formatif": ["Rubrik Diskusi Bakteri", "Rubrik LKPD Pengamatan Koloni Bakteri", "Laporan Praktikum Pembuatan Nata de Coco"],
    "suggested_asesmen_sumatif": ["Rubrik Proses dan Produk Projek Makanan Fermentasi", "Tes Tertulis Bakteri dan Peranannya"]
  },
  "Materi 4": {
    "topik": "Jamur",
    "sub_materi_essensial": [
      "Karakteristik Jamur",
      "Peranan Jamur dalam Kehidupan"
    ],
    "buku": {
      "Karakteristik Jamur": {
        "X": ["Buku X Bab 6 — Keanekaragaman Makhluk Hidup, Interaksi dan Peranannya di Alam (§D Fungi)"]
      },
      "Peranan Jamur dalam Kehidupan": {
        "X": ["Buku X Bab 6 — Keanekaragaman Makhluk Hidup, Interaksi dan Peranannya di Alam (§D Fungi)"]
      }
    },
    "cp_target": "Murid mendeskripsikan karakteristik dan peranan jamur dalam kehidupan.",
    "suggested_profil": ["Kreativitas", "Penalaran Kritis", "Kesehatan"],
    "suggested_asesmen_formatif": ["Rubrik Observasi Jamur", "Rubrik Diskusi Peranan Jamur", "Rubrik LKPD Faktor Pertumbuhan Jamur"],
    "suggested_asesmen_sumatif": ["Rubrik Proses dan Produk Projek Makanan Berbasis Jamur", "Tes Tertulis Jamur dan Peranannya"]
  },
  "Materi 5": {
    "topik": "Ekosistem",
    "sub_materi_essensial": [
      "Interaksi Antar Komponen dan Pengaruhnya terhadap Keseimbangan Ekosistem",
      "Aliran Energi, Daur Materi, dan Piramida Ekologi"
    ],
    "buku": {
      "Interaksi Antar Komponen dan Pengaruhnya terhadap Keseimbangan Ekosistem": {
        "X": ["Buku X Bab 6 — Keanekaragaman Makhluk Hidup, Interaksi dan Peranannya di Alam (§E Makhluk Hidup dalam Ekosistem)"]
      },
      "Aliran Energi, Daur Materi, dan Piramida Ekologi": {
        "X": ["Buku X Bab 6 — Keanekaragaman Makhluk Hidup, Interaksi dan Peranannya di Alam (§E Makhluk Hidup dalam Ekosistem; piramida ekologi tidak ada bagian khusus di buku — dari CP/Panduan)"]
      }
    },
    "cp_target": "Murid menganalisis interaksi antar komponen ekosistem dan pengaruhnya terhadap keseimbangan ekosistem.",
    "suggested_profil": ["Kreativitas", "Penalaran Kritis", "Kolaborasi"],
    "suggested_asesmen_formatif": ["Rubrik Laporan Observasi Ekosistem", "Rubrik Observasi Kerja Kelompok", "Rubrik LKPD Rantai Makanan"],
    "suggested_asesmen_sumatif": ["Rubrik Proses dan Produk Projek Solusi Ketidakseimbangan Ekosistem", "Tes Tertulis Ekosistem"]
  },
  "Materi 6": {
    "topik": "Partikel Penyusun Materi",
    "sub_materi_essensial": [
      "Perkembangan Model Atom",
      "Partikel Subatom dan Lambang Atom",
      "Konfigurasi Elektron dan Elektron Valensi",
      "Sistem Periodik Unsur, Sifat Keperiodikan, dan Tata Nama Senyawa"
    ],
    "buku": {
      "Perkembangan Model Atom": {
        "X": ["Buku X Bab 3 — Struktur Atom: Fakta di Balik Materi (§A Konsep Atom Zaman Yunani; §B Rekonseptualisasi Atom oleh John Dalton)"]
      },
      "Partikel Subatom dan Lambang Atom": {
        "X": ["Buku X Bab 3 — Struktur Atom: Fakta di Balik Materi (§C Partikel Subatom dan Sifatnya; §D Lambang Atom, Ion, dan Isotop)"]
      },
      "Konfigurasi Elektron dan Elektron Valensi": {
        "X": ["Buku X Bab 3 — Struktur Atom: Fakta di Balik Materi (§E Konfigurasi Elektron, Kulit Atom, dan Elektron Valensi)"]
      },
      "Sistem Periodik Unsur, Sifat Keperiodikan, dan Tata Nama Senyawa": {
        "X": ["Buku X Bab 3 — Struktur Atom: Fakta di Balik Materi (§F Sistem Periodik Unsur Modern; §G Sifat Keperiodikan Unsur; tata nama senyawa tidak ada bagian khusus di buku — dari CP/Panduan)"]
      }
    },
    "cp_target": "Murid menganalisis partikel penyusun materi.",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["Peta Konsep Perkembangan Model Atom", "Jurnal Reflektif Struktur Atom", "Lembar Kerja Penentuan Nomor Atom dan Massa"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Struktur Atom dan Sistem Periodik", "Rubrik Model Struktur Atom dan Molekul"]
  },
  "Materi 7": {
    "topik": "Stoikiometri",
    "sub_materi_essensial": [
      "Ciri dan Jenis Reaksi Kimia",
      "Hukum Dasar Kimia",
      "Konsep Mol dan Perhitungan Stoikiometri",
      "Penyetaraan Persamaan Reaksi dan Pereaksi Pembatas"
    ],
    "buku": {
      "Ciri dan Jenis Reaksi Kimia": {
        "X": ["Buku X Bab 4 — Hukum Dasar Kimia di Sekitar Kita (§A Ciri-ciri, Jenis, dan Cara Menuliskan Reaksi Kimia)"]
      },
      "Hukum Dasar Kimia": {
        "X": ["Buku X Bab 4 — Hukum Dasar Kimia di Sekitar Kita (§B Empat Hukum Dasar Kimia; §C Hukum Dasar Kimia untuk Menyelesaikan Kasus dalam Kehidupan Sehari-Hari)"]
      },
      "Konsep Mol dan Perhitungan Stoikiometri": {
        "X": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Penyetaraan Persamaan Reaksi dan Pereaksi Pembatas": {
        "X": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid menerapkan konsep stoikiometri dalam berbagai aspek kuantitatif reaksi kimia.",
    "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Komunikasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Perhitungan Hukum Dasar Kimia", "Laporan Praktikum Reaksi Kimia", "Kuis Konsep Mol"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Stoikiometri", "Rubrik Studi Kasus Perhitungan Reaksi Industri"]
  },
  "Materi 8": {
    "topik": "Sistem Pengukuran dalam Kerja Ilmiah",
    "sub_materi_essensial": [
      "Besaran, Satuan, dan Dimensi",
      "Alat Ukur dan Penggunaannya",
      "Aturan Angka Penting",
      "Ketidakpastian Pengukuran dan Penyajian Hasil Pengukuran"
    ],
    "buku": {
      "Besaran, Satuan, dan Dimensi": {
        "X": ["Buku X Bab 1 — Sistem Pengukuran dalam Kerja Ilmiah (§B Besaran, Satuan, dan Dimensi)"]
      },
      "Alat Ukur dan Penggunaannya": {
        "X": ["Buku X Bab 1 — Sistem Pengukuran dalam Kerja Ilmiah (§A Macam-Macam Alat Ukur)"]
      },
      "Aturan Angka Penting": {
        "X": ["Buku X Bab 1 — Sistem Pengukuran dalam Kerja Ilmiah (§C Aturan Angka Penting)"]
      },
      "Ketidakpastian Pengukuran dan Penyajian Hasil Pengukuran": {
        "X": ["Buku X Bab 1 — Sistem Pengukuran dalam Kerja Ilmiah (§D Nilai Ketidakpastian pada Pengukuran Berulang)"]
      }
    },
    "cp_target": "Murid menggunakan sistem pengukuran dalam kerja ilmiah.",
    "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Komunikasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Pengukuran", "Observasi Praktikum Alat Ukur", "Penilaian Diri dan Sebaya"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Sistem Pengukuran", "Ujian Praktik Pengukuran dan Laporan Eksperimen"]
  },
  "Materi 9": {
    "topik": "Gerak Dua Dimensi",
    "sub_materi_essensial": [
      "Gerak dengan Kecepatan Tetap",
      "Gerak dengan Percepatan Tetap",
      "Gerak Parabola"
    ],
    "buku": {
      "Gerak dengan Kecepatan Tetap": {
        "X": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gerak dengan Percepatan Tetap": {
        "X": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Gerak Parabola": {
        "X": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid menganalisis gerak dua dimensi.",
    "suggested_profil": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Grafik Gerak", "Observasi Praktikum Gerak Peluru", "Penilaian Diri dan Sebaya"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Gerak Dua Dimensi", "Rubrik Laporan Penyelidikan Gerak Parabola"]
  },
  "Materi 10": {
    "topik": "Energi Alternatif",
    "sub_materi_essensial": [
      "Perpindahan dan Perubahan Bentuk Energi",
      "Ragam Sumber Energi Alternatif",
      "Produksi Biogas Limbah Organik sebagai Energi Alternatif",
      "Pemanfaatan Potensi Sumber Energi Lokal"
    ],
    "buku": {
      "Perpindahan dan Perubahan Bentuk Energi": {
        "X": ["Buku X Bab 7 — Energi Terbarukan (§B Berbagai Macam Bentuk Energi; §C Konversi Energi)"]
      },
      "Ragam Sumber Energi Alternatif": {
        "X": ["Buku X Bab 7 — Energi Terbarukan (§D Berbagai Macam Sumber Energi; §E Sumber Energi Terbarukan dan Tak Terbarukan; §F Dampak Eksplorasi dan Penggunaan Energi)"]
      },
      "Produksi Biogas Limbah Organik sebagai Energi Alternatif": {
        "X": ["Buku X Bab 7 — Energi Terbarukan (§2 Energi Biogas)"]
      },
      "Pemanfaatan Potensi Sumber Energi Lokal": {
        "X": ["Buku X Bab 7 — Energi Terbarukan (§G Pemanfaatan Potensi Sumber Energi Lokal sebagai Upaya Pemenuhan Kebutuhan Energi Listrik)"]
      }
    },
    "cp_target": "Murid menganalisis pemanfaatan energi alternatif untuk mengatasi permasalahan ketersediaan energi.",
    "suggested_profil": ["Kreativitas", "Penalaran Kritis", "Kewargaan"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Sumber Energi", "Rubrik Diskusi Kelayakan Energi Alternatif", "Laporan Survei Potensi Energi Lokal"],
    "suggested_asesmen_sumatif": ["Rubrik Proposal Pemanfaatan Energi Lokal", "Tes Tertulis Energi Alternatif"]
  },
  "Materi 11": {
    "topik": "Perubahan Iklim",
    "sub_materi_essensial": [
      "Gejala dan Penyebab Perubahan Iklim",
      "Dampak Perubahan Iklim",
      "Mitigasi dan Adaptasi terhadap Perubahan Iklim"
    ],
    "buku": {
      "Gejala dan Penyebab Perubahan Iklim": {
        "X": ["Buku X Bab 8 — Perubahan Iklim (§A Perubahan Iklim; §B Gejala Perubahan Iklim; §D Penyebab Perubahan Iklim)"]
      },
      "Dampak Perubahan Iklim": {
        "X": ["Buku X Bab 8 — Perubahan Iklim (§C Dampak Perubahan Iklim)"]
      },
      "Mitigasi dan Adaptasi terhadap Perubahan Iklim": {
        "X": ["Buku X Bab 8 — Perubahan Iklim (§E Upaya Mitigasi dan Adaptasi terhadap Perubahan Iklim; §F Kerja Sama Global untuk Mengatasi Perubahan Iklim)"]
      }
    },
    "cp_target": "Murid menerapkan konsep IPA untuk mengatasi permasalahan berkaitan dengan perubahan iklim.",
    "suggested_profil": ["Kreativitas", "Penalaran Kritis", "Komunikasi", "Kolaborasi"],
    "suggested_asesmen_formatif": ["Rubrik Video Analisis Perubahan Iklim", "Rubrik Infografis Dampak Iklim", "Rubrik Observasi Diskusi Iklim"],
    "suggested_asesmen_sumatif": ["Rubrik Projek Unit of Inquiry Aksi Iklim", "Tes Tertulis Perubahan Iklim"]
  },
  "Materi 12": {
    "topik": "Kimia Hijau",
    "sub_materi_essensial": [
      "Pengertian dan Pentingnya Kimia Hijau",
      "Prinsip Kimia Hijau dalam Pelestarian Lingkungan",
      "Menciptakan Kegiatan yang Mendukung Prinsip Kimia Hijau"
    ],
    "buku": {
      "Pengertian dan Pentingnya Kimia Hijau": {
        "X": ["Buku X Bab 5 — Kimia Hijau dalam Pembangunan Berkelanjutan 2030 (§A Pengertian dan Pentingnya Kimia Hijau)"]
      },
      "Prinsip Kimia Hijau dalam Pelestarian Lingkungan": {
        "X": ["Buku X Bab 5 — Kimia Hijau dalam Pembangunan Berkelanjutan 2030 (§B Prinsip Kimia Hijau dalam Mendukung Upaya Pelestarian Lingkungan)"]
      },
      "Menciptakan Kegiatan yang Mendukung Prinsip Kimia Hijau": {
        "X": ["Buku X Bab 5 — Kimia Hijau dalam Pembangunan Berkelanjutan 2030 (§C Proses Kimia dalam Kehidupan Sehari-hari Terkait Hal-Hal yang Tidak Sesuai dengan Prinsip Kimia Hijau; §D Menciptakan Kegiatan yang Mendukung Prinsip Kimia Hijau)"]
      }
    },
    "cp_target": "Murid menerapkan prinsip kimia hijau dalam upaya pelestarian lingkungan dan pembangunan berkelanjutan.",
    "suggested_profil": ["Kewargaan", "Kreativitas", "Penalaran Kritis"],
    "suggested_asesmen_formatif": ["Rubrik Diskusi Prinsip Kimia Hijau", "Laporan Observasi Proses Kimia Sehari-hari", "Rubrik LKPD Analisis Kasus Industri"],
    "suggested_asesmen_sumatif": ["Rubrik Proposal Proses Kimia Hijau", "Tes Tertulis Kimia Hijau dan Pembangunan Berkelanjutan"]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...]}`) — **IPA Fase E hanya Kelas X, jadi hanya ada satu kunci**. Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

Buku yang dipakai:
- Kelas X — "Ilmu Pengetahuan Alam untuk SMA/MA Kelas X (Edisi Revisi)" (Niken Resminingpuri Krisdianti, Elizabeth Tjahjadarmawan, Ayuk Ratna Puspaningsih; Edisi Revisi 2023; ISBN 978-623-118-461-0 (jil. 1); 320 hlm; 8 bab; SIBI id 3277).

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| IPA-01 Keanekaragaman Hayati | Sistem Pengklasifikasian dan Sistem Takson | X | Buku X Bab 6 — Keanekaragaman Makhluk Hidup, Interaksi dan Peranannya di Alam (§B Klasifikasi Makhluk Hidup) |
| IPA-01 Keanekaragaman Hayati | Peranan dan Pelestarian Keanekaragaman Hayati | X | Buku X Bab 6 (§A Keanekaragaman Hayati) |
| IPA-02 Virus | Karakteristik Virus | X | Buku X Bab 2 — Virus dan Peranannya (§A Apakah Itu Virus?) |
| IPA-02 Virus | Reproduksi Virus | X | Buku X Bab 2 (§B Bagaimana Virus Bereproduksi?) |
| IPA-02 Virus | Peranan Virus dalam Kehidupan | X | Buku X Bab 2 (§C Peranan Virus) |
| IPA-02 Virus | Pencegahan Penyebaran Virus | X | Buku X Bab 2 (§D Cara Mencegah Penyebaran Virus) |
| IPA-03 Bakteri | Karakteristik Bakteri | X | Buku X Bab 6 (§C Bakteri) |
| IPA-03 Bakteri | Peranan Bakteri dalam Kehidupan | X | Buku X Bab 6 (§C Bakteri) |
| IPA-04 Jamur | Karakteristik Jamur | X | Buku X Bab 6 (§D Fungi) |
| IPA-04 Jamur | Peranan Jamur dalam Kehidupan | X | Buku X Bab 6 (§D Fungi) |
| IPA-05 Ekosistem | Interaksi Antar Komponen dan Pengaruhnya terhadap Keseimbangan Ekosistem | X | Buku X Bab 6 (§E Makhluk Hidup dalam Ekosistem) |
| IPA-05 Ekosistem | Aliran Energi, Daur Materi, dan Piramida Ekologi | X | Buku X Bab 6 (§E; piramida ekologi tidak ada bagian khusus — dari CP/Panduan) |
| IPA-06 Partikel Penyusun Materi | Perkembangan Model Atom | X | Buku X Bab 3 — Struktur Atom (§A–B) |
| IPA-06 Partikel Penyusun Materi | Partikel Subatom dan Lambang Atom | X | Buku X Bab 3 (§C–D) |
| IPA-06 Partikel Penyusun Materi | Konfigurasi Elektron dan Elektron Valensi | X | Buku X Bab 3 (§E) |
| IPA-06 Partikel Penyusun Materi | Sistem Periodik Unsur, Sifat Keperiodikan, dan Tata Nama Senyawa | X | Buku X Bab 3 (§F–G; tata nama senyawa tidak ada bagian khusus — dari CP/Panduan) |
| IPA-07 Stoikiometri | Ciri dan Jenis Reaksi Kimia | X | Buku X Bab 4 — Hukum Dasar Kimia di Sekitar Kita (§A) |
| IPA-07 Stoikiometri | Hukum Dasar Kimia | X | Buku X Bab 4 (§B–C) |
| IPA-07 Stoikiometri | Konsep Mol dan Perhitungan Stoikiometri | X | Tidak ada bab khusus — lihat §1.6 |
| IPA-07 Stoikiometri | Penyetaraan Persamaan Reaksi dan Pereaksi Pembatas | X | Tidak ada bab khusus — lihat §1.6 |
| IPA-08 Sistem Pengukuran dalam Kerja Ilmiah | Besaran, Satuan, dan Dimensi | X | Buku X Bab 1 — Sistem Pengukuran dalam Kerja Ilmiah (§B) |
| IPA-08 Sistem Pengukuran dalam Kerja Ilmiah | Alat Ukur dan Penggunaannya | X | Buku X Bab 1 (§A) |
| IPA-08 Sistem Pengukuran dalam Kerja Ilmiah | Aturan Angka Penting | X | Buku X Bab 1 (§C) |
| IPA-08 Sistem Pengukuran dalam Kerja Ilmiah | Ketidakpastian Pengukuran dan Penyajian Hasil Pengukuran | X | Buku X Bab 1 (§D) |
| IPA-09 Gerak Dua Dimensi | Gerak dengan Kecepatan Tetap | X | Tidak ada bab khusus — lihat §1.6 |
| IPA-09 Gerak Dua Dimensi | Gerak dengan Percepatan Tetap | X | Tidak ada bab khusus — lihat §1.6 |
| IPA-09 Gerak Dua Dimensi | Gerak Parabola | X | Tidak ada bab khusus — lihat §1.6 |
| IPA-10 Energi Alternatif | Perpindahan dan Perubahan Bentuk Energi | X | Buku X Bab 7 — Energi Terbarukan (§B–C) |
| IPA-10 Energi Alternatif | Ragam Sumber Energi Alternatif | X | Buku X Bab 7 (§D–F) |
| IPA-10 Energi Alternatif | Produksi Biogas Limbah Organik sebagai Energi Alternatif | X | Buku X Bab 7 (§2 Energi Biogas) |
| IPA-10 Energi Alternatif | Pemanfaatan Potensi Sumber Energi Lokal | X | Buku X Bab 7 (§G) |
| IPA-11 Perubahan Iklim | Gejala dan Penyebab Perubahan Iklim | X | Buku X Bab 8 — Perubahan Iklim (§A–B, §D) |
| IPA-11 Perubahan Iklim | Dampak Perubahan Iklim | X | Buku X Bab 8 (§C) |
| IPA-11 Perubahan Iklim | Mitigasi dan Adaptasi terhadap Perubahan Iklim | X | Buku X Bab 8 (§E–F) |
| IPA-12 Kimia Hijau | Pengertian dan Pentingnya Kimia Hijau | X | Buku X Bab 5 — Kimia Hijau dalam Pembangunan Berkelanjutan 2030 (§A) |
| IPA-12 Kimia Hijau | Prinsip Kimia Hijau dalam Pelestarian Lingkungan | X | Buku X Bab 5 (§B) |
| IPA-12 Kimia Hijau | Menciptakan Kegiatan yang Mendukung Prinsip Kimia Hijau | X | Buku X Bab 5 (§C–D) |

Catatan:
- **Satu sub-materi = satu kelas:** IPA Fase E hanya Kelas X; semua sub-materi Kelas X.
- **Sub-materi tanpa bab khusus:** Konsep Mol dan Perhitungan Stoikiometri; Penyetaraan Persamaan Reaksi dan Pereaksi Pembatas; Gerak dengan Kecepatan Tetap; Gerak dengan Percepatan Tetap; Gerak Parabola — tidak ada bab/bagian khusus di Buku Siswa X; TP-nya dirancang dari CP/Panduan sebagai materi ajar (keputusan yang sama seperti pola SMP dan skill SMA lain).
- **Gerak Dua Dimensi (IPA-09) tidak ada di buku sama sekali:** frasa "gerak dua dimensi" dan "gerak parabola" tidak muncul sama sekali dalam teks Buku Siswa X (audit isi penuh 10 Des 2026). Ketiga sub-materinya diajarkan dari CP 046 dan Panduan IPA 2025 (Materi 23). Sub-materi ini adalah kelanjutan dari kinematika Fase E yang juga dipakai sebagai penguatan di skill Fisika Fase F (FIS-01: Vektor, Gerak Lurus, Gerak Parabola, Gerak Melingkar) — lihat SKILL.md.
- **Cakupan bab sebagian:** (a) Bab 4 hanya memuat empat hukum dasar kimia (Lavoisier, Proust, Dalton, Gay-Lussac) dan penerapannya — "konsep mol", "penyetaraan", dan "pereaksi pembatas" tidak muncul sama sekali di buku; (b) Bab 3 tidak memuat tata nama senyawa; (c) Bab 6 §E membahas rantai/jaring makanan, aliran energi, dan daur materi secara singkat, tetapi "piramida ekologi" tidak muncul sama sekali; (d) Bab 1 memakai bingkai "kerja ilmiah", frasa "metode ilmiah" tidak muncul — TP penyajian hasil dan metode ilmiah diajarkan dari CP/Panduan.
- **Kimia Hijau (IPA-12) — materi dari buku saja:** Bab 5 Buku Siswa tidak tercantum dalam CP 046 Fase E maupun Pemetaan Materi Esensial Panduan IPA 2025 (Materi 15–25). Materi ini tetap dibuatkan TP-nya karena babnya ada di buku resmi dan menjadi konteks penerapan hukum dasar kimia serta pelestarian lingkungan; bila sekolah tidak mengajarkan Bab 5, materi ini dilewati.
- **Biogas (IPA-10):** sub-materi "Produksi Biogas Limbah Organik sebagai Energi Alternatif" mengikuti contoh Alur Tujuan Pembelajaran Panduan IPA 2025 (hlm. 72–73) — TP itu tidak ada verbatim di CP 046, tetapi didukung isi Buku X Bab 7 (§2 Energi Biogas).
- **Bab 8 sebagai unit of inquiry:** menurut Petunjuk Penggunaan Buku (hlm. xii), materi terpadu disajikan pada Bab 8 (Perubahan Iklim) yang dilaksanakan dengan unit of inquiry — sebuah projek untuk menyelesaikan masalah atau isu lingkungan dari berbagai sudut pandang fisika, kimia, dan biologi. Sub-materi IPA-11 "Mitigasi dan Adaptasi terhadap Perubahan Iklim" dirancang sebagai projek unit of inquiry.
- **Nama sub-materi mengikuti Panduan, nama bab mengikuti buku:** "Sistem Pengukuran dalam Kerja Ilmiah" (Panduan: Sistem Pengukuran dalam Kerja Ilmiah); "Struktur Atom: Fakta di Balik Materi" adalah judul Bab 3 buku; "Hukum Dasar Kimia di Sekitar Kita" adalah judul Bab 4 buku.

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu ilmiah (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan ilmiah, atau penyusunan hipotesis.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan hening cipta, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep IPA dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksperimen dengan alat sekitar, pemodelan fisik, atau investigasi isu sosial-ekologis (misalnya perubahan iklim, krisis energi, atau kesehatan masyarakat).<br>- Menjawab tantangan riil dunia profesional (misal: berperan sebagai peneliti lingkungan atau perancang energi terbarukan). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi, praktikum motorik, atau permainan peran (role-play).<br>- Pembuatan produk kreatif berkelompok (poster digital Canva, video Reels pendek, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas IPA |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan sains dari berbagai sumber.<br>4. Murid mengorganisasikan informasi sains dasar secara mandiri. | - *"Amati video wabah ini. Apa yang kalian rasakan? Mengapa virus bisa menyebar begitu cepat?"*<br>- *"Mari kita identifikasi variabel-variabel apa saja yang memengaruhi pertumbuhan jamur."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep IPA ke dalam situasi nyata atau baru.<br>2. Melakukan praktik eksperimental pemecahan masalah / penyelidikan ilmiah.<br>3. Berpikir kritis mengolah data eksperimen (tabel/grafik) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan data suhu dan curah hujan ini untuk memodelkan gejala perubahan iklim di daerah kalian!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 aksi praktis menghemat energi di rumah kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen ilmiah pada postermu!"*<br>- *"Tuliskan komitmen harian kalian untuk menekan emisi karbon rumah di selembar daun kertas, lalu gantungkan di Pohon Komitmen Kelas!"* |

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
         - Praktikum sains/kinestetik
         - Uji hipotesis kolaboratif
         - Menemukan pola sains (Aha! Moment)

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
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui pemecahan masalah sains nyata atau kreasi aksi sosial-ekologis, dengan TP terakhir menekankan refleksi dan aksi nyata.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: IPA
- Kelas: {Kelas} (ditentukan oleh sub-materi yang dipilih — lihat §1.6; bukan pilihan bebas)
- Jumlah Sesi/Pertemuan: {Jumlah_Pertemuan}
- Alokasi Waktu per Sesi: {JP_per_Sesi} (1 JP = 45 menit)
- Topik Utama: {Topik}
- Sub-Materi Esensial: {Sub_Materi}
- Rujukan Buku: {Rujukan_Buku} (Bab kelas terpilih dari §1.6; bila tidak ada bab khusus, tulis "[Kelas X — tidak ada bab khusus]" — JANGAN mengarang Bab yang tidak ada)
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
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD eksperimen kontekstual lengkap dengan identitas kelompok, petunjuk praktikum, alur pengumpulan data, tabel pengamatan sains, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan manipulasi alat sains).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk sains murid mencakup akurasi sains, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis data/grafik riil atau studi kasus sosial-ekologis, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis sains yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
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
import databaseIPA from './ipa_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databaseIPA[topikKey]) {
      setProfilCentang(databaseIPA[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databaseIPA).map((key) => (
          <option key={key}>{databaseIPA[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databaseIPA[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databaseIPA[selectedTopik].cp_target : ''} rows="3" />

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
    Mata Pelajaran: IPA SMA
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
