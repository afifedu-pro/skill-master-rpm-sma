#!/usr/bin/env python3
"""Bangun references/tp-cache.json untuk skill RPM Bahasa Indonesia SMA (Fase E/F).
Sumber: CP 046 Fase E/F (cp-bahasa-indonesia.md), Pemetaan Materi Esensial Panduan
Bahasa Indonesia Fase A-F dan Fase F Tingkat Lanjut (BSKAP 2025, Revisi 3), dan isi
penuh Buku Siswa X (Edisi Revisi 2023) + XII (Edisi Revisi 2025). Kelas XI TIDAK PUNYA
Buku Siswa (tidak ada di katalog SIBI, dicek ulang 10 Des 2026) — TP XI dari CP/Panduan.
Jalankan: python3 build_tp_cache.py  ->  menulis ../references/tp-cache.json + hash."""
import hashlib, json, os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'references', 'tp-cache.json')
NO_BAB = "Tidak ada bab khusus — lihat §1.6"
NO_BAB_XI = "Tidak ada bab khusus — tidak ada Buku Siswa Kelas XI; TP dari CP/Panduan (lihat §1.6)"

def buku(x=None, xi=None, xii=None):
    return {"X": [x or NO_BAB], "XI": [xi or NO_BAB], "XII": [xii or NO_BAB]}

CACHE = {}

CACHE["BIN-01"] = {
    "nama": "Teks Laporan Hasil Observasi",
    "cp_target": "Murid mengevaluasi gagasan, pandangan, arahan, dan/atau pesan dari teks laporan hasil observasi berbentuk teks aural dan teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat; menulis gagasan, pandangan, arahan, pesan, dan/atau imajinasi dalam teks laporan hasil observasi secara logis, kritis, dan kreatif; serta mempresentasikan hasil observasi secara sistematis, kritis, dan/atau kreatif.",
    "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Komunikasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Laporan Hasil Observasi", "Observasi Presentasi Laporan Hasil Observasi"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Teks Laporan Hasil Observasi", "Rubrik Produk Teks Laporan Hasil Observasi dan Presentasi"],
    "buku": {
        "Kaidah Kebahasaan Teks Laporan Hasil Observasi": buku(x="Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi)"),
        "Makna Kata dan Informasi Faktual dalam Teks Laporan Hasil Observasi": buku(x="Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi)"),
        "Membandingkan Informasi dalam Teks Laporan Hasil Observasi": buku(x="Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi)"),
        "Menulis dan Mempresentasikan Teks Laporan Hasil Observasi": buku(x="Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi)"),
    },
    "sub_materi": {
        "Kaidah Kebahasaan Teks Laporan Hasil Observasi": [
            "Murid menganalisis kaidah kebahasaan teks laporan hasil observasi (kalimat definisi, kalimat deskripsi, dan kata baku) melalui identifikasi ciri bahasa dalam contoh teks.",
            "Murid menerapkan kaidah kebahasaan yang tepat dalam kalimat laporan hasil observasi melalui latihan penyusunan dan penyuntingan kalimat.",
            "Murid mengevaluasi ketepatan penggunaan bahasa dalam teks laporan hasil observasi melalui telaah sejawat dan perbaikan draf.",
        ],
        "Makna Kata dan Informasi Faktual dalam Teks Laporan Hasil Observasi": [
            "Murid mengidentifikasi makna kata dan istilah dalam teks laporan hasil observasi melalui penelusuran kamus dan tesaurus daring.",
            "Murid menentukan informasi faktual dalam teks laporan hasil observasi dan sumber pendukungnya melalui analisis isi teks dan rujukan.",
            "Murid menginterpretasi informasi faktual untuk mengungkapkan gagasan dan perasaan melalui penyajian simpulan secara kreatif.",
        ],
        "Membandingkan Informasi dalam Teks Laporan Hasil Observasi": [
            "Murid membandingkan informasi yang akurat dari dua teks laporan hasil observasi melalui analisis kesamaan dan perbedaan isi, sumber, dan sudut pandang.",
            "Murid menilai keakuratan informasi dalam teks laporan hasil observasi melalui pemeriksaan fakta dengan sumber lain yang terpercaya.",
            "Murid menyimpulkan informasi yang paling akurat dari beberapa teks laporan hasil observasi melalui diskusi kelompok dan penyajian argumen.",
        ],
        "Menulis dan Mempresentasikan Teks Laporan Hasil Observasi": [
            "Murid merancang teks laporan hasil observasi yang objektif berdasarkan data pengamatan lapangan melalui penyusunan kerangka dan pengumpulan data.",
            "Murid menulis teks laporan hasil observasi yang sistematis dan faktual melalui pengembangan kerangka menjadi teks utuh dengan bahasa ilmiah.",
            "Murid menyajikan laporan hasil observasi dalam bentuk buku tempel (scrapbook) melalui pengolahan data dan visual secara kreatif.",
            "Murid mempresentasikan laporan hasil observasi secara sistematis dan kreatif melalui gelar wicara atau media digital.",
        ],
    },
}

