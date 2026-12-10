#!/usr/bin/env python3
"""Generate references/tp-cache.json untuk Skill Master RPM SMA Seni Rupa.
Sumber: CP Seni Rupa Fase E/F (BSKAP 046/H/KR/2025, Lampiran II Bag. XVIII.2),
Pemetaan Materi Esensial Panduan Mata Pelajaran Seni Rupa Fase A-F
(BSKAP 2025 Revisi 3, 121 hlm), dan isi penuh Buku Panduan Guru Seni Rupa SMA
Kelas X (Edisi Revisi 2023), XI (Edisi Revisi 2024), XII (Edisi Revisi 2025).
Setiap TP diawali "Murid" dan mengandung "melalui".
Hash = SHA-256 16 karakter pertama dari semua TP, diurutkan berdasarkan
kunci materi terurut lalu kunci sub-materi terurut, digabung dengan "\n".
"""
import hashlib, json, os

NB = "Tidak ada bab khusus — lihat §1.6"

def sub(bab_x=None, bab_xi=None, bab_xii=None):
    return {"X": [bab_x] if bab_x else [NB],
            "XI": [bab_xi] if bab_xi else [NB],
            "XII": [bab_xii] if bab_xii else [NB]}

CACHE = {
 "RUP-01": {
  "nama": "Unsur rupa, prinsip desain, dan gaya seni rupa",
  "cp_target": "Murid mampu mengeksplorasi unsur rupa dan prinsip desain dalam benda-benda di sekitar/karya seni rupa (Fase E 5.1).",
  "suggested_profil": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"],
  "suggested_asesmen_formatif": ["LKPD", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Unsur rupa": sub(bab_x="Buku X Bab I — Mendalami Unsur, Prinsip, dan Gaya Seni Rupa dan Desain"),
   "Prinsip desain": sub(bab_x="Buku X Bab I — Mendalami Unsur, Prinsip, dan Gaya Seni Rupa dan Desain"),
   "Gaya seni rupa dan klasifikasi seni": sub(bab_x="Buku X Bab I — Mendalami Unsur, Prinsip, dan Gaya Seni Rupa dan Desain"),
  },
  "sub_materi": {
   "Unsur rupa": [
    "Murid mampu mengidentifikasi unsur rupa (garis, bentuk, warna, tekstur, ruang, dan gelap-terang) pada benda-benda di sekitar melalui kegiatan pengamatan dan pendokumentasian foto.",
    "Murid mampu menjelaskan fungsi tiap unsur rupa dalam membentuk kesan visual suatu karya melalui analisis contoh karya dan diskusi kelompok.",
    "Murid mampu membandingkan penggunaan unsur rupa pada dua karya yang berbeda melalui pengamatan dan presentasi hasil analisis.",
    "Murid mampu menerapkan unsur rupa yang dipilih dalam pembuatan sketsa sederhana melalui eksplorasi garis, bentuk, dan warna secara berkelompok.",
   ],
   "Prinsip desain": [
    "Murid mampu mengidentifikasi prinsip desain (kesatuan, keseimbangan, irama, penekanan, dan proporsi) pada karya seni rupa melalui kegiatan pengamatan dan analisis visual.",
    "Murid mampu menjelaskan pengaruh prinsip desain terhadap keharmonisan dan daya tarik karya melalui analisis contoh karya dan diskusi kelompok.",
    "Murid mampu membandingkan penerapan prinsip desain pada dua karya dengan gaya yang berbeda melalui pengamatan dan presentasi hasil analisis.",
    "Murid mampu menerapkan prinsip desain yang dipilih dalam penataan komposisi visual melalui pembuatan kolase dari bahan bekas secara berkelompok.",
   ],
   "Gaya seni rupa dan klasifikasi seni": [
    "Murid mampu mengidentifikasi gaya seni rupa pada karya berdasarkan ciri visualnya melalui kegiatan pengamatan karya seniman Indonesia dan mancanegara.",
    "Murid mampu menjelaskan hubungan gaya seni rupa dengan era dan konteks sejarah kemunculannya melalui kajian sumber dan diskusi kelompok.",
    "Murid mampu mengklasifikasikan karya seni rupa berdasarkan gaya dan jenisnya melalui analisis contoh karya dan penyusunan peta klasifikasi.",
    "Murid mampu menyimpulkan pemahaman tentang unsur, prinsip, dan gaya seni rupa melalui pembuatan rendisi sederhana atas karya seniman ternama.",
   ],
  },
 },
 "RUP-02": {
  "nama": "Konsep berkarya seni rupa: design thinking",
  "cp_target": "Murid mampu mengeksplorasi alternatif/potensi alat dan bahan yang ada di lingkungan sekitar dan menghubungkan seni dengan kelompok atau bidang keilmuan lain dalam berkarya seni rupa (Fase E 5.3).",
  "suggested_profil": ["Kreativitas", "Kolaborasi", "Penalaran Kritis"],
  "suggested_asesmen_formatif": ["LKPD", "Rubrik Observasi Kinerja Kelompok"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Konsep dan tahapan design thinking": sub(bab_x="Buku X Bab II — Mengenal Design Thinking untuk Menemukan Gagasan dalam Berkarya"),
   "Menemukan gagasan dari isu dan pengalaman": sub(bab_x="Buku X Bab II — Mengenal Design Thinking untuk Menemukan Gagasan dalam Berkarya"),
   "Menyusun gagasan secara kolaboratif": sub(bab_x="Buku X Bab II — Mengenal Design Thinking untuk Menemukan Gagasan dalam Berkarya"),
  },
  "sub_materi": {
   "Konsep dan tahapan design thinking": [
    "Murid mampu menjelaskan konsep design thinking sebagai metode menemukan gagasan berkarya melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengidentifikasi tahapan design thinking (empati, definisi masalah, ideasi, prototipe, dan pengujian) melalui analisis contoh proses berkarya seniman.",
    "Murid mampu membandingkan design thinking dengan cara menemukan gagasan lainnya melalui diskusi kelompok dan presentasi hasil kajian.",
   ],
   "Menemukan gagasan dari isu dan pengalaman": [
    "Murid mampu mengidentifikasi isu, fenomena, dan pengalaman sehari-hari yang dapat menjadi sumber gagasan karya melalui kegiatan pengamatan lingkungan sekitar.",
    "Murid mampu menjelaskan keterkaitan isu yang ditemukan dengan perasaan dan minat pribadi melalui diskusi kelompok dan pencatatan jurnal.",
    "Murid mampu merumuskan masalah dan cerita yang akan diangkat menjadi karya melalui penerapan tahapan empati dan definisi masalah design thinking.",
    "Murid mampu menyusun alternatif gagasan karya dari satu isu yang sama melalui curah pendapat dan pembuatan sketsa awal secara berkelompok.",
   ],
   "Menyusun gagasan secara kolaboratif": [
    "Murid mampu menjelaskan manfaat menyusun gagasan secara kolaboratif dalam proses berkarya melalui diskusi kelompok dan kajian contoh.",
    "Murid mampu menyusun gagasan karya secara kolaboratif berdasarkan hasil temuan masalah, kondisi lingkungan sekitar, pengalaman, atau pengetahuan yang dimiliki melalui musyawarah kelompok.",
    "Murid mampu mempresentasikan gagasan karya kelompok secara runtut dan meyakinkan melalui presentasi di depan kelas dengan kosakata seni rupa yang tepat.",
    "Murid mampu mengevaluasi gagasan karya kelompok lain dan memberikan saran perbaikan melalui diskusi kelas yang santun dan argumentatif.",
   ],
  },
 },
 "RUP-03": {
  "nama": "Jenis-jenis karya dan fungsi karya seni rupa",
  "cp_target": "Murid mampu membuat karya seni rupa berdasarkan pengalaman dan/atau hasil pengamatan terhadap lingkungan sekitar, dengan mempertimbangkan fungsi, menggunakan gaya atau teknik yang dipilih (Fase E 5.4).",
  "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kemandirian"],
  "suggested_asesmen_formatif": ["LKPD", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Karya seni rupa dua dimensi": sub(bab_x="Buku X Bab III — Ragam Medium Seni Rupa"),
   "Teknik lukis, cetak, dan ragam hias": sub(bab_x="Buku X Bab III — Ragam Medium Seni Rupa"),
   "Fungsi karya seni rupa": sub(),
  },
  "sub_materi": {
   "Karya seni rupa dua dimensi": [
    "Murid mampu menjelaskan pengertian dan ciri karya seni rupa dua dimensi melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengidentifikasi ragam karya dua dimensi (lukisan, seni cetak, dan ragam hias) melalui kegiatan pengamatan contoh karya dan diskusi kelompok.",
    "Murid mampu membandingkan karya dua dimensi berdasarkan medium dan teknik pembuatannya melalui analisis contoh karya dan presentasi hasil pengamatan.",
    "Murid mampu mendemonstrasikan teknik dasar karya dua dimensi (lukis, cetak, atau ragam hias) melalui latihan terbimbing dengan bahan yang tersedia di sekitar.",
   ],
   "Teknik lukis, cetak, dan ragam hias": [
    "Murid mampu menjelaskan teknik lukis, cetak tinggi, dan ragam hias serta bahan yang digunakan melalui pengamatan demonstrasi dan diskusi kelompok.",
    "Murid mampu membedakan karakter visual hasil teknik lukis, cetak, dan ragam hias melalui analisis contoh karya dan pengamatan proses.",
    "Murid mampu mendemonstrasikan teknik lukis, cetak, atau ragam hias dalam pembuatan karya dua dimensi melalui latihan praktik secara berkelompok.",
    "Murid mampu mengevaluasi hasil penerapan teknik lukis, cetak, atau ragam hias pada karya sendiri dan teman melalui pengamatan dan diskusi kelas.",
   ],
   "Fungsi karya seni rupa": [
    "Murid mampu menjelaskan fungsi karya seni rupa (murni, terapan, dan media baru) melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengklasifikasikan karya seni rupa berdasarkan fungsinya melalui analisis contoh karya dan penyusunan tabel klasifikasi.",
    "Murid mampu menjelaskan pertimbangan fungsi dalam pembuatan karya seni rupa melalui analisis contoh karya dan diskusi kelompok.",
   ],
  },
 },
 "RUP-04": {
  "nama": "Karakteristik alat, bahan, dan teknik berkarya seni rupa",
  "cp_target": "Murid mampu mengeksplorasi alternatif/potensi alat dan bahan yang ada di lingkungan sekitar dan menghubungkan seni dengan kelompok atau bidang keilmuan lain dalam berkarya seni rupa (Fase E 5.3).",
  "suggested_profil": ["Kreativitas", "Kemandirian", "Kolaborasi"],
  "suggested_asesmen_formatif": ["Rubrik Produk Kreatif (Poster/Video)", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Potensi alat dan bahan di lingkungan sekitar": sub(bab_x="Buku X Bab IV — Eksperimen dengan Ragam Medium: Teknik dan Bahan"),
   "Eksperimen teknik dan bahan dua dimensi": sub(bab_x="Buku X Bab IV — Eksperimen dengan Ragam Medium: Teknik dan Bahan"),
   "Manipulasi dan kombinasi bahan/teknik": sub(bab_x="Buku X Bab IV — Eksperimen dengan Ragam Medium: Teknik dan Bahan"),
  },
  "sub_materi": {
   "Potensi alat dan bahan di lingkungan sekitar": [
    "Murid mampu mengidentifikasi potensi alat dan bahan di lingkungan sekitar untuk berkarya seni rupa melalui kegiatan pengamatan dan pendataan bahan.",
    "Murid mampu menjelaskan karakteristik alat dan bahan yang tersedia di sekitar serta kesesuaiannya dengan gagasan karya melalui analisis contoh dan diskusi kelompok.",
    "Murid mampu membandingkan alat dan bahan alami dan buatan untuk berkarya seni rupa melalui pengamatan dan penyusunan tabel perbandingan.",
    "Murid mampu memilih alat dan bahan yang sesuai dengan gagasan dan ketersediaan di lingkungan sekitar melalui diskusi kelompok dan penyusunan rencana karya.",
   ],
   "Eksperimen teknik dan bahan dua dimensi": [
    "Murid mampu menjelaskan konsep dan metode eksperimen dalam berkarya seni rupa dua dimensi melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu melakukan eksperimen dengan ragam medium teknik dan bahan melalui praktik manipulasi bahan secara sistematis dan terencana.",
    "Murid mampu mendokumentasikan proses dan hasil eksperimen teknik dan bahan melalui pencatatan, foto, dan laporan analisis karya.",
    "Murid mampu menyimpulkan cara yang efektif dalam menyampaikan gagasan melalui teknik dan bahan yang relevan melalui presentasi hasil eksperimen.",
   ],
   "Manipulasi dan kombinasi bahan/teknik": [
    "Murid mampu menjelaskan teknik manipulasi bahan (rekonstruksi, dekonstruksi, dan kombinasi) dalam berkarya seni rupa melalui kajian contoh karya dan diskusi kelompok.",
    "Murid mampu memanipulasi bahan dalam mengembangkan kreativitas penciptaan karya seni rupa dua dimensi berdasarkan isu dari hasil pengamatan lingkungan sekitar melalui latihan praktik secara berkelompok.",
    "Murid mampu mengombinasikan bahan dan teknik yang berbeda dalam satu karya dua dimensi melalui praktik eksperimen dan penyusunan rencana karya.",
    "Murid mampu mengevaluasi hasil manipulasi dan kombinasi bahan/teknik pada karya sendiri dan teman melalui pengamatan dan diskusi kelas.",
   ],
  },
 },
 "RUP-05": {
  "nama": "Apresiasi seni dan umpan balik",
  "cp_target": "Murid mampu merefleksikan penggunaan unsur rupa, prinsip desain, dan fungsi dalam karya diri sendiri dan teman sekelas menggunakan kosakata seni rupa yang sesuai (Fase E 5.2).",
  "suggested_profil": ["Komunikasi", "Penalaran Kritis", "Kolaborasi"],
  "suggested_asesmen_formatif": ["Rubrik Observasi Kinerja Kelompok", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Struktur presentasi karya": sub(bab_x="Buku X Bab V — Bercerita tentang Karya untuk Mendapat Umpan Balik"),
   "Memberi dan menerima umpan balik": sub(bab_x="Buku X Bab V — Bercerita tentang Karya untuk Mendapat Umpan Balik"),
   "Merefleksikan karya diri sendiri dan teman sekelas": sub(bab_x="Buku X Bab V — Bercerita tentang Karya untuk Mendapat Umpan Balik"),
  },
  "sub_materi": {
   "Struktur presentasi karya": [
    "Murid mampu menjelaskan struktur presentasi karya seni rupa yang efektif melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu menyusun naskah presentasi karya dengan kosakata seni rupa yang tepat melalui penulisan dan latihan berkelompok.",
    "Murid mampu menyampaikan penjelasan tentang karya dalam presentasi yang efektif melalui penampilan di depan kelas dengan kosakata seni rupa yang tepat.",
   ],
   "Memberi dan menerima umpan balik": [
    "Murid mampu menjelaskan komponen penting dalam memberi dan menerima umpan balik atas karya seni rupa melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu memberikan umpan balik yang spesifik dan membangun atas karya teman melalui pengamatan karya dan diskusi kelas yang santun.",
    "Murid mampu mempertimbangkan umpan balik yang bermakna untuk pengembangan diri dan orang lain melalui refleksi tertulis dan diskusi kelompok.",
    "Murid mampu menunjukkan sikap terbuka dalam menerima umpan balik atas karyanya melalui presentasi ulang dan revisi karya.",
   ],
   "Merefleksikan karya diri sendiri dan teman sekelas": [
    "Murid mampu merefleksikan penggunaan unsur rupa, prinsip desain, dan fungsi dalam karya diri sendiri melalui penulisan refleksi dengan kosakata seni rupa yang sesuai.",
    "Murid mampu merefleksikan penggunaan unsur rupa, prinsip desain, dan fungsi dalam karya teman sekelas melalui pengamatan karya dan diskusi kelompok.",
    "Murid mampu menyimpulkan kelebihan dan kekurangan karya berdasarkan hasil refleksi melalui presentasi dan penulisan laporan refleksi.",
   ],
  },
 },
 "RUP-06": {
  "nama": "Karya seni rupa yang berdampak",
  "cp_target": "Murid mampu menghasilkan karya seni rupa untuk mengajak orang lain, merespon pengalaman sehari-hari, dan mengekspresikan perasaan atau minat (Fase E 5.5).",
  "suggested_profil": ["Kewargaan", "Kreativitas", "Penalaran Kritis"],
  "suggested_asesmen_formatif": ["Jurnal Refleksi Mandiri", "LKPD"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Karya yang berbicara: pesan dari isu dan pengalaman": sub(bab_x="Buku X Bab VI — Karya yang Berbicara"),
   "Kritik seni dan ulasan karya": sub(bab_x="Buku X Bab VI — Karya yang Berbicara"),
   "Makna karya bagi diri dan lingkungan sekitar": sub(bab_x="Buku X Bab VI — Karya yang Berbicara"),
  },
  "sub_materi": {
   "Karya yang berbicara: pesan dari isu dan pengalaman": [
    "Murid mampu mengidentifikasi pesan pada karya seni yang terinspirasi dari isu, kondisi lingkungan, fenomena, atau pengalaman sehari-hari melalui kegiatan pengamatan dan analisis karya.",
    "Murid mampu mencari referensi karya yang memiliki pesan terkait isu, kondisi lingkungan, fenomena, atau pengalaman tertentu melalui kajian sumber dan diskusi kelompok.",
    "Murid mampu menentukan karya yang bermakna bagi diri maupun lingkungan melalui analisis referensi dan musyawarah kelompok.",
    "Murid mampu membuat karya dua dimensi yang mengomunikasikan pesan dari isu yang dipilih melalui proses design thinking dengan unsur dan prinsip yang sesuai.",
   ],
   "Kritik seni dan ulasan karya": [
    "Murid mampu menjelaskan pengertian dan fungsi kritik seni serta ulasan karya melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengidentifikasi pesan dan tujuan karya seni berdasarkan analisis unsur rupa, prinsip desain, dan fungsinya melalui pengamatan karya dan diskusi kelompok.",
    "Murid mampu menyusun ulasan karya seni rupa secara runtut dan sistematis melalui penulisan tanggapan tertulis dengan kosakata seni rupa yang tepat.",
   ],
   "Makna karya bagi diri dan lingkungan sekitar": [
    "Murid mampu menjelaskan makna karya yang dibuat bagi diri sendiri melalui refleksi tertulis dan diskusi kelompok.",
    "Murid mampu menyimpulkan makna karya yang dibuat bagi lingkungan sekitar melalui analisis dampak karya dan presentasi hasil refleksi.",
    "Murid mampu menunjukkan tanggung jawab dalam berkarya dengan menyadari dampak karya bagi diri sendiri dan orang lain melalui diskusi kelompok dan pembuatan karya yang berdampak positif.",
   ],
  },
 },
 "RUP-07": {
  "nama": "Perancangan desain komunikasi visual",
  "cp_target": "Murid mampu menganalisis bagaimana unsur rupa dan prinsip desain diterapkan dalam karya seni rupa, serta menyusun gagasan artistik untuk kreasi seni rupa yang berkaitan dengan mata pelajaran lain (Fase F 6.1 dan 6.3).",
  "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Kolaborasi"],
  "suggested_asesmen_formatif": ["Rubrik Produk Kreatif (Poster/Video)", "LKPD"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Unsur rupa dan prinsip perancangan desain": sub(bab_xi="Buku XI Bab I — Perancangan Desain Komunikasi Visual"),
   "Design thinking untuk perancangan poster": sub(bab_xi="Buku XI Bab I — Perancangan Desain Komunikasi Visual"),
   "Membuat poster ilustrasi dan laporan karya": sub(bab_xi="Buku XI Bab I — Perancangan Desain Komunikasi Visual"),
  },
  "sub_materi": {
   "Unsur rupa dan prinsip perancangan desain": [
    "Murid mampu menganalisis bagaimana unsur rupa dan prinsip desain diterapkan dalam karya seni rupa melalui pengamatan karya desain dan diskusi kelompok.",
    "Murid mampu membandingkan efektivitas penggunaan unsur dan prinsip desain pada berbagai objek visual melalui analisis contoh karya dan presentasi hasil kajian.",
    "Murid mampu menyimpulkan kelebihan, kekurangan, dan potensi pengembangan dari karya yang dianalisis melalui penulisan laporan analisis secara sistematis.",
   ],
   "Design thinking untuk perancangan poster": [
    "Murid mampu menjelaskan tahapan design thinking dalam perancangan desain komunikasi visual melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengidentifikasi fenomena isu sosial di lingkungan sekitar sebagai dasar perancangan poster melalui kegiatan pengamatan dan diskusi kelompok.",
    "Murid mampu merumuskan gagasan kritis yang orisinal untuk perancangan poster berdasarkan isu sosial yang ditemukan melalui curah pendapat dan pembuatan sketsa.",
    "Murid mampu menghubungkan perancangan desain komunikasi visual dengan bidang keilmuan lain (sains, matematika, teknologi informasi, sosial-budaya) melalui analisis contoh dan diskusi kelompok.",
   ],
   "Membuat poster ilustrasi dan laporan karya": [
    "Murid mampu merancang karya desain poster berbasis permasalahan di masyarakat atau lingkungan sekitar melalui penyusunan konsep dan sketsa secara berkelompok.",
    "Murid mampu membuat poster ilustrasi dengan menerapkan unsur rupa dan prinsip perancangan desain melalui praktik berkarya dengan bahan yang tersedia.",
    "Murid mampu menyusun laporan karya desain komunikasi visual secara sistematis melalui penulisan dan presentasi laporan di depan kelas.",
    "Murid mampu mengevaluasi poster ilustrasi karya sendiri dan teman berdasarkan kesesuaian pesan dan kaidah desain melalui pengamatan dan diskusi kelas.",
   ],
  },
 },
 "RUP-08": {
  "nama": "Seni rupa tradisi dua dimensi",
  "cp_target": "Murid mampu membuat karya seni rupa berdasarkan pengalaman dan/atau hasil pengamatan terhadap lingkungan sekitar, dengan mempertimbangkan fungsi, menggunakan gaya atau teknik yang dikuasai (Fase F 6.4).",
  "suggested_profil": ["Kreativitas", "Kemandirian", "Kolaborasi"],
  "suggested_asesmen_formatif": ["Rubrik Produk Kreatif (Poster/Video)", "Rubrik Observasi Kinerja Kelompok"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Ragam hias dan ornamen geometri serta organis": sub(bab_xi="Buku XI Bab II — Seni Rupa Tradisi Dua Dimensi"),
   "Merancang motif dan desain pola": sub(bab_xi="Buku XI Bab II — Seni Rupa Tradisi Dua Dimensi"),
   "Batik: mencanting dan pewarnaan": sub(bab_xi="Buku XI Bab II — Seni Rupa Tradisi Dua Dimensi"),
  },
  "sub_materi": {
   "Ragam hias dan ornamen geometri serta organis": [
    "Murid mampu menjelaskan ragam hias seni rupa tradisi dua dimensi dan kekhasan tiap daerah melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengidentifikasi ornamen geometri dan ornamen organis pada karya ragam hias tradisi melalui kegiatan pengamatan contoh karya dan diskusi kelompok.",
    "Murid mampu membandingkan ragam hias dari dua daerah yang berbeda berdasarkan motif, makna, dan konteks budayanya melalui analisis contoh karya dan presentasi.",
   ],
   "Merancang motif dan desain pola": [
    "Murid mampu menjelaskan proses kreatif dalam merancang ragam hias melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu merancang motif ornamen yang mencerminkan kebudayaan di lingkungan sekitar melalui pembuatan sketsa dan pengembangan motif secara berkelompok.",
    "Murid mampu membuat desain pola atau prototipe dari motif yang dirancang melalui praktik menggambar pola dengan teknik yang dipilih.",
    "Murid mampu mengevaluasi desain pola yang dibuat berdasarkan kesesuaian motif dengan budaya setempat melalui pengamatan dan diskusi kelas.",
   ],
   "Batik: mencanting dan pewarnaan": [
    "Murid mampu menjelaskan proses pembuatan batik dari desain prototipe hingga pewarnaan melalui pengamatan demonstrasi dan diskusi kelompok.",
    "Murid mampu mendemonstrasikan teknik mencanting pada kain sesuai desain pola yang dibuat melalui latihan praktik secara berkelompok.",
    "Murid mampu menerapkan teknik pewarnaan batik (colet atau gradasi) pada karya batik melalui praktik dengan bahan pewarna yang tersedia.",
    "Murid mampu membuat kreasi ragam hias seni rupa tradisi dua dimensi di lingkungan sekitar untuk mengangkat potensi kebudayaan daerah melalui pembuatan karya batik secara berkelompok.",
   ],
  },
 },
 "RUP-09": {
  "nama": "Seni rupa ekspresi personal",
  "cp_target": "Murid mampu membuat karya seni rupa ekspresi personal, baik dua dimensi maupun tiga dimensi, berdasarkan gagasan dan konsep berkreasi secara mandiri ataupun bekerja sama (Fase F 6.4).",
  "suggested_profil": ["Kreativitas", "Kemandirian", "Penalaran Kritis"],
  "suggested_asesmen_formatif": ["Rubrik Produk Kreatif (Poster/Video)", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Ekspresi personal dua dimensi: menggambar dan nirmana": sub(bab_xi="Buku XI Bab III — Seni Rupa Ekspresi Personal"),
   "Ekspresi personal tiga dimensi: patung": sub(bab_xi="Buku XI Bab III — Seni Rupa Ekspresi Personal"),
   "Mengeksplorasi alat, bahan, dan teknik ekspresi personal": sub(bab_xi="Buku XI Bab III — Seni Rupa Ekspresi Personal"),
  },
  "sub_materi": {
   "Ekspresi personal dua dimensi: menggambar dan nirmana": [
    "Murid mampu menjelaskan konsep ekspresi personal dalam seni rupa dua dimensi melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu menggambar dengan menerapkan unsur rupa dan prinsip desain melalui latihan menggambar dari pengamatan dan imajinasi.",
    "Murid mampu membuat nirmana dua dimensi sebagai latihan dasar komposisi visual melalui praktik penyusunan unsur rupa secara berkelompok.",
    "Murid mampu mengekspresikan perasaan dan identitas diri melalui karya dua dimensi dengan teknik yang dipilih melalui pembuatan lukisan secara mandiri.",
   ],
   "Ekspresi personal tiga dimensi: patung": [
    "Murid mampu menjelaskan konsep karya seni rupa tiga dimensi dan bahan pembuatnya melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengidentifikasi bahan, alat, dan teknik pembuatan patung melalui kegiatan pengamatan contoh patung dan diskusi kelompok.",
    "Murid mampu membuat patung ekspresi personal dari bahan yang tersedia di lingkungan sekitar melalui praktik membentuk secara mandiri atau berkelompok.",
    "Murid mampu mengevaluasi karya patung ekspresi personal berdasarkan kesesuaian bentuk dengan gagasan melalui pengamatan dan diskusi kelas.",
   ],
   "Mengeksplorasi alat, bahan, dan teknik ekspresi personal": [
    "Murid mampu mengidentifikasi potensi alat dan bahan yang ada di lingkungan sekitar untuk berkarya ekspresi personal melalui kegiatan pengamatan dan pendataan bahan.",
    "Murid mampu mengeksplorasi berbagai alat, bahan, dan teknik yang menunjang pembuatan karya seni rupa dua dan tiga dimensi melalui praktik percobaan secara berkelompok.",
    "Murid mampu menerapkan alat, bahan, dan teknik yang dipilih dalam pembuatan karya ekspresi personal melalui praktik berkarya secara mandiri.",
    "Murid mampu merefleksikan proses eksplorasi alat, bahan, dan teknik dalam berkarya ekspresi personal melalui penulisan jurnal proses kreatif.",
   ],
  },
 },
 "RUP-10": {
  "nama": "Publikasi dan apresiasi seni rupa",
  "cp_target": "Murid mampu merefleksikan penggunaan unsur rupa, prinsip desain, dan fungsi dalam karya diri sendiri dan teman sekelas menggunakan kosakata seni rupa yang sesuai (Fase F 6.2).",
  "suggested_profil": ["Kolaborasi", "Komunikasi", "Kemandirian"],
  "suggested_asesmen_formatif": ["Rubrik Observasi Kinerja Kelompok", "Rubrik Produk Kreatif (Poster/Video)"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Manajemen pameran seni rupa": sub(bab_xi="Buku XI Bab IV — Publikasi dan Apresiasi Seni Rupa"),
   "Penataan karya dan ruang pameran": sub(bab_xi="Buku XI Bab IV — Publikasi dan Apresiasi Seni Rupa"),
   "Apresiasi dan penilaian karya seni rupa": sub(bab_xi="Buku XI Bab IV — Publikasi dan Apresiasi Seni Rupa"),
  },
  "sub_materi": {
   "Manajemen pameran seni rupa": [
    "Murid mampu menjelaskan manajemen administrasi dalam penyelenggaraan pameran seni rupa melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu menyusun strategi teknis pameran seni rupa hasil berkarya dalam kegiatan pembelajaran selama satu tahun melalui perencanaan kepanitiaan secara berkelompok.",
    "Murid mampu mengorganisasi kegiatan pameran seni rupa sederhana di lingkungan sekolah melalui kerja tim dengan pembagian tugas yang jelas.",
   ],
   "Penataan karya dan ruang pameran": [
    "Murid mampu menjelaskan prinsip penataan karya dan ruang pameran melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu merancang tata letak karya dan sirkulasi pengunjung dalam ruang pameran melalui pembuatan denah dan simulasi penataan.",
    "Murid mampu menata karya dan ruang pameran sesuai rancangan melalui praktik penataan karya secara berkelompok.",
    "Murid mampu memublikasikan pameran seni rupa melalui pembuatan pamflet, katalog, dan media promosi secara berkelompok.",
   ],
   "Apresiasi dan penilaian karya seni rupa": [
    "Murid mampu menjelaskan tahapan apresiasi seni rupa (menyebutkan dan mendeskripsikan fakta, menganalisis fakta, menafsirkan bukti, menilai karya, dan pertimbangan dasar) melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengidentifikasi dan menilai karya seni dalam bentuk ulasan berdasarkan hasil kegiatan pameran melalui pengamatan karya dan diskusi kelompok.",
    "Murid mampu mengapresiasi karya diri sendiri dan teman sekelas menggunakan argumen yang kuat dan kosakata seni rupa yang sesuai melalui diskusi dan penulisan ulasan.",
    "Murid mampu merefleksikan pengalaman pameran dan apresiasi karya untuk pengembangan diri melalui penulisan refleksi dan presentasi kelompok.",
   ],
  },
 },
 "RUP-11": {
  "nama": "Ekspedisi visual",
  "cp_target": "Murid mampu mengeksplorasi penggunaan unsur rupa dan prinsip desain dalam benda-benda di sekitar/karya seni rupa (Fase F 6.1).",
  "suggested_profil": ["Penalaran Kritis", "Kemandirian", "Komunikasi"],
  "suggested_asesmen_formatif": ["LKPD", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Mengamati unsur rupa pada objek di lingkungan sekitar": sub(bab_xii="Buku XII Bab I — Ekspedisi Visual"),
   "Mendokumentasi dan membuat sketsa pengamatan": sub(bab_xii="Buku XII Bab I — Ekspedisi Visual"),
   "Menyajikan dan menanggapi hasil pengamatan visual": sub(bab_xii="Buku XII Bab I — Ekspedisi Visual"),
  },
  "sub_materi": {
   "Mengamati unsur rupa pada objek di lingkungan sekitar": [
    "Murid mampu mengidentifikasi unsur-unsur seni rupa pada objek nyata di lingkungan sekitar melalui pengamatan langsung dan dokumentasi foto.",
    "Murid mampu menjelaskan karakter visual objek yang diamati berdasarkan unsur rupa dan prinsip desain melalui analisis hasil pengamatan dan diskusi kelompok.",
    "Murid mampu membandingkan karakter visual dari beberapa objek yang diamati melalui analisis dokumentasi foto dan presentasi hasil pengamatan.",
   ],
   "Mendokumentasi dan membuat sketsa pengamatan": [
    "Murid mampu mendokumentasikan objek pengamatan melalui foto dan catatan lapangan secara sistematis dan runtut melalui kegiatan ekspedisi visual.",
    "Murid mampu menggambarkan karakter visual dan unsur rupa dari objek yang diamati dalam bentuk sketsa atau gambar ulang melalui praktik menggambar di lapangan.",
    "Murid mampu menyajikan hasil pengamatan secara lisan atau tertulis dengan runtut dan jelas melalui penyusunan laporan ekspedisi visual.",
   ],
   "Menyajikan dan menanggapi hasil pengamatan visual": [
    "Murid mampu menyajikan hasil pengamatan ekspedisi visual di depan kelas melalui presentasi laporan dengan kosakata seni rupa yang tepat.",
    "Murid mampu menanggapi hasil pengamatan teman dalam forum presentasi atau diskusi kelas secara santun dan konstruktif melalui diskusi kelompok.",
    "Murid mampu merefleksikan pengalaman ekspedisi visual dan kaitannya dengan bidang keilmuan lain melalui penulisan refleksi dan diskusi kelas.",
   ],
  },
 },
 "RUP-12": {
  "nama": "Bercerita dengan seni rupa",
  "cp_target": "Murid mampu membuat karya seni rupa berdasarkan pengalaman dan/atau hasil pengamatan terhadap lingkungan sekitar, dengan mempertimbangkan fungsi, menggunakan gaya atau teknik yang dikuasai (Fase F 6.4).",
  "suggested_profil": ["Kreativitas", "Penalaran Kritis", "Kolaborasi"],
  "suggested_asesmen_formatif": ["Rubrik Produk Kreatif (Poster/Video)", "LKPD"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Ilustrasi naratif: buku bergambar dan komik": sub(bab_xii="Buku XII Bab II — Bercerita dengan Seni Rupa"),
   "Teknik dan alat menggambar ilustrasi": sub(bab_xii="Buku XII Bab II — Bercerita dengan Seni Rupa"),
   "Menciptakan buku bergambar, komik, atau reliefboard": sub(bab_xii="Buku XII Bab II — Bercerita dengan Seni Rupa"),
  },
  "sub_materi": {
   "Ilustrasi naratif: buku bergambar dan komik": [
    "Murid mampu menjelaskan pengertian dan ciri ilustrasi naratif dalam buku bergambar dan komik melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu menganalisis perbedaan karya ilustrasi berupa buku bergambar dan komik melalui pengamatan contoh karya dan diskusi kelompok.",
    "Murid mampu mengidentifikasi ciri khas ilustrasi naratif berdasarkan teknik, gaya, dan pesan ceritanya melalui analisis contoh karya dan presentasi hasil kajian.",
   ],
   "Teknik dan alat menggambar ilustrasi": [
    "Murid mampu menjelaskan teknik dan alat yang digunakan untuk menciptakan karya ilustrasi yang orisinal melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu membandingkan teknik menggambar ilustrasi berdasarkan karakter visual yang dihasilkan melalui pengamatan contoh karya dan diskusi kelompok.",
    "Murid mampu menerapkan teknik dan alat menggambar ilustrasi dalam pembuatan sketsa cerita melalui latihan praktik secara berkelompok.",
   ],
   "Menciptakan buku bergambar, komik, atau reliefboard": [
    "Murid mampu merancang kerangka cerita untuk karya ilustrasi berdasarkan gagasan kreatif dan pengalaman pribadi melalui penyusunan rincian kasar cerita secara berkelompok.",
    "Murid mampu menciptakan karya ilustrasi yang orisinal dan inovatif berupa buku bergambar atau komik melalui eksplorasi gagasan kreatif dan penguasaan teknik serta gaya ilustrasi.",
    "Murid mampu mengintegrasikan pengetahuan multidisiplin dalam pembuatan karya ilustrasi melalui kolaborasi dengan mata pelajaran lain dan diskusi kelompok.",
    "Murid mampu mengevaluasi karya ilustrasi yang dibuat berdasarkan kesesuaian cerita, teknik, dan gaya melalui pengamatan dan diskusi kelas.",
   ],
  },
 },
 "RUP-13": {
  "nama": "Seni rupa di ruang publik",
  "cp_target": "Murid mampu memanfaatkan alternatif/potensi alat dan bahan yang ada di lingkungan sekitar dan terampil dalam menggunakannya, serta menghasilkan karya seni rupa untuk merespon isu sosial dalam masyarakat (Fase F 6.3 dan 6.5).",
  "suggested_profil": ["Kewargaan", "Kolaborasi", "Kreativitas"],
  "suggested_asesmen_formatif": ["Rubrik Produk Kreatif (Poster/Video)", "Rubrik Observasi Kinerja Kelompok"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Jenis dan fungsi seni rupa di ruang publik": sub(bab_xii="Buku XII Bab III — Seni Rupa di Ruang Publik"),
   "Potensi alat dan bahan dari lingkungan sekitar": sub(bab_xii="Buku XII Bab III — Seni Rupa di Ruang Publik"),
   "Kolaborasi dan proyek seni rupa ruang publik": sub(bab_xii="Buku XII Bab III — Seni Rupa di Ruang Publik"),
  },
  "sub_materi": {
   "Jenis dan fungsi seni rupa di ruang publik": [
    "Murid mampu menjelaskan definisi, peran, dan fungsi seni rupa di ruang publik melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengidentifikasi dan membedakan jenis-jenis seni rupa di ruang publik (mural, poster, dekorasi ruang publik) melalui kegiatan pengamatan lingkungan sekitar dan diskusi kelompok.",
    "Murid mampu menjelaskan fungsi seni rupa di ruang publik bagi masyarakat melalui analisis contoh karya dan presentasi hasil pengamatan.",
   ],
   "Potensi alat dan bahan dari lingkungan sekitar": [
    "Murid mampu mengidentifikasi potensi alat dan bahan dari lingkungan sekitar untuk karya seni rupa ruang publik melalui kegiatan pengamatan dan pendataan bahan.",
    "Murid mampu menggunakan secara terampil alternatif atau potensi alat dan bahan dari lingkungan sekitar melalui latihan praktik secara berkelompok.",
    "Murid mampu mengolah secara kreatif potensi alat dan bahan yang tersedia melalui praktik eksperimen dan pembuatan karya.",
    "Murid mampu menerapkan gaya atau teknik seni rupa yang sesuai dengan sumber daya yang dimiliki melalui pembuatan karya seni rupa untuk ruang publik.",
   ],
   "Kolaborasi dan proyek seni rupa ruang publik": [
    "Murid mampu menjelaskan pentingnya kolaborasi dengan kelompok atau bidang keilmuan lain dalam berkarya seni rupa melalui kajian contoh proyek dan diskusi kelompok.",
    "Murid mampu merancang proyek seni rupa untuk ruang publik yang mengangkat isu atau tema yang relevan dengan masyarakat melalui penyusunan proposal proyek secara berkelompok.",
    "Murid mampu memecahkan masalah di lingkungan sekitar melalui kolaborasi dengan kelompok atau bidang keilmuan lain menjadi sebuah karya seni rupa melalui pelaksanaan proyek secara berkelompok.",
    "Murid mampu melibatkan komunitas di lingkungan sekitar dalam pembuatan karya seni rupa melalui kegiatan kolaboratif dan presentasi hasil proyek.",
   ],
  },
 },
 "RUP-14": {
  "nama": "Apresiasi dan pameran seni rupa",
  "cp_target": "Murid mampu merefleksikan penggunaan unsur rupa, prinsip desain, dan fungsi dalam karya diri sendiri dan teman sekelas menggunakan kosakata seni rupa yang sesuai, serta mengembangkan karya seni rupa dengan tujuan mengajak orang lain merespon isu sosial dalam masyarakat (Fase F 6.2 dan 6.5).",
  "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kolaborasi"],
  "suggested_asesmen_formatif": ["Rubrik Observasi Kinerja Kelompok", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Kritik seni: Chapman, Feldman, dan Soedarso": sub(bab_xii="Buku XII Bab IV — Apresiasi dan Pameran Seni Rupa"),
   "Merancang dan melaksanakan pameran seni rupa": sub(bab_xii="Buku XII Bab IV — Apresiasi dan Pameran Seni Rupa"),
   "Merefleksikan karya dengan kosakata seni rupa yang tepat": sub(bab_xii="Buku XII Bab IV — Apresiasi dan Pameran Seni Rupa"),
  },
  "sub_materi": {
   "Kritik seni: Chapman, Feldman, dan Soedarso": [
    "Murid mampu menjelaskan metode kritik seni menurut Chapman, Feldman, dan Soedarso melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu membandingkan metode kritik seni Chapman, Feldman, dan Soedarso berdasarkan tahapan dan pendekatannya melalui analisis contoh ulasan dan diskusi kelompok.",
    "Murid mampu menerapkan metode kritik seni yang dipilih dalam menilai karya seni rupa melalui penulisan ulasan karya secara sistematis.",
   ],
   "Merancang dan melaksanakan pameran seni rupa": [
    "Murid mampu menjelaskan konsep, tujuan, dan jenis pameran seni rupa melalui kajian bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengomunikasikan perancangan pameran secara visual dalam menyusun konsep, tata letak, dan strategi penyajian karya agar komunikatif melalui pembuatan denah dan presentasi rancangan.",
    "Murid mampu melaksanakan pameran seni rupa berdasarkan rancangan yang disusun melalui kerja tim dengan pembagian tugas yang jelas.",
    "Murid mampu mengevaluasi pelaksanaan pameran seni rupa berdasarkan tanggapan pengunjung dan pengamatan melalui diskusi dan penulisan laporan evaluasi.",
   ],
   "Merefleksikan karya dengan kosakata seni rupa yang tepat": [
    "Murid mampu mengapresiasi hasil analisis unsur rupa, prinsip desain, dan fungsi dalam karya diri sendiri dan teman sekelas menggunakan kosakata seni rupa yang sesuai melalui pengamatan karya dan diskusi kelompok.",
    "Murid mampu memberi dan menerima umpan balik hasil analisis unsur rupa, prinsip desain, dan fungsi dalam karya diri sendiri dan teman sekelas menggunakan kosakata seni rupa yang sesuai melalui diskusi kelas yang santun.",
    "Murid mampu merefleksikan hasil analisis unsur rupa, prinsip desain, dan fungsi dalam karya diri sendiri dan teman sekelas menggunakan kosakata seni rupa yang sesuai melalui penulisan refleksi.",
    "Murid mampu mengidentifikasi kelebihan dan kekurangan karya sendiri berdasarkan unsur rupa, prinsip desain, dan fungsinya melalui pengamatan karya dan penulisan laporan refleksi.",
   ],
  },
 },
}

