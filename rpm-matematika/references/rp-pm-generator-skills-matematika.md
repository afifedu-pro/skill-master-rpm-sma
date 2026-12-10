# RP PM GENERATOR — MATEMATIKA SMA (FASE E/F)

Panduan database dan logika pembuatan RP PM Matematika SMA Fase E (Kelas X) dan Fase F (Kelas XI–XII). Pola mengikuti skill RPM yang sudah ada; isi mengikuti CP Matematika Fase E/F (BSKAP 046/H/KR/2025 — diverifikasi langsung terhadap teks resmi, 10 Des 2026) dan Bab Buku Siswa Matematika Kelas X–XII.

Sumber data: `references/tp-cache.json` adalah SATU-SATUNYA sumber kebenaran database (materi, sub-materi, cp_target, TP, saran profil, saran asesmen). File ini TIDAK menduplikasi database — hanya berisi aturan pembuatan TP dan RP PM. **Pilihan penyimpanan saran (mengikuti pola skill Matematika SMP):** `suggested_profil`, `suggested_asesmen_formatif`, dan `suggested_asesmen_sumatif` tersimpan di `references/tp-cache.json` per materi — BUKAN di file prompt ini. File ini hanya menjelaskan cara memakainya (§4).

## 1. DATABASE FASE E/F MATEMATIKA & INTEGRASI CP

### 1.1 Empat materi (elemen CP Fase E/F yang memiliki konten)

CP Matematika Fase E dan Fase F (BSKAP 046/H/KR/2025, diverifikasi langsung terhadap teks resmi 10 Des 2026) terdiri dari 5 elemen konten — Bilangan; Aljabar dan Fungsi; Pengukuran; Geometri; Analisis Data dan Peluang — tetapi **Pengukuran tidak memiliki butir pada Fase E maupun Fase F** (Fase E: butir 5.1–5.4; Fase F: butir 6.1–6.4 — tidak ada butir Pengukuran). Karena itu skill ini memakai 4 materi (MAT-01, MAT-02, MAT-04, MAT-05); **MAT-03 dicadangkan untuk Pengukuran** dan hanya diisi bila revisi CP menambahkan kontennya. **Kalkulus bukan bagian skill ini:** Kalkulus adalah elemen Matematika Tingkat Lanjut (Fase F, CP 046/H/KR/2025 bagian IV.2: limit, diferensial, integral) — skill terpisah yang direncanakan. **Matriks juga bukan bagian skill ini:** operasi aljabar pada matriks adalah elemen Matematika Tingkat Lanjut (CP 046/H/KR/2025 bagian IV.2 butir 1) — sub-materi matriks beserta 4 TP-nya dipindahkan ke skill Tingkat Lanjut (benih tersimpan di `research/matriks-untuk-tingkat-lanjut.md`). Penomoran elemen CP bukan urutan pembelajaran — urutan MAT-01 s.d. MAT-05 di bawah ini hanya penomoran database.

| Kode | Materi | CP Fase E + Fase F (ringkas, dari 046/H/KR/2025) |
|---|---|---|
| MAT-01 | Bilangan | Fase E: menggeneralisasi sifat-sifat bilangan berpangkat (termasuk bilangan pangkat pecahan). Fase F: menjelaskan barisan dan deret (aritmetika dan geometri) dan menerapkannya pada beragam masalah terutama masalah bunga tunggal dan bunga majemuk; memodelkan pinjaman dan investasi dengan bunga majemuk dan anuitas, serta menyelidiki pengaruh masing-masing parameter (suku bunga, periode pembayaran). |
| MAT-02 | Aljabar dan Fungsi | Fase E: menyelesaikan masalah sistem pertidaksamaan linear dua variabel; persamaan dan fungsi kuadrat (termasuk akar imajiner); persamaan eksponensial (basis sama) dan fungsi eksponensial. Fase F: menentukan fungsi invers, komposisi fungsi, dan transformasi fungsi untuk memodelkan situasi dunia nyata. (Sistem persamaan linear tiga variabel TIDAK ada di CP 046 — sub-materi SPLTV di skill ini adalah Pengayaan dari Buku X Bab 4, di luar CP; matriks pindah ke Matematika Tingkat Lanjut.) |
| MAT-03 | Pengukuran | **Tidak ada butir Pengukuran pada Fase E/F (CP 046/H/KR/2025). Dicadangkan — lihat di atas.** |
| MAT-04 | Geometri | Fase E: mengaplikasikan perbandingan trigonometri (sinus, cosinus, tangen) dari sudut lancip. Fase F: menerapkan, mengidentifikasi dan menjelaskan hubungan antara unsur-unsur lingkaran untuk menyelesaikan masalah (panjang busur termasuk unsur yang disebut contoh ATP Fase F; luas juring BUKAN bagian Fase F — luas juring adalah konten Pengukuran Fase D menurut Pemetaan Materi Esensial Panduan, lihat §1.5). |
| MAT-05 | Analisis Data dan Peluang | Fase E: merepresentasikan dan menginterpretasi data dengan cara menentukan jangkauan kuartil dan interkuartil; membuat dan menginterpretasi diagram box plot; menentukan dan menggunakan box plot, histogram dan dot plot; menggunakan diagram pencar; mengevaluasi laporan statistika di media (termasuk yang disajikan dalam bentuk matriks). Fase F: melakukan proses penyelidikan statistika (asosiasi dua variabel kategorikal/numerikal, model linear terbaik, asosiasi vs sebab-akibat); menentukan peluang kejadian majemuk, frekuensi harapan, kejadian saling bebas/lepas, dan peluang bersyarat (permutasi dan kombinasi). |

