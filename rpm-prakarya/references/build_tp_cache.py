#!/usr/bin/env python3
"""Build references/tp-cache.json untuk Skill Master RPM SMA — Prakarya dan
Kewirausahaan (Budi Daya), Fase E/F, 10 Des 2026.

Sumber: CP 046/H/KR/2025 (Lamp. II Bag. XX.1 Fase F + Bag. XIX.1 Fase E),
Pemetaan Materi Esensial Panduan Mata Pelajaran Prakarya Budi Daya &
Prakarya dan Kewirausahaan Budi Daya Fase D-F (BSKAP 2025, Revisi 3),
dan Buku Panduan Guru Budi Daya Kelas X/XI/XII (SIBI).
Jalankan: python3 build_tp_cache.py  ->  menulis tp-cache.json + mencetak hash TP.
"""
import hashlib
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "tp-cache.json")
NO_UNIT = "Tidak ada Unit khusus — lihat §1.6"

CACHE = {
 "MAT-01": {
  "nama": "Keragaman teknik budi daya tanaman, ternak, dan ikan",
  "cp_target": "Murid mampu menganalisis keragaman teknik budi daya tanaman, jamur, ternak, atau ikan yang bernilai ekonomis. (CP 046/H/KR/2025, Fase E butir 2.1)",
  "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kewargaan", "Komunikasi"],
  "suggested_asesmen_formatif": ["LKPD", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Keragaman teknik budi daya tanaman pangan": {
    "X": ["Buku Panduan Guru X Unit I — Budi Daya Tanaman Pangan dan Pemanfaatan Limbahnya"],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
   "Keragaman teknik budi daya ikan konsumsi air tawar": {
    "X": ["Buku Panduan Guru X Unit II — Budi Daya Ikan Konsumsi Air Tawar"],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
   "Keragaman teknik budi daya ternak": {
    "X": ["Buku Panduan Guru X Unit III — Pemanfaatan Limbah Budi Daya Ternak"],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
   "Pemilihan teknik budi daya sesuai potensi wilayah dan nilai ekonomis": {
    "X": ["Buku Panduan Guru X Unit I — Budi Daya Tanaman Pangan dan Pemanfaatan Limbahnya",
          "Buku Panduan Guru X Unit II — Budi Daya Ikan Konsumsi Air Tawar",
          "Buku Panduan Guru X Unit III — Pemanfaatan Limbah Budi Daya Ternak"],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
  },
  "sub_materi": {
   "Keragaman teknik budi daya tanaman pangan": [
    "Murid mampu menjelaskan keragaman teknik budi daya tanaman pangan melalui pengamatan contoh budi daya padi sawah, padi gogo, dan sayuran di lingkungan sekitar.",
    "Murid mampu membandingkan teknik budi daya tanaman pangan di dataran tinggi, dataran sedang, dan dataran rendah melalui analisis contoh kasus dan diskusi kelompok.",
    "Murid mampu menganalisis kesesuaian teknik budi daya tanaman pangan dengan potensi wilayah melalui studi literatur dan pengamatan lahan di sekitar satuan pendidikan.",
    "Murid mampu menganalisis nilai ekonomis teknik budi daya tanaman pangan melalui perhitungan hasil panen dan survei harga pasar setempat.",
   ],
   "Keragaman teknik budi daya ikan konsumsi air tawar": [
    "Murid mampu menjelaskan keragaman teknik budi daya ikan konsumsi air tawar melalui pengamatan kolam, kolam terpal, tambak, dan karamba.",
    "Murid mampu membandingkan teknik budikdamber dengan teknik kolam konvensional melalui analisis contoh kasus dan diskusi kelompok.",
    "Murid mampu menganalisis kesesuaian teknik budi daya ikan dengan ketersediaan lahan dan air melalui studi literatur dan pengamatan lingkungan sekitar.",
    "Murid mampu menganalisis nilai ekonomis budi daya ikan konsumsi air tawar melalui perhitungan biaya pakan dan survei harga jual di pasar setempat.",
   ],
   "Keragaman teknik budi daya ternak": [
    "Murid mampu menjelaskan keragaman teknik budi daya ternak melalui pengamatan sistem kandang tertutup, kandang terbuka, dan ternak yang dilepas di padang rumput.",
    "Murid mampu membandingkan teknik budi daya unggas pedaging, unggas petelur, dan hewan peliharaan melalui analisis contoh kasus dan diskusi kelompok.",
    "Murid mampu menganalisis kesesuaian teknik budi daya ternak dengan potensi wilayah melalui studi literatur dan wawancara dengan peternak setempat.",
    "Murid mampu menganalisis nilai ekonomis budi daya ternak melalui perhitungan biaya pakan dan survei harga jual ternak di pasar setempat.",
   ],
   "Pemilihan teknik budi daya sesuai potensi wilayah dan nilai ekonomis": [
    "Murid mampu menjelaskan kriteria pemilihan teknik budi daya berdasarkan potensi wilayah melalui analisis data sumber daya alam dan diskusi kelompok.",
    "Murid mampu membandingkan beberapa teknik budi daya tanaman, ternak, dan ikan untuk satu wilayah melalui analisis kelebihan dan kekurangan masing-masing teknik.",
    "Murid mampu menentukan teknik budi daya yang paling sesuai dengan potensi wilayah dan nilai ekonomisnya melalui penyusunan rekomendasi berbasis data pengamatan.",
   ],
  },
 },
 "MAT-02": {
  "nama": "Rencana kegiatan budi daya berdasarkan analisis kebutuhan pasar dan/atau potensi sumber daya yang tersedia",
  "cp_target": "Murid mampu menyusun rencana kegiatan budi daya dan kelayakannya berdasarkan analisis kebutuhan pasar dan/atau potensi sumber daya yang tersedia. (CP 046/H/KR/2025, Fase E butir 2.2)",
  "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Kolaborasi", "Komunikasi"],
  "suggested_asesmen_formatif": ["LKPD", "Rubrik Observasi Kinerja Kelompok"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Analisis kebutuhan pasar dan potensi sumber daya yang tersedia": {
    "X": ["Buku Panduan Guru X Unit I KP 2 — Perencanaan Budi Daya Tanaman Pangan",
          "Buku Panduan Guru X Unit II KP 2 — Perencanaan Budikdamber"],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
   "Komponen rencana kegiatan budi daya": {
    "X": [NO_UNIT],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
   "Penyusunan rencana kegiatan budi daya dan analisis kelayakannya": {
    "X": ["Buku Panduan Guru X Unit III KP 3 — Perencanaan Budi Daya Ternak dan Pemanfaatan Limbah Sesuai dengan Potensi Lokal",
          "Buku Panduan Guru X Unit III KP 5 — Menyusun Rencana Wirausaha Limbah Ternak"],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
  },
  "sub_materi": {
   "Analisis kebutuhan pasar dan potensi sumber daya yang tersedia": [
    "Murid mampu mengidentifikasi kebutuhan pasar terhadap produk budi daya melalui survei harga dan wawancara dengan pedagang di pasar setempat.",
    "Murid mampu menganalisis potensi sumber daya yang tersedia di lingkungan sekitar melalui pengamatan lahan, air, tenaga kerja, dan bahan yang dimiliki.",
    "Murid mampu membandingkan kesesuaian musim dan kondisi lahan dengan jenis tanaman atau ternak yang akan dibudidayakan melalui analisis data cuaca dan diskusi kelompok.",
    "Murid mampu menentukan target pemasaran dan kuantitas budi daya melalui analisis lokasi pasar dan perkiraan permintaan konsumen.",
   ],
   "Komponen rencana kegiatan budi daya": [
    "Murid mampu menjelaskan komponen rencana kegiatan budi daya melalui telaah Tabel Komponen Perencanaan Budi Daya dalam Panduan dan diskusi kelompok.",
    "Murid mampu menguraikan hubungan antarkomponen rencana (tujuan, analisis situasi, target pemasaran, waktu, teknik, pembiayaan, evaluasi) melalui analisis contoh rencana dan diskusi kelompok.",
    "Murid mampu menyusun kerangka rencana kegiatan budi daya yang memuat seluruh komponen perencanaan melalui kerja kelompok berdasarkan studi kasus nyata.",
   ],
   "Penyusunan rencana kegiatan budi daya dan analisis kelayakannya": [
    "Murid mampu menyusun rencana kegiatan budi daya secara sistematis melalui kerja proyek kelompok berdasarkan analisis kebutuhan pasar dan potensi sumber daya.",
    "Murid mampu menghitung rencana pembiayaan kegiatan budi daya melalui perhitungan biaya bahan, alat, dan tenaga kerja secara berkelompok.",
    "Murid mampu menganalisis kelayakan rencana budi daya melalui proyeksi keuntungan dan kerugian serta simulasi skenario gagal panen dan cuaca ekstrem.",
    "Murid mampu menyajikan rencana kegiatan budi daya beserta analisis kelayakannya melalui presentasi kelompok dengan media beragam.",
   ],
  },
 },
 "MAT-03": {
  "nama": "Praktek budi daya berbasis kebutuhan pasar dan/atau sumber daya yang tersedia",
  "cp_target": "Murid mampu melakukan kegiatan budi daya berbasis nilai ekonomi produk/kebutuhan pasar dan/atau sumber daya yang tersedia dan pengemasan yang menarik; murid mampu mengevaluasi dan merefleksi proses serta produk budi daya bernilai ekonomis yang dihasilkan. (CP 046/H/KR/2025, Fase E butir 2.3–2.4)",
  "suggested_profil": ["Kemandirian", "Kolaborasi", "Kreativitas", "Penalaran Kritis"],
  "suggested_asesmen_formatif": ["Rubrik Observasi Kinerja Kelompok", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Praktik budi daya tanaman pangan": {
    "X": ["Buku Panduan Guru X Unit I KP 3 — Praktik Budi Daya Tanaman Pangan"],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
   "Praktik budi daya ikan konsumsi air tawar": {
    "X": ["Buku Panduan Guru X Unit II KP 3 — Pembuatan Budikdamber"],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
   "Praktik budi daya ternak unggas dan pemanfaatan limbah": {
    "X": ["Buku Panduan Guru X Unit III KP 4 — Praktik Budi Daya Ternak Unggas dan Pemanfaatan"],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
   "Pengemasan produk budi daya yang menarik": {
    "X": ["Buku Panduan Guru X Unit II KP 3 — Pembuatan Budikdamber (pengemasan budikdamber)",
          "Buku Panduan Guru X Unit I KP 3 — Praktik Budi Daya Tanaman Pangan (pasca panen)"],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
   "Evaluasi dan refleksi proses serta produk budi daya bernilai ekonomis": {
    "X": ["Buku Panduan Guru X Unit III KP 6 — Evaluasi Limbah Ternak Bernilai Ekonomis dan Berdampak Lingkungan"],
    "XI": [NO_UNIT], "XII": [NO_UNIT]},
  },
  "sub_materi": {
   "Praktik budi daya tanaman pangan": [
    "Murid mampu menyiapkan lahan, benih, pupuk, dan pestisida untuk budi daya tanaman pangan melalui praktik langsung sesuai rencana yang telah disusun.",
    "Murid mampu melaksanakan penanaman dan pemeliharaan tanaman pangan melalui praktik langsung meliputi penyiraman, pemupukan, penyiangan, dan pengendalian hama penyakit.",
    "Murid mampu melaksanakan panen dan pascapanen tanaman pangan melalui praktik langsung dengan memperhatikan kebersihan dan keamanan pangan.",
    "Murid mampu mencatat perkembangan tanaman pangan secara berkala melalui pengamatan dan pengukuran langsung dalam lembar monitoring kelompok.",
   ],
   "Praktik budi daya ikan konsumsi air tawar": [
    "Murid mampu menyiapkan wadah budikdamber, benih ikan, dan pakan melalui praktik langsung sesuai rencana yang telah disusun.",
    "Murid mampu melaksanakan pembuatan dan pemeliharaan budikdamber melalui praktik langsung meliputi pemberian pakan dan pengendalian kualitas air.",
    "Murid mampu melaksanakan panen ikan konsumsi air tawar melalui praktik langsung dengan memperhatikan ketepatan waktu dan keamanan pangan.",
    "Murid mampu memanfaatkan limbah budikdamber untuk budi daya sayuran melalui praktik langsung penanaman kangkung atau sayuran lain di atas ember.",
   ],
   "Praktik budi daya ternak unggas dan pemanfaatan limbah": [
    "Murid mampu menyiapkan kandang, bibit ternak unggas, pakan, dan vitamin melalui praktik langsung sesuai rencana yang telah disusun.",
    "Murid mampu melaksanakan pemeliharaan ternak unggas melalui praktik langsung meliputi pemberian pakan, pemeliharaan kesehatan, dan pengelolaan kandang.",
    "Murid mampu memanfaatkan limbah ternak sebagai pupuk atau sumber energi melalui praktik langsung pengolahan kotoran ternak secara berkelompok.",
    "Murid mampu melaksanakan panen dan pascapanen ternak unggas melalui praktik langsung dengan memperhatikan kesejahteraan hewan dan keamanan pangan.",
   ],
   "Pengemasan produk budi daya yang menarik": [
    "Murid mampu menjelaskan fungsi pengemasan produk budi daya melalui pengamatan berbagai kemasan produk budi daya di pasar dan diskusi kelompok.",
    "Murid mampu membuat kemasan produk budi daya yang menarik dan fungsional melalui kerja proyek kelompok dengan memanfaatkan bahan di lingkungan sekitar.",
    "Murid mampu menilai kemasan produk budi daya kelompok lain melalui presentasi dan pemberian saran perbaikan berdasarkan kriteria kemasan yang baik.",
   ],
   "Evaluasi dan refleksi proses serta produk budi daya bernilai ekonomis": [
    "Murid mampu mengevaluasi proses kegiatan budi daya yang telah dilaksanakan melalui analisis lembar monitoring dan diskusi kelompok.",
    "Murid mampu mengevaluasi produk budi daya bernilai ekonomis yang dihasilkan melalui perbandingan hasil panen dengan target dan standar yang ditetapkan.",
    "Murid mampu merefleksikan keberhasilan dan kegagalan kegiatan budi daya melalui penulisan jurnal refleksi dan diskusi kelompok.",
    "Murid mampu merumuskan saran perbaikan untuk kegiatan budi daya berikutnya melalui analisis penyebab kegagalan dan presentasi kelompok.",
   ],
  },
 },
 "MAT-04": {
  "nama": "Peluang usaha berdasarkan potensi internal dan eksternal",
  "cp_target": "Murid mampu menganalisis peluang usaha produk budi daya berdasarkan potensi internal dan eksternal. (CP 046/H/KR/2025, Fase F butir 1)",
  "suggested_profil": ["Penalaran Kritis", "Kewargaan", "Komunikasi", "Kemandirian"],
  "suggested_asesmen_formatif": ["LKPD", "Rubrik Observasi Kinerja Kelompok"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Potensi internal usaha budi daya": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 1 KP 1 — Sistem Produksi Budi Daya Berdasarkan Analisa Ekonomi dan Teknologi"],
    "XII": [NO_UNIT]},
   "Potensi eksternal usaha budi daya": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 1 KP 1 — Sistem Produksi Budi Daya Berdasarkan Analisa Ekonomi dan Teknologi"],
    "XII": [NO_UNIT]},
   "Analisis peluang usaha produk budi daya": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 1 KP 1 — Sistem Produksi Budi Daya Berdasarkan Analisa Ekonomi dan Teknologi"],
    "XII": [NO_UNIT]},
   "Peluang usaha budi daya sesuai wilayah tempat tinggal": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 1 KP 1 — Sistem Produksi Budi Daya Berdasarkan Analisa Ekonomi dan Teknologi"],
    "XII": [NO_UNIT]},
  },
  "sub_materi": {
   "Potensi internal usaha budi daya": [
    "Murid mampu mengidentifikasi potensi internal usaha budi daya melalui analisis ketersediaan lahan, modal, tenaga kerja, dan teknologi yang dimiliki.",
    "Murid mampu menganalisis keterampilan dan pengetahuan budi daya yang dimiliki sebagai potensi internal melalui penilaian diri dan diskusi kelompok.",
    "Murid mampu menilai minat dan motivasi berwirausaha sebagai potensi internal melalui refleksi diri dan wawancara dengan pelaku usaha budi daya.",
   ],
   "Potensi eksternal usaha budi daya": [
    "Murid mampu mengidentifikasi potensi eksternal usaha budi daya melalui pengamatan kondisi iklim, lingkungan, dan ekosistem di wilayah tempat tinggal.",
    "Murid mampu menganalisis permintaan pasar dan tren konsumsi sebagai potensi eksternal melalui survei kebutuhan konsumen dan studi literatur.",
    "Murid mampu menganalisis dukungan kebijakan pemerintah, persaingan, dan rantai distribusi sebagai potensi eksternal melalui wawancara dan studi literatur.",
   ],
   "Analisis peluang usaha produk budi daya": [
    "Murid mampu menjelaskan cara mengintegrasikan potensi internal dan eksternal dalam analisis peluang usaha melalui penyusunan tabel integrasi potensi dan diskusi kelompok.",
    "Murid mampu menganalisis beberapa alternatif produk budi daya berdasarkan potensi internal dan eksternal melalui diskusi kelompok dan perbandingan data pasar.",
    "Murid mampu menentukan produk budi daya yang paling berpeluang (produk jadi, setengah jadi, atau bibit/benih) melalui analisis permintaan pasar dan presentasi kelompok.",
    "Murid mampu mengantisipasi risiko kegagalan usaha budi daya melalui analisis kesalahan penilaian pasar dan pemanfaatan sumber daya yang tersedia.",
   ],
   "Peluang usaha budi daya sesuai wilayah tempat tinggal": [
    "Murid mampu mengidentifikasi peluang usaha budi daya di wilayah pegunungan, perairan, perkebunan, dan perkotaan melalui pengamatan lingkungan sekitar dan studi literatur.",
    "Murid mampu menganalisis peluang usaha budi daya berdasarkan permintaan pasar dan tren konsumsi di wilayahnya melalui survei dan diskusi kelompok.",
    "Murid mampu menyajikan hasil analisis peluang usaha budi daya sesuai wilayah tempat tinggal melalui presentasi kelompok dengan media beragam.",
   ],
  },
 },
 "MAT-05": {
  "nama": "Proposal usaha",
  "cp_target": "Murid mampu menyusun rencana usaha dalam bentuk proposal sederhana berdasarkan kajian ilmiah, pemanfaatan teknologi, ekosistem dan analisis kebutuhan pasar sesuai potensi lingkungan/kearifan lokal. (CP 046/H/KR/2025, Fase F butir 2)",
  "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kreativitas", "Kemandirian"],
  "suggested_asesmen_formatif": ["LKPD", "Rubrik Produk Kreatif (Poster/Video)"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Pengertian, tujuan, dan komponen proposal usaha sederhana": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 1 KP 2 — Proposal Usaha Budi Daya"],
    "XII": [NO_UNIT]},
   "Analisis pasar dan kebutuhan konsumen dalam proposal usaha": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 1 KP 2 — Proposal Usaha Budi Daya"],
    "XII": [NO_UNIT]},
   "Aspek produksi, teknologi, dan ekosistem dalam proposal usaha": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 1 KP 2 — Proposal Usaha Budi Daya"],
    "XII": [NO_UNIT]},
   "Aspek keuangan, strategi pemasaran, dan penyusunan proposal usaha": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 1 KP 2 — Proposal Usaha Budi Daya"],
    "XII": [NO_UNIT]},
  },
  "sub_materi": {
   "Pengertian, tujuan, dan komponen proposal usaha sederhana": [
    "Murid mampu menjelaskan pengertian, tujuan, dan manfaat proposal usaha budi daya melalui telaah contoh proposal usaha dan diskusi kelompok.",
    "Murid mampu mengidentifikasi komponen proposal usaha sederhana melalui analisis contoh proposal dan diskusi kelompok.",
    "Murid mampu menjelaskan fungsi proposal usaha sebagai alat perencanaan, komunikasi, dan pengambilan keputusan melalui analisis contoh kasus dan diskusi kelompok.",
   ],
   "Analisis pasar dan kebutuhan konsumen dalam proposal usaha": [
    "Murid mampu menganalisis potensi pasar berdasarkan survei atau data melalui pengumpulan data permintaan dan penawaran di wilayah sekitar.",
    "Murid mampu menentukan target pasar dan strategi bersaing berdasarkan analisis usia, tingkat ekonomi, dan gaya hidup konsumen melalui diskusi kelompok.",
    "Murid mampu menyusun bagian analisis pasar dan kebutuhan konsumen dalam proposal usaha melalui kerja kelompok berdasarkan data survei yang dikumpulkan.",
   ],
   "Aspek produksi, teknologi, dan ekosistem dalam proposal usaha": [
    "Murid mampu menjelaskan aspek produksi dan teknologi dalam proposal usaha melalui analisis bahan baku, proses produksi, dan inovasi teknologi yang digunakan.",
    "Murid mampu menganalisis dampak usaha budi daya terhadap lingkungan melalui kajian ekosistem dan diskusi kelompok.",
    "Murid mampu menyusun bagian aspek produksi, teknologi, dan ekosistem dalam proposal usaha melalui kerja kelompok berdasarkan kajian ilmiah.",
   ],
   "Aspek keuangan, strategi pemasaran, dan penyusunan proposal usaha": [
    "Murid mampu menghitung estimasi modal awal dan biaya operasional usaha budi daya melalui perhitungan komponen biaya secara berkelompok.",
    "Murid mampu menyusun proyeksi keuntungan usaha budi daya melalui perhitungan harga pokok produksi dan harga jual secara berkelompok.",
    "Murid mampu merumuskan strategi pemasaran dan jalur distribusi produk budi daya melalui analisis pemasaran digital dan diskusi kelompok.",
    "Murid mampu menyusun proposal usaha budi daya secara lengkap melalui kerja proyek kelompok dan menyajikannya dengan media beragam.",
   ],
  },
 },
 "MAT-06": {
  "nama": "Strategi produksi dan standar produk",
  "cp_target": "Murid mampu menyusun strategi produksi dan standar produk. (CP 046/H/KR/2025, Fase F butir 3, bagian pertama)",
  "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Kolaborasi"],
  "suggested_asesmen_formatif": ["LKPD", "Rubrik Observasi Kinerja Kelompok"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Strategi produksi budi daya": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 1 KP 3 — Kegiatan Budi Daya Bernilai Ekonomis dan Pengemasan"],
    "XII": [NO_UNIT]},
   "Kriteria standar produk budi daya": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 1 KP 3 — Kegiatan Budi Daya Bernilai Ekonomis dan Pengemasan"],
    "XII": [NO_UNIT]},
   "Penyusunan strategi produksi dan standar produk dalam tabel monitoring": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 1 KP 3 — Kegiatan Budi Daya Bernilai Ekonomis dan Pengemasan"],
    "XII": [NO_UNIT]},
  },
  "sub_materi": {
   "Strategi produksi budi daya": [
    "Murid mampu menjelaskan pengertian dan tujuan strategi produksi budi daya melalui telaah contoh kasus keberhasilan dan kegagalan usaha budi daya.",
    "Murid mampu menganalisis faktor keberhasilan dan kegagalan usaha budi daya melalui perbandingan contoh kasus nyata dan diskusi kelompok.",
    "Murid mampu menyusun strategi produksi budi daya (pemilihan bibit unggul, teknik produksi, jadwal pemeliharaan, pengendalian hama) melalui kerja kelompok berdasarkan produk yang dipilih.",
    "Murid mampu merumuskan alternatif solusi bila strategi produksi tidak sesuai target melalui analisis kendala produksi dan diskusi kelompok.",
   ],
   "Kriteria standar produk budi daya": [
    "Murid mampu menjelaskan kriteria standar produk budi daya dari aspek fisik, kimia, biologis, dan keamanan lingkungan melalui telaah contoh produk dan diskusi kelompok.",
    "Murid mampu menganalisis kesesuaian standar produk budi daya dengan permintaan dan selera pasar sasaran melalui pengamatan di pasar dan wawancara konsumen.",
    "Murid mampu menyusun kriteria standar produk budi daya yang dipilih melalui kerja kelompok berdasarkan hasil pengamatan pasar.",
   ],
   "Penyusunan strategi produksi dan standar produk dalam tabel monitoring": [
    "Murid mampu menyusun tabel monitoring strategi produksi budi daya melalui kerja kelompok berdasarkan strategi dan standar produk yang telah ditetapkan.",
    "Murid mampu memantau pelaksanaan strategi produksi menggunakan tabel monitoring melalui pencatatan berkala selama kegiatan produksi.",
    "Murid mampu mengomunikasikan hasil monitoring strategi produksi di depan kelas melalui presentasi kelompok dan pemberian umpan balik.",
   ],
  },
 },
 "MAT-07": {
  "nama": "Kegiatan produksi dan mengendalikan mutu produk",
  "cp_target": "Murid mampu melaksanakan kegiatan budi daya dan mengendalikan mutu produk. (CP 046/H/KR/2025, Fase F butir 3, bagian kedua)",
  "suggested_profil": ["Kemandirian", "Kolaborasi", "Kesehatan", "Penalaran Kritis"],
  "suggested_asesmen_formatif": ["Rubrik Observasi Kinerja Kelompok", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Persiapan dan pelaksanaan kegiatan produksi budi daya": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 2 KP 1 — Kegiatan Produksi Budi Daya Berdasarkan Analisa Teknologi"],
    "XII": [NO_UNIT]},
   "Panen dan pascapanen produk budi daya": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 2 KP 1 — Kegiatan Produksi Budi Daya Berdasarkan Analisa Teknologi"],
    "XII": [NO_UNIT]},
   "Pengendalian mutu produk budi daya": {
    "X": [NO_UNIT],
    "XI": ["Buku Panduan Guru XI Unit 2 KP 1 — Kegiatan Produksi Budi Daya Berdasarkan Analisa Teknologi"],
    "XII": [NO_UNIT]},
  },
  "sub_materi": {
   "Persiapan dan pelaksanaan kegiatan produksi budi daya": [
    "Murid mampu menyiapkan lokasi, sarana dan prasarana, bibit/benih unggul, serta nutrisi/pakan melalui praktik langsung sesuai strategi produksi yang telah disusun.",
    "Murid mampu melaksanakan kegiatan produksi budi daya sesuai tahapan yang dirancang melalui praktik langsung meliputi penanaman atau pemeliharaan dan pemberian pakan/nutrisi.",
    "Murid mampu memantau pertumbuhan dan perkembangan objek budi daya melalui pencatatan berkala pada lembar monitoring kelompok.",
    "Murid mampu mengantisipasi kendala selama kegiatan produksi melalui analisis masalah yang muncul dan penerapan solusi secara berkelompok.",
   ],
   "Panen dan pascapanen produk budi daya": [
    "Murid mampu melaksanakan panen produk budi daya sesuai tingkat kematangan melalui praktik langsung dan penyortiran hasil panen.",
    "Murid mampu melaksanakan penanganan pascapanen produk budi daya melalui praktik langsung dengan memperhatikan kebersihan dan keamanan pangan.",
    "Murid mampu mengevaluasi hasil panen berdasarkan standar produk yang ditetapkan melalui perbandingan hasil panen dengan kriteria standar secara berkelompok.",
   ],
   "Pengendalian mutu produk budi daya": [
    "Murid mampu menjelaskan cara pengendalian mutu produk budi daya melalui telaah pengujian bahan baku, pengawasan proses, dan pengujian mutu hasil panen.",
    "Murid mampu menguji kualitas bahan baku (benih/bibit, tanah, air) sebelum budi daya melalui pengamatan dan pengukuran langsung secara berkelompok.",
    "Murid mampu mengawasi proses produksi budi daya melalui pemantauan pertumbuhan, pakan/pupuk, dan obat-obatan sesuai standar keamanan.",
    "Murid mampu menentukan mutu produk hasil panen melalui uji organoleptik (warna, bau, tekstur) dan pengukuran kandungan nutrisi secara berkelompok.",
   ],
  },
 },
 "MAT-08": {
  "nama": "Pengemasan produk budi daya",
  "cp_target": "Murid mampu melaksanakan pengemasan produk budi daya. (CP 046/H/KR/2025, Fase F butir 3, bagian pengemasan)",
  "suggested_profil": ["Kreativitas", "Kemandirian", "Kolaborasi", "Kewargaan"],
  "suggested_asesmen_formatif": ["Rubrik Produk Kreatif (Poster/Video)", "Rubrik Observasi Kinerja Kelompok"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Fungsi dan jenis kemasan produk budi daya": {
    "X": [NO_UNIT], "XI": [NO_UNIT],
    "XII": ["Buku Panduan Guru XII Unit 1 KP 3 — Kegiatan Produksi Budi Daya (pengemasan hasil produksi)",
            "Buku Panduan Guru XII Unit 2 KP 1 — Pemasaran Produk Budi Daya (pengemasan produk)"]},
   "Kemasan kreatif, inovatif, dan ramah lingkungan": {
    "X": [NO_UNIT], "XI": [NO_UNIT],
    "XII": ["Buku Panduan Guru XII Unit 2 KP 1 — Pemasaran Produk Budi Daya (pengemasan produk)"]},
   "Pembuatan kemasan produk budi daya sesuai rencana proposal": {
    "X": [NO_UNIT], "XI": [NO_UNIT],
    "XII": ["Buku Panduan Guru XII Unit 1 KP 3 — Kegiatan Produksi Budi Daya (praktik dan pengemasan)"]},
  },
  "sub_materi": {
   "Fungsi dan jenis kemasan produk budi daya": [
    "Murid mampu menjelaskan fungsi kemasan produk budi daya (melindungi, menjaga mutu, identitas produk, daya tarik pemasaran) melalui pengamatan berbagai kemasan dan diskusi kelompok.",
    "Murid mampu mengidentifikasi jenis dan bahan kemasan produk budi daya melalui pengamatan kemasan di pasar dan studi literatur.",
    "Murid mampu menganalisis kesesuaian bahan kemasan dengan karakteristik produk budi daya melalui analisis contoh kasus kemasan yang merusak kualitas produk.",
   ],
   "Kemasan kreatif, inovatif, dan ramah lingkungan": [
    "Murid mampu menjelaskan inovasi kemasan produk budi daya (kemasan biodegradable, bioplastik, besek, QR Code) melalui studi literatur dan pengamatan kemasan kekinian.",
    "Murid mampu merancang kemasan produk budi daya yang kreatif dan ramah lingkungan melalui kerja proyek kelompok dengan memanfaatkan potensi lokal.",
    "Murid mampu membuat logo produk dan label kemasan yang memuat informasi produk melalui kerja proyek kelompok dengan media digital.",
   ],
   "Pembuatan kemasan produk budi daya sesuai rencana proposal": [
    "Murid mampu menyiapkan alat dan bahan pembuatan kemasan produk budi daya melalui kerja kelompok sesuai rencana pada proposal usaha.",
    "Murid mampu membuat kemasan produk budi daya melalui praktik langsung meliputi pembahanan, pembentukan, perakitan, dan perapihan kemasan.",
    "Murid mampu melengkapi kemasan dengan logo, merk dagang, dan QR Code melalui kerja proyek kelompok sesuai rencana proposal.",
    "Murid mampu mempresentasikan kemasan produk budi daya yang dibuat melalui presentasi kelompok dan pemberian umpan balik.",
   ],
  },
 },
 "MAT-09": {
  "nama": "Pemasaran produk budi daya dan layanan pelanggan",
  "cp_target": "Murid mampu melaksanakan pemasaran produk serta memberikan layanan terhadap pelanggan. (CP 046/H/KR/2025, Fase F butir 3, bagian pemasaran)",
  "suggested_profil": ["Komunikasi", "Kreativitas", "Kemandirian", "Penalaran Kritis"],
  "suggested_asesmen_formatif": ["Rubrik Observasi Kinerja Kelompok", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Strategi pemasaran produk budi daya": {
    "X": [NO_UNIT], "XI": [NO_UNIT],
    "XII": ["Buku Panduan Guru XII Unit 2 KP 1 — Pemasaran Produk Budi Daya"]},
   "Harga pokok produksi dan Break Even Point": {
    "X": [NO_UNIT], "XI": [NO_UNIT],
    "XII": [NO_UNIT]},
   "Layanan pelanggan dan penanganan keluhan": {
    "X": [NO_UNIT], "XI": [NO_UNIT],
    "XII": [NO_UNIT]},
   "Penjualan, pencatatan hasil penjualan, dan evaluasi pemasaran": {
    "X": [NO_UNIT], "XI": [NO_UNIT],
    "XII": ["Buku Panduan Guru XII Unit 2 KP 1 — Pemasaran Produk Budi Daya"]},
  },
  "sub_materi": {
   "Strategi pemasaran produk budi daya": [
    "Murid mampu menjelaskan strategi pemasaran produk budi daya (langsung, media sosial, e-commerce, marketplace) melalui studi literatur dan pengamatan praktik pemasaran digital.",
    "Murid mampu menganalisis pasar sasaran produk budi daya melalui survei kebutuhan konsumen dan diskusi kelompok.",
    "Murid mampu merumuskan strategi harga yang kompetitif berdasarkan perhitungan harga pokok produksi melalui kerja kelompok.",
    "Murid mampu memasarkan produk budi daya ke pasar target melalui praktik langsung secara tatap muka dan media digital.",
   ],
   "Harga pokok produksi dan Break Even Point": [
    "Murid mampu menghitung harga pokok produksi melalui perhitungan biaya bahan baku, kemasan, tenaga kerja, dan overhead secara berkelompok.",
    "Murid mampu menghitung Break Even Point usaha budi daya melalui analisis biaya dan harga jual secara berkelompok.",
    "Murid mampu menentukan harga jual produk budi daya berdasarkan harga pokok produksi dan Break Even Point melalui analisis keuntungan dan diskusi kelompok.",
   ],
   "Layanan pelanggan dan penanganan keluhan": [
    "Murid mampu menjelaskan pentingnya layanan pelanggan bagi keberlanjutan usaha budi daya melalui analisis contoh kasus dan diskusi kelompok.",
    "Murid mampu membangun komunikasi yang efektif dengan pelanggan melalui simulasi layanan pelanggan dan pemberian umpan balik.",
    "Murid mampu menangani keluhan pelanggan melalui simulasi penyelesaian keluhan dan perumusan tindak lanjut secara berkelompok.",
   ],
   "Penjualan, pencatatan hasil penjualan, dan evaluasi pemasaran": [
    "Murid mampu melaksanakan penjualan produk budi daya melalui praktik langsung di pasar target yang telah direncanakan.",
    "Murid mampu menghitung keuntungan atau kerugian usaha budi daya melalui pencatatan biaya produksi dan pemasukan hasil penjualan secara berkelompok.",
    "Murid mampu merumuskan solusi bila produk tidak terjual melalui analisis penyebab penumpukan produk dan diskusi kelompok.",
   ],
  },
 },
 "MAT-10": {
  "nama": "Evaluasi dan refleksi proses dan produk budi daya",
  "cp_target": "Murid mampu mengevaluasi, merefleksikan proses dan produk budi daya, kepuasan pelanggan, serta melakukan perbaikan secara berkelanjutan. (CP 046/H/KR/2025, Fase F butir 4)",
  "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Komunikasi", "Kewargaan"],
  "suggested_asesmen_formatif": ["Jurnal Refleksi Mandiri", "LKPD"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Evaluasi proses dan produk budi daya": {
    "X": [NO_UNIT], "XI": [NO_UNIT],
    "XII": ["Buku Panduan Guru XII Unit 2 KP 2 — Evaluasi Keberhasilan serta Kegagalan Budi Daya"]},
   "Evaluasi kepuasan pelanggan": {
    "X": [NO_UNIT], "XI": [NO_UNIT],
    "XII": [NO_UNIT]},
   "Refleksi dan perbaikan berkelanjutan": {
    "X": [NO_UNIT], "XI": [NO_UNIT],
    "XII": ["Buku Panduan Guru XII Unit 2 KP 2 — Evaluasi Keberhasilan serta Kegagalan Budi Daya"]},
  },
  "sub_materi": {
   "Evaluasi proses dan produk budi daya": [
    "Murid mampu mengevaluasi kualitas produk budi daya melalui perbandingan hasil produksi dengan standar produk yang ditetapkan secara berkelompok.",
    "Murid mampu mengevaluasi proses produksi budi daya melalui analisis lembar monitoring dan diskusi kelompok.",
    "Murid mampu menganalisis penyebab keberhasilan dan kegagalan budi daya melalui analisis 5 Why dan diskusi kelompok.",
    "Murid mampu menyusun laporan evaluasi proses dan produk budi daya melalui kerja kelompok dengan media beragam.",
   ],
   "Evaluasi kepuasan pelanggan": [
    "Murid mampu menjelaskan cara mengukur kepuasan pelanggan melalui telaah contoh survei kepuasan dan diskusi kelompok.",
    "Murid mampu mengumpulkan umpan balik pelanggan terhadap produk budi daya melalui survei dan wawancara secara berkelompok.",
    "Murid mampu menganalisis tingkat kepuasan pelanggan melalui pengolahan data umpan balik dan diskusi kelompok.",
   ],
   "Refleksi dan perbaikan berkelanjutan": [
    "Murid mampu merefleksikan proses dan produk budi daya yang telah dihasilkan melalui penulisan jurnal refleksi dan diskusi kelompok.",
    "Murid mampu merumuskan perbaikan proses dan produk budi daya secara berkelanjutan melalui analisis hasil evaluasi dan diskusi kelompok.",
    "Murid mampu menyajikan rencana perbaikan berkelanjutan usaha budi daya melalui presentasi kelompok dengan media beragam.",
   ],
  },
 },
}