if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(base, "tp-cache.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(CACHE, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")
    # --- validasi ---
    n_sub = sum(len(v["sub_materi"]) for v in CACHE.values())
    tps = []
    for mk in sorted(CACHE):
        for sk in sorted(CACHE[mk]["sub_materi"]):
            for tp in CACHE[mk]["sub_materi"][sk]:
                tps.append(tp)
    bad_start = [t for t in tps if not t.startswith("Murid")]
    bad_melalui = [t for t in tps if "melalui" not in t]
    bad_buku = []
    for mk, v in CACHE.items():
        assert set(v["buku"]) == set(v["sub_materi"]), f"buku/sub_materi tidak selaras di {mk}"
        for sk, refs in v["buku"].items():
            real = [r for k, lst in refs.items() for r in lst if "Tidak ada bab khusus" not in r]
            assert len(real) <= 1, f"{mk} | {sk} | bab khusus harus 0 atau 1, ditemukan {real}"
            if len(real) == 0:
                bad_buku.append(f"{mk} | {sk} | tanpa bab khusus (TP dari CP/Panduan)")
    h = hashlib.sha256("\n".join(tps).encode("utf-8")).hexdigest()[:16]
    print(f"materi: {len(CACHE)} | sub-materi: {n_sub} | TP: {len(tps)}")
    print(f"TP tanpa awalan 'Murid': {len(bad_start)} | TP tanpa 'melalui': {len(bad_melalui)}")
    print(f"sub-materi tanpa bab khusus: {len(bad_buku)}")
    for b in bad_buku:
        print("  -", b)
    print(f"TP hash: {h}")
    print("tersimpan:", out)