CACHE["BIN-02"] = {
    "nama": "Teks Anekdot dan Teks Eksposisi",
    "cp_target": "Murid mengevaluasi gagasan, pandangan, arahan, dan/atau pesan dari teks anekdot dan teks eksposisi berbentuk teks aural dan teks visual dan/atau audiovisual; menulis gagasan, pandangan, dan/atau pesan dalam teks eksposisi hasil penelitian sederhana secara logis, kritis, dan kreatif; serta mempresentasikan kritik sosial secara kreatif melalui monolog, dialog, dan/atau gelar wicara.",
    "suggested_profil": ["Kreativitas", "Komunikasi", "Penalaran Kritis"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Anekdot", "Observasi Penampilan Lawakan Tunggal"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Teks Anekdot dan Eksposisi", "Rubrik Produk Teks Eksposisi dan Komik Potongan"],
    "buku": {
        "Kritik Sosial dan Kaidah Bahasa dalam Teks Anekdot": buku(x="Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi)"),
        "Mengubah Teks Anekdot menjadi Komik dan Menampilkan Lawakan Tunggal": buku(x="Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi)"),
        "Menulis Teks Eksposisi Hasil Penelitian Sederhana": buku(x="Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi)"),
        "Menyimak dan Mengevaluasi Teks Anekdot": buku(x="Buku X Bab II — Mengungkapkan Kritik Lewat Humor (Teks Anekdot dan Teks Eksposisi)"),
    },
    "sub_materi": {
        "Kritik Sosial dan Kaidah Bahasa dalam Teks Anekdot": [
            "Murid menilai akurasi kritik sosial yang disampaikan dalam teks anekdot melalui pembandingan beberapa isi teks dengan fakta di masyarakat.",
            "Murid menganalisis penggunaan kaidah bahasa untuk menyampaikan kritik secara santun melalui identifikasi pilihan kata dan kalimat dalam teks.",
            "Murid merumuskan kritik sosial secara santun dan bertanggung jawab melalui penyusunan pesan kritik berdasarkan isu di lingkungan sekitar.",
        ],
        "Mengubah Teks Anekdot menjadi Komik dan Menampilkan Lawakan Tunggal": [
            "Murid mengubah teks anekdot ke dalam bentuk komik potongan (comic strip) melalui adaptasi alur, dialog, dan visual secara kreatif.",
            "Murid menampilkan lawakan tunggal secara santun melalui latihan intonasi, ekspresi, dan penguasaan panggung.",
            "Murid mengevaluasi efektivitas penyampaian kritik melalui lawakan tunggal dan komik melalui tanggapan audiens dan refleksi.",
        ],
        "Menulis Teks Eksposisi Hasil Penelitian Sederhana": [
            "Murid merancang teks eksposisi hasil penelitian sederhana sebagai bahan kritik sosial melalui pengumpulan data dan penyusunan kerangka.",
            "Murid menulis teks eksposisi berdasarkan data penelitian sederhana melalui pengembangan gagasan secara logis dan sistematis.",
            "Murid mengevaluasi keakuratan fakta dan ketepatan argumen dalam teks eksposisi melalui telaah sejawat dan penyuntingan.",
            "Murid memublikasikan teks eksposisi hasil penelitian melalui media cetak, elektronik, dan/atau digital.",
        ],
        "Menyimak dan Mengevaluasi Teks Anekdot": [
            "Murid mengevaluasi pesan dari teks monolog lawakan tunggal dan/atau anekdot yang disimak melalui analisis isi dan nilai yang terkandung.",
            "Murid menentukan struktur teks monolog lawakan tunggal dan/atau anekdot melalui identifikasi bagian pembuka, isi, dan penutup.",
            "Murid membandingkan pesan dari beberapa teks anekdot melalui analisis kesamaan dan perbedaan kritik sosial yang disampaikan.",
        ],
    },
}

