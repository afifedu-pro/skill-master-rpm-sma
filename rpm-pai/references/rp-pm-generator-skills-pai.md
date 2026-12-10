# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — PENDIDIKAN AGAMA ISLAM DAN BUDI PEKERTI SMA FASE E/F
## Panduan Konfigurasi Sistem, Database Fase E/F PAI dan Budi Pekerti, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum PAI dan Budi Pekerti Fase E/F, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP PAI dan Budi Pekerti Fase E/F dikutip verbatim dari **Lampiran I amandemen BKPDM No. 020 Tahun 2026** (perubahan atas SK Kepala BSKAP No. 046/H/KR/2025), bagian **1.1** (hlm. 4–9 berkas amandemen) — teks lengkapnya tersimpan di `research/cp-per-mapel/cp-pai.md`. **PAI TIDAK MEMILIKI Buku Panduan Mata Pelajaran** (tidak ada Panduan PAI dalam seri BSKAP 2025; lihat §1.6) — karena itu materi dan TP disusun langsung dari CP (patokan utama) dan isi Buku Siswa. Referensi bab dari Buku Siswa Kelas X (2021, Cetakan Pertama, ISBN 978-602-244-546-3 (jil. lengkap) / 978-602-244-547-0 (jil. 1), 344 hlm, 10 bab), Kelas XI (2021, Cetakan Pertama, ISBN 978-602-244-684-2 (jil. 2), 376 hlm, 10 bab), dan Kelas XII (2022, Cetakan Pertama, ISBN 978-602-244-677-4 (jil. 3), 376 hlm, 10 bab) — **isi ketiga buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi**; temuan audit: (1) wakaf dan sumber hukum Islam tidak punya bab khusus di buku mana pun; (2) ekonomi syariah Fase F tidak punya bab khusus di Buku XI/XII; (3) pembagian semester hanya dinyatakan eksplisit di Buku X (lihat §1.6 dan `references/semester-map.json`). Ketiga buku cocok dengan metadata katalog SIBI (id 656, 1476, 2454); salinan Kelas XII berasal dari mirror Zenodo yang sudah diverifikasi identik dengan edisi resmi (tautan PDF SIBI-nya 404). **1 JP SMA = 45 menit.**

**Cakupan agama:** skill ini memuat **Pendidikan Agama Islam dan Budi Pekerti saja**. CP pada Lampiran I amandemen memang memuat enam agama (1.1 Islam, 1.2 Kristen, dan seterusnya), tetapi berkas `cp-pai.md` hanya menyalin bagian 1.1 (Islam) dan Buku Siswa yang dipakai adalah Buku Siswa PAI Islam. Guru agama lain (Kristen, Katolik, Hindu, Buddha, Khonghucu) memakai skill tersendiri dengan CP dan Buku Siswa agamanya masing-masing — pola yang sama seperti skill RPM PAI SMP, yang juga memuat Islam saja (5 materi = 5 elemen CP Islam). **JANGAN mencampur materi agama lain ke dalam skill ini.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"Pendidikan Agama Islam dan Budi Pekerti"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. PAI Fase E = Kelas X; PAI Fase F = Kelas XI dan XII.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 5 Materi Pokok Fase E/F PAI dan Budi Pekerti (lihat Database di Bagian 2).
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

