# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — SOSIOLOGI SMA FASE F
## Panduan Konfigurasi Sistem, Database Fase F Sosiologi, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran Sosiologi 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum Sosiologi Fase F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP Sosiologi Fase F dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025, Lampiran II Bagian XVI; materi SOS-01 s.d. SOS-04 mengikuti Pemetaan Materi Esensial Panduan Mata Pelajaran Sosiologi Fase F 2025 (hlm. 14); pembagian kelas mengikuti contoh ATP Panduan (hlm. 42); referensi bab dari Buku Siswa Sosiologi XI (Pratiwi & Purwasih, Edisi Revisi 2024, ISBN 978-623-388-481-5 (jil. 1 PDF)) dan XII (Purwasih & Pratiwi, Cetakan Pertama 2022, ISBN 978-602-427-973-8 (jil. 2)) — **isi kedua buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi**; empat temuan audit: pemberdayaan tidak punya bab khusus di Buku XI, kelompok sosial tidak punya bab khusus di Buku XII, kelas buku vs kelas ajar pada SOS-03, dan penempatan Buku XII Bab 4 sebagai penutup SOS-04 (lihat §1.6). **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"Sosiologi"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. Sosiologi Fase F hanya Kelas XI dan XII.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 4 Materi Pokok Fase F Sosiologi (lihat Database di Bagian 2).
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