CACHE["BIN-03"] = {
    "nama": "Hikayat dan Cerpen",
    "cp_target": "Murid mengevaluasi unsur intrinsik dan ekstrinsik teks sastra (hikayat dan cerpen) berbentuk teks aural dan teks visual dan/atau audiovisual; menulis gagasan, pandangan, dan/atau imajinasi dalam bentuk cerpen secara logis, kritis, dan kreatif; serta mempresentasikan cerita pendek secara kreatif.",
    "suggested_profil": ["Kreativitas", "Penalaran Kritis", "Komunikasi", "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Hikayat dan Cerpen", "Observasi Diskusi Nilai Cerita"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Hikayat dan Cerpen", "Rubrik Produk Cerpen dan Presentasi"],
    "buku": {
        "Karakterisasi, Plot, dan Nilai dalam Hikayat dan Cerpen": buku(x="Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen)"),
        "Mempresentasikan Cerpen dengan Media yang Tepat": buku(x="Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen)"),
        "Mengidentifikasi Ide dan Makna Kata dalam Teks Hikayat": buku(x="Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen)"),
        "Menulis Cerpen Berdasarkan Nilai dalam Hikayat": buku(x="Buku X Bab III — Menyusuri Nilai dalam Cerita Lintas Zaman (Hikayat dan Cerpen)"),
    },
    "sub_materi": {
        "Karakterisasi, Plot, dan Nilai dalam Hikayat dan Cerpen": [
            "Murid menganalisis karakterisasi tokoh dalam hikayat dan cerpen melalui identifikasi watak, cara penggambaran, dan peran tokoh.",
            "Murid menganalisis plot dan alur dalam hikayat dan cerpen melalui pemetaan tahapan peristiwa.",
            "Murid membandingkan nilai-nilai dalam hikayat dan cerpen melalui analisis nilai moral, sosial, dan budaya yang terkandung.",
            "Murid mengevaluasi relevansi nilai hikayat dengan kehidupan masa kini melalui diskusi dan penyusunan argumen.",
        ],
        "Mempresentasikan Cerpen dengan Media yang Tepat": [
            "Murid membuat media presentasi berupa video gerak henti (stop motion) untuk cerpen melalui perancangan storyboard dan pengambilan gambar.",
            "Murid mempresentasikan cerita pendek dengan media yang tepat melalui pembacaan ekspresif dan pemanfaatan media visual.",
            "Murid mengevaluasi efektivitas presentasi cerpen melalui tanggapan audiens dan refleksi diri.",
        ],
        "Mengidentifikasi Ide dan Makna Kata dalam Teks Hikayat": [
            "Murid mengidentifikasi ide pokok dan ide penjelas dalam teks hikayat melalui analisis isi dan makna kata arkais.",
            "Murid menentukan makna kata dan ungkapan dalam teks hikayat melalui penelusuran kamus dan konteks kalimat.",
            "Murid menyimpulkan pesan dan nilai dalam teks hikayat melalui diskusi dan penyajian gagasan.",
        ],
        "Menulis Cerpen Berdasarkan Nilai dalam Hikayat": [
            "Murid merancang kerangka cerpen berdasarkan nilai dalam hikayat melalui penentuan tema, tokoh, latar, dan alur.",
            "Murid menulis cerpen berdasarkan nilai dalam hikayat melalui pengembangan kerangka menjadi cerita yang utuh dan menarik.",
            "Murid menyunting cerpen hasil karya sendiri dan teman melalui telaah unsur intrinsik dan kebahasaan.",
            "Murid memublikasikan cerpen melalui media cetak, elektronik, dan/atau digital.",
        ],
    },
}

CACHE["BIN-04"] = {
    "nama": "Teks Negosiasi",
    "cp_target": "Murid mengevaluasi gagasan, pandangan, arahan, dan/atau pesan dari teks negosiasi berbentuk teks aural dan teks visual dan/atau audiovisual; menulis gagasan, pandangan, dan/atau pesan dalam teks negosiasi secara logis, kritis, dan kreatif; serta mempresentasikan teks negosiasi secara sistematis, kritis, dan/atau kreatif.",
    "suggested_profil": ["Komunikasi", "Kolaborasi", "Penalaran Kritis"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Negosiasi", "Observasi Simulasi Negosiasi"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Teks Negosiasi", "Rubrik Produk Teks Negosiasi dan Presentasi"],
    "buku": {
        "Menilai Informasi dan Membandingkan Isi Teks Negosiasi": buku(x="Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi)"),
        "Menulis dan Mempresentasikan Teks Negosiasi": buku(x="Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi)"),
        "Menyimak Kritis Teks Negosiasi": buku(x="Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi)"),
        "Unsur Kebahasaan Teks Negosiasi": buku(x="Buku X Bab IV — Belajar Menjadi Negosiator Ulung (Teks Negosiasi)"),
    },
    "sub_materi": {
        "Menilai Informasi dan Membandingkan Isi Teks Negosiasi": [
            "Murid menilai informasi dalam teks negosiasi melalui pemeriksaan keakuratan dan kelengkapan isi.",
            "Murid membandingkan isi dua teks negosiasi melalui analisis kesamaan dan perbedaan strategi serta hasil yang dicapai.",
            "Murid menemukan informasi pada sumber pendukung teks negosiasi melalui penelusuran referensi yang relevan.",
        ],
        "Menulis dan Mempresentasikan Teks Negosiasi": [
            "Murid merancang teks negosiasi berbentuk naratif melalui penentuan masalah, pihak, dan strategi penyelesaian.",
            "Murid menulis teks negosiasi berbentuk naratif melalui pengembangan dialog yang logis dan persuasif.",
            "Murid mempresentasikan teks negosiasi secara santun dan meyakinkan melalui simulasi dan permainan peran.",
            "Murid mengevaluasi efektivitas negosiasi yang dipresentasikan melalui tanggapan audiens dan refleksi.",
        ],
        "Menyimak Kritis Teks Negosiasi": [
            "Murid mengevaluasi gagasan dan pesan dalam teks negosiasi yang disimak melalui analisis isi dan strategi negosiasi yang digunakan.",
            "Murid mengidentifikasi pihak-pihak dan kepentingan dalam teks negosiasi melalui pemetaan posisi dan tawaran tiap pihak.",
            "Murid menyimpulkan hasil negosiasi dari teks yang disimak melalui diskusi dan penyajian argumen.",
        ],
        "Unsur Kebahasaan Teks Negosiasi": [
            "Murid menganalisis unsur kebahasaan teks negosiasi (kalimat persuasif, ungkapan kesepakatan, dan kata modalitas) melalui identifikasi dalam contoh teks.",
            "Murid menerapkan unsur kebahasaan yang tepat dalam kalimat negosiasi melalui latihan penyusunan dialog.",
            "Murid mengevaluasi kesantunan bahasa dalam teks negosiasi melalui telaah sejawat dan perbaikan draf.",
        ],
    },
}

CACHE["BIN-05"] = {
    "nama": "Teks Biografi",
    "cp_target": "Murid mengevaluasi gagasan, pandangan, arahan, dan/atau pesan dari teks biografi dan teks rekon berbentuk teks aural dan teks visual dan/atau audiovisual; menulis gagasan, pandangan, dan/atau imajinasi dalam teks biografi secara logis, kritis, dan kreatif; serta mempresentasikan teks biografi secara sistematis, kritis, dan/atau kreatif.",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Biografi", "Observasi Presentasi Biografi"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Teks Biografi dan Rekon", "Rubrik Produk Teks Biografi dan Presentasi"],
    "buku": {
        "Menafsirkan Ide Pokok dan Ide Penjelas dalam Teks Biografi": buku(x="Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi)"),
        "Menginterpretasi Isi Teks Rekon dan Biografi": buku(x="Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi)"),
        "Menulis dan Mempresentasikan Teks Biografi": buku(x="Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi)"),
        "Tanda Baca, Kata Serapan, dan Unsur Kebahasaan Teks Biografi": buku(x="Buku X Bab V — Memetik Keteladanan dari Biografi Tokoh Inspiratif (Teks Biografi)"),
    },
    "sub_materi": {
        "Menafsirkan Ide Pokok dan Ide Penjelas dalam Teks Biografi": [
            "Murid menafsirkan ide pokok dan ide penjelas dari teks biografi melalui analisis struktur dan isi teks.",
            "Murid mengidentifikasi keteladanan tokoh dalam teks biografi melalui pemetaan peristiwa penting dalam kehidupan tokoh.",
            "Murid menyimpulkan pesan dan nilai keteladanan dari teks biografi melalui diskusi dan penyajian gagasan.",
        ],
        "Menginterpretasi Isi Teks Rekon dan Biografi": [
            "Murid menginterpretasi isi teks rekon dan/atau biografi untuk menemukan gagasan, pikiran, dan pesan melalui analisis peristiwa dan urutan waktu.",
            "Murid membandingkan isi teks rekon dan teks biografi melalui analisis kesamaan dan perbedaan penyajian peristiwa.",
            "Murid mengevaluasi keakuratan informasi dalam teks rekon dan biografi melalui pemeriksaan dengan sumber lain.",
        ],
        "Menulis dan Mempresentasikan Teks Biografi": [
            "Murid merancang teks biografi tokoh inspiratif melalui pengumpulan data dan penyusunan kerangka.",
            "Murid menulis teks biografi secara logis dan kreatif melalui pengembangan kerangka menjadi teks utuh.",
            "Murid mempresentasikan teks biografi secara menarik melalui pembacaan ekspresif dan media visual.",
            "Murid mengevaluasi keteladanan tokoh yang dipresentasikan melalui tanggapan audiens dan refleksi.",
        ],
        "Tanda Baca, Kata Serapan, dan Unsur Kebahasaan Teks Biografi": [
            "Murid menelaah penggunaan tanda baca dan kata serapan dalam teks biografi melalui identifikasi dan perbaikan contoh teks.",
            "Murid menganalisis unsur kebahasaan teks biografi (kata ganti orang ketiga, kata kerja tindakan, dan keterangan waktu) melalui identifikasi dalam contoh teks.",
            "Murid menerapkan kaidah kebahasaan yang tepat dalam penulisan teks biografi melalui latihan penyuntingan.",
        ],
    },
}