Tiap materi berisi sub-materi esensial dari CP + Bab Buku Siswa — total 20 sub-materi (Bilangan 5, Aljabar dan Fungsi 6, Geometri 3, Analisis Data dan Peluang 6), masing-masing 3–4 TP sesuai keluasan dan kedalaman sub-materi — total 73 TP. Urutan sub-materi di dalam cache adalah alfabetis (seperti skill Matematika SMP); urutan pembelajaran mengikuti urutan Bab buku di §1.2.

Keputusan pemetaan yang perlu diketahui:

- **Transformasi fungsi PUNYA bab khusus — koreksi 10 Des 2026.** Build awal mengira Buku XI hanya 3 bab (edisi 2021) sehingga transformasi fungsi dicatat "tidak ada bab khusus". Verifikasi isi penuh Buku XI Edisi Revisi 2024 membuktikan Bab 3 adalah Transformasi Fungsi (pergeseran, pencerminan, peregangan/pemampatan, pemodelan) — sub-materi ini kini merujuk Buku XI Bab 3 (lihat §1.5–§1.6). **Matriks PINDAH ke Matematika Tingkat Lanjut** (CP 046/H/KR/2025 bagian IV.2 butir 1) — lihat §1.1.
- **Barisan dan deret muncul dua kali (Kelas X dan Kelas XII) dengan kedalaman berbeda.** Kelas X Bab 2: barisan/deret aritmetika dan geometri + bunga tunggal/majemuk. Kelas XII Bab 1: konsolidasi barisan dan deret termasuk deret geometri tak hingga. Keduanya sub-materi terpisah dengan TP berbeda.
- **Jumlah TP mengikuti keluasan sub-materi:** 3 TP untuk sub-materi fokus tunggal (mis. bunga tunggal/majemuk; deret tak hingga; transformasi fungsi); 4 TP bila ada dua aspek/kompetensi berbeda (mis. eksponen + bentuk akar; SPLTV (Pengayaan); lingkaran); tidak ada sub-materi 5 TP pada skill ini.

### 1.2 Alur pembelajaran per kelas (urutan Bab Buku Siswa — bukan ATP mengikat)

Panduan Mata Pelajaran Matematika Fase A–F dan Fase F Tingkat Lanjut (BSKAP 2025, Revisi 3, 12 Sep 2025) **sudah terverifikasi** dalam penyelarasan ulang 10 Des 2026 — Pemetaan Materi Esensial (hlm. 21–29) dan contoh ATP Fase E (hlm. 263) serta Fase F (hlm. 264) dibaca langsung dari teks lengkap. Pengelompokan materi skill ini selaras dengan Pemetaan: Fase E/F hanya memuat Bilangan, Aljabar dan Fungsi, Geometri, Analisis Data dan Peluang — Pengukuran hanya muncul di Fase D (termasuk "panjang busur dan luas juring lingkaran"), dan matriks hanya di Fase F+ (Tingkat Lanjut). Alur di bawah ini disusun dari urutan Bab Buku Siswa Edisi Revisi; bila contoh ATP Panduan dan buku berbeda kelas (lihat _tidak_pasti di `references/semester-map.json`), dipakai buku.

- **Kelas X (Fase E, 7 bab):** Bab 1 Eksponen → Bab 2 Barisan dan Deret → Bab 3 Perbandingan Trigonometri → Bab 4 Sistem Persamaan dan Pertidaksamaan Linear → Bab 5 Persamaan dan Fungsi Kuadrat → Bab 6 Representasi dan Interpretasi Data → Bab 7 Peluang. Semester 1: Bab 1–3 + SPLTV (Bab 4, Pengayaan); Semester 2: pertidaksamaan linear (Bab 4), Bab 5–7.
- **Kelas XI (Fase F, 4 bab):** Bab 1 Analisis Data Bivariat → Bab 2 Komposisi Fungsi dan Fungsi Invers → Bab 3 Transformasi Fungsi → Bab 4 Lingkaran. Semester 1: Bab 1–2; Semester 2: Bab 3–4.
- **Kelas XII (Fase F, 4 bab):** Bab 1 Barisan dan Deret → Bab 2 Investasi dan Pinjaman → Bab 3 Kaidah Pencacahan → Bab 4 Peluang. Semester 1: Bab 1–2; Semester 2: Bab 3–4.

### 1.3 Jenjang kata kerja operasional

Tidak ada tabel taksonomi tersendiri di CP Matematika; jenjang di bawah ini dirumuskan dari kata kerja CP per elemen dan jenjang Bloom:

- C2 Memahami: menjelaskan, mengidentifikasi, membandingkan, membedakan, menyatakan.
- C3 Mengaplikasi: menentukan, menghitung, menerapkan, menyajikan, menggambar grafik, mengonstruksi.
- C4 Menganalisis: menganalisis, membandingkan antar-kelompok data, membuktikan, memodelkan, menafsirkan.
- C5 Mengevaluasi: mengevaluasi, menilai kevalidan, menafsirkan keputusan.
- C6 Mencipta: merancang, merakit model, merumuskan generalisasi, merancang survei.