## 2. DATABASE UTUH FASE E/F PAI DAN BUDI PEKERTI & INTEGRASI CP
*(Sumber Grounding: CP amandemen BKPDM 020/2026 Lampiran I 1.1 & Analisis CP — CP dikutip verbatim dari amandemen; materi mengikuti 5 elemen CP karena tidak ada Pemetaan Materi Esensial Panduan)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Al-Qur'an Hadis",
    "sub_materi_essensial": [
      "Berlomba-lomba dalam Kebaikan dan Etos Kerja",
      "Berpikir Kritis dan Semangat Mencintai Iptek",
      "Cinta Tanah Air dan Moderasi Beragama",
      "Larangan Pergaulan Bebas dan Zina",
      "Sabar dalam Menghadapi Musibah dan Ujian",
      "Toleransi dan Memelihara Kehidupan Manusia"
    ],
    "buku": {
      "Berlomba-lomba dalam Kebaikan dan Etos Kerja": {
        "X": [
          "Buku X Bab 1 — Meraih Kesuksesan dengan Kompetisi dalam Kebaikan dan Etos Kerja"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Berpikir Kritis dan Semangat Mencintai Iptek": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab 1 — Membiasakan Berpikir Kritis dan Semangat Mencintai Iptek"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Cinta Tanah Air dan Moderasi Beragama": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 6 — Cinta Tanah Air dan Moderasi Beragama"
        ]
      },
      "Larangan Pergaulan Bebas dan Zina": {
        "X": [
          "Buku X Bab 6 — Menjauhi Pergaulan Bebas dan Perbuatan Zina untuk Melindungi Harkat dan Martabat Manusia"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Sabar dalam Menghadapi Musibah dan Ujian": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 1 — Sabar Dalam Menghadapi Musibah Dan Ujian"
        ]
      },
      "Toleransi dan Memelihara Kehidupan Manusia": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab 6 — Menguatkan Kerukunan melalui Toleransi dan Memelihara Kehidupan Manusia"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Pada akhir Fase E, murid membaca, menghafal, menulis, dan menganalisis ayat Al-Qur'an tentang perintah berlomba-lomba dalam kebaikan, larangan pergaulan bebas, dan zina beserta hadis terkait. Pada akhir Fase F, murid membaca, menghafal, menulis, dan merefleksikan ayat Al-Qur'an tentang pentingnya berpikir kritis, ilmu pengetahuan dan teknologi, memelihara kehidupan manusia, dan moderasi beragama beserta hadis terkait.",
    "suggested_profil": [
      "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa",
      "Penalaran Kritis",
      "Komunikasi",
      "Kemandirian"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Ayat dan Hadis",
      "Penilaian Kinerja Membaca dan Menghafal Ayat"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Penerapan Ayat dalam Kehidupan",
      "Rubrik Presentasi Tafsir Ayat"
    ]
  },
  "Materi 2": {
    "topik": "Akidah",
    "sub_materi_essensial": [
      "Bukti Beriman: Janji, Syukur, Lisan, dan Aib",
      "Ilmu Kalam",
      "Iman, Islam, dan Ihsan",
      "Mencintai Allah Swt., Khauf, Raja', dan Tawakkal",
      "Menjaga Kehormatan, Ikhlas, Malu, dan Zuhud",
      "Syu'abul Iman (Cabang-cabang Iman)"
    ],
    "buku": {
      "Bukti Beriman: Janji, Syukur, Lisan, dan Aib": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab 2 — Bukti Beriman: Memenuhi Janji, Mensyukuri Nikmat, Memelihara Lisan, Menutupi Aib Orang Lain"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Ilmu Kalam": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 7 — Ilmu Kalam"
        ]
      },
      "Iman, Islam, dan Ihsan": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 2 — Indahnya Kehidupan Bermakna"
        ]
      },
      "Mencintai Allah Swt., Khauf, Raja', dan Tawakkal": {
        "X": [
          "Buku X Bab 7 — Hakikat Mencintai Allah Swt., Khauf, Raja', dan Tawakkal Kepada-Nya"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menjaga Kehormatan, Ikhlas, Malu, dan Zuhud": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab 7 — Menguatkan Iman dengan Menjaga Kehormatan, Ikhlas, Malu, dan Zuhud"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Syu'abul Iman (Cabang-cabang Iman)": {
        "X": [
          "Buku X Bab 2 — Memahami Hakikat dan Mewujudkan Ketauhidan dengan Syu'abul (Cabang) Iman"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Pada akhir Fase E, murid meyakini dan merefleksikan beberapa cabang iman (syu'ab al-īmān). Pada akhir Fase F, murid meyakini dan merefleksikan beberapa cabang iman (syu'ab al-īmān) serta keterkaitan antara iman, Islam, dan ihsan.",
    "suggested_profil": [
      "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa",
      "Penalaran Kritis",
      "Komunikasi",
      "Kemandirian"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Cabang Iman",
      "Jurnal Refleksi Pengamalan Iman"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Penerapan Cabang Iman",
      "Rubrik Presentasi Keterkaitan Iman, Islam, dan Ihsan"
    ]
  },
  "Materi 3": {
    "topik": "Akhlak",
    "sub_materi_essensial": [
      "Adab Menggunakan Media Sosial",
      "Menghindari Akhlak Madzmumah dan Membiasakan Akhlak Mahmudah",
      "Menghindari Berfoya-foya, Riya', Sum'ah, Takabbur, dan Hasad",
      "Menghindari Perkelahian Pelajar, Minuman Keras, dan Narkoba",
      "Munafik dan Keras Hati",
      "Sikap Inovatif dan Etika dalam Berorganisasi"
    ],
    "buku": {
      "Adab Menggunakan Media Sosial": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab 8 — Adab Menggunakan Media Sosial"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menghindari Akhlak Madzmumah dan Membiasakan Akhlak Mahmudah": {
        "X": [
          "Buku X Bab 8 — Menghindari Akhlak Madzmumah dan Membiasakan Akhlak Mahmudah Agar Hidup Nyaman dan Berkah"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menghindari Berfoya-foya, Riya', Sum'ah, Takabbur, dan Hasad": {
        "X": [
          "Buku X Bab 3 — Menjalani Hidup Penuh Manfaat dengan Menghindari Berfoya-foya, Riya', Sum'ah, Takabbur, dan Hasad"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Menghindari Perkelahian Pelajar, Minuman Keras, dan Narkoba": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab 3 — Menghindari Perkelahian Pelajar, Minuman Keras, dan Narkoba"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Munafik dan Keras Hati": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 3 — Munafik dan Keras Hati Tak Akan Pernah Maju"
        ]
      },
      "Sikap Inovatif dan Etika dalam Berorganisasi": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 8 — Sikap Inovatif dan Etika dalam Berorganisasi"
        ]
      }
    },
    "cp_target": "Pada akhir Fase E, murid menerapkan manfaat menghindari penyakit hati. Pada akhir Fase F, murid menerapkan manfaat menghindari penyakit sosial serta merefleksikan adab bermasyarakat dan etika digital dalam Islam.",
    "suggested_profil": [
      "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa",
      "Kewargaan",
      "Kolaborasi",
      "Komunikasi"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Kasus Akhlak",
      "Observasi Pembiasaan Akhlak Mulia"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Penyakit Hati dan Penyakit Sosial",
      "Rubrik Proyek Kampanye Akhlak Mulia"
    ]
  },
  "Materi 4": {
    "topik": "Fikih",
    "sub_materi_essensial": [
      "Al-Kulliyatu al-Khamsah",
      "Dakwah, Khotbah, dan Tablig",
      "Ekonomi Syariah dan Wakaf",
      "Ekonomi Syariah: Asuransi, Bank, dan Koperasi Syariah",
      "Ijtihad",
      "Ketentuan Pernikahan dalam Islam",
      "Kewarisan dalam Islam",
      "Sumber Hukum Islam dan Wakaf"
    ],
    "buku": {
      "Al-Kulliyatu al-Khamsah": {
        "X": [
          "Buku X Bab 9 — Menerapkan al-Kulliyatu al-Khamsah dalam Kehidupan Sehari-hari"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Dakwah, Khotbah, dan Tablig": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab 4 — Menebarkan Islam dengan Santun dan Damai Melalui Dakwah, Khutbah, dan Tablig"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Ekonomi Syariah dan Wakaf": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Ekonomi Syariah: Asuransi, Bank, dan Koperasi Syariah": {
        "X": [
          "Buku X Bab 4 — Asuransi, Bank, Koperasi Syariah untuk Perekonomian Umat dan Bisnis yang Maslahah"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Ijtihad": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 9 — Ijtihad"
        ]
      },
      "Ketentuan Pernikahan dalam Islam": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab 9 — Ketentuan Pernikahan dalam Islam"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Kewarisan dalam Islam": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 4 — Kewarisan dan Kearifan dalam Islam"
        ]
      },
      "Sumber Hukum Islam dan Wakaf": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Pada akhir Fase E, murid menerapkan dan merefleksikan sumber hukum Islam, pentingnya menjaga lima prinsip dasar hukum Islam (al-kulliyāt al-khamsah), ekonomi syariah, dan wakaf. Pada akhir Fase F, murid menerapkan dan merefleksikan ketentuan khotbah, tablig dan dakwah, ekonomi syariah, wakaf, munakahat, dan mawaris.",
    "suggested_profil": [
      "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa",
      "Penalaran Kritis",
      "Kewargaan",
      "Kolaborasi"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Ketentuan Fikih",
      "Penilaian Kinerja Praktik (Khutbah, Perhitungan Waris)"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Fikih Muamalah dan Ibadah",
      "Rubrik Proyek Praktik Fikih"
    ]
  },
  "Materi 5": {
    "topik": "Sejarah Peradaban Islam",
    "sub_materi_essensial": [
      "Metode Dakwah Wali Songo di Tanah Jawa",
      "Peradaban Islam pada Masa Modern",
      "Peran Organisasi Islam di Indonesia",
      "Peran Ulama Penyebar Islam di Indonesia",
      "Perkembangan Peradaban Islam di Dunia",
      "Ulama Indonesia yang Mendunia"
    ],
    "buku": {
      "Metode Dakwah Wali Songo di Tanah Jawa": {
        "X": [
          "Buku X Bab 10 — Peran Tokoh Ulama dalam Penyebaran Islam di Indonesia (Metode Dakwah Islam oleh Wali Songo di Tanah Jawa)"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Peradaban Islam pada Masa Modern": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab 10 — Peradaban Islam pada Masa Modern"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Peran Organisasi Islam di Indonesia": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 10 — Peran Organisasi Islam di Indonesia"
        ]
      },
      "Peran Ulama Penyebar Islam di Indonesia": {
        "X": [
          "Buku X Bab 5 — Meneladani Peran Ulama Penyebar Ajaran Islam di Indonesia"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      },
      "Perkembangan Peradaban Islam di Dunia": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XII": [
          "Buku XII Bab 5 — Perkembangan Peradaban Islam di Dunia"
        ]
      },
      "Ulama Indonesia yang Mendunia": {
        "X": [
          "Tidak ada bab khusus — lihat §1.6"
        ],
        "XI": [
          "Buku XI Bab 5 — Meneladani Jejak Langkah Ulama Indonesia yang Mendunia"
        ],
        "XII": [
          "Tidak ada bab khusus — lihat §1.6"
        ]
      }
    },
    "cp_target": "Pada akhir Fase E, murid merefleksikan peran tokoh ulama dalam penyebaran Islam di Indonesia. Pada akhir Fase F, murid merefleksikan peran tokoh ulama Indonesia dalam perkembangan peradaban Islam di dunia dan peran organisasi-organisasi Islam di Indonesia.",
    "suggested_profil": [
      "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa",
      "Kewargaan",
      "Penalaran Kritis",
      "Komunikasi"
    ],
    "suggested_asesmen_formatif": [
      "Lembar Kerja Analisis Sejarah Tokoh Ulama",
      "Tugas Bagan Garis Waktu (Timeline) Peradaban Islam"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Peran Ulama dan Organisasi Islam",
      "Rubrik Presentasi Sejarah Peradaban Islam"
    ]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

**PAI tidak memiliki Buku Panduan Mata Pelajaran.** Berbeda dengan mapel SMA lain yang Pemetaan Materi Esensialnya diambil dari Panduan, PAI tidak punya Panduan dalam seri BSKAP 2025 — karena itu struktur 5 materi di skill ini mengikuti **5 elemen CP** (Al-Qur'an Hadis, Akidah, Akhlak, Fikih, Sejarah Peradaban Islam), dan sub-materi diturunkan dari bab-bab Buku Siswa yang dipetakan ke elemen CP-nya (dipastikan dari "Tujuan Pembelajaran" tiap bab, bukan hanya judul bab).

Buku yang dipakai:
- Kelas X — "Pendidikan Agama Islam dan Budi Pekerti untuk SMA/SMK Kelas X" (2021, Cetakan Pertama, ISBN 978-602-244-546-3 (jil. lengkap) / 978-602-244-547-0 (jil. 1); 344 hlm; 10 bab; Daftar Isi menyatakan eksplisit Semester 1 = Bab 1–5, Semester 2 = Bab 6–10).
- Kelas XI — "Pendidikan Agama Islam dan Budi Pekerti untuk SMA/SMK Kelas XI" (2021, Cetakan Pertama, ISBN 978-602-244-684-2 (jil. 2); 376 hlm; 10 bab).
- Kelas XII — "Pendidikan Agama Islam dan Budi Pekerti untuk SMA/SMK/MA Kelas XII" (2022, Cetakan Pertama, ISBN 978-602-244-677-4 (jil. 3); 376 hlm; 10 bab; salinan dari mirror Zenodo, terverifikasi identik dengan edisi resmi).

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| PAI-01 Al-Qur'an Hadis | Berlomba-lomba dalam Kebaikan dan Etos Kerja | X | Buku X Bab 1 — Meraih Kesuksesan dengan Kompetisi dalam Kebaikan dan Etos Kerja |
| PAI-01 Al-Qur'an Hadis | Berpikir Kritis dan Semangat Mencintai Iptek | XI | Buku XI Bab 1 — Membiasakan Berpikir Kritis dan Semangat Mencintai Iptek |
| PAI-01 Al-Qur'an Hadis | Cinta Tanah Air dan Moderasi Beragama | XII | Buku XII Bab 6 — Cinta Tanah Air dan Moderasi Beragama |
| PAI-01 Al-Qur'an Hadis | Larangan Pergaulan Bebas dan Zina | X | Buku X Bab 6 — Menjauhi Pergaulan Bebas dan Perbuatan Zina untuk Melindungi Harkat dan Martabat Manusia |
| PAI-01 Al-Qur'an Hadis | Sabar dalam Menghadapi Musibah dan Ujian | XII | Buku XII Bab 1 — Sabar Dalam Menghadapi Musibah Dan Ujian |
| PAI-01 Al-Qur'an Hadis | Toleransi dan Memelihara Kehidupan Manusia | XI | Buku XI Bab 6 — Menguatkan Kerukunan melalui Toleransi dan Memelihara Kehidupan Manusia |
| PAI-02 Akidah | Bukti Beriman: Janji, Syukur, Lisan, dan Aib | XI | Buku XI Bab 2 — Bukti Beriman: Memenuhi Janji, Mensyukuri Nikmat, Memelihara Lisan, Menutupi Aib Orang Lain |
| PAI-02 Akidah | Ilmu Kalam | XII | Buku XII Bab 7 — Ilmu Kalam |
| PAI-02 Akidah | Iman, Islam, dan Ihsan | XII | Buku XII Bab 2 — Indahnya Kehidupan Bermakna |
| PAI-02 Akidah | Mencintai Allah Swt., Khauf, Raja', dan Tawakkal | X | Buku X Bab 7 — Hakikat Mencintai Allah Swt., Khauf, Raja', dan Tawakkal Kepada-Nya |
| PAI-02 Akidah | Menjaga Kehormatan, Ikhlas, Malu, dan Zuhud | XI | Buku XI Bab 7 — Menguatkan Iman dengan Menjaga Kehormatan, Ikhlas, Malu, dan Zuhud |
| PAI-02 Akidah | Syu'abul Iman (Cabang-cabang Iman) | X | Buku X Bab 2 — Memahami Hakikat dan Mewujudkan Ketauhidan dengan Syu'abul (Cabang) Iman |
| PAI-03 Akhlak | Adab Menggunakan Media Sosial | XI | Buku XI Bab 8 — Adab Menggunakan Media Sosial |
| PAI-03 Akhlak | Menghindari Akhlak Madzmumah dan Membiasakan Akhlak Mahmudah | X | Buku X Bab 8 — Menghindari Akhlak Madzmumah dan Membiasakan Akhlak Mahmudah Agar Hidup Nyaman dan Berkah |
| PAI-03 Akhlak | Menghindari Berfoya-foya, Riya', Sum'ah, Takabbur, dan Hasad | X | Buku X Bab 3 — Menjalani Hidup Penuh Manfaat dengan Menghindari Berfoya-foya, Riya', Sum'ah, Takabbur, dan Hasad |
| PAI-03 Akhlak | Menghindari Perkelahian Pelajar, Minuman Keras, dan Narkoba | XI | Buku XI Bab 3 — Menghindari Perkelahian Pelajar, Minuman Keras, dan Narkoba |
| PAI-03 Akhlak | Munafik dan Keras Hati | XII | Buku XII Bab 3 — Munafik dan Keras Hati Tak Akan Pernah Maju |
| PAI-03 Akhlak | Sikap Inovatif dan Etika dalam Berorganisasi | XII | Buku XII Bab 8 — Sikap Inovatif dan Etika dalam Berorganisasi |
| PAI-04 Fikih | Al-Kulliyatu al-Khamsah | X | Buku X Bab 9 — Menerapkan al-Kulliyatu al-Khamsah dalam Kehidupan Sehari-hari |
| PAI-04 Fikih | Dakwah, Khotbah, dan Tablig | XI | Buku XI Bab 4 — Menebarkan Islam dengan Santun dan Damai Melalui Dakwah, Khutbah, dan Tablig |
| PAI-04 Fikih | Ekonomi Syariah dan Wakaf | XII | Tidak ada bab khusus — lihat §1.6 |
| PAI-04 Fikih | Ekonomi Syariah: Asuransi, Bank, dan Koperasi Syariah | X | Buku X Bab 4 — Asuransi, Bank, Koperasi Syariah untuk Perekonomian Umat dan Bisnis yang Maslahah |
| PAI-04 Fikih | Ijtihad | XII | Buku XII Bab 9 — Ijtihad |
| PAI-04 Fikih | Ketentuan Pernikahan dalam Islam | XI | Buku XI Bab 9 — Ketentuan Pernikahan dalam Islam |
| PAI-04 Fikih | Kewarisan dalam Islam | XII | Buku XII Bab 4 — Kewarisan dan Kearifan dalam Islam |
| PAI-04 Fikih | Sumber Hukum Islam dan Wakaf | X | Tidak ada bab khusus — lihat §1.6 |
| PAI-05 Sejarah Peradaban Islam | Metode Dakwah Wali Songo di Tanah Jawa | X | Buku X Bab 10 — Peran Tokoh Ulama dalam Penyebaran Islam di Indonesia (Metode Dakwah Islam oleh Wali Songo di Tanah Jawa) |
| PAI-05 Sejarah Peradaban Islam | Peradaban Islam pada Masa Modern | XI | Buku XI Bab 10 — Peradaban Islam pada Masa Modern |
| PAI-05 Sejarah Peradaban Islam | Peran Organisasi Islam di Indonesia | XII | Buku XII Bab 10 — Peran Organisasi Islam di Indonesia |
| PAI-05 Sejarah Peradaban Islam | Peran Ulama Penyebar Islam di Indonesia | X | Buku X Bab 5 — Meneladani Peran Ulama Penyebar Ajaran Islam di Indonesia |
| PAI-05 Sejarah Peradaban Islam | Perkembangan Peradaban Islam di Dunia | XII | Buku XII Bab 5 — Perkembangan Peradaban Islam di Dunia |
| PAI-05 Sejarah Peradaban Islam | Ulama Indonesia yang Mendunia | XI | Buku XI Bab 5 — Meneladani Jejak Langkah Ulama Indonesia yang Mendunia |
Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas).
- **Sub-materi tanpa bab khusus:** "Sumber Hukum Islam dan Wakaf" (Kelas X) dan "Ekonomi Syariah dan Wakaf" (Kelas XII) — CP Fase E butir 5.4 menuntut sumber hukum Islam dan wakaf, CP Fase F butir 6.4 menuntut ekonomi syariah dan wakaf, tetapi tidak ada bab khusus untuk ketiganya di Buku X, XI, maupun XII ("wakaf" hanya disebut sepintas: 1 kali di Buku X Bab 4 dalam konteks koperasi syariah, 0 kali di Buku XI, dan 3 kali sepintas di Buku XII; "sumber hukum Islam" juga hanya disebut sepintas). TP keduanya dirancang dari CP sebagai materi ajar (keputusan yang sama seperti pola SMP). Penempatan kelas dan semester keduanya tercantum di `_tidak_pasti` di `references/semester-map.json` untuk dikoreksi guru.
- **Klasifikasi Bab 1 XII ("Sabar Dalam Menghadapi Musibah Dan Ujian"):** dimasukkan ke Al-Qur'an Hadis (PAI-01), bukan Akidah — strukturnya adalah kajian ayat dan hadis (membaca, menghafal, tafsir Q.S. al-Baqarah/2: 155–156 dan Q.S. Ibrahim/14: 9 serta hadis tentang sabar), sejajar dengan Bab 1 dan Bab 6 Kelas X yang juga kajian ayat. Bila guru memandang sabar sebagai cabang iman, sub-materi ini dapat dipindah ke Akidah (PAI-02); dicatat di `_tidak_pasti`.
- **Ilmu Kalam (Bab 7 XII):** diklasifikasikan ke Akidah (PAI-02) karena ilmu kalam adalah ilmu tentang akidah, walau CP 6.2 tidak menyebutnya secara eksplisit; dicatat di `_tidak_pasti`.
- **Ayat acuan tiap sub-materi Al-Qur'an Hadis (dari isi bab, bukan hanya judul):** X Bab 1 = Q.S. al-Māidah/5: 48 dan Q.S. at-Taubah/9: 105; X Bab 6 = Q.S. al-Isrā'/17: 32 dan Q.S. an-Nūr/24: 2; XI Bab 1 = Q.S. Āli 'Imrān/3: 190–191 dan Q.S. ar-Raḥmān/55: 33; XI Bab 6 = Q.S. Yūnus/10: 40–41 dan Q.S. al-Māidah/5: 32; XII Bab 1 = Q.S. al-Baqarah/2: 155–156 dan Q.S. Ibrāhīm/14: 9; XII Bab 6 = Q.S. al-Qaṣaṣ/28: 85 dan Q.S. al-Baqarah/2: 143.
- **Nama sub-materi mengikuti elemen CP dan isi bab; nama bab mengikuti buku:** "Indahnya Kehidupan Bermakna" (Bab 2 XII) adalah bab tentang iman, Islam, dan ihsan; "Munafik dan Keras Hati Tak Akan Pernah Maju" (Bab 3 XII) adalah bab tentang penyakit sosial; "Sikap Inovatif dan Etika dalam Berorganisasi" (Bab 8 XII) adalah bab tentang adab bermasyarakat.

---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu dan kesadaran beragama. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan, atau penyusunan hipotesis.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan tadabbur, perenungan ayat, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep agama dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Telaah ayat atau hadis yang dikaitkan dengan peristiwa nyata (misalnya perundungan, hoaks, atau pinjaman online).<br>- Menjawab tantangan riil (misal: berperan sebagai dai muda atau penyusun kampanye akhlak mulia). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi praktik ibadah, permainan peran (role-play), atau praktik khutbah.<br>- Pembuatan produk kreatif berkelompok (poster dakwah digital, video pendek, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas PAI |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan dari berbagai sumber.<br>4. Murid mengorganisasikan informasi secara mandiri. | - *"Amati poster ajakan berbuat baik ini. Ayat apa yang mendasari ajakan itu?"*<br>- *"Mari kita identifikasi cabang iman apa saja yang sudah kita amalkan minggu ini."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep ke dalam situasi baru atau nyata.<br>2. Melakukan praktik pemecahan masalah / penyelidikan.<br>3. Berpikir kritis mengolah data atau dalil menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan Q.S. al-Māidah/5: 32 untuk menilai kasus perundungan di sekolah kalian!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 aksi praktis menghindari hoaks!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah argumen dalil pada postermu!"*<br>- *"Tuliskan komitmen harian kalian untuk menjaga lisan di selembar kertas, lalu tempelkan di Pohon Komitmen Kelas!"* |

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
│    Penyelidikan / Telaah Dalil / Olah Data   │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / GEMBIRA ]
         - Telaah ayat dan hadis
         - Uji hipotesis kolaboratif
         - Menemukan hikmah (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi proses kerja
         - Penilaian diri & Metakognisi
         - Menanamkan nilai akhlak & komitmen moral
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
   c. Kontekstualisasi/Keterampilan Proses: Cara murid mencapai kompetensi tersebut (misalnya melalui telaah ayat dan hadis, diskusi kelompok, analisis kasus nyata, atau pembuatan solusi kreatif).
3. TP harus selaras dengan gradasi taksonomi Pembalaman Belajar:
   - TP 1: Berorientasi pada tahap "Memahami" (C2-C4) melalui telaah dasar ayat, hadis, atau konsep.
   - TP 2 s.d. TP terakhir: Berorientasi pada "Mengaplikasi" dan "Merefleksi" (C4-C6) melalui pemecahan masalah nyata atau kreasi aksi, dengan TP terakhir menekankan refleksi dan aksi nyata.
4. Tulis output langsung dalam bentuk penomoran bullet-list yang rapi, bersih, tanpa preamble basa-basi.
```

---

## 5. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

```text
[SYSTEM INSTRUCTION: GENERATE RP PM FULL]
Anda adalah AI Modul Ajar Kurikulum Merdeka Terhebat di Indonesia. Tugas Anda adalah meng-generate dokumen Rencana Pelaksanaan Pembelajaran Mendalam (RP PM) secara utuh, lengkap, dan tanpa bagian yang disingkat/dihilangkan. Format dan pola penulisan wajib mengikuti secara presisi standar layout di `references/layout-standard.md` — JANGAN meniru format dokumen contoh lain sebagai template.

INPUT PARAMETER DARI APLIKASI:
- Satuan Pendidikan: {Nama_Sekolah}
- Mata Pelajaran: Pendidikan Agama Islam dan Budi Pekerti
- Kelas: {Kelas} (ditentukan oleh sub-materi yang dipilih — lihat §1.6; bukan pilihan bebas)
- Jumlah Sesi/Pertemuan: {Jumlah_Pertemuan}
- Alokasi Waktu per Sesi: {JP_per_Sesi} (1 JP = 45 menit)
- Topik Utama: {Topik}
- Sub-Materi Esensial: {Sub_Materi}
- Rujukan Buku: {Rujukan_Buku} (Bab kelas terpilih dari §1.6; bila tidak ada bab khusus, tulis "[Kelas X — tidak ada bab khusus]" atau "[Kelas XII — tidak ada bab khusus]" — JANGAN mengarang Bab yang tidak ada)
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
- Penerapan prinsip dan pengalaman belajar mendalam harus dimasukkan secara logis dan kontekstual mengikuti panduan logika pemetaan di Bagian 3.

### 3. LAMPIRAN INSTRUMEN EVALUASI / ASESMEN UTUH
Hasilkan lampiran instrumen asesmen lengkap (tanpa template kosong atau instruksi "guru membuat soal sendiri"). Sediakan instrumen nyata sesuai pilihan checklist user:
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD telaah ayat/hadis kontekstual lengkap dengan identitas kelompok, petunjuk telaah, alur pengumpulan data, tabel pengamatan, dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan telaah dalil).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk dakwah murid mencakup akurasi dalil, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis studi kasus sosial-keagamaan, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
5.  **Jika "Esai Studi Kasus Real-World (SOLO Taxonomy)" dicentang**: Buatkan minimal 2 soal studi kasus esai berbasis masalah sosial-keagamaan atau dunia nyata, lengkap dengan Rubrik Penilaian Gradasi Kompetensi berskala 0-4 menggunakan indikator SOLO Taxonomy (Prestructural, Unistructural, Multistructural, Relational, Extended Abstract) sesuai panduan Modul 3.2.
6.  **Jika "Jurnal Refleksi Mandiri" dicentang**: Sediakan lembar penilaian diri metakognitif (self-assessment) berbasis pertanyaan panduan reflektif (misalnya "sekarang saya paham bahwa...", "tantangan terbesar saya adalah...", "komitmen nyata saya untuk mengamalkan ajaran Islam adalah...").

Aturan layout yang mengikat (lihat `references/layout-standard.md`): ukuran kertas F4 (210 × 330 mm); gunakan kata "Murid"; tiap kelompok daftar memakai numId Word baru sendiri dengan restart dari 1; dan patuhi aturan kata terlarang di SKILL.md bagian Pola asesmen terintegrasi.

Seluruh dokumen harus ditulis menggunakan bahasa Indonesia yang baik, baku, profesional, dan menginspirasi bagi guru pembaca.
```

---

## 6. CONTOH IMPLEMENTASI INTEGRASI CODEBASE (FRONTEND REACT & BACKEND API)

### A. Contoh Logika Dropdown Dinamis (React.js):
```javascript
import React, { useState } from 'react';
import databasePAI from './pai_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databasePAI[topikKey]) {
      setProfilCentang(databasePAI[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={(e) => handleTopikChange(e)}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databasePAI).map((key) => (
          <option key={key} value={key}>{databasePAI[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databasePAI[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databasePAI[selectedTopik].cp_target : ''} rows="3" />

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
    - Tahap Penyelidikan / Telaah Dalil / Kerja Ilmiah wajib memicu Pengalaman "MENGAPLIKASI" dan Prinsip "BERMAKNA" serta "MENGGEMBIRAKAN" melalui aktivitas interaktif.
    - Tahap Penutup / Evaluasi / Refleksi Diri wajib memicu Pengalaman "MEREFLEKSI" dan Prinsip "BERKESADARAN" melalui evaluasi diri, metakognisi, dan komitmen moral pribadi murid.
  `;

  const userPrompt = `
    Buatkan modul RP PM lengkap dengan data parameter berikut:
    Satuan Pendidikan: ${sekolah}
    Mata Pelajaran: Pendidikan Agama Islam dan Budi Pekerti SMA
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