CACHE["BIN-06"] = {
    "nama": "Puisi, Teks Diskusi, dan Resensi",
    "cp_target": "Murid mengevaluasi unsur intrinsik dan ekstrinsik teks sastra (puisi) dan teks diskusi berbentuk teks aural dan teks visual dan/atau audiovisual; menulis gagasan, pandangan, dan/atau imajinasi dalam bentuk puisi dan resensi secara logis, kritis, dan kreatif; serta menyajikan puisi secara kreatif dan menarik.",
    "suggested_profil": ["Kreativitas", "Penalaran Kritis", "Komunikasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Puisi dan Teks Diskusi", "Observasi Pembacaan Puisi"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Puisi, Diskusi, dan Resensi", "Rubrik Produk Resensi dan Musikalisasi Puisi"],
    "buku": {
        "Menulis Resensi dan Menyajikan Puisi": buku(x="Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi)"),
        "Mengidentifikasi Diksi dalam Teks Puisi": buku(x="Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi)"),
        "Pendapat Pro/Kontra dalam Teks Diskusi dan Efektivitas Puisi": buku(x="Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi)"),
        "Tema dan Suasana dalam Teks Puisi": buku(x="Buku X Bab VI — Berkarya dan Berekspresi Melalui Puisi (Puisi, Teks Diskusi, dan Resensi)"),
    },
    "sub_materi": {
        "Menulis Resensi dan Menyajikan Puisi": [
            "Murid menulis resensi buku antologi puisi secara logis dan kritis melalui analisis keunggulan dan kelemahan buku.",
            "Murid menyajikan musikalisasi puisi secara kreatif melalui perpaduan pembacaan puisi dan musik.",
            "Murid menyajikan pembacaan puisi dengan ekspresif dan kreatif melalui latihan vokal, intonasi, dan ekspresi.",
            "Murid mengevaluasi resensi dan pembacaan puisi melalui tanggapan audiens dan refleksi.",
        ],
        "Mengidentifikasi Diksi dalam Teks Puisi": [
            "Murid mengidentifikasi diksi dalam teks puisi yang dibacakan melalui analisis pilihan kata dan efek yang ditimbulkan.",
            "Murid menginterpretasi makna kata dan larik dalam puisi melalui analisis konteks dan majas.",
            "Murid mengevaluasi ketepatan diksi dalam puisi melalui pembandingan beberapa puisi bertema sama.",
        ],
        "Pendapat Pro/Kontra dalam Teks Diskusi dan Efektivitas Puisi": [
            "Murid menginterpretasi pendapat pro dan kontra dalam teks diskusi melalui identifikasi argumen tiap pihak.",
            "Murid menilai efektivitas diksi, rima, dan tipografi dalam teks puisi melalui analisis unsur pembangun puisi.",
            "Murid menyusun pendapat pro dan kontra terhadap suatu isu melalui diskusi dan penyajian argumen.",
        ],
        "Tema dan Suasana dalam Teks Puisi": [
            "Murid menilai tema dan suasana dalam teks puisi melalui analisis citraan dan perasaan penyair.",
            "Murid membandingkan tema dan suasana dari beberapa puisi melalui analisis kesamaan dan perbedaan.",
            "Murid mengungkapkan tanggapan terhadap tema dan suasana puisi melalui presentasi kreatif.",
        ],
    },
}

CACHE["BIN-07"] = {
    "nama": "Teks Berita",
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari teks berita berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan dari teks berita; serta menulis gagasan, pandangan, imajinasi, dan/atau pengetahuan metakognisi dalam teks berita secara logis, kritis, dan kreatif dan memublikasikannya di media cetak, elektronik, dan/atau digital.",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kewargaan", "Kreativitas"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Berita", "Observasi Diskusi Kredibilitas Berita"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Teks Berita dan Hoaks", "Rubrik Produk Teks Berita dan Publikasi Media Sosial"],
    "buku": {
        "Mengevaluasi Isi dan Pesan Teks Berita Media Sosial": buku(xi=NO_BAB_XI),
        "Memublikasikan Teks Berita di Media Sosial": buku(xi=NO_BAB_XI),
        "Menulis Teks Berita": buku(xi=NO_BAB_XI),
        "Struktur dan Ciri Kebahasaan Teks Berita": buku(xi=NO_BAB_XI),
    },
    "sub_materi": {
        "Mengevaluasi Isi dan Pesan Teks Berita Media Sosial": [
            "Murid mengevaluasi isi teks berita media sosial melalui analisis unsur 5W+1H dan kelengkapan informasi.",
            "Murid membedakan fakta dan opini dalam teks berita melalui identifikasi kalimat faktual dan kalimat opini.",
            "Murid menilai kredibilitas sumber berita melalui pemeriksaan asal sumber dan pembandingan dengan berita lain.",
            "Murid menyimpulkan pesan tersurat dan tersirat dalam teks berita melalui diskusi dan penyajian argumen berdasarkan kaidah logika berpikir.",
        ],
        "Memublikasikan Teks Berita di Media Sosial": [
            "Murid memublikasikan teks berita dalam bentuk unggahan media sosial, buletin, blog, atau media digital lainnya melalui penyiapan naskah dan visual pendukung.",
            "Murid menyajikan berita dalam bentuk video singkat atau infografis melalui pengolahan informasi secara kreatif.",
            "Murid mengevaluasi dampak berita yang dipublikasikan bagi audiens melalui tanggapan dan refleksi.",
        ],
        "Menulis Teks Berita": [
            "Murid merancang teks berita berdasarkan peristiwa nyata di lingkungan sekitar melalui pengamatan dan pencatatan fakta.",
            "Murid menulis teks berita secara faktual, logis, dan sistematis melalui pengembangan kerangka menjadi teks utuh.",
            "Murid menyunting teks berita untuk memastikan kelengkapan informasi, keakuratan fakta, dan kesesuaian bahasa melalui telaah sejawat.",
            "Murid merefleksi gagasan dan pandangan dalam teks berita melalui penulisan takarir yang menumbuhkan empati.",
        ],
        "Struktur dan Ciri Kebahasaan Teks Berita": [
            "Murid menganalisis struktur teks berita (judul, teras berita, dan tubuh berita) melalui identifikasi bagian-bagian contoh berita.",
            "Murid menganalisis ciri kebahasaan teks berita (kalimat langsung, bahasa lugas, dan kata kerja) melalui identifikasi dalam contoh teks.",
            "Murid mengevaluasi ketepatan struktur dan bahasa dalam teks berita melalui telaah sejawat dan perbaikan.",
        ],
    },
}