def tp_hash(cache):
    lines = []
    for mk in sorted(cache):
        for sk in sorted(cache[mk]["sub_materi"]):
            lines.extend(cache[mk]["sub_materi"][sk])
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()[:16]


def validate(cache):
    n_sub = n_tp = 0
    for mk, mv in cache.items():
        assert set(mv["sub_materi"]) == set(mv["buku"]), f"{mk}: sub_materi != buku keys"
        for sk, tps in mv["sub_materi"].items():
            n_sub += 1
            n_tp += len(tps)
            assert 3 <= len(tps) <= 5, f"{mk}/{sk}: {len(tps)} TP"
            for tp in tps:
                assert tp.startswith("Murid"), f"{mk}/{sk}: TP tidak diawali 'Murid': {tp[:60]}"
                assert "melalui" in tp, f"{mk}/{sk}: TP tanpa 'melalui': {tp[:60]}"
        for field in ("nama", "cp_target", "suggested_profil",
                      "suggested_asesmen_formatif", "suggested_asesmen_sumatif"):
            assert field in mv, f"{mk}: tanpa {field}"
    print(f"materi={len(cache)} sub_materi={n_sub} TP={n_tp} hash={tp_hash(cache)}")


if __name__ == "__main__":
    validate(CACHE)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(CACHE, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    print("ditulis:", OUT)