Kata kerja baku per elemen sudah ada di CP: Bilangan — menggeneralisasi, menerapkan, memodelkan, menyelidiki; Aljabar dan Fungsi — menyelesaikan, menentukan; Geometri — mengaplikasikan, menerapkan, mengidentifikasi, menjelaskan; Analisis Data dan Peluang — merepresentasikan, menginterpretasi, melakukan penyelidikan, mengevaluasi.

### 1.4 Konsep dan rumus kunci per materi (untuk ketepatan isi dokumen)

- Bilangan: sifat bilangan berpangkat (termasuk pangkat pecahan, pangkat nol, pangkat negatif); bentuk akar dan merasionalkan penyebut; fungsi eksponen f(x) = a × bˣ (pertumbuhan dan peluruhan); barisan aritmetika Uₙ = a + (n−1)b dan geometri Uₙ = arⁿ⁻¹; deret aritmetika dan geometri; deret geometri tak hingga konvergen S∞ = a/(1−r); bunga tunggal Mₙ = M₀(1 + ni) dan bunga majemuk Mₙ = M₀(1 + i)ⁿ; anuitas (nilai akhir dan angsuran pinjaman).
- Aljabar dan Fungsi: persamaan eksponen basis sama; SPLTV — Pengayaan (eliminasi, substitusi, gabungan — tanpa determinan: determinan tidak ada di Buku X Bab 4 maupun CP 046); sistem pertidaksamaan linear dua variabel dan daerah himpunan penyelesaian; persamaan kuadrat ax² + bx + c = 0 (pemfaktoran, melengkapkan kuadrat sempurna, rumus ABC), diskriminan D = b² − 4ac dan akar imajiner; fungsi kuadrat (titik puncak, sumbu simetri, titik potong); komposisi fungsi (f∘g)(x), operasi aljabar pada fungsi, fungsi invers; transformasi fungsi (pergeseran, peregangan, pencerminan).
- Geometri: sinus, kosinus, tangen segitiga siku-siku; nilai sudut istimewa 0°, 30°, 45°, 60°, 90°; sudut elevasi dan depresi; unsur lingkaran (jari-jari, diameter, busur, sudut pusat, sudut keliling, tali busur, garis singgung); panjang busur dari sudut pusat (tanpa luas juring — luas juring adalah Pengukuran Fase D, bukan Geometri Fase F); posisi di permukaan Bumi (garis lintang/bujur) dan jarak dua tempat.
- Analisis Data dan Peluang: tabel distribusi frekuensi, histogram, diagram kotak garis (box plot); mean, median, modus, kuartil, jangkauan interkuartil, simpangan baku, pencilan; data bivariat, diagram pencar, regresi linear (metode kuadrat terkecil), korelasi; kaidah pencacahan (aturan pengisian tempat, permutasi, kombinasi); ruang sampel, distribusi peluang, aturan penjumlahan dan perkalian, peluang kejadian saling lepas, saling bebas, dan bersyarat, frekuensi harapan.

### 1.5 Catatan keselarasan dengan Buku Siswa (verifikasi 10 Des 2026)

- **Kelas X — Matematika untuk SMA/MA/SMK/MAK Kelas X, Edisi Revisi 2023** (Dicky Susanto, Theja Kurniawan, Savitri K. Sihombing, dkk.; ISBN 978-623-118-558-7), 7 bab: Bab 1 Eksponen; Bab 2 Barisan dan Deret; Bab 3 Perbandingan Trigonometri; Bab 4 Sistem Persamaan dan Pertidaksamaan Linear; Bab 5 Persamaan dan Fungsi Kuadrat; Bab 6 Representasi dan Interpretasi Data; Bab 7 Peluang.
- **Kelas XI — Matematika untuk SMA/MA/SMK/MAK Kelas XI, Edisi Revisi 2024** (Dicky Susanto, Savitri K. Sihombing, Marianna Magdalena Radjawane, Yulian Candra, Daniel Sinambela; ISBN 978-623-388-329-0; 264 hlm PDF), **4 bab: Bab 1 Analisis Data Bivariat; Bab 2 Komposisi Fungsi dan Fungsi Invers; Bab 3 Transformasi Fungsi; Bab 4 Lingkaran.** Koreksi 10 Des 2026: build awal memakai Buku XI Cetakan Pertama 2021 (3 bab: Komposisi Fungsi; Lingkaran; Statistika) karena Edisi Revisi belum terverifikasi saat itu — seluruh pemetaan Bab XI di skill ini sudah diperbaiki ke Edisi Revisi 2024 (lihat §1.6).
- **Kelas XII — Matematika untuk SMA/MA/SMK/MAK Kelas XII, Edisi Revisi 2025** (Mohammad Tohir, Ahmad Choirul Anam, Ibnu Taufiq, Tista Imam Riyadi; ISBN 978-634-00-3118-8 jil. 3 PDF / 978-623-118-557-0 no. jil. lengkap; 216 hlm PDF), 4 bab: Bab 1 Barisan dan Deret; Bab 2 Investasi dan Pinjaman; Bab 3 Kaidah Pencacahan; Bab 4 Peluang.

Perbedaan yang perlu diketahui guru:

- **Vektor tidak lagi di Buku Matematika wajib Kelas X.** Edisi 2021 Bab 3 adalah "Vektor dan Operasinya"; Edisi Revisi 2023 menghapus vektor dari buku wajib (vektor pindah ke Matematika Tingkat Lanjut Kelas XI). Skill ini tidak memuat sub-materi vektor.
- **Logaritma tidak ada di Bab 1 Edisi Revisi 2023.** Edisi 2021 Bab 1 berjudul "Eksponen dan Logaritma"; Edisi Revisi 2023 Bab 1 hanya memuat eksponen, fungsi eksponensial, dan bentuk akar. Skill ini tidak memuat sub-materi logaritma; guru yang memakai edisi 2021 dapat menambahkannya sendiri.
- **Transformasi fungsi PUNYA bab khusus** — Buku XI Edisi Revisi 2024 Bab 3 Transformasi Fungsi (pergeseran, pencerminan, peregangan/pemampatan, pemodelan). Catatan lama "tidak punya bab khusus" sudah dihapus (koreksi 10 Des 2026).
- **Buku XI Edisi Revisi 2024 punya 4 bab** (bukan 3): Statistika diajarkan sebagai Bab 1 Analisis Data Bivariat (data kategorikal/numerikal, asosiasi, diagram pencar, korelasi, model linear terbaik/best-fit, sebab-akibat) — bukan Bab 3; Lingkaran adalah Bab 4 — bukan Bab 2. Semester Kelas XI mengikuti urutan Bab: Bab 1–2 Ganjil, Bab 3–4 Genap (lihat `references/semester-map.json`).
- **Luas juring DIHAPUS dari skill ini (10 Des 2026).** Kata "juring" 0 kemunculan di ketiga Buku Siswa; "luas juring" tidak ada di CP 046 Fase E/F dan tidak ada di contoh ATP Fase F Panduan. Pemetaan Materi Esensial Panduan menempatkan "panjang busur dan luas juring lingkaran" pada elemen Pengukuran Fase D — sedangkan CP Fase E/F tidak punya butir Pengukuran (MAT-03 dicadangkan kosong). Sub-materi MAT-04 yang lama "Panjang busur, luas juring, dan posisi di permukaan Bumi" diganti "Panjang busur dan posisi di permukaan Bumi" dan 2 TP-nya dibersihkan dari frasa "luas juring". Panjang busur dipertahankan karena disebut contoh ATP Fase F Panduan butir 8 dan tercakup CP Fase F 6.3 (hubungan unsur-unsur lingkaran).
- **Buku vs contoh ATP Panduan — dipakai buku (lihat _tidak_pasti semester-map.json):** contoh ATP Fase F menempatkan barisan/deret + bunga majemuk/anuitas di Kelas XI dan penyelidikan statistika di Kelas XII, tetapi Buku Siswa mengajarkan barisan/deret/bunga di Kelas X Bab 2 dan Kelas XII Bab 1–2, serta penyelidikan statistika di Kelas XI Bab 1. **"Bersyarat" dihapus dari TP peluang Kelas X** (Buku X Bab 7 tidak memuat peluang bersyarat — 0 kemunculan; bersyarat diajarkan di Buku XII Bab 4). **"Determinan" dihapus dari TP SPLTV** (tidak ada di Buku X Bab 4 maupun CP 046).
- **Buku XII Edisi Revisi 2025 adalah buku baru (Oktober 2025).** Bab 2 Investasi dan Pinjaman memberi porsi penuh pada matematika finansial (bunga majemuk, anuitas, parameter suku bunga dan periode pembayaran) sesuai CP Fase F Bilangan.

**Sub-materi bertanda 'Tidak ada bab khusus' tetap dipakai TP-nya:** materinya diajarkan dari sumber di luar Buku Siswa — CP, Panduan, dan referensi lain yang sah — dan dokumen RPM TIDAK BOLEH mengarang Bab yang tidak ada.

### 1.6 Pemetaan sub-materi ke Bab Buku Siswa

Setiap sub-materi di `references/tp-cache.json` membawa kunci `buku` — referensi Bab Buku Siswa Matematika Kelas X–XII yang membahasnya, agar guru langsung tahu bab dan kelasnya saat memilih sub-materi di langkah 2. Field `buku` berupa dict per kelas (`{"X": [...], "XI": [...], "XII": [...]}`) — tetapi **satu sub-materi = satu kelas**: hanya SATU kunci berisi Bab yang sebenarnya, dua kunci lain berisi penanda "Tidak ada bab khusus — lihat §1.6". Pada versi ini **semua 20 sub-materi punya bab khusus** (tidak ada lagi sub-materi tanpa bab — transformasi fungsi mendapat Bab 3 di Buku XI Edisi Revisi 2024, koreksi 10 Des 2026); penanda "Tidak ada bab khusus" tetap dipertahankan sebagai aturan bila revisi buku/CP mendatang mengubah keadaan. Kelas ditentukan oleh sub-materi yang dipilih — TIDAK ADA langkah memilih kelas terpisah di alur chat. Dokumen RPM hanya merujuk buku kelas itu — JANGAN menyisipkan daftar buku campuran dari beberapa kelas ke dalam dokumen. Nomor dan judul Bab mengikuti daftar isi buku (X: 7 bab; XI: 4 bab; XII: 4 bab).