CACHE["BIN-08"] = {
    "nama": "Puisi",
    "cp_target": "Murid mengapresiasi teks sastra (puisi) berbentuk teks aural dan teks visual dan/atau audiovisual; merefleksi gagasan dan pandangan berdasarkan kaidah logika berpikir; serta menulis gagasan, pandangan, imajinasi, dan/atau pengetahuan metakognisi dalam bentuk puisi secara logis, kritis, dan kreatif dan menyajikan karya sastra secara kreatif dan menarik.",
    "suggested_profil": ["Kreativitas", "Penalaran Kritis", "Komunikasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Puisi", "Observasi Diskusi Apresiasi Puisi"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Apresiasi Puisi", "Rubrik Produk Puisi Reflektif dan Publikasi"],
    "buku": {
        "Menganalisis Struktur dan Gaya Bahasa Puisi": buku(xi=NO_BAB_XI),
        "Menginterpretasi Makna dan Pesan Puisi": buku(xi=NO_BAB_XI),
        "Menulis dan Memublikasikan Puisi Reflektif": buku(xi=NO_BAB_XI),
    },
    "sub_materi": {
        "Menganalisis Struktur dan Gaya Bahasa Puisi": [
            "Murid menganalisis struktur puisi (tema, larik, bait, rima, dan tipografi) melalui identifikasi unsur pembangun dalam contoh puisi.",
            "Murid menganalisis gaya bahasa (majas) dalam puisi melalui identifikasi metafora, simile, personifikasi, dan majas lainnya.",
            "Murid membandingkan gaya bahasa dari beberapa puisi melalui analisis kesamaan dan perbedaan efek yang ditimbulkan.",
        ],
        "Menginterpretasi Makna dan Pesan Puisi": [
            "Murid menginterpretasi makna tersurat dan tersirat dalam puisi melalui analisis diksi, citraan, dan konteks.",
            "Murid merefleksi gagasan dan pandangan penyair berdasarkan kaidah logika berpikir melalui diskusi dan penyajian argumen.",
            "Murid mengungkapkan tanggapan terhadap puisi secara kreatif melalui presentasi atau tulisan reflektif.",
        ],
        "Menulis dan Memublikasikan Puisi Reflektif": [
            "Murid merancang puisi reflektif berdasarkan pengalaman pribadi atau isu sosial melalui penentuan tema dan diksi.",
            "Murid menulis puisi secara kreatif dengan memadukan gagasan, imajinasi, dan pengetahuan metakognisi melalui pengembangan larik dan bait.",
            "Murid menyunting puisi dengan memperhatikan diksi, bunyi, dan kesesuaian gaya bahasa melalui telaah sejawat.",
            "Murid memublikasikan puisi melalui media cetak, elektronik, dan/atau digital.",
        ],
    },
}

CACHE["BIN-09"] = {
    "nama": "Teks Argumentasi, Opini, dan Ulasan Kritis",
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari berbagai tipe teks berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan; mempertahankan hasil penelitian dengan argumentasi; serta menulis gagasan, pandangan, imajinasi, dan/atau pengetahuan metakognisi dalam teks argumentasi secara logis, kritis, dan kreatif.",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kewargaan"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Argumentasi", "Observasi Debat dan Diskusi Argumentatif"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Teks Argumentasi dan Opini", "Rubrik Produk Teks Argumentasi dan Ulasan Kritis"],
    "buku": {
        "Mengevaluasi Gagasan dalam Teks Argumentasi": buku(xi=NO_BAB_XI),
        "Menulis Teks Argumentasi dan Opini": buku(xi=NO_BAB_XI),
        "Menulis Ulasan Kritis": buku(xi=NO_BAB_XI),
        "Struktur dan Ciri Kebahasaan Teks Argumentasi": buku(xi=NO_BAB_XI),
    },
    "sub_materi": {
        "Mengevaluasi Gagasan dalam Teks Argumentasi": [
            "Murid mengevaluasi gagasan, perasaan, pandangan, arahan, dan/atau pesan dalam teks argumentasi melalui analisis klaim, data, dan penalaran.",
            "Murid menilai kekuatan argumen dalam teks melalui pemeriksaan bukti dan keabsahan logika.",
            "Murid membandingkan argumen dari beberapa teks melalui analisis kesamaan dan perbedaan sudut pandang.",
        ],
        "Menulis Teks Argumentasi dan Opini": [
            "Murid merancang teks argumentasi atau opini berdasarkan isu aktual melalui pengumpulan data dan penyusunan kerangka.",
            "Murid menulis teks argumentasi atau opini secara logis, sistematis, kritis, dan kreatif melalui pengembangan argumen dengan bukti.",
            "Murid mempertahankan hasil penelitian dengan argumentasi melalui presentasi dan tanya jawab.",
            "Murid menyunting teks argumentasi melalui telaah logika, bukti, dan bahasa.",
        ],
        "Menulis Ulasan Kritis": [
            "Murid mengevaluasi informasi dari berbagai tipe teks untuk menemukan makna tersurat dan tersirat melalui analisis isi dan konteks.",
            "Murid menulis ulasan kritis terhadap teks atau karya melalui penyusunan penilaian berdasarkan kriteria yang jelas.",
            "Murid memublikasikan ulasan kritis melalui media cetak, elektronik, dan/atau digital.",
        ],
        "Struktur dan Ciri Kebahasaan Teks Argumentasi": [
            "Murid menganalisis struktur teks argumentasi (pendahuluan, tubuh argumen, dan simpulan) melalui identifikasi bagian-bagian contoh teks.",
            "Murid menganalisis ciri kebahasaan teks argumentasi (kata hubung argumentatif, kalimat persuasif, dan modalitas) melalui identifikasi dalam contoh teks.",
            "Murid mengevaluasi ketepatan struktur dan bahasa dalam teks argumentasi melalui telaah sejawat.",
        ],
    },
}

CACHE["BIN-10"] = {
    "nama": "Teks Naratif",
    "cp_target": "Murid mengevaluasi gagasan, perasaan, pandangan, arahan, dan/atau pesan dari teks naratif berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan; serta menulis gagasan, pandangan, dan/atau imajinasi dalam teks naratif secara logis, kritis, dan kreatif.",
    "suggested_profil": ["Kreativitas", "Penalaran Kritis", "Komunikasi"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Naratif", "Observasi Diskusi Cerita"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Teks Naratif", "Rubrik Produk Teks Naratif Reflektif dan Presentasi"],
    "buku": {
        "Mengevaluasi Gagasan dalam Teks Naratif": buku(xi=NO_BAB_XI),
        "Menulis dan Mempresentasikan Teks Naratif Reflektif": buku(xi=NO_BAB_XI),
        "Struktur dan Ciri Kebahasaan Teks Naratif": buku(xi=NO_BAB_XI),
    },
    "sub_materi": {
        "Mengevaluasi Gagasan dalam Teks Naratif": [
            "Murid mengevaluasi gagasan, perasaan, pandangan, dan/atau pesan dalam teks naratif melalui analisis unsur intrinsik dan ekstrinsik.",
            "Murid menganalisis karakterisasi, latar, dan alur dalam teks naratif melalui pemetaan unsur cerita.",
            "Murid merefleksi gagasan dan pandangan dari teks naratif berdasarkan kaidah logika berpikir melalui diskusi.",
        ],
        "Menulis dan Mempresentasikan Teks Naratif Reflektif": [
            "Murid merancang teks naratif reflektif berdasarkan pengalaman pribadi melalui penentuan tema, tokoh, dan alur.",
            "Murid menulis teks naratif reflektif secara logis, kritis, dan kreatif melalui pengembangan kerangka menjadi cerita utuh.",
            "Murid mempresentasikan teks naratif melalui pembacaan ekspresif atau gelar wicara.",
            "Murid mengevaluasi teks naratif yang dipresentasikan melalui tanggapan audiens dan refleksi.",
        ],
        "Struktur dan Ciri Kebahasaan Teks Naratif": [
            "Murid menganalisis struktur teks naratif (orientasi, komplikasi, dan resolusi) melalui identifikasi tahapan peristiwa.",
            "Murid menganalisis ciri kebahasaan teks naratif (kata kerja tindakan, keterangan waktu dan tempat, serta kalimat langsung) melalui identifikasi dalam contoh teks.",
            "Murid mengevaluasi ketepatan struktur dan bahasa dalam teks naratif melalui telaah sejawat.",
        ],
    },
}