## 2. DATABASE UTUH FASE F SOSIOLOGI & INTEGRASI CP
*(Sumber Grounding: Panduan Mata Pelajaran Sosiologi 2025 & Analisis CP — CP dikutip verbatim dari SK 046/H/KR/2025 Lampiran II Bagian XVI)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Masalah Sosial dan Upaya Pemecahan Masalah Sosial berdasarkan Perspektif Pemberdayaan Masyarakat",
    "sub_materi_essensial": [
      "Konsep Masalah Sosial",
      "Ragam Masalah Sosial",
      "Penelitian Sosial untuk Pemecahan Masalah Sosial",
      "Pemberdayaan Masyarakat sebagai Pendekatan Pemecahan Masalah Sosial"
    ],
    "buku": {
      "Konsep Masalah Sosial": {
        "XI": ["Buku XI Bab 1 — Masalah Sosial (§A Mengenal Masalah Sosial)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Ragam Masalah Sosial": {
        "XI": ["Buku XI Bab 1 — Masalah Sosial (§B Ragam Masalah Sosial)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Penelitian Sosial untuk Pemecahan Masalah Sosial": {
        "XI": ["Buku XI Bab 1 — Masalah Sosial (§C Penelitian Berbasis Pemecahan Masalah Sosial)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Pemberdayaan Masyarakat sebagai Pendekatan Pemecahan Masalah Sosial": {
        "XI": ["Tidak ada bab khusus — lihat §1.6 (pemberdayaan hanya disebut sepintas di Buku XI; diperdalam di Buku XII Bab 4 — Pemberdayaan Komunitas Berbasis Kearifan Lokal)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid menganalisis berbagai permasalahan sosial yang terjadi di masyarakat dan menyusun pemecahan masalah sosial dalam perspektif pemberdayaan.",
    "suggested_profil": ["Penalaran Kritis", "Kolaborasi", "Komunikasi", "Kewargaan"],
    "suggested_asesmen_formatif": ["LKPD Penelitian Masalah Sosial", "Jurnal Refleksi Masalah Sosial di Lingkungan Sekitar"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Masalah Sosial", "Rubrik Projek Pemberdayaan Masyarakat"]
  },
  "Materi 2": {
    "topik": "Konflik dan Integrasi Sosial",
    "sub_materi_essensial": [
      "Konsep dan Jenis-Jenis Konflik Sosial",
      "Faktor Penyebab dan Dampak Konflik Sosial",
      "Penanganan Konflik Sosial untuk Menciptakan Perdamaian",
      "Penelitian Berbasis Pemecahan Konflik",
      "Integrasi Sosial"
    ],
    "buku": {
      "Konsep dan Jenis-Jenis Konflik Sosial": {
        "XI": ["Buku XI Bab 2 — Konflik Sosial (§A Mengenal Konflik Sosial)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Faktor Penyebab dan Dampak Konflik Sosial": {
        "XI": ["Buku XI Bab 2 — Konflik Sosial (§A Mengenal Konflik Sosial; Tabel 2.2 Jenis, Potensi, dan Dampak Konflik Sosial)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Penanganan Konflik Sosial untuk Menciptakan Perdamaian": {
        "XI": ["Buku XI Bab 2 — Konflik Sosial (§B Penanganan Konflik Sosial untuk Menciptakan Perdamaian)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Penelitian Berbasis Pemecahan Konflik": {
        "XI": ["Buku XI Bab 2 — Konflik Sosial (§C Penelitian Berbasis Pemecahan Konflik)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Integrasi Sosial": {
        "XI": ["Buku XI Bab 3 — Membangun Harmoni Sosial (§A Prinsip-Prinsip Membangun Harmoni Sosial; bagian Integrasi Sosial)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid menganalisis berbagai permasalahan sosial, konflik, dan integrasi sosial yang terjadi di masyarakat.",
    "suggested_profil": ["Penalaran Kritis", "Kolaborasi", "Komunikasi", "Kewargaan"],
    "suggested_asesmen_formatif": ["LKPD Analisis Konflik Sosial", "Rubrik Observasi Simulasi Mediasi"],
    "suggested_asesmen_sumatif": ["Esai Studi Kasus Konflik Sosial", "Rubrik Projek Integrasi Sosial"]
  },
  "Materi 3": {
    "topik": "Prinsip Kesetaraan dalam Perbedaan Sosial yang Digunakan untuk Mewujudkan Masyarakat Multikultural",
    "sub_materi_essensial": [
      "Kelompok Sosial sebagai Realitas Empiris dalam Masyarakat Majemuk",
      "Prinsip Kesetaraan dalam Perbedaan Sosial",
      "Membangun Harmoni Sosial untuk Mewujudkan Masyarakat Multikultural"
    ],
    "buku": {
      "Kelompok Sosial sebagai Realitas Empiris dalam Masyarakat Majemuk": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Tidak ada bab khusus — lihat §1.6 (kelompok sosial hanya disebut sepintas di Buku XII, mis. Bab 4 tentang komunitas sebagai kelompok sosial)"]
      },
      "Prinsip Kesetaraan dalam Perbedaan Sosial": {
        "XI": ["Buku XI Bab 3 — Membangun Harmoni Sosial (§A: integrasi, inklusi, dan kesetaraan sosial; diajarkan di Kelas XII mengikuti ATP Panduan — tidak ada bab khusus di Buku XII)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      },
      "Membangun Harmoni Sosial untuk Mewujudkan Masyarakat Multikultural": {
        "XI": ["Buku XI Bab 3 — Membangun Harmoni Sosial (§A Prinsip-Prinsip, §B Upaya, §C Merancang Aksi; diajarkan di Kelas XII mengikuti ATP Panduan — bab ini ada di Buku XI)"],
        "XII": ["Tidak ada bab khusus — lihat §1.6"]
      }
    },
    "cp_target": "Murid menerapkan prinsip kesetaraan dalam perbedaan sosial yang digunakan untuk mewujudkan masyarakat multikultural.",
    "suggested_profil": ["Kewargaan", "Penalaran Kritis", "Kolaborasi", "Komunikasi"],
    "suggested_asesmen_formatif": ["LKPD Studi Kasus Diskriminasi dan Marginalisasi", "Jurnal Refleksi Multikultural"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Kesetaraan dalam Perbedaan Sosial", "Rubrik Projek Kampanye Toleransi"]
  },
  "Materi 4": {
    "topik": "Hubungan Perubahan Sosial pada Kelompok atau Komunitas dan Globalisasi",
    "sub_materi_essensial": [
      "Konsep dan Teori Perubahan Sosial",
      "Bentuk dan Dampak Perubahan Sosial",
      "Globalisasi dan Masyarakat Digital",
      "Masalah Sosial Akibat Globalisasi dan Era Digital",
      "Pemberdayaan Komunitas Berbasis Kearifan Lokal"
    ],
    "buku": {
      "Konsep dan Teori Perubahan Sosial": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 1 — Perubahan Sosial (§A Memahami Perubahan Sosial; §B Teori dan Bentuk Perubahan Sosial)"]
      },
      "Bentuk dan Dampak Perubahan Sosial": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 1 — Perubahan Sosial (§B Teori dan Bentuk Perubahan Sosial; §C Dampak Perubahan Sosial)"]
      },
      "Globalisasi dan Masyarakat Digital": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 2 — Globalisasi dan Masyarakat Digital (§A Memahami Globalisasi; §B Perkembangan Masyarakat Digital; §C Respons Masyarakat Terhadap Globalisasi dan Era Digital)"]
      },
      "Masalah Sosial Akibat Globalisasi dan Era Digital": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 3 — Masalah Sosial Akibat Globalisasi dan Era Digital (§A Penyebab; §B Ragam; §C Upaya Mengatasi Masalah)"]
      },
      "Pemberdayaan Komunitas Berbasis Kearifan Lokal": {
        "XI": ["Tidak ada bab khusus — lihat §1.6"],
        "XII": ["Buku XII Bab 4 — Pemberdayaan Komunitas Berbasis Kearifan Lokal (§A Pemberdayaan dan Potensi Kearifan Lokal; §B Berbagai Aksi Pemberdayaan Komunitas; §C Tahapan Pemberdayaan Komunitas Lokal)"]
      }
    },
    "cp_target": "Murid menganalisis hubungan perubahan sosial pada kelompok atau komunitas dan globalisasi.",
    "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kolaborasi", "Kewargaan"],
    "suggested_asesmen_formatif": ["LKPD Analisis Perubahan Sosial", "Lembar Kerja Analisis Dampak Globalisasi"],
    "suggested_asesmen_sumatif": ["Tes Studi Kasus Globalisasi dan Masyarakat Digital", "Rubrik Projek Aksi Pemberdayaan Komunitas"]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Pengecualian SOS-03 (kelas buku vs kelas ajar):** dua sub-materi SOS-03 ("Prinsip Kesetaraan dalam Perbedaan Sosial" dan "Membangun Harmoni Sosial untuk Mewujudkan Masyarakat Multikultural") diajarkan di **Kelas XII** mengikuti contoh ATP Panduan (hlm. 42, butir 5–6), tetapi bab yang membahasnya — Buku XI Bab 3 "Membangun Harmoni Sosial" — ada di **Buku XI**; tidak ada bab khusus di Buku XII. Pada kedua sub-materi itu, kunci `buku.XI` memuat bab rujukan beserta catatan kelas ajarnya, dan kunci `buku.XII` memuat penanda "Tidak ada bab khusus". Di alur chat (Langkah 2 SKILL.md) keduanya ditampilkan sebagai "(Kelas XII — Buku XI Bab 3 — Membangun Harmoni Sosial)".

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

Buku yang dipakai:
- Kelas XI — "Sosiologi untuk SMA/MA Kelas XI (Edisi Revisi)" (Seli Septiana Pratiwi, Joan Hesti Gita Purwasih; Edisi Revisi 2024; ISBN 978-623-388-481-5 (jil. 1 PDF); 210 hlm; 3 bab: Bab 1 Masalah Sosial; Bab 2 Konflik Sosial; Bab 3 Membangun Harmoni Sosial).
- Kelas XII — "Sosiologi untuk SMA/MA Kelas XII" (Joan Hesti Gita Purwasih, Seli Septiana Pratiwi; Cetakan Pertama 2022; ISBN 978-602-427-973-8 (jil. 2); 226 hlm; 4 bab: Bab 1 Perubahan Sosial; Bab 2 Globalisasi dan Masyarakat Digital; Bab 3 Masalah Sosial Akibat Globalisasi dan Era Digital; Bab 4 Pemberdayaan Komunitas Berbasis Kearifan Lokal). **Tidak ada Edisi Revisi Buku XII** — yang beredar di katalog SIBI maupun di berbagai sumber semuanya Cetakan Pertama 2022 yang sama; buku ini adalah edisi yang berlaku.

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| SOS-01 Masalah Sosial dan Pemberdayaan Masyarakat | Konsep Masalah Sosial | XI | Buku XI Bab 1 — Masalah Sosial (§A Mengenal Masalah Sosial) |
| SOS-01 Masalah Sosial dan Pemberdayaan Masyarakat | Ragam Masalah Sosial | XI | Buku XI Bab 1 — Masalah Sosial (§B Ragam Masalah Sosial) |
| SOS-01 Masalah Sosial dan Pemberdayaan Masyarakat | Penelitian Sosial untuk Pemecahan Masalah Sosial | XI | Buku XI Bab 1 — Masalah Sosial (§C Penelitian Berbasis Pemecahan Masalah Sosial) |
| SOS-01 Masalah Sosial dan Pemberdayaan Masyarakat | Pemberdayaan Masyarakat sebagai Pendekatan Pemecahan Masalah Sosial | XI | Tidak ada bab khusus — lihat §1.6 |
| SOS-02 Konflik dan Integrasi Sosial | Konsep dan Jenis-Jenis Konflik Sosial | XI | Buku XI Bab 2 — Konflik Sosial (§A Mengenal Konflik Sosial) |
| SOS-02 Konflik dan Integrasi Sosial | Faktor Penyebab dan Dampak Konflik Sosial | XI | Buku XI Bab 2 — Konflik Sosial (§A; Tabel 2.2 Jenis, Potensi, dan Dampak Konflik Sosial) |
| SOS-02 Konflik dan Integrasi Sosial | Penanganan Konflik Sosial untuk Menciptakan Perdamaian | XI | Buku XI Bab 2 — Konflik Sosial (§B Penanganan Konflik Sosial untuk Menciptakan Perdamaian) |
| SOS-02 Konflik dan Integrasi Sosial | Penelitian Berbasis Pemecahan Konflik | XI | Buku XI Bab 2 — Konflik Sosial (§C Penelitian Berbasis Pemecahan Konflik) |
| SOS-02 Konflik dan Integrasi Sosial | Integrasi Sosial | XI | Buku XI Bab 3 — Membangun Harmoni Sosial (§A Prinsip-Prinsip Membangun Harmoni Sosial; bagian Integrasi Sosial) |
| SOS-03 Prinsip Kesetaraan dan Masyarakat Multikultural | Kelompok Sosial sebagai Realitas Empiris dalam Masyarakat Majemuk | XII | Tidak ada bab khusus — lihat §1.6 |
| SOS-03 Prinsip Kesetaraan dan Masyarakat Multikultural | Prinsip Kesetaraan dalam Perbedaan Sosial | XII | Buku XI Bab 3 — Membangun Harmoni Sosial (§A: integrasi, inklusi, dan kesetaraan sosial; diajarkan di Kelas XII mengikuti ATP Panduan) |
| SOS-03 Prinsip Kesetaraan dan Masyarakat Multikultural | Membangun Harmoni Sosial untuk Mewujudkan Masyarakat Multikultural | XII | Buku XI Bab 3 — Membangun Harmoni Sosial (§A Prinsip-Prinsip, §B Upaya, §C Merancang Aksi; diajarkan di Kelas XII mengikuti ATP Panduan) |
| SOS-04 Perubahan Sosial dan Globalisasi | Konsep dan Teori Perubahan Sosial | XII | Buku XII Bab 1 — Perubahan Sosial (§A Memahami Perubahan Sosial; §B Teori dan Bentuk Perubahan Sosial) |
| SOS-04 Perubahan Sosial dan Globalisasi | Bentuk dan Dampak Perubahan Sosial | XII | Buku XII Bab 1 — Perubahan Sosial (§B Teori dan Bentuk Perubahan Sosial; §C Dampak Perubahan Sosial) |
| SOS-04 Perubahan Sosial dan Globalisasi | Globalisasi dan Masyarakat Digital | XII | Buku XII Bab 2 — Globalisasi dan Masyarakat Digital |
| SOS-04 Perubahan Sosial dan Globalisasi | Masalah Sosial Akibat Globalisasi dan Era Digital | XII | Buku XII Bab 3 — Masalah Sosial Akibat Globalisasi dan Era Digital |
| SOS-04 Perubahan Sosial dan Globalisasi | Pemberdayaan Komunitas Berbasis Kearifan Lokal | XII | Buku XII Bab 4 — Pemberdayaan Komunitas Berbasis Kearifan Lokal |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas ajar (kolom "Kelas" pada tabel di atas), mengikuti contoh ATP Panduan Sosiologi 2025 (hlm. 42): XI = masalah sosial, pemberdayaan, konflik, integrasi; XII = kelompok sosial, kesetaraan, perubahan sosial, globalisasi.
- **Kelas buku vs kelas ajar (SOS-03):** "Prinsip Kesetaraan dalam Perbedaan Sosial" dan "Membangun Harmoni Sosial untuk Mewujudkan Masyarakat Multikultural" diajarkan di Kelas XII, tetapi bab rujukannya (Buku XI Bab 3) ada di Buku XI. Di Kelas XII materi itu diajarkan dari CP/Panduan dengan merujuk bab Buku XI tersebut — jangan klaim ada Bab 3 di Buku XII. Guru yang mengajar di Kelas XI dapat memakai Bab 3 XI sebagai pendalaman SOS-02 (Integrasi Sosial dan harmoni).
- **Sub-materi tanpa bab khusus:** "Pemberdayaan Masyarakat sebagai Pendekatan Pemecahan Masalah Sosial" (Buku XI hanya menyebut pemberdayaan sepintas — "pemberdayaan akan kalian pelajari lebih lanjut di kelas XII"; pendalamannya di Buku XII Bab 4) dan "Kelompok Sosial sebagai Realitas Empiris dalam Masyarakat Majemuk" (Buku XII hanya menyebut kelompok sosial sepintas, mis. Bab 4 tentang komunitas sebagai kelompok sosial) — tidak ada bab khusus di buku kelasnya; TP-nya dirancang dari CP/Panduan sebagai materi ajar (keputusan yang sama seperti pola SMP).
- **Penempatan Buku XII Bab 4 (Pemberdayaan Komunitas Berbasis Kearifan Lokal):** ditempatkan sebagai penutup SOS-04, bukan SOS-01. Panduan memetakan pemberdayaan-sebagai-pendekatan di bawah Materi 1 (XI), tetapi Bab 4 membahas pemberdayaan komunitas sebagai aksi/respons terhadap perubahan sosial dan globalisasi (kearifan lokal, aksi pemberdayaan, tahapan, evaluasi). Pembacaan alternatif: guru dapat memakainya sebagai pendalaman SOS-01 di Kelas XII.
- **Nama sub-materi mengikuti Panduan, nama bab mengikuti buku:** "Penelitian Berbasis Pemecahan Masalah Sosial" dan "Penelitian Berbasis Pemecahan Konflik" adalah judul §C Bab 1 dan Bab 2 Buku XI; "Membangun Harmoni Sosial" adalah judul Bab 3 Buku XI; "Masalah Sosial Akibat Globalisasi dan Era Digital" adalah judul Bab 3 Buku XII.

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu ilmiah (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan sosiologis, atau penyusunan hipotesis sosial.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan hening cipta, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep sosiologi dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Penyelidikan lapangan, wawancara tokoh masyarakat, atau investigasi isu sosial-ekologis (misalnya kemiskinan, konflik antarkelompok, atau perubahan iklim).<br>- Menjawab tantangan riil dunia sosial (misal: berperan sebagai mediator konflik atau perancang program pemberdayaan komunitas). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi mediasi konflik, permainan peran (role-play), atau debat isu sosial.<br>- Pembuatan produk kreatif berkelompok (poster digital Canva, video Reels pendek, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Sosiologi |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena sosial yang dekat.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan sosiologis dari berbagai sumber.<br>4. Murid mengorganisasikan informasi sosial dasar secara mandiri. | - *"Amati foto anak jalanan ini. Apa yang kalian rasakan? Mengapa fenomena itu bisa terjadi di kota kita?"*<br>- *"Mari kita identifikasi faktor-faktor apa saja yang dapat memicu konflik antar kelompok di masyarakat."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep sosiologi ke dalam situasi sosial baru atau nyata.<br>2. Melakukan praktik penyelidikan sosial / pemecahan masalah nyata.<br>3. Berpikir kritis mengolah data sosial (tabel/grafik/studi kasus) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan data angka kemiskinan dan rasio Gini ini untuk menganalisis ketimpangan di daerah kalian!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 aksi praktis membangun harmoni sosial di sekolah kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen sosiologis pada postermu!"*<br>- *"Tuliskan komitmen harian kalian untuk merawat keberagaman di selembar daun kertas, lalu gantungkan di Pohon Komitmen Kelas!"* |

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
│    Penyelidikan / Observasi / Olah Data      │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Penyelidikan sosial / wawancara
         - Uji hipotesis kolaboratif
         - Menemukan pola sosial (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi proses kerja penyelidikan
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
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui pemecahan masalah sosial nyata atau kreasi aksi sosial, dengan TP terakhir menekankan refleksi dan aksi nyata.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: Sosiologi
- Kelas: {Kelas} (ditentukan oleh sub-materi yang dipilih — lihat §1.6; bukan pilihan bebas)
- Jumlah Sesi/Pertemuan: {Jumlah_Pertemuan}
- Alokasi Waktu per Sesi: {JP_per_Sesi} (1 JP = 45 menit)
- Topik Utama: {Topik}
- Sub-Materi Esensial: {Sub_Materi}
- Rujukan Buku: {Rujukan_Buku} (Bab kelas terpilih dari §1.6; bila tidak ada bab khusus, tulis "[Kelas XI — tidak ada bab khusus]" atau "[Kelas XII — tidak ada bab khusus]" — JANGAN mengarang Bab yang tidak ada; pengecualian SOS-03: dua sub-materi diajarkan di Kelas XII dengan rujukan Bab Buku XI — tulis "[Kelas XII — Buku XI Bab 3 — Membangun Harmoni Sosial]")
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
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD penyelidikan sosial kontekstual lengkap dengan identitas kelompok, petunjuk pengumpulan data, alur pengumpulan data, tabel pengamatan sosial, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan pengumpulan data lapangan).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk sosiologis murid mencakup akurasi konsep sosiologi, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis data/grafik riil atau studi kasus sosial, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis sosiologis yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
5.  **Jika "Esai Studi Kasus Real-World (SOLO Taxonomy)" dicentang**: Buatkan minimal 2 soal studi kasus esai berbasis masalah sosial atau dunia nyata, lengkap dengan Rubrik Penilaian Gradasi Kompetensi berskala 0-4 menggunakan indikator SOLO Taxonomy (Prestructural, Unistructural, Multistructural, Relational, Extended Abstract) sesuai panduan Modul 3.2.
6.  **Jika "Jurnal Refleksi Mandiri" dicentang**: Sediakan lembar penilaian diri metakognitif (self-assessment) berbasis pertanyaan panduan reflektif (misalnya "sekarang saya paham bahwa...", "tantangan terbesar saya adalah...", "komitmen nyata saya untuk merawat keberagaman adalah...").

Aturan layout yang mengikat (lihat `references/layout-standard.md`): ukuran kertas F4 (210 × 330 mm); gunakan kata "Murid"; tiap kelompok daftar memakai numId Word baru sendiri dengan restart dari 1; dan patuhi aturan kata terlarang di SKILL.md bagian Pola asesmen terintegrasi.

Seluruh dokumen harus ditulis menggunakan bahasa Indonesia yang baik, baku, profesional, dan menginspirasi bagi guru pembaca.
```

---

## 6. CONTOH IMPLEMENTASI INTEGRASI CODEBASE (FRONTEND REACT & BACKEND API)

### A. Contoh Logika Dropdown Dinamis (React.js):
```javascript
import React, { useState } from 'react';
import databaseSosiologi from './sosiologi_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databaseSosiologi[topikKey]) {
      setProfilCentang(databaseSosiologi[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databaseSosiologi).map((key) => (
          <option key={key} value={key}>{databaseSosiologi[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databaseSosiologi[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databaseSosiologi[selectedTopik].cp_target : ''} rows="3" />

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
    - Tahap Penyelidikan / Observasi / Kerja Lapangan wajib memicu Pengalaman "MENGAPLIKASI" dan Prinsip "BERMAKNA" serta "MENGGEMBIRAKAN" melalui aktivitas interaktif.
    - Tahap Penutup / Evaluasi / Refleksi Diri wajib memicu Pengalaman "MEREFLEKSI" dan Prinsip "BERKESADARAN" melalui evaluasi diri, metakognisi, dan komitmen moral pribadi murid.
  `;

  const userPrompt = `
    Buatkan modul RP PM lengkap dengan data parameter berikut:
    Satuan Pendidikan: ${sekolah}
    Mata Pelajaran: Sosiologi SMA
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