| Materi | Sub-materi | Kelas | Bab Buku Siswa |
|---|---|---|---|
| MAT-01 Bilangan | Sifat-sifat eksponen dan bentuk akar | X | Buku X Bab 1 — Eksponen |
| MAT-01 Bilangan | Barisan dan deret aritmetika dan geometri | X | Buku X Bab 2 — Barisan dan Deret |
| MAT-01 Bilangan | Bunga tunggal dan bunga majemuk | X | Buku X Bab 2 — Barisan dan Deret |
| MAT-01 Bilangan | Barisan dan deret tak hingga | XII | Buku XII Bab 1 — Barisan dan Deret |
| MAT-01 Bilangan | Investasi dan pinjaman: bunga majemuk dan anuitas | XII | Buku XII Bab 2 — Investasi dan Pinjaman |
| MAT-02 Aljabar dan Fungsi | Fungsi eksponen dan persamaan eksponen | X | Buku X Bab 1 — Eksponen |
| MAT-02 Aljabar dan Fungsi | Sistem persamaan linear tiga variabel (Pengayaan) | X | Buku X Bab 4 — Sistem Persamaan dan Pertidaksamaan Linear |
| MAT-02 Aljabar dan Fungsi | Sistem pertidaksamaan linear dua variabel | X | Buku X Bab 4 — Sistem Persamaan dan Pertidaksamaan Linear |
| MAT-02 Aljabar dan Fungsi | Persamaan dan fungsi kuadrat | X | Buku X Bab 5 — Persamaan dan Fungsi Kuadrat |
| MAT-02 Aljabar dan Fungsi | Komposisi fungsi dan fungsi invers | XI | Buku XI Bab 2 — Komposisi Fungsi dan Fungsi Invers |
| MAT-02 Aljabar dan Fungsi | Transformasi fungsi | XI | Buku XI Bab 3 — Transformasi Fungsi |
| MAT-04 Geometri | Perbandingan trigonometri | X | Buku X Bab 3 — Perbandingan Trigonometri |
| MAT-04 Geometri | Lingkaran: unsur, garis singgung, dan tali busur | XI | Buku XI Bab 4 — Lingkaran |
| MAT-04 Geometri | Panjang busur dan posisi di permukaan Bumi | XI | Buku XI Bab 4 — Lingkaran |
| MAT-05 Analisis Data dan Peluang | Representasi dan interpretasi data: kuartil dan penyebaran | X | Buku X Bab 6 — Representasi dan Interpretasi Data |
| MAT-05 Analisis Data dan Peluang | Peluang: distribusi, aturan penjumlahan dan perkalian | X | Buku X Bab 7 — Peluang |
| MAT-05 Analisis Data dan Peluang | Statistika: diagram pencar dan regresi linear | XI | Buku XI Bab 1 — Analisis Data Bivariat |
| MAT-05 Analisis Data dan Peluang | Analisis korelasi dan evaluasi laporan statistik | XI | Buku XI Bab 1 — Analisis Data Bivariat |
| MAT-05 Analisis Data dan Peluang | Kaidah pencacahan: permutasi dan kombinasi | XII | Buku XII Bab 3 — Kaidah Pencacahan |
| MAT-05 Analisis Data dan Peluang | Peluang kejadian majemuk | XII | Buku XII Bab 4 — Peluang |

Catatan:

- **Satu sub-materi = satu kelas:** tiap sub-materi hanya punya satu kelas dengan Bab yang sebenarnya (kolom "Kelas" pada tabel di atas). Di Langkah 2 alur chat, tiap sub-materi ditulis dengan kelas dan Bab-nya, mis. "(Kelas X Bab 1 — Eksponen)".
- **Bab 4 Kelas X terbelah dua semester** (SPLTV Pengayaan Ganjil, pertidaksamaan Genap) — lihat `references/semester-map.json` `_tidak_pasti`.
- **Bab gabungan.** Buku X Bab 2 memuat barisan/deret sekaligus bunga; Buku XI Bab 4 memuat seluruh materi lingkaran; Buku XI Bab 1 memuat diagram pencar, regresi, korelasi, dan asosiasi sekaligus — karena itu beberapa sub-materi merujuk ke bab yang sama, dengan bagian yang berbeda.

### 1.7 KERANGKA TEORITIS: LOGIKA PEMILIHAN PRINSIP & PENGALAMAN BELAJAR (Modul 3.1 & 3.2)
*(Sesuai Modul 3.1 & Modul 3.2)*

AI wajib menggunakan pedoman ilmiah di bawah ini untuk memilih dan membenarkan pencantuman **Prinsip Pembelajaran Mendalam** dan **Aspek Pengalaman Belajar** pada skenario Rencana Pelaksanaan Pembelajaran (RP PM).

#### A. TIGA PRINSIP PEMBELAJARAN MENDALAM (MODUL 3.1)