CACHE["BIN-11"] = {
    "nama": "Surat Resmi",
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari surat resmi berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; menulis gagasan, pandangan, dan/atau pesan dalam surat resmi secara logis, kritis, dan kreatif; serta mempresentasikan dan membalas surat resmi melalui media yang tepat.",
    "suggested_profil": ["Komunikasi", "Penalaran Kritis", "Kewargaan"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Surat Resmi", "Observasi Presentasi Telaah Surat"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Surat Resmi", "Rubrik Produk Surat Resmi dan Balasan Elektronik"],
    "buku": {
        "Mengevaluasi Isi Rekaman Surat Resmi yang Disimak": buku(xii="Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi)"),
        "Mengevaluasi Pesan Tersurat dan Tersirat dari Surat Resmi": buku(xii="Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi)"),
        "Menulis, Membalas, dan Memublikasikan Surat Resmi": buku(xii="Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi)"),
        "Struktur dan Penggunaan Bahasa pada Surat Resmi": buku(xii="Buku XII Bab 1 — Mengomunikasikan Informasi Penting tentang Pendidikan dan/atau Pekerjaan (Surat Resmi)"),
    },
    "sub_materi": {
        "Mengevaluasi Isi Rekaman Surat Resmi yang Disimak": [
            "Murid mengevaluasi isi rekaman surat resmi yang disimak melalui analisis isi, tujuan, dan pihak yang dituju.",
            "Murid mengidentifikasi informasi penting dalam surat resmi yang disimak melalui pencatatan pokok-pokok isi.",
            "Murid menyimpulkan pesan dalam surat resmi melalui diskusi dan penyajian argumen.",
        ],
        "Mengevaluasi Pesan Tersurat dan Tersirat dari Surat Resmi": [
            "Murid mengevaluasi pesan tersurat dan tersirat dari dua surat resmi yang berbeda melalui pembandingan isi dan gaya bahasa.",
            "Murid merefleksi gagasan berdasarkan isi surat resmi melalui penyusunan tanggapan yang logis.",
            "Murid membandingkan isi surat resmi dengan surat edaran melalui analisis kesamaan dan perbedaan fungsi.",
        ],
        "Menulis, Membalas, dan Memublikasikan Surat Resmi": [
            "Murid menulis surat resmi dengan memperhatikan penggunaan kata baku dan kalimat efektif melalui penyusunan draf berdasarkan kerangka.",
            "Murid membalas pesan surat resmi yang diterima menggunakan layanan pos elektronik melalui penyusunan balasan yang santun dan tepat.",
            "Murid memublikasikan poster pengumuman berdasarkan surat edaran yang diperoleh melalui pengolahan isi surat menjadi media visual.",
            "Murid mengevaluasi surat resmi hasil karya sendiri dan teman melalui telaah sejawat dan perbaikan.",
        ],
        "Struktur dan Penggunaan Bahasa pada Surat Resmi": [
            "Murid menganalisis struktur surat resmi (kop, nomor, lampiran, perihal, salam, isi, dan penutup) melalui identifikasi bagian-bagian contoh surat.",
            "Murid menganalisis penggunaan bahasa pada surat resmi (kata baku, kalimat efektif, dan ejaan) melalui identifikasi dalam contoh surat.",
            "Murid mempresentasikan kesalahan kaidah penulisan contoh surat resmi melalui telaah dan perbaikan.",
        ],
    },
}

CACHE["BIN-12"] = {
    "nama": "Teks Prosedur Kompleks",
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari teks prosedur kompleks berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan; serta menulis gagasan, pandangan, dan/atau pesan dalam teks prosedur kompleks secara logis, kritis, dan kreatif.",
    "suggested_profil": ["Penalaran Kritis", "Kreativitas", "Komunikasi", "Kemandirian"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Prosedur Kompleks", "Observasi Praktik Mengikuti Prosedur"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Teks Prosedur Kompleks", "Rubrik Produk Video Tutorial dan Demonstrasi"],
    "buku": {
        "Mendemonstrasikan dan Memproduksi Video Tutorial": buku(xii="Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks)"),
        "Memahami dan Melakukan Instruksi pada Teks Prosedur Kompleks": buku(xii="Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks)"),
        "Mengungkapkan Kembali Informasi dari Teks Prosedur Kompleks": buku(xii="Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks)"),
        "Merefleksi Gagasan dan Pandangan dari Teks Prosedur": buku(xii="Buku XII Bab 2 — Meningkatkan Produktivitas Melalui Gaya Hidup Sehat, Aktif, dan Seimbang (Teks Prosedur Kompleks)"),
    },
    "sub_materi": {
        "Mendemonstrasikan dan Memproduksi Video Tutorial": [
            "Murid mendemonstrasikan cara melakukan atau membuat sesuatu secara runtut melalui peragaan langkah sesuai prosedur.",
            "Murid memproduksi video tutorial cara melakukan atau membuat sesuatu sesuai prosedur melalui perencanaan, pengambilan gambar, dan penyuntingan.",
            "Murid mengevaluasi video tutorial yang dihasilkan melalui tanggapan audiens dan refleksi.",
        ],
        "Memahami dan Melakukan Instruksi pada Teks Prosedur Kompleks": [
            "Murid memahami instruksi pada teks prosedur kompleks yang dibaca melalui analisis kata kerja imperatif dan penanda urutan.",
            "Murid melakukan instruksi sesuai teks prosedur kompleks melalui praktik langkah demi langkah secara berkelompok.",
            "Murid mengevaluasi kejelasan instruksi dalam teks prosedur melalui telaah dan perbaikan langkah.",
        ],
        "Mengungkapkan Kembali Informasi dari Teks Prosedur Kompleks": [
            "Murid mengungkapkan kembali informasi secara eksplisit dari teks prosedur kompleks melalui penyajian ulang langkah-langkah secara runtut.",
            "Murid mengidentifikasi dan menanggapi informasi dari teks prosedur kompleks yang disimak melalui analisis isi dan tujuan.",
            "Murid membandingkan dua teks prosedur kompleks yang dibaca melalui analisis kesamaan dan perbedaan langkah serta tujuan.",
        ],
        "Merefleksi Gagasan dan Pandangan dari Teks Prosedur": [
            "Murid merefleksi gagasan dan pandangan dari teks prosedur yang dibaca berdasarkan kaidah logika berpikir melalui diskusi dan penyajian argumen.",
            "Murid menilai efektivitas teks prosedur dalam memandu pembaca melalui analisis kelengkapan dan keruntutan langkah.",
            "Murid menyusun rekomendasi perbaikan teks prosedur melalui telaah sejawat.",
        ],
    },
}

