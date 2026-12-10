# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RP PM) GENERATOR SKILLS — IPS SMA FASE E
## Panduan Konfigurasi Sistem, Database Fase E IPS, dan Logika Kecerdasan Buatan (AI)
*(Berdasarkan Modul 3.1, Modul 3.2, Analisis CP, Panduan Mata Pelajaran IPS 2025, dan Template RP PM standar)*

Dokumen ini adalah cetak biru (*blueprint*) sekaligus berkas instruksi teknis (*skills*) yang digunakan oleh mesin kecerdasan buatan (AI) pada aplikasi **RPM Generator**. Dokumen ini merangkum seluruh parameter input, database kurikulum IPS Fase E, logika pengambilan keputusan berbasis modul pembelajaran mendalam (Modul 3.1 & 3.2), serta Master System Prompt untuk menghasilkan Tujuan Pembelajaran (TP) dan modul RP PM yang utuh.

**Dasar penyusunan (10 Des 2026):** CP IPS Fase E dikutip verbatim dari SK Kepala BSKAP No. 046/H/KR/2025 (Lampiran II, Bagian XII) — berkas `research/cp-per-mapel/cp-ips-fase-e.md` (blok Fase D dihapus; hanya Fase E yang dipakai); materi IPS-01 s.d. IPS-11 mengikuti 11 butir ATP Panduan Mata Pelajaran IPS Fase D dan E 2025 (hlm. 83–85) yang menguraikan 9 baris Pemetaan Materi Esensial (hlm. 16–17) — baris 1 Pemetaan diurai menjadi IPS-01 dan IPS-02, baris 8 diurai menjadi IPS-09 dan IPS-10 (lihat §1.6); cp_target tiap materi disusun dari fragmen-fragmen verbatim butir Pemahaman Konsep CP 2.1 (klausa topik materi itu persis seperti tertulis di CP) + klausa keterampilan proses dari butir 2.2 yang sama, dirangkai dengan ";"; referensi bab dari Buku Siswa IPS X (Sari Oktaiana, Efvinggo Fasya Jaya, M. Rizky Satria, Edisi Revisi 2023, ISBN 978-623-118-469-6 (jil. 1)) — **isi buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi**; temuan audit (Bab II C terbagi dua materi, penomoran Bab IV E melompat) lihat §1.6. **1 JP SMA = 45 menit.**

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
2.  **Mata Pelajaran**: Terkunci otomatis pada **"IPS"**.
3.  **Kelas**: Otomatis mengikuti kelas yang ditetapkan untuk sub-materi terpilih (lihat §1.6) — bukan pilihan bebas; tidak ada dropdown Kelas. IPS Fase E hanya Kelas X.
4.  **Jumlah Pertemuan**: Dropdown Pilihan `["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]`.
5.  **JP per Sesi (Pertemuan)**: Dropdown Pilihan:
    *   `"2 JP (@45 Menit)"` (Total 90 Menit)
    *   `"3 JP (@45 Menit)"` (Total 135 Menit)
    *   `"4 JP (@45 Menit)"` (Total 180 Menit)
    *   `"5 JP (@45 Menit)"` (Total 225 Menit)
6.  **Pilih Topik/CP Terintegrasi**: Dropdown 11 Materi Pokok Fase E IPS (lihat Database di Bagian 2).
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
*(Sumber Grounding: SK 046/H/KR/2025 Lampiran II Bagian XII & Panduan Mata Pelajaran IPS Fase D dan E 2025 — CP dikutip verbatim dari SK 046)*

Berikut adalah data terstruktur berbentuk JSON yang harus diintegrasikan ke sistem untuk dropdown dinamis:

```json
{
  "Materi 1": {
    "topik": "Konsep Dasar Geografi dan Fenomena Geografi Fisik",
    "sub_materi_essensial": [
      "Atmosfer, Iklim, dan Cuaca",
      "Hidrosfer dan Pemanfaatan Sumber Daya Air",
      "Konsep Dasar, Aspek, dan Prinsip Geografi",
      "Litosfer: Tektonisme, Vulkanisme, dan Seisme"
    ],
    "buku": {
      "Konsep Dasar, Aspek, dan Prinsip Geografi": {
        "X": [
          "Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§D.1 Perkembangan Ilmu Geografi; §D.2 Objek dan Pendekatan Geografi; §D.3 Geografi: Aspek, Konsep Dasar, dan Prinsip)"
        ]
      },
      "Litosfer: Tektonisme, Vulkanisme, dan Seisme": {
        "X": [
          "Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§C.1 Karakteristik Lapisan Bumi; §C.2 Tektonisme dan Dampaknya bagi Kehidupan; §C.3 Vulkanisme dan Dampaknya bagi Kehidupan; §C.4 Seisme dan Dampaknya bagi Kehidupan; §C.5 Pelapukan, Erosi, dan Sedimentasi)"
        ]
      },
      "Atmosfer, Iklim, dan Cuaca": {
        "X": [
          "Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§D.1 Lapisan Atmosfer; §D.2 Iklim dan Cuaca Wilayah Indonesia; §D.3 Pengaruh Iklim dan Cuaca bagi Kehidupan)"
        ]
      },
      "Hidrosfer dan Pemanfaatan Sumber Daya Air": {
        "X": [
          "Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§E.1 Siklus Air; §E.2 Perairan Darat dan Pemanfaatan Sumber Daya; §E.3 Perairan Laut dan Pemanfaatan Sumber Daya Hasil Laut; §E.4 Potensi Bencana Hidrometeorologi dan Upaya Mitigasi)"
        ]
      }
    },
    "cp_target": "Menjelaskan konsep dasar geografi, fenomena geografi fisik melalui litosfer, atmosfer, dan hidrosfer sebagai ruang hidup; menerapkan keterampilan proses dengan cara mengamati fenomena kehidupan manusia dalam dimensi ruang dan waktu secara sistematis, mengumpulkan informasi dari sumber primer dan/atau sekunder, menarik simpulan, mengomunikasikan hasil analisis, dan merefleksikannya serta menyusun rencana tindak lanjut.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kolaborasi",
      "Kemandirian",
      "Kreativitas"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Fenomena Geosfer",
      "Jurnal Refleksi Ruang Hidup"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Bencana Geosfer",
      "Rubrik Proyek Peta Risiko"
    ]
  },
  "Materi 2": {
    "topik": "Teknologi Geospasial: Peta, Penginderaan Jauh, dan SIG",
    "sub_materi_essensial": [
      "Penginderaan Jauh",
      "Peta sebagai Alat Kajian Geografi",
      "Sistem Informasi Geografis (SIG)"
    ],
    "buku": {
      "Peta sebagai Alat Kajian Geografi": {
        "X": [
          "Buku X Bab 2 — Penelitian Sosial (§C.1 Peta)"
        ]
      },
      "Penginderaan Jauh": {
        "X": [
          "Buku X Bab 2 — Penelitian Sosial (§C.2 Penginderaan Jauh)"
        ]
      },
      "Sistem Informasi Geografis (SIG)": {
        "X": [
          "Buku X Bab 2 — Penelitian Sosial (§C.3 Sistem Informasi Geografis)"
        ]
      }
    },
    "cp_target": "Mengimplementasikan teknologi geospasial berupa peta, penginderaan jauh dan Sistem Informasi Geografis (SIG); menerapkan keterampilan proses dengan cara mengamati fenomena kehidupan manusia dalam dimensi ruang dan waktu secara sistematis, mengumpulkan informasi dari sumber primer dan/atau sekunder, menarik simpulan, mengomunikasikan hasil analisis, dan merefleksikannya serta menyusun rencana tindak lanjut.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kreativitas",
      "Kolaborasi",
      "Kemandirian"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Membaca Peta dan Citra",
      "Rubrik Observasi Praktik SIG"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Pemanfaatan SIG",
      "Rubrik Proyek Peta Digital"
    ]
  },
  "Materi 3": {
    "topik": "Hakikat Ilmu Ekonomi",
    "sub_materi_essensial": [
      "Bertindak Ekonomis: Skala Prioritas dan Biaya Peluang",
      "Kebutuhan Manusia dan Kelangkaan Sumber Daya",
      "Permintaan, Penawaran, dan Terbentuknya Harga Pasar",
      "Sejarah dan Pembagian Ilmu Ekonomi"
    ],
    "buku": {
      "Sejarah dan Pembagian Ilmu Ekonomi": {
        "X": [
          "Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§B.1 Sejarah Ilmu Ekonomi; §B.4 Pembagian Ilmu Ekonomi)"
        ]
      },
      "Kebutuhan Manusia dan Kelangkaan Sumber Daya": {
        "X": [
          "Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§B.2 Kebutuhan Manusia dan Kelangkaan Sumber Daya)"
        ]
      },
      "Bertindak Ekonomis: Skala Prioritas dan Biaya Peluang": {
        "X": [
          "Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§B.3 Bertindak Ekonomis: Menyusun Skala Prioritas)"
        ]
      },
      "Permintaan, Penawaran, dan Terbentuknya Harga Pasar": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§D.1 Permintaan (Demand) Barang atau Jasa oleh Masyarakat; §D.2 Penawaran (Supply) Barang dan Jasa oleh Produsen; §D.3 Permintaan Masyarakat dan Penawaran Produsen; §D.4 Fungsi Permintaan dan Penawaran; §D.5 Masyarakat, Pasar, dan Kegiatan Ekonomi)"
        ]
      }
    },
    "cp_target": "Menelaah hakikat ilmu ekonomi sebagai ilmu yang mempelajari upaya manusia dalam memenuhi kebutuhan hidupnya; menerapkan keterampilan proses dengan cara mengamati fenomena kehidupan manusia dalam dimensi ruang dan waktu secara sistematis, mengumpulkan informasi dari sumber primer dan/atau sekunder, menarik simpulan, mengomunikasikan hasil analisis, dan merefleksikannya serta menyusun rencana tindak lanjut.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kemandirian",
      "Kreativitas",
      "Komunikasi"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Simulasi Pilihan Ekonomi",
      "Jurnal Refleksi Pengelolaan Uang Saku"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Mekanisme Pasar",
      "Rubrik Infografis Anggaran"
    ]
  },
  "Materi 4": {
    "topik": "Produk Keuangan Bank dan Nonbank",
    "sub_materi_essensial": [
      "Industri Keuangan Nonbank: Asuransi, Dana Pensiun, dan Lembaga Pembiayaan",
      "Lembaga Jasa Keuangan Khusus, Lembaga Keuangan Mikro, dan Pasar Modal",
      "Peran Bank dalam Kehidupan Masyarakat"
    ],
    "buku": {
      "Peran Bank dalam Kehidupan Masyarakat": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.1 Peran Bank dalam Kehidupan Masyarakat)"
        ]
      },
      "Industri Keuangan Nonbank: Asuransi, Dana Pensiun, dan Lembaga Pembiayaan": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.2 Industri Keuangan Non Bank (IKNB) dan Perannya dalam Kehidupan Masyarakat — bagian asuransi, dana pensiun, dan lembaga pembiayaan)"
        ]
      },
      "Lembaga Jasa Keuangan Khusus, Lembaga Keuangan Mikro, dan Pasar Modal": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.2 Industri Keuangan Non Bank (IKNB) — bagian lembaga jasa keuangan khusus, lembaga keuangan mikro, dan pasar modal)"
        ]
      }
    },
    "cp_target": "Membedakan produk keuangan bank dan nonbank sebagai dasar dalam menggunakan produk dan layanan; menerapkan keterampilan proses dengan cara mengamati fenomena kehidupan manusia dalam dimensi ruang dan waktu secara sistematis, mengumpulkan informasi dari sumber primer dan/atau sekunder, menarik simpulan, mengomunikasikan hasil analisis, dan merefleksikannya serta menyusun rencana tindak lanjut.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kemandirian",
      "Komunikasi",
      "Kreativitas"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Membandingkan Produk Keuangan",
      "Rubrik Observasi Diskusi Literasi Keuangan"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Pemilihan Produk Keuangan",
      "Rubrik Kampanye Literasi Keuangan"
    ]
  },
  "Materi 5": {
    "topik": "Risiko Keuangan dan Laporan Keuangan Pribadi",
    "sub_materi_essensial": [
      "Menyusun Laporan Keuangan Pribadi dan Ekonomi Digital",
      "Peran dan Fungsi Otoritas Jasa Keuangan (OJK)",
      "Risiko Keuangan dan Strategi Mitigasi"
    ],
    "buku": {
      "Risiko Keuangan dan Strategi Mitigasi": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.2 — studi kasus jebakan pinjaman online; §E.4 Peran dan Fungsi Otoritas Jasa Keuangan (OJK) — ciri pinjaman online ilegal)"
        ]
      },
      "Peran dan Fungsi Otoritas Jasa Keuangan (OJK)": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.4 Peran dan Fungsi Otoritas Jasa Keuangan (OJK) dalam Kehidupan Masyarakat)"
        ]
      },
      "Menyusun Laporan Keuangan Pribadi dan Ekonomi Digital": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.5 Membuat Laporan Keuangan Pribadi dan Ekonomi Digital)"
        ]
      }
    },
    "cp_target": "Membedakan produk keuangan bank dan nonbank sebagai dasar dalam menggunakan produk dan layanan, risiko keuangan dan menyusun laporan keuangan pribadi; menerapkan keterampilan proses dengan cara mengamati fenomena kehidupan manusia dalam dimensi ruang dan waktu secara sistematis, mengumpulkan informasi dari sumber primer dan/atau sekunder, menarik simpulan, mengomunikasikan hasil analisis, dan merefleksikannya serta menyusun rencana tindak lanjut.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kemandirian",
      "Kreativitas",
      "Komunikasi"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Risiko Keuangan",
      "Jurnal Keuangan Pribadi"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Pinjaman Online Ilegal",
      "Rubrik Portofolio Laporan Keuangan Pribadi"
    ]
  },
  "Materi 6": {
    "topik": "Fungsi Sosiologi",
    "sub_materi_essensial": [
      "Definisi, Objek Kajian, dan Fungsi Sosiologi",
      "Pengantar Sosiologi: Sejarah Kelahiran dan Perkembangan",
      "Sosialisasi, Nilai, dan Norma Sosial"
    ],
    "buku": {
      "Pengantar Sosiologi: Sejarah Kelahiran dan Perkembangan": {
        "X": [
          "Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§A.1 Pengantar Sosiologi: Sejarah Kelahiran dan Perkembangan Sosiologi)"
        ]
      },
      "Definisi, Objek Kajian, dan Fungsi Sosiologi": {
        "X": [
          "Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§A.2 Definisi, Objek Kajian, dan Fungsi Sosiologi)"
        ]
      },
      "Sosialisasi, Nilai, dan Norma Sosial": {
        "X": [
          "Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§A pengantar: sosialisasi, nilai dan norma sosial, serta lembaga sosial)"
        ]
      }
    },
    "cp_target": "Menjelaskan fungsi sosiologi sebagai ilmu yang secara kritis, analitis, kreatif, dan solutif mengkaji masyarakat; menerapkan keterampilan proses dengan cara mengamati fenomena kehidupan manusia dalam dimensi ruang dan waktu secara sistematis, mengumpulkan informasi dari sumber primer dan/atau sekunder, menarik simpulan, mengomunikasikan hasil analisis, dan merefleksikannya serta menyusun rencana tindak lanjut.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kolaborasi",
      "Komunikasi",
      "Kreativitas"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Gejala Sosial",
      "Jurnal Refleksi Perundungan"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Fungsi Sosiologi",
      "Rubrik Esai Sosiologi"
    ]
  },
  "Materi 7": {
    "topik": "Status dan Peran Individu serta Gejala Sosial",
    "sub_materi_essensial": [
      "Gejala Sosial: Keluarga, Kependudukan, dan Lingkungan Hidup",
      "Ragam Gejala Sosial: Kemiskinan dan Kejahatan",
      "Status dan Peran Sosial",
      "Stratifikasi dan Mobilitas Sosial"
    ],
    "buku": {
      "Status dan Peran Sosial": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§A.2 Status dan Peran Sosial)"
        ]
      },
      "Stratifikasi dan Mobilitas Sosial": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§A.1 Stratifikasi Sosial; §A.3 Mobilitas Sosial)"
        ]
      },
      "Ragam Gejala Sosial: Kemiskinan dan Kejahatan": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§B.1 Kemiskinan; §B.2 Kejahatan)"
        ]
      },
      "Gejala Sosial: Keluarga, Kependudukan, dan Lingkungan Hidup": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§B.3 Keluarga; §B.4 Kependudukan; §B.5 Masalah Lingkungan Hidup)"
        ]
      }
    },
    "cp_target": "Menelaah status dan peran individu dalam kelompok sosial dan memberikan contoh berbagai ragam gejala sosial yang ada di dalam masyarakat; menerapkan keterampilan proses dengan cara mengamati fenomena kehidupan manusia dalam dimensi ruang dan waktu secara sistematis, mengumpulkan informasi dari sumber primer dan/atau sekunder, menarik simpulan, mengomunikasikan hasil analisis, dan merefleksikannya serta menyusun rencana tindak lanjut.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kolaborasi",
      "Komunikasi",
      "Kewargaan"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Analisis Status dan Peran",
      "Rubrik Observasi Diskusi Gejala Sosial"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Gejala Sosial",
      "Rubrik Laporan Investigasi Sosial"
    ]
  },
  "Materi 8": {
    "topik": "Keragaman Manusia dan Budaya",
    "sub_materi_essensial": [
      "Dampak Diferensiasi Sosial Budaya",
      "Diferensiasi Sosial Budaya: Suku Bangsa, Gender, dan Religi",
      "Mata Pencaharian dan Profesi dalam Masyarakat Multikultural"
    ],
    "buku": {
      "Diferensiasi Sosial Budaya: Suku Bangsa, Gender, dan Religi": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§C.1 Suku Bangsa di Indonesia; §C.2 Jenis Kelamin dan Gender; §C.3 Sistem Religi)"
        ]
      },
      "Mata Pencaharian dan Profesi dalam Masyarakat Multikultural": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§C.4 Mata Pencarian dan Profesi)"
        ]
      },
      "Dampak Diferensiasi Sosial Budaya": {
        "X": [
          "Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§C.5 Dampak Diferensiasi Sosial Budaya)"
        ]
      }
    },
    "cp_target": "Menganalisis keragaman manusia dan budayanya sebagai bagian dari masyarakat multikultural; menerapkan keterampilan proses dengan cara mengamati fenomena kehidupan manusia dalam dimensi ruang dan waktu secara sistematis, mengumpulkan informasi dari sumber primer dan/atau sekunder, menarik simpulan, mengomunikasikan hasil analisis, dan merefleksikannya serta menyusun rencana tindak lanjut.",
    "suggested_profil": [
      "Kewargaan",
      "Penalaran Kritis",
      "Komunikasi",
      "Kolaborasi"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Klasifikasi Diferensiasi Sosial Budaya",
      "Jurnal Refleksi Keberagaman"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Masyarakat Multikultural",
      "Rubrik Proyek Pelestarian Budaya"
    ]
  },
  "Materi 9": {
    "topik": "Konsep Dasar Ilmu Sejarah",
    "sub_materi_essensial": [
      "Konsep Dasar Ilmu Sejarah",
      "Manfaat Belajar Sejarah",
      "Mengenal Ilmu Sejarah"
    ],
    "buku": {
      "Mengenal Ilmu Sejarah": {
        "X": [
          "Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§C.1 Mengenal Ilmu Sejarah)"
        ]
      },
      "Konsep Dasar Ilmu Sejarah": {
        "X": [
          "Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§C.2 Konsep Dasar Ilmu Sejarah)"
        ]
      },
      "Manfaat Belajar Sejarah": {
        "X": [
          "Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§C.3 Manfaat Belajar Sejarah)"
        ]
      }
    },
    "cp_target": "Menelaah konsep dasar ilmu sejarah; menerapkan keterampilan proses dengan cara mengamati fenomena kehidupan manusia dalam dimensi ruang dan waktu secara sistematis, mengumpulkan informasi dari sumber primer dan/atau sekunder, menarik simpulan, mengomunikasikan hasil analisis, dan merefleksikannya serta menyusun rencana tindak lanjut.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kewargaan",
      "Komunikasi",
      "Kemandirian"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Kronologi Sejarah Lokal",
      "Jurnal Refleksi Manfaat Sejarah"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Konsep Sejarah",
      "Rubrik Infografis Kronologi"
    ]
  },
  "Materi 10": {
    "topik": "Penelitian Sejarah",
    "sub_materi_essensial": [
      "Penelitian Sejarah: Heuristik dan Verifikasi",
      "Penelitian Sejarah: Interpretasi dan Historiografi",
      "Penelitian Sosial: Pengantar, Metode, dan Etika"
    ],
    "buku": {
      "Penelitian Sosial: Pengantar, Metode, dan Etika": {
        "X": [
          "Buku X Bab 2 — Penelitian Sosial (§A Penelitian Sosial Suatu Pengantar; §C Kekhasan Penelitian Geografi — bagian jenis penelitian, data, dan langkah penelitian)"
        ]
      },
      "Penelitian Sejarah: Heuristik dan Verifikasi": {
        "X": [
          "Buku X Bab 2 — Penelitian Sosial (§B.1 Heuristik; §B.2 Verifikasi)"
        ]
      },
      "Penelitian Sejarah: Interpretasi dan Historiografi": {
        "X": [
          "Buku X Bab 2 — Penelitian Sosial (§B.3 Interpretasi; §B.4 Historiografi)"
        ]
      }
    },
    "cp_target": "Menelaah konsep dasar ilmu sejarah dan mengimplementasikan penelitian sejarah untuk merefleksikan keterhubungan antara masa lampau, masa kini, dan masa yang akan datang; menerapkan keterampilan proses dengan cara mengamati fenomena kehidupan manusia dalam dimensi ruang dan waktu secara sistematis, mengumpulkan informasi dari sumber primer dan/atau sekunder, menarik simpulan, mengomunikasikan hasil analisis, dan merefleksikannya serta menyusun rencana tindak lanjut.",
    "suggested_profil": [
      "Penalaran Kritis",
      "Kemandirian",
      "Kolaborasi",
      "Komunikasi"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Tahapan Penelitian Sejarah",
      "Rubrik Observasi Penelitian Kelompok"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Kritik Sumber",
      "Rubrik Laporan Penelitian Sejarah"
    ]
  },
  "Materi 11": {
    "topik": "Peristiwa Penting: Kerajaan Hindu-Buddha hingga Kerajaan Islam",
    "sub_materi_essensial": [
      "Kehidupan Masyarakat pada Masa Kerajaan Hindu–Buddha",
      "Kehidupan Masyarakat pada Masa Kerajaan Islam",
      "Peninggalan Budaya Masa Kerajaan Hindu–Buddha",
      "Peninggalan Budaya Masa Kerajaan Islam"
    ],
    "buku": {
      "Kehidupan Masyarakat pada Masa Kerajaan Hindu–Buddha": {
        "X": [
          "Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§A.1 Perdagangan Dunia dan Perkembangan Kehidupan; §A.2 Jejak Hubungan Awal India dan Nusantara; §A.3 Proses Masuknya Pengaruh Budaya Hindu–Buddha; §A.4 Berdirinya Kerajaan-Kerajaan Hindu–Buddha di Nusantara; §A.5 Perkembangan Kehidupan pada Masa Kerajaan Hindu–Buddha)"
        ]
      },
      "Peninggalan Budaya Masa Kerajaan Hindu–Buddha": {
        "X": [
          "Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§A.6 Peninggalan Budaya Masa Kerajaan Hindu–Buddha)"
        ]
      },
      "Kehidupan Masyarakat pada Masa Kerajaan Islam": {
        "X": [
          "Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§B.1 Jejak Awal Pengaruh Islam di Nusantara; §B.2 Proses Penyebaran Pengaruh Budaya Islam di Nusantara; §B.3 Berdirinya Kerajaan-Kerajaan Islam di Nusantara; §B.4 Perkembangan Kehidupan pada Masa Kerajaan Islam)"
        ]
      },
      "Peninggalan Budaya Masa Kerajaan Islam": {
        "X": [
          "Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§B.5 Peninggalan Budaya Masa Kerajaan Islam)"
        ]
      }
    },
    "cp_target": "Menganalisis berbagai peristiwa atau kejadian penting dalam lingkup lokal, nasional dan global mulai dari masa kerajaan Hindu-Buddha hingga masa kerajaan Islam; menerapkan keterampilan proses dengan cara mengamati fenomena kehidupan manusia dalam dimensi ruang dan waktu secara sistematis, mengumpulkan informasi dari sumber primer dan/atau sekunder, menarik simpulan, mengomunikasikan hasil analisis, dan merefleksikannya serta menyusun rencana tindak lanjut.",
    "suggested_profil": [
      "Kewargaan",
      "Penalaran Kritis",
      "Komunikasi",
      "Kreativitas"
    ],
    "suggested_asesmen_formatif": [
      "LKPD Garis Waktu Kerajaan Nusantara",
      "Jurnal Refleksi Peninggalan Budaya"
    ],
    "suggested_asesmen_sumatif": [
      "Tes Studi Kasus Kerajaan Nusantara",
      "Rubrik Pameran Peninggalan Budaya"
    ]
  }
}
```

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...]}`) — **satu sub-materi = satu kelas** (di sini selalu Kelas X): hanya ada SATU kunci kelas. Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada. **Untuk IPS, seluruh 37 sub-materi punya bab khusus** — tidak ada sub-materi IPS tanpa bab buku.

Buku yang dipakai:
- Kelas X — "Ilmu Pengetahuan Sosial untuk SMA/MA Kelas X (Edisi Revisi)" (Sari Oktaiana, Efvinggo Fasya Jaya, M. Rizky Satria; Edisi Revisi 2023; ISBN 978-623-118-469-6 (jil. 1); 320 hlm; 4 bab).
- Buku diverifikasi terhadap katalog resmi SIBI (SIBI id 3285; dicek 10 Des 2026 — tidak ada Edisi Revisi yang lebih baru di katalog; buku 2023 adalah edisi Kurikulum Merdeka yang berlaku). **Isi buku diverifikasi penuh dari teks lengkap (audit 10 Des 2026), bukan hanya daftar isi** — lihat temuan audit di bawah.

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| IPS-01 Konsep Dasar Geografi dan Fenomena Geografi Fisik | Atmosfer, Iklim, dan Cuaca | X | Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§D.1 Lapisan Atmosfer; §D.2 Iklim dan Cuaca Wilayah Indonesia; §D.3 Pengaruh Iklim dan Cuaca bagi Kehidupan) |
| IPS-01 Konsep Dasar Geografi dan Fenomena Geografi Fisik | Hidrosfer dan Pemanfaatan Sumber Daya Air | X | Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§E.1 Siklus Air; §E.2 Perairan Darat dan Pemanfaatan Sumber Daya; §E.3 Perairan Laut dan Pemanfaatan Sumber Daya Hasil Laut; §E.4 Potensi Bencana Hidrometeorologi dan Upaya Mitigasi) |
| IPS-01 Konsep Dasar Geografi dan Fenomena Geografi Fisik | Konsep Dasar, Aspek, dan Prinsip Geografi | X | Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§D.1 Perkembangan Ilmu Geografi; §D.2 Objek dan Pendekatan Geografi; §D.3 Geografi: Aspek, Konsep Dasar, dan Prinsip) |
| IPS-01 Konsep Dasar Geografi dan Fenomena Geografi Fisik | Litosfer: Tektonisme, Vulkanisme, dan Seisme | X | Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§C.1 Karakteristik Lapisan Bumi; §C.2 Tektonisme dan Dampaknya bagi Kehidupan; §C.3 Vulkanisme dan Dampaknya bagi Kehidupan; §C.4 Seisme dan Dampaknya bagi Kehidupan; §C.5 Pelapukan, Erosi, dan Sedimentasi) |
| IPS-02 Teknologi Geospasial: Peta, Penginderaan Jauh, dan SIG | Penginderaan Jauh | X | Buku X Bab 2 — Penelitian Sosial (§C.2 Penginderaan Jauh) |
| IPS-02 Teknologi Geospasial: Peta, Penginderaan Jauh, dan SIG | Peta sebagai Alat Kajian Geografi | X | Buku X Bab 2 — Penelitian Sosial (§C.1 Peta) |
| IPS-02 Teknologi Geospasial: Peta, Penginderaan Jauh, dan SIG | Sistem Informasi Geografis (SIG) | X | Buku X Bab 2 — Penelitian Sosial (§C.3 Sistem Informasi Geografis) |
| IPS-03 Hakikat Ilmu Ekonomi | Bertindak Ekonomis: Skala Prioritas dan Biaya Peluang | X | Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§B.3 Bertindak Ekonomis: Menyusun Skala Prioritas) |
| IPS-03 Hakikat Ilmu Ekonomi | Kebutuhan Manusia dan Kelangkaan Sumber Daya | X | Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§B.2 Kebutuhan Manusia dan Kelangkaan Sumber Daya) |
| IPS-03 Hakikat Ilmu Ekonomi | Permintaan, Penawaran, dan Terbentuknya Harga Pasar | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§D.1 Permintaan (Demand) Barang atau Jasa oleh Masyarakat; §D.2 Penawaran (Supply) Barang dan Jasa oleh Produsen; §D.3 Permintaan Masyarakat dan Penawaran Produsen; §D.4 Fungsi Permintaan dan Penawaran; §D.5 Masyarakat, Pasar, dan Kegiatan Ekonomi) |
| IPS-03 Hakikat Ilmu Ekonomi | Sejarah dan Pembagian Ilmu Ekonomi | X | Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§B.1 Sejarah Ilmu Ekonomi; §B.4 Pembagian Ilmu Ekonomi) |
| IPS-04 Produk Keuangan Bank dan Nonbank | Industri Keuangan Nonbank: Asuransi, Dana Pensiun, dan Lembaga Pembiayaan | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.2 Industri Keuangan Non Bank (IKNB) dan Perannya dalam Kehidupan Masyarakat — bagian asuransi, dana pensiun, dan lembaga pembiayaan) |
| IPS-04 Produk Keuangan Bank dan Nonbank | Lembaga Jasa Keuangan Khusus, Lembaga Keuangan Mikro, dan Pasar Modal | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.2 Industri Keuangan Non Bank (IKNB) — bagian lembaga jasa keuangan khusus, lembaga keuangan mikro, dan pasar modal) |
| IPS-04 Produk Keuangan Bank dan Nonbank | Peran Bank dalam Kehidupan Masyarakat | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.1 Peran Bank dalam Kehidupan Masyarakat) |
| IPS-05 Risiko Keuangan dan Laporan Keuangan Pribadi | Menyusun Laporan Keuangan Pribadi dan Ekonomi Digital | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.5 Membuat Laporan Keuangan Pribadi dan Ekonomi Digital) |
| IPS-05 Risiko Keuangan dan Laporan Keuangan Pribadi | Peran dan Fungsi Otoritas Jasa Keuangan (OJK) | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.4 Peran dan Fungsi Otoritas Jasa Keuangan (OJK) dalam Kehidupan Masyarakat) |
| IPS-05 Risiko Keuangan dan Laporan Keuangan Pribadi | Risiko Keuangan dan Strategi Mitigasi | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.2 — studi kasus jebakan pinjaman online; §E.4 Peran dan Fungsi Otoritas Jasa Keuangan (OJK) — ciri pinjaman online ilegal) |
| IPS-06 Fungsi Sosiologi | Definisi, Objek Kajian, dan Fungsi Sosiologi | X | Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§A.2 Definisi, Objek Kajian, dan Fungsi Sosiologi) |
| IPS-06 Fungsi Sosiologi | Pengantar Sosiologi: Sejarah Kelahiran dan Perkembangan | X | Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§A.1 Pengantar Sosiologi: Sejarah Kelahiran dan Perkembangan Sosiologi) |
| IPS-06 Fungsi Sosiologi | Sosialisasi, Nilai, dan Norma Sosial | X | Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§A pengantar: sosialisasi, nilai dan norma sosial, serta lembaga sosial) |
| IPS-07 Status dan Peran Individu serta Gejala Sosial | Gejala Sosial: Keluarga, Kependudukan, dan Lingkungan Hidup | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§B.3 Keluarga; §B.4 Kependudukan; §B.5 Masalah Lingkungan Hidup) |
| IPS-07 Status dan Peran Individu serta Gejala Sosial | Ragam Gejala Sosial: Kemiskinan dan Kejahatan | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§B.1 Kemiskinan; §B.2 Kejahatan) |
| IPS-07 Status dan Peran Individu serta Gejala Sosial | Status dan Peran Sosial | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§A.2 Status dan Peran Sosial) |
| IPS-07 Status dan Peran Individu serta Gejala Sosial | Stratifikasi dan Mobilitas Sosial | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§A.1 Stratifikasi Sosial; §A.3 Mobilitas Sosial) |
| IPS-08 Keragaman Manusia dan Budaya | Dampak Diferensiasi Sosial Budaya | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§C.5 Dampak Diferensiasi Sosial Budaya) |
| IPS-08 Keragaman Manusia dan Budaya | Diferensiasi Sosial Budaya: Suku Bangsa, Gender, dan Religi | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§C.1 Suku Bangsa di Indonesia; §C.2 Jenis Kelamin dan Gender; §C.3 Sistem Religi) |
| IPS-08 Keragaman Manusia dan Budaya | Mata Pencaharian dan Profesi dalam Masyarakat Multikultural | X | Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§C.4 Mata Pencarian dan Profesi) |
| IPS-09 Konsep Dasar Ilmu Sejarah | Konsep Dasar Ilmu Sejarah | X | Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§C.2 Konsep Dasar Ilmu Sejarah) |
| IPS-09 Konsep Dasar Ilmu Sejarah | Manfaat Belajar Sejarah | X | Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§C.3 Manfaat Belajar Sejarah) |
| IPS-09 Konsep Dasar Ilmu Sejarah | Mengenal Ilmu Sejarah | X | Buku X Bab 1 — Menjelajah Ilmu Pengetahuan Sosial (§C.1 Mengenal Ilmu Sejarah) |
| IPS-10 Penelitian Sejarah | Penelitian Sejarah: Heuristik dan Verifikasi | X | Buku X Bab 2 — Penelitian Sosial (§B.1 Heuristik; §B.2 Verifikasi) |
| IPS-10 Penelitian Sejarah | Penelitian Sejarah: Interpretasi dan Historiografi | X | Buku X Bab 2 — Penelitian Sosial (§B.3 Interpretasi; §B.4 Historiografi) |
| IPS-10 Penelitian Sejarah | Penelitian Sosial: Pengantar, Metode, dan Etika | X | Buku X Bab 2 — Penelitian Sosial (§A Penelitian Sosial Suatu Pengantar; §C Kekhasan Penelitian Geografi — bagian jenis penelitian, data, dan langkah penelitian) |
| IPS-11 Peristiwa Penting: Kerajaan Hindu-Buddha hingga Kerajaan Islam | Kehidupan Masyarakat pada Masa Kerajaan Hindu–Buddha | X | Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§A.1 Perdagangan Dunia dan Perkembangan Kehidupan; §A.2 Jejak Hubungan Awal India dan Nusantara; §A.3 Proses Masuknya Pengaruh Budaya Hindu–Buddha; §A.4 Berdirinya Kerajaan-Kerajaan Hindu–Buddha di Nusantara; §A.5 Perkembangan Kehidupan pada Masa Kerajaan Hindu–Buddha) |
| IPS-11 Peristiwa Penting: Kerajaan Hindu-Buddha hingga Kerajaan Islam | Kehidupan Masyarakat pada Masa Kerajaan Islam | X | Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§B.1 Jejak Awal Pengaruh Islam di Nusantara; §B.2 Proses Penyebaran Pengaruh Budaya Islam di Nusantara; §B.3 Berdirinya Kerajaan-Kerajaan Islam di Nusantara; §B.4 Perkembangan Kehidupan pada Masa Kerajaan Islam) |
| IPS-11 Peristiwa Penting: Kerajaan Hindu-Buddha hingga Kerajaan Islam | Peninggalan Budaya Masa Kerajaan Hindu–Buddha | X | Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§A.6 Peninggalan Budaya Masa Kerajaan Hindu–Buddha) |
| IPS-11 Peristiwa Penting: Kerajaan Hindu-Buddha hingga Kerajaan Islam | Peninggalan Budaya Masa Kerajaan Islam | X | Buku X Bab 3 — Dinamika Masyarakat dan Lingkungan Indonesia (§B.5 Peninggalan Budaya Masa Kerajaan Islam) |

Catatan:
- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas — selalu X).
- **Pembagian semester:** Bab 1–2 Ganjil (IPS-02, IPS-06, IPS-09, IPS-10, serta sub-materi IPS-01 dan IPS-03 yang bersumber dari Bab 1), Bab 3–4 Genap (IPS-04, IPS-05, IPS-07, IPS-08, IPS-11, serta sub-materi IPS-01 dan IPS-03 yang bersumber dari Bab 3–4). Tidak satu pun buku menyatakan pembagian semester secara eksplisit — pemetaan mengikuti urutan bab (lihat `references/semester-map.json`, `_tidak_pasti`).
- **Tiga materi terbelah antar semester:** IPS-01 (sub-materi "Konsep Dasar, Aspek, dan Prinsip Geografi" dari Bab 1 Ganjil; tiga sub-materi geosfer dari Bab 3 Genap), IPS-03 (tiga sub-materi dari Bab 1 Ganjil; "Permintaan, Penawaran, dan Terbentuknya Harga Pasar" dari Bab 4 Genap). Bila ATP sekolah menempatkan satu materi utuh dalam satu semester, pemetaan ini perlu dikoreksi guru — lihat `_tidak_pasti`.
- **Bab II terbagi dua materi:** Bab II C "Kekhasan Penelitian Geografi" memuat dua hal — (a) metode penelitian geografi (jenis penelitian, data, langkah penelitian) yang menjadi bagian sub-materi IPS-10 "Penelitian Sosial: Pengantar, Metode, dan Etika", dan (b) alat teknologi geospasial (§C.1 Peta, §C.2 Penginderaan Jauh, §C.3 SIG) yang menjadi materi IPS-02. Jangan klaim Bab II C seluruhnya membahas salah satunya.
- **Keanehan penomoran Bab IV E:** buku melompat dari §E.2 (IKNB) langsung ke §E.4 (OJK) lalu §E.5 (Laporan Keuangan Pribadi) — tidak ada §E.3; sub-bagian "Pasar Modal" muncul sebagai anak-bagian di dalam §E.2. Sub-materi IPS-04 mengikuti isi, bukan nomor yang hilang: "Lembaga Jasa Keuangan Khusus, Lembaga Keuangan Mikro, dan Pasar Modal" seluruhnya dari §E.2.
- **Nama sub-materi mengikuti Panduan (ATP hlm. 83–85), nama bab mengikuti buku:** "Menjelajah Ilmu Pengetahuan Sosial" (Bab 1); "Penelitian Sosial" (Bab 2); "Dinamika Masyarakat dan Lingkungan Indonesia" (Bab 3); "Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia" (Bab 4).
- **Materi IPS-01 s.d. IPS-11 mengikuti 11 butir ATP Panduan IPS Fase E (hlm. 83–85)** — yang merupakan penguraian 9 baris Pemetaan Materi Esensial (hlm. 16–17): baris 1 Pemetaan ("Konsep dasar geografi, fenomena geografi fisik ..., serta teknologi geospasial ...") diurai menjadi IPS-01 (geografi dan geosfer) dan IPS-02 (teknologi geospasial); baris 8 Pemetaan ("Konsep dasar ilmu sejarah serta mengenali penelitian sejarah ...") diurai menjadi IPS-09 (konsep dasar ilmu sejarah) dan IPS-10 (penelitian sejarah). Urutan materi mengikuti urutan ATP 1–11.
---

## 3. KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu ilmiah (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri, perumusan pertanyaan ilmiah, atau penyusunan hipotesis.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan hening cipta, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep sosial dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Investigasi fenomena sosial, analisis data sosial, atau kajian isu sosial (misalnya kemiskinan, perubahan iklim, atau literasi keuangan).<br>- Menjawab tantangan riil dunia sosial (misal: berperan sebagai peneliti muda yang menyusun pameran isu sosial sekolah). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Simulasi pasar dan lelang harga, permainan peran pelaku ekonomi, atau kunjungan virtual ke museum dan bank sentral.<br>- Pembuatan produk kreatif berkelompok (poster garis waktu Canva, video Reels pendek, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

---

### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas IPS |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan sosial dari berbagai sumber.<br>4. Murid mengorganisasikan informasi sosial dasar secara mandiri. | - *"Amati foto ini: antrean warga di pasar tradisional saat harga cabai naik tajam. Apa yang kalian rasakan? Mengapa harga bisa berubah begitu cepat?"*<br>- *"Mari kita identifikasi faktor-faktor apa saja yang mendorong terjadinya urbanisasi di kota-kota besar Indonesia."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep sosial ke dalam situasi sosial baru atau nyata.<br>2. Melakukan penyelidikan sosial / inkuiri (mengamati, menanya, mengumpulkan informasi, menganalisis, menyimpulkan).<br>3. Berpikir kritis mengolah data sosial menjadi pola hubungan sebab-akibat (kausalitas, kronologi, konektivitas).<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan data harga kebutuhan pokok minggu ini untuk menganalisis mengapa harga cabai naik dan siapa yang paling terdampak!"*<br>- *"Rancanglah poster kampanye di Canva yang menawarkan 3 cara menghemat uang saku dan menyusun anggaran mingguan!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen sosial pada postermu!"*<br>- *"Tuliskan komitmen harian kalian untuk menjaga persatuan di selembar daun kertas, lalu gantungkan di Pohon Komitmen Kelas!"* |

---

### C. DECISION LOGIC MATRIX: PENENTUAN KOMBINASI UNTUK AI
AI harus mengikuti rumus pemetaan kombinasi ini berdasarkan sintaks pembelajaran (khususnya **Inquiry Learning** dan **Problem-Based Learning** — untuk IPS, inkuiri berarti penelitian sosial: mengamati, menanya, mengumpulkan informasi, menganalisis, menyimpulkan, mengomunikasikan):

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
- Mata Pelajaran: IPS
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
1.  **Jika "Lembar Kerja Peserta Didik (LKPD)" dicentang**: Buatkan LKPD inkuiri sosial lengkap dengan identitas kelompok, petunjuk kerja, alur pengumpulan sumber (heuristik), tabel analisis sumber (asal, isi, bias, koroborasi), dan 3-4 pertanyaan analisis kritis berjenjang.
2.  **Jika "Rubrik Observasi Kinerja Kelompok" dicentang**: Sediakan matriks penilaian observasi aktivitas kolaborasi murid (skala 1-4) lengkap dengan indikator penilaian kinerja (misal: efektivitas komunikasi, kontribusi kerja sama, ketepatan kritik sumber).
3.  **Jika "Rubrik Produk Kreatif (Poster/Video)" dicentang**: Sediakan rubrik penilaian produk sosial murid mencakup akurasi konsep sosial, kekuatan persuasi solusi, dan estetika desain visual.
4.  **Jika "Pilihan Ganda Kontekstual (HOTS)" dicentang**: Buatkan minimal 3 soal pilihan ganda HOTS berbasis studi kasus sosial, lengkap dengan Kunci Jawaban dan Analisis Pembahasan Pedagogis sosial yang mendalam. Nomor soal memakai list Word bernomor (satu numId sendiri, restart dari 1); opsi jawaban memakai huruf a., b., c., d. yang DIKETIK LANGSUNG sebagai teks biasa di awal paragraf biasa (tanpa list Word), supaya tampil sama di semua aplikasi.
5.  **Jika "Esai Studi Kasus Real-World (SOLO Taxonomy)" dicentang**: Buatkan minimal 2 soal studi kasus esai berbasis isu sosial atau dunia nyata, lengkap dengan Rubrik Penilaian Gradasi Kompetensi berskala 0-4 menggunakan indikator SOLO Taxonomy (Prestructural, Unistructural, Multistructural, Relational, Extended Abstract) sesuai panduan Modul 3.2.
6.  **Jika "Jurnal Refleksi Mandiri" dicentang**: Sediakan lembar penilaian diri metakognitif (self-assessment) berbasis pertanyaan panduan reflektif (misalnya "sekarang saya paham bahwa...", "tantangan terbesar saya adalah...", "komitmen nyata saya untuk menerapkan nilai sosial adalah...").

Aturan layout yang mengikat (lihat `references/layout-standard.md`): ukuran kertas F4 (210 × 330 mm); gunakan kata "Murid"; tiap kelompok daftar memakai numId Word baru sendiri dengan restart dari 1; dan patuhi aturan kata terlarang di SKILL.md bagian Pola asesmen terintegrasi.

Seluruh dokumen harus ditulis menggunakan bahasa Indonesia yang baik, baku, profesional, dan menginspirasi bagi guru pembaca.
```