| Prinsip | Deskripsi Operasional (Modul 3.1) | Karakteristik Kunci untuk Penulisan Aktivitas Pembelajaran | Indikator Pemilihan oleh AI |
| :--- | :--- | :--- | :--- |
| **Berkesadaran** *(Mindful)* | Pengalaman belajar ketika murid memiliki kesadaran penuh menjadi pembelajar aktif dan mampu meregulasi diri. Murid termotivasi secara intrinsik, memahami tujuan pembelajaran, dan sadar akan proses berfikirnya. | 1. Memprioritaskan kenyamanan emosional & fisik murid dalam belajar.<br>2. Melatih fokus, konsentrasi, dan perhatian mendalam.<br>3. Mendorong kesadaran metakognitif (menyadari proses berpikir sendiri).<br>4. Memberikan kebebasan murid menentukan pilihan belajar & alasannya.<br>5. Melibatkan murid menyusun strategi belajarnya sendiri.<br>6. Menumbuhkan rasa ingin tahu matematis (curiosity). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Eksplorasi mandiri pola bilangan, perumusan dugaan (konjektur) matematika, atau penyusunan strategi penyelesaian soal.<br>- Penilaian diri (*self-assessment*), metakognisi, atau pengisian jurnal refleksi pribadi.<br>- Kegiatan hening cipta, relaksasi emosi, atau mendengarkan penjelasan teman dengan asertif. |
| **Bermakna** *(Meaningful)* | Pembelajaran terjadi ketika murid dapat menerapkan pengetahuannya secara kontekstual pada isu nyata. Lebih berorientasi pada retensi jangka panjang & pengaplikasian dibanding sekadar menguasai konten. | 1. Mengaitkan materi langsung dengan kehidupan sehari-hari murid.<br>2. Menghubungkan konsep matematika dengan isu nyata lokal, nasional, atau global.<br>3. Menghubungkan konsep baru dengan pengetahuan awal murid.<br>4. Mendorong murid memahami peran dirinya di lingkungan masyarakat.<br>5. Melibatkan pendekatan multidisiplin atau kolaborasi dengan komunitas. | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Pemodelan soal cerita, literasi finansial (bunga, anuitas, pinjaman), atau penyelidikan data nyata (harga, jarak, suhu).<br>- Menjawab tantangan riil dunia profesional (misal: berperan sebagai analis data, perencana keuangan, atau surveyor yang mengukur tinggi bangunan dengan trigonometri). |
| **Menggembirakan** *(Joyful)* | Proses pembelajaran yang melahirkan perasaan positif, keterikatan, dan antusiasme intrinsik murid melalui proses dinamis, interaktif, dan penemuan bermakna. | 1. Menyajikan tantangan belajar yang menantang namun dapat dicapai (*scaffolding*).<br>2. Menciptakan budaya belajar interaktif dan komunikasi dua arah.<br>3. Memberikan ruang kebebasan berekspresi secara kreatif (audio, visual, kinestetik).<br>4. Memfasilitasi kolaborasi kelompok yang menyenangkan.<br>5. Memicu momen penemuan jawaban secara mandiri (*AHA moment*). | **Pilihlah prinsip ini ketika aktivitas kelas menuntut:**<br>- Permainan matematika, teka-teki pola bilangan, atau simulasi interaktif.<br>- Pembuatan produk kreatif berkelompok (infografis data, poster literasi finansial, pameran kelas *Gallery Walk*).<br>- Diskusi interaktif menggunakan perangkat digital/aplikasi gamifikasi. |

#### B. TIGA PILAR PENGALAMAN BELAJAR MENDALAM (MODUL 3.2)

| Pengalaman Belajar | Gradasi Taksonomi (Modul 3.2) | Karakteristik Aktivitas Murid (Modul 3.2) | Contoh Teks Perintah Guru di Kelas Matematika |
| :--- | :--- | :--- | :--- |
| **MEMAHAMI** | - **Taksonomi Bloom**: C1 (Mengingat), C2 (Memahami).<br>- **SOLO Taxonomy**: *Unistructural* & *Multistructural*. | 1. Mengaktifkan pengetahuan awal (*prior knowledge*) murid lewat fenomena unik.<br>2. Menstimulasi proses berpikir melalui pertanyaan pemantik kontekstual.<br>3. Murid aktif mengkonstruksi pengetahuan matematis dari berbagai sumber.<br>4. Murid mengorganisasikan informasi matematis dasar secara mandiri. | - *"Amati tabel perkalian berulang ini. Pola apa yang kalian lihat? Mengapa 2³ × 2² sama dengan 2⁵?"*<br>- *"Mari kita identifikasi besaran-besaran apa saja yang memengaruhi besar angsuran pinjaman."* |
| **MENGAPLIKASI** | - **Taksonomi Bloom**: C3 (Menerapkan), C4 (Menganalisis).<br>- **SOLO Taxonomy**: *Relational*. | 1. Menerapkan konsep matematika ke dalam situasi baru atau nyata.<br>2. Melakukan praktik pemecahan masalah / penyelidikan matematis.<br>3. Berpikir kritis mengolah data hasil penyelidikan (tabel/grafik) menjadi pola hubungan sebab-akibat.<br>4. Berkolaborasi membangun solusi inovatif berupa produk orisinal. | - *"Gunakan data harga dan diskon toko ini untuk memodelkan fungsi yang menghitung harga akhir yang harus dibayar!"*<br>- *"Rancanglah infografis yang membandingkan bunga tunggal dan bunga majemuk untuk tabungan kalian!"* |
| **MEREFLEKSI** | - **Taksonomi Bloom**: C5 (Mengevaluasi), C6 (Mencipta).<br>- **SOLO Taxonomy**: *Extended Abstract*. | 1. Mengevaluasi keefektifan produk, solusi, atau jalannya proses kerja kelompok.<br>2. Mengembangkan kemampuan metakognisi (meregulasi dan menyadari cara belajarnya).<br>3. Menghubungkan apa yang dipelajari dengan komitmen moral pribadi/sosial.<br>4. Menerima, merespons, dan menindaklanjuti umpan balik spesifik dari rekan sejawat. | - *"Berdasarkan komentar temanmu saat Gallery Walk, perbaikilah kelemahan argumen matematis pada infografismu!"*<br>- *"Tuliskan komitmen kalian untuk selalu memeriksa kembali langkah penyelesaian soal sebelum menyerahkannya!"* |

#### C. DECISION LOGIC MATRIX: PENENTUAN KOMBINASI UNTUK AI
AI harus mengikuti rumus pemetaan kombinasi ini berdasarkan sintaks pembelajaran (khususnya **Inquiry Learning** dan **Problem-Based Learning**):