CACHE["BIN-13"] = {
    "nama": "Novel",
    "cp_target": "Murid mengapresiasi teks sastra (novel) berbentuk teks aural dan teks visual dan/atau audiovisual; mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari novel untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; serta menyajikan karya sastra secara kreatif dan menarik dan menulis gagasan, pandangan, dan/atau imajinasi dalam novel secara logis, kritis, dan kreatif.",
    "suggested_profil": ["Kreativitas", "Penalaran Kritis", "Komunikasi", "Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Novel", "Observasi Diskusi Pesan Novel"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Apresiasi Novel", "Rubrik Produk Kerangka Novel dan Publikasi Buku"],
    "buku": {
        "Memahami Cara Pandang Pengarang dalam Novel": buku(xii="Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel)"),
        "Mendiskusikan Pesan dalam Novel": buku(xii="Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel)"),
        "Menulis dan Menyajikan Novel": buku(xii="Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel)"),
        "Perwatakan Tokoh dan Pengembangan Alur dalam Novel": buku(xii="Buku XII Bab 3 — Menciptakan Lingkungan Sekolah Aman dan Nyaman (Novel)"),
    },
    "sub_materi": {
        "Memahami Cara Pandang Pengarang dalam Novel": [
            "Murid memahami cara pandang pengarang terhadap permasalahan dalam novel yang disimak melalui analisis sudut pandang dan sikap pengarang.",
            "Murid mengidentifikasi permasalahan yang diangkat pengarang dalam novel melalui pemetaan konflik dan isu.",
            "Murid mengevaluasi cara pandang pengarang melalui diskusi dan penyajian argumen berdasarkan kaidah logika berpikir.",
        ],
        "Mendiskusikan Pesan dalam Novel": [
            "Murid mendiskusikan pesan yang terkandung dalam novel melalui analisis nilai dan amanat.",
            "Murid merefleksi gagasan dan pandangan berdasarkan isi novel melalui penyusunan tanggapan yang logis.",
            "Murid menghubungkan pesan novel dengan kehidupan sehari-hari melalui diskusi dan contoh nyata.",
        ],
        "Menulis dan Menyajikan Novel": [
            "Murid menulis gagasan, pandangan, atau imajinasi dalam novel melalui penyusunan kerangka novel (tema, tokoh, latar, dan alur).",
            "Murid menyajikan novel secara kreatif dan menarik dengan memperhatikan penggunaan tanda baca melalui penulisan bab awal novel.",
            "Murid memublikasikan hasil penulisan novel ke dalam bentuk buku melalui penyuntingan dan penataan naskah.",
            "Murid mengevaluasi novel hasil karya sendiri dan teman melalui telaah sejawat dan perbaikan.",
        ],
        "Perwatakan Tokoh dan Pengembangan Alur dalam Novel": [
            "Murid mengungkapkan perwatakan tokoh dalam novel melalui analisis dialog, tindakan, dan penggambaran pengarang.",
            "Murid memberikan penilaian terhadap pengembangan alur pada novel yang dibaca melalui analisis tahapan peristiwa.",
            "Murid membandingkan perwatakan tokoh dari dua novel melalui analisis kesamaan dan perbedaan.",
        ],
    },
}

CACHE["BIN-14"] = {
    "nama": "Teks Eksplanasi Kompleks",
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari teks eksplanasi kompleks berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan; serta menulis gagasan, pandangan, dan/atau pengetahuan metakognisi dalam teks eksplanasi kompleks secara logis, kritis, dan kreatif.",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kewargaan"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Eksplanasi Kompleks", "Observasi Presentasi Eksplanasi"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Teks Eksplanasi Kompleks", "Rubrik Produk Teks Eksplanasi dan Presentasi"],
    "buku": {
        "Memahami Informasi Teks Eksplanasi Kompleks secara Implisit": buku(xii="Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks)"),
        "Mempresentasikan dan Menulis Teks Eksplanasi Kompleks": buku(xii="Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks)"),
        "Mengevaluasi Gagasan dalam Teks Eksplanasi Kompleks": buku(xii="Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks)"),
        "Struktur, Gaya Bahasa, dan Akurasi Data Teks Eksplanasi Kompleks": buku(xii="Buku XII Bab 4 — Menerapkan Kecerdasan Artifisial dalam Kehidupan Modern (Teks Eksplanasi Kompleks)"),
    },
    "sub_materi": {
        "Memahami Informasi Teks Eksplanasi Kompleks secara Implisit": [
            "Murid memahami informasi teks eksplanasi kompleks secara implisit melalui analisis pernyataan umum dan deretan penjelas.",
            "Murid mengidentifikasi fenomena yang dijelaskan dalam teks eksplanasi melalui pemetaan sebab dan akibat.",
            "Murid menyimpulkan gagasan utama teks eksplanasi melalui diskusi dan penyajian argumen.",
        ],
        "Mempresentasikan dan Menulis Teks Eksplanasi Kompleks": [
            "Murid mempresentasikan teks eksplanasi kompleks berdasarkan hasil elaborasi gagasan, pandangan, dan perasaan melalui monolog, dialog, dan gelar wicara.",
            "Murid menulis gagasan, pandangan, dan/atau pengetahuan metakognisi dalam teks eksplanasi kompleks dengan memperhatikan struktur dan penggunaan konjungsi melalui pengembangan kerangka menjadi teks utuh.",
            "Murid memublikasikan teks eksplanasi kompleks melalui media cetak, elektronik, dan/atau digital.",
        ],
        "Mengevaluasi Gagasan dalam Teks Eksplanasi Kompleks": [
            "Murid mengevaluasi gagasan, pandangan, atau pesan dalam teks eksplanasi kompleks melalui analisis keakuratan dan kelengkapan penjelasan.",
            "Murid merefleksi gagasan dan pandangan berdasarkan kaidah logika berpikir dari teks eksplanasi kompleks melalui diskusi dan penyajian tanggapan.",
            "Murid membandingkan penjelasan dari dua teks eksplanasi melalui analisis kesamaan dan perbedaan.",
        ],
        "Struktur, Gaya Bahasa, dan Akurasi Data Teks Eksplanasi Kompleks": [
            "Murid menganalisis struktur teks, gaya bahasa, dan tujuan teks eksplanasi kompleks melalui identifikasi bagian-bagian contoh teks.",
            "Murid menganalisis akurasi data teks eksplanasi kompleks yang dibaca melalui pemeriksaan fakta dengan sumber lain.",
            "Murid mengevaluasi ketepatan struktur, bahasa, dan data dalam teks eksplanasi melalui telaah sejawat.",
        ],
    },
}