---

## 6. CONTOH IMPLEMENTASI INTEGRASI CODEBASE (FRONTEND REACT & BACKEND API)

### A. Contoh Logika Dropdown Dinamis (React.js):
```javascript
import React, { useState } from 'react';
import databaseIPS from './ips_database.json'; // Database dari Bagian 2

export default function RPMGeneratorForm() {
  const [selectedTopik, setSelectedTopik] = useState('');
  const [selectedSubMateri, setSelectedSubMateri] = useState('');
  const [profilCentang, setProfilCentang] = useState([]);

  const handleTopikChange = (e) => {
    const topikKey = e.target.value;
    setSelectedTopik(topikKey);
    setSelectedSubMateri(''); // Reset sub-materi

    // Auto-checklist dimensi profil lulusan berdasarkan rekomendasi database
    if (databaseIPS[topikKey]) {
      setProfilCentang(databaseIPS[topikKey].suggested_profil);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white rounded-xl shadow-md space-y-4">
      <p>Pilih Topik/CP Terintegrasi</p>
      <select value={selectedTopik} onChange={handleTopikChange}>
        <option value="">-- Pilih Topik --</option>
        {Object.keys(databaseIPS).map((key) => (
          <option key={key} value={key}>{databaseIPS[key].topik}</option>
        ))}
      </select>

      <p>Pilih Fokus Sub-materi Esensial</p>
      <select value={selectedSubMateri} onChange={(e) => setSelectedSubMateri(e.target.value)} disabled={!selectedTopik}>
        <option value="">-- Pilih Sub-materi --</option>
        {selectedTopik && databaseIPS[selectedTopik].sub_materi_essensial.map((sub, idx) => (
          <option key={idx} value={sub}>{sub}</option>
        ))}
      </select>

      <p>CP yang Ditargetkan (Read-Only)</p>
      <textarea readOnly value={selectedTopik ? databaseIPS[selectedTopik].cp_target : ''} rows="3" />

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
    - Tahap Penyelidikan / Inkuiri IPS / Kerja Ilmiah wajib memicu Pengalaman "MENGAPLIKASI" dan Prinsip "BERMAKNA" serta "MENGGEMBIRAKAN" melalui aktivitas interaktif.
    - Tahap Penutup / Evaluasi / Refleksi Diri wajib memicu Pengalaman "MEREFLEKSI" dan Prinsip "BERKESADARAN" melalui evaluasi diri, metakognisi, dan komitmen moral pribadi murid.
  `;

  const userPrompt = `
    Buatkan modul RP PM lengkap dengan data parameter berikut:
    Satuan Pendidikan: ${sekolah}
    Mata Pelajaran: IPS SMA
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