```
┌──────────────────────────────────────────────┐
│                  SINTAKS 1                   │
│      Orientasi & Perumusan Masalah           │
└──────────────────────┬───────────────────────┘
                       ▼
         [ MEMAHAMI ] & [ BERKESADARAN ]
         - Memantik keingintahuan alami
           (tebakan pola, soal cerita sehari-hari)
         - Menghubungkan isu autentik
           (harga, pinjaman, data nyata)
         - Membangun fokus emosional awal

┌──────────────────────────────────────────────┐
│                  SINTAKS 2-4                 │
│    Penyelidikan / Eksperimen / Olah Data     │
└──────────────────────┬───────────────────────┘
                       ▼
     [ MENGAPLIKASI ] & [ BERMAKNA / MENGGEMBIRAKAN ]
         - Penyelidikan pola bilangan,
           pemodelan soal cerita, pengukuran langsung
         - Uji dugaan (konjektur) secara kolaboratif
         - Menemukan pola matematika (Aha! Moment)

┌──────────────────────────────────────────────┐
│                  SINTAKS 5-6                 │
│      Evaluasi Solusi / Refleksi Diri         │
└──────────────────────┬───────────────────────┘
                       ▼
         [ MEREFLEKSI ] & [ BERKESADARAN ]
         - Evaluasi proses penyelesaian soal
         - Penilaian diri & Metakognisi
         - Menanamkan nilai etika & komitmen
           (kejujuran data, tanggung jawab finansial)
```

## 2. MASTER PROMPT 1: GENERATE TP (TUJUAN PEMBELAJARAN)

Aturan merumuskan TP Matematika (ikuti pola TP di `references/tp-cache.json`):

1. 3–5 TP per sub-materi, berjenjang (scaffolding). Jumlah TP mengikuti keluasan dan kedalaman sub-materi — 3 TP untuk sub-materi yang fokus tunggal, 4 TP bila ada dua aspek/kompetensi berbeda yang tidak tertampung 3 TP. Jangan menambah TP hanya demi variasi: tiap TP tambahan harus menutup celah kompetensi nyata dari CP.
   - **TP1 — Memahami:** menjelaskan / mengidentifikasi / membandingkan — murid memahami konsep dan mengenali objek matematikanya.
   - **TP2 — Mengaplikasi:** menentukan / menghitung / menerapkan — murid memakai konsep pada soal dan prosedur.
   - **TP3 — Menganalisis/Merefleksi:** menganalisis / membuktikan / menafsirkan / mengevaluasi — murid menilai, membuktikan, dan menafsirkan hasil.
   - **TP4 — Aspek tambahan + masalah kontekstual:** aspek kedua sub-materi dan TP penutup berupa penyelesaian masalah kontekstual.
2. Format baku satu kalimat: `Murid [mampu] + kata kerja operasional + lingkup materi + melalui + keterampilan proses/konteks.` Panjang kisaran 14–25 kata. Semua TP diawali "Murid" dan **wajib mengandung kata "melalui"**.
3. Kata kerja operasional (KKO) utamakan C4–C6 (menganalisis, membuktikan, merancang, mengevaluasi) dengan fondasi C2–C3 di TP1; kata kerja baku elemen (lihat §1.3) harus muncul sesuai elemennya.
4. Klausa "melalui ..." memakai proses matematika, bukan proses sains: eksplorasi pola, pengukuran, diskusi kelompok, latihan soal berjenjang, pemodelan masalah, presentasi solusi, analisis data, analisis grafik, analisis contoh, analisis kasus, analisis peta, analisis numerik dan grafik, pengamatan pola, pengamatan model, pengamatan tabel data, eksplorasi grafik, penyelidikan data, percobaan acak, penggambaran grafik, penggambaran koordinat, perhitungan koordinat, penalaran deduktif, latihan terbimbing, proyek pengumpulan data, proyek pembuatan model, pengumpulan data.
5. TP tidak memisahkan aspek kognitif dan proses — keduanya menyatu dalam satu kalimat. TP harus sesuai CP elemennya dan kedalaman Buku Siswa Matematika Kelas X–XII.
6. Jangan menulis TP generik tanpa rujukan materi (nama teorema, nama bangun, nama ukuran statistik, nama metode) bila CP menyebutkannya secara spesifik.
7. Pentahapan TP mengikuti gradasi pengalaman belajar di §1.7B: TP 1 berorientasi "Memahami" (C2–C4) melalui eksplorasi dasar; TP 2 s.d. terakhir berorientasi "Mengaplikasi" dan "Merefleksi" (C4–C6) melalui pemecahan masalah kontekstual atau kreasi; TP terakhir menekankan refleksi dan aksi nyata (mis. mengevaluasi keputusan finansial, mengomunikasikan rekomendasi berbasis data, atau merumuskan komitmen tindak lanjut).

## 3. MASTER PROMPT 2: BUAT RP PM (FULL LESSON PLAN GENERATION)

### 3.1 Komponen administrasi & identitas modul