CACHE["BIN-15"] = {
    "nama": "Teks Esai",
    "cp_target": "Murid mengevaluasi informasi berupa gagasan, perasaan, pandangan, arahan, dan/atau pesan dari teks esai berwujud teks visual dan/atau audiovisual untuk menemukan makna yang tersurat dan tersirat berdasarkan kaidah logika berpikir; merefleksi gagasan dan pandangan; serta menulis gagasan, pandangan, dan/atau imajinasi dalam teks esai secara logis, kritis, dan kreatif.",
    "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kewargaan", "Kreativitas"],
    "suggested_asesmen_formatif": ["Lembar Kerja Analisis Teks Esai", "Observasi Diskusi Kearifan Lokal"],
    "suggested_asesmen_sumatif": ["Tes Tertulis Teks Esai", "Rubrik Produk Teks Esai dan Presentasi"],
    "buku": {
        "Mengidentifikasi Fakta, Opini, dan Asumsi dalam Teks Esai": buku(xii="Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai)"),
        "Mempresentasikan dan Menulis Teks Esai": buku(xii="Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai)"),
        "Merefleksi Gagasan dan Pandangan dari Teks Esai": buku(xii="Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai)"),
        "Menyimak Pembacaan Teks Esai tentang Kearifan Lokal": buku(xii="Buku XII Bab 5 — Mengungkapkan Kekaguman tentang Kearifan Lokal (Teks Esai)"),
    },
    "sub_materi": {
        "Mengidentifikasi Fakta, Opini, dan Asumsi dalam Teks Esai": [
            "Murid mengidentifikasi fakta, opini, dan asumsi penulis dalam teks esai yang dibaca melalui pemilahan kalimat berdasarkan jenisnya.",
            "Murid membandingkan gagasan, pandangan, dan pesan dari teks esai yang dibaca melalui analisis kesamaan dan perbedaan.",
            "Murid mengevaluasi kekuatan argumen penulis dalam teks esai melalui pemeriksaan bukti dan logika.",
        ],
        "Mempresentasikan dan Menulis Teks Esai": [
            "Murid mempresentasikan gagasan, pandangan, dan pesan teks esai melalui monolog, dialog, dan/atau gelar wicara.",
            "Murid menulis teks esai secara logis, kritis, dan kreatif melalui pengembangan gagasan tentang kearifan lokal menjadi teks utuh.",
            "Murid memublikasikan teks esai melalui media cetak, elektronik, dan/atau digital.",
            "Murid mengevaluasi teks esai hasil karya sendiri dan teman melalui telaah sejawat dan perbaikan.",
        ],
        "Merefleksi Gagasan dan Pandangan dari Teks Esai": [
            "Murid merefleksi gagasan dan pandangan dari teks esai yang dibaca berdasarkan kaidah logika berpikir melalui diskusi dan penyajian tanggapan.",
            "Murid menghubungkan gagasan esai tentang kearifan lokal dengan kehidupan sehari-hari melalui contoh nyata di lingkungan sekitar.",
            "Murid menyusun tanggapan kritis terhadap teks esai melalui penulisan refleksi yang logis.",
        ],
        "Menyimak Pembacaan Teks Esai tentang Kearifan Lokal": [
            "Murid menyimak pembacaan teks esai tentang kearifan lokal melalui pencatatan gagasan pokok dan pendukung.",
            "Murid mengungkapkan kembali informasi yang diperoleh dari teks esai yang disimak melalui penyajian ulang secara lisan atau tulis.",
            "Murid mengevaluasi pesan dalam teks esai yang disimak melalui diskusi dan penyajian argumen.",
        ],
    },
}

# ---------------- tulis + validasi + hash ----------------
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(CACHE, f, ensure_ascii=False, indent=2, sort_keys=True)
    f.write("\n")

n_mat = len(CACHE)
n_sub = sum(len(v["sub_materi"]) for v in CACHE.values())
tps = []
for mk in sorted(CACHE):
    for sk in sorted(CACHE[mk]["sub_materi"]):
        tps.extend(CACHE[mk]["sub_materi"][sk])
n_tp = len(tps)
bad = [t for t in tps if not t.startswith("Murid") or "melalui" not in t]
assert not bad, f"TP tidak memenuhi aturan: {bad[:3]}"
for mk, v in CACHE.items():
    assert set(v["sub_materi"]) == set(v["buku"]), f"buku/sub_materi tidak cocok: {mk}"
    for sk, lst in v["sub_materi"].items():
        assert 3 <= len(lst) <= 5, f"{mk}/{sk}: {len(lst)} TP"
    assert set(v) == {"buku", "cp_target", "nama", "sub_materi",
                      "suggested_asesmen_formatif", "suggested_asesmen_sumatif",
                      "suggested_profil"}, f"kunci materi tidak lengkap: {mk}"
h = hashlib.sha256("\n".join(tps).encode("utf-8")).hexdigest()[:16]
print(f"Materi: {n_mat} | Sub-materi: {n_sub} | TP: {n_tp} | Hash TP: {h}")
for mk in sorted(CACHE):
    print(f"  {mk} {CACHE[mk]['nama']}: {len(CACHE[mk]['sub_materi'])} sub, "
          f"{sum(len(t) for t in CACHE[mk]['sub_materi'].values())} TP")