Ikuti `references/layout-standard.md`: judul "RENCANA PEMBELAJARAN" saja (tanpa topik); tabel identitas 2 kolom TANPA warna (tanpa shading dan tanpa border terlihat) dengan 7 baris berurutan — Satuan Pendidikan: [nama sekolah — jawaban Langkah 0], Mata Pelajaran: Matematika, Kelas / Fase ("X / Fase E" atau "XI / Fase F" / "XII / Fase F"), Alokasi Waktu ("[n] Pertemuan ( [JP] JP @ 45 Menit )"), Topik, Sub-Materi Esensial, Rujukan Buku — kolom 1 label (bold), kolom 2 nilai; tanpa baris header; tabel identifikasi 3 kolom × 8 baris — baris 0 header Komponen | Sub-komponen | Uraian — (Dimensi Profil Lulusan; Desain Pembelajaran: Tujuan Pembelajaran, Praktik Pedagogis, Kemitraan Pembelajaran, Lingkungan Pembelajaran, Pemanfaatan Digital; Asesmen Pembelajaran: Detail Asesmen — Asesmen Awal, Formatif, Sumatif).

### 3.2 Struktur utama skenario aktivitas pembelajaran

- Tabel aktivitas per pertemuan memakai TEPAT 3 kolom: **Tahap | Durasi | Detail Kegiatan** (kolom Tahap di-merge vertikal per kelompok tahap). TIDAK ada kolom "Pengalaman Belajar".
- Label pengalaman belajar (MEMAHAMI / MENGAPLIKASI / MEREFLEKSI) + prinsip (BERKESADARAN / BERMAKNA / MENGGEMBIRAKAN) ditulis bold-italic inline di awal tiap blok kegiatan, tepat di bawah baris sintaks model.
- Setiap blok kegiatan: bullet Guru dan Murid yang detail, sertakan contoh dialog instruksi guru, akhiri dengan tag dimensi italic. Bullet memakai list Word asli dengan hanging indent — lihat layout-standard.md.
- Pemetaan prinsip dan pengalaman belajar mengikuti Kerangka Teoritis di §1.7 (khususnya Decision Logic Matrix §1.7C): label pada tiap blok kegiatan dipilih berdasarkan sintaks model yang sedang berjalan — bukan ditempel seragam pada semua blok.
- Logika wajib pemetaan (Modul 3.1 & 3.2, lihat §1.7): Pendahuluan → MEMAHAMI + BERKESADARAN; Penyelidikan/Eksperimen → MENGAPLIKASI + BERMAKNA & MENGGEMBIRAKAN; Penutup/Refleksi → MEREFLEKSI + BERKESADARAN.
- Sintaks model yang tidak muat satu pertemuan ditulis eksplisit bersambung ke pertemuan berikutnya; bila sintaks belum tuntas, lanjutkan model yang sama. JANGAN buat bagian/tabel analisa tersendiri sebelum skenario.
- Contoh konteks Matematika SMA untuk kegiatan: eksplorasi sifat eksponen dan pola barisan, pemodelan soal cerita dan literasi finansial (bunga, anuitas, pinjaman), eksperimen pengukuran sudut elevasi dengan klinometer sederhana, analisis grafik fungsi (eksponen, kuadrat, transformasi), proyek survei dan pengumpulan data bivariat, analisis data nyata (harga, jarak, suhu) dan laporan statistik.

### 3.3 Lampiran instrumen evaluasi / asesmen utuh

- **Asesmen Awal:** pertanyaan pemantik (mis. pengalaman murid berhitung, soal cerita sehari-hari, tebakan pola).
- **Asesmen Formatif:** LKPD (soal berjenjang, pemodelan masalah, analisis data/grafik), rubrik observasi (diskusi, praktik pengukuran, presentasi), rubrik produk kreatif (infografis data, poster), jurnal refleksi mandiri.
- **Asesmen Sumatif (segmen penutup pertemuan terakhir, 30–40 menit):** minimal 3 soal Pilihan Ganda Kontekstual (HOTS) berbasis soal cerita/data/grafik nyata + kunci + pembahasan, ATAU minimal 2 esai studi kasus + rubrik SOLO 0–4, sesuai pilihan user di langkah 7. Proyek (laporan survei, analisis laporan statistik) dapat menjadi bentuk sumatif bila dipilih sebagai produk.
- Asumsi yang selalu dicantumkan: ketuntasan 75 dan komposisi nilai 40% produk + 60% tes HOTS (dapat disesuaikan).
- **Pola asesmen terintegrasi:** formatif di penutup tiap pertemuan; sumatif sebagai segmen penutup pertemuan terakhir, BUKAN pertemuan tersendiri. Aturan kata terlarang: lihat `SKILL.md` bagian Operating Rules — kata itu tidak ditulis di file skill ini dengan sengaja.

## 4. LOGIC SUGGESTION SYSTEM (generik)

- Rekomendasi model per TP berdasarkan kata kerja (lihat `SKILL.md` langkah 5): menganalisis/menyelidiki → Inquiry; memecahkan masalah nyata → PBL; menghasilkan produk/karya → PjBL; menemukan konsep/rumus → Discovery; kerja kelompok/berbagi peran → Cooperative.
- Saran profil per model: Inquiry → Penalaran Kritis + Kolaborasi; PBL → Penalaran Kritis + Komunikasi + Kewargaan; PjBL → Kreativitas + Kolaborasi + Kemandirian; Cooperative → Kolaborasi + Komunikasi.
- Saran profil/asesmen per materi tersimpan di `references/tp-cache.json` (field `suggested_profil`, `suggested_asesmen_formatif`, `suggested_asesmen_sumatif`); dimensi Penalaran Kritis dominan pada MAT-01, MAT-02, MAT-04, dan MAT-05.
- Dropdown dinamis: pilih materi → tampilkan sub-materi → otomatis tampilkan TP dari cache (3–4 TP sesuai sub-materi; jangan generate ulang).
