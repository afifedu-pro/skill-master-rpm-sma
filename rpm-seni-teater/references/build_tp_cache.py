#!/usr/bin/env python3
"""Generate references/tp-cache.json untuk Skill Master RPM SMA Seni Teater.
Sumber: CP Seni Teater Fase E/F (BSKAP 046/H/KR/2025, Lampiran II Bag. XVIII.4),
Pemetaan Materi Esensial Panduan Mata Pelajaran Seni Teater Fase D dan E
(BSKAP 2025 Revisi 3), dan isi penuh Buku Panduan Guru Seni Teater SMA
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
 "TEA-01": {
  "nama": "Mengalami (Experiencing)",
  "cp_target": "Murid menginterpretasi dialog atau naskah dengan ragam teater bergenre propaganda, serta tokoh dan perwatakannya berdasar analisis karakteristik dan sosiologis untuk menunjang pesan/isu cerita secara realis (Fase E); dan menerapkan teknik keaktoran melalui bahasa tubuh, mimik wajah dan vokal untuk menunjukkan kepekaan terhadap persoalan sosial, serta melakukan pengamatan mengenai ragam teknik/genre teater, ide penokohan dan peristiwa yang berasal dari karya profesional sebagai inspirasi dalam memproduksi dan menampilkan pertunjukan secara berkolaborasi dengan memanfaatkan platform digital (Fase F).",
  "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kemandirian"],
  "suggested_asesmen_formatif": ["LKPD", "Jurnal Refleksi Mandiri"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Konsep teater dan perkembangannya": sub(bab_x="Buku X Bab I — Selisik Teater"),
   "Pengamatan dan eksperimen ragam teknik dan genre teater": sub(bab_x="Buku X Bab I — Selisik Teater"),
   "Teknik keaktoran: olah tubuh, mimik wajah, dan vokal": sub(bab_x="Buku X Bab III — Studi Keaktoran"),
   "Menginterpretasi dialog dan naskah teater propaganda": sub(bab_x="Buku X Bab III — Studi Keaktoran"),
   "Analisis tokoh dan perwatakan berdasarkan isiologis, psikologis, dan sosiologis": sub(bab_x="Buku X Bab III — Studi Keaktoran"),
   "Teater tradisional Indonesia": sub(bab_xi="Buku XI Bab III — Teater Tradisional Indonesia"),
   "Menggunakan teknik keaktoran dalam pertunjukan monolog": sub(bab_xi="Buku XI Bab II — Mementaskan Monolog"),
   "Teater kontemporer: perpaduan teater Barat dan tradisional": sub(bab_xi="Buku XI Bab IV — Teater Kontemporer"),
   "Pengamatan karya teater profesional dan ragam bentuk teater": sub(bab_xii="Buku XII Bab 1 — Mengapresiasi Seni Teater"),
  },
  "sub_materi": {
   "Konsep teater dan perkembangannya": [
    "Murid mampu menjelaskan pengertian teater dan fungsinya sebagai cermin kehidupan masyarakat melalui diskusi dan pengamatan pertunjukan teater.",
    "Murid mampu menjelaskan perkembangan teater dari masa Yunani Kuno hingga teater modern melalui analisis infografik dan bahan bacaan.",
    "Murid mampu membedakan drama dan teater serta mengidentifikasi unsur-unsur pembentuk pertunjukan teater melalui diskusi kelompok dan pengamatan.",
   ],
   "Pengamatan dan eksperimen ragam teknik dan genre teater": [
    "Murid mampu melakukan pengamatan mengenai ragam teknik teater melalui observasi pertunjukan dan wawancara dengan pelaku teater di masyarakat.",
    "Murid mampu melakukan eksperimen dengan ragam genre teater melalui latihan permainan peran dan improvisasi di kelas.",
    "Murid mampu menyimpulkan hasil pengamatan dan eksperimen mengenai ragam teknik/genre teater melalui presentasi sinopsis lakon dalam diskusi kelas.",
   ],
   "Teknik keaktoran: olah tubuh, mimik wajah, dan vokal": [
    "Murid mampu menjelaskan unsur keaktoran (unsur luar, unsur dalam, dan kecerdasan aktor) melalui analisis bahan bacaan dan diskusi kelompok.",
    "Murid mampu melakukan olah tubuh sebagai latihan dasar pemeranan melalui latihan konsentrasi dan gerak tubuh terstruktur.",
    "Murid mampu melakukan olah mimik wajah dan vokal sebagai latihan dasar pemeranan melalui latihan pernapasan dan ekspresi wajah.",
    "Murid mampu menerapkan teknik keaktoran melalui bahasa tubuh, mimik wajah, dan vokal dalam penggalan adegan melalui latihan pemeranan berkelompok.",
   ],
   "Menginterpretasi dialog dan naskah teater propaganda": [
    "Murid mampu menjelaskan pengertian teater propaganda dan ciri-ciri naskahnya melalui analisis bahan bacaan dan diskusi kelompok.",
    "Murid mampu menginterpretasi dialog tokoh dalam naskah teater propaganda melalui analisis isiologis, psikologis, dan sosiologis tokoh.",
    "Murid mampu menganalisis watak dan perwatakan tokoh berdasarkan dialog yang disampaikan melalui diskusi dan pengamatan naskah.",
    "Murid mampu menyajikan interpretasi dialog naskah teater propaganda secara realis melalui dramatic reading di depan kelas.",
   ],
   "Analisis tokoh dan perwatakan berdasarkan isiologis, psikologis, dan sosiologis": [
    "Murid mampu menjelaskan pendekatan isiologis, psikologis, dan sosiologis dalam analisis tokoh melalui diskusi dan contoh naskah.",
    "Murid mampu menganalisis karakteristik tokoh berdasarkan latar belakang sosialnya melalui observasi tokoh nyata dan fiksi.",
    "Murid mampu menyusun pendalaman tokoh berdasarkan hasil analisis isiologis, psikologis, dan sosiologis melalui latihan pemeranan.",
   ],
   "Teater tradisional Indonesia": [
    "Murid mampu menjelaskan fungsi dan karakteristik teater tradisional Indonesia melalui analisis bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengidentifikasi ragam teater tradisional Indonesia dan keunikan pemanggungannya melalui pengamatan pertunjukan dan bahan bacaan.",
    "Murid mampu menerapkan teknik akting teater tradisional (ruang keakraban, cerita unik, akting berani malu, spontanitas) melalui latihan pemeranan.",
    "Murid mampu menciptakan cerita gaya tradisi berdasarkan isu kehidupan masyarakat melalui diskusi dan kerja kelompok.",
   ],
   "Menggunakan teknik keaktoran dalam pertunjukan monolog": [
    "Murid mampu menjelaskan teknik keaktoran melalui bahasa tubuh, mimik wajah, dan vokal dalam pertunjukan monolog melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu menggunakan teknik keaktoran melalui bahasa tubuh, mimik wajah, dan vokal untuk menunjukkan kepekaan terhadap persoalan sosial melalui latihan pemeranan.",
    "Murid mampu mengeksplorasi komunikasi nonverbal dalam pemeranan monolog melalui latihan pemeranan dan diskusi kelompok.",
   ],
   "Teater kontemporer: perpaduan teater Barat dan tradisional": [
    "Murid mampu menjelaskan pengertian teater kontemporer dan ciri-cirinya melalui analisis bahan bacaan dan diskusi kelompok.",
    "Murid mampu membandingkan konsep teater Barat (teater fisik dan teater Brecht) dengan teater tradisional Indonesia melalui analisis pertunjukan.",
    "Murid mampu mengidentifikasi unsur pendukung pemanggungan teater kontemporer melalui pengamatan pertunjukan dan diskusi kelompok.",
    "Murid mampu merancang konsep pertunjukan teater kontemporer melalui diskusi dan kerja kelompok.",
   ],
   "Pengamatan karya teater profesional dan ragam bentuk teater": [
    "Murid mampu melakukan pengamatan mengenai ragam teknik dan genre teater dari karya profesional melalui penayangan video pertunjukan.",
    "Murid mampu mengidentifikasi bentuk teater musikal, teater kabaret, dan teatrikalisasi puisi melalui pengamatan dan analisis pertunjukan.",
    "Murid mampu menganalisis ide penokohan dan peristiwa dalam karya teater profesional melalui diskusi kelompok dan pengamatan.",
    "Murid mampu menyimpulkan hasil pengamatan karya profesional sebagai inspirasi produksi pertunjukan melalui presentasi kelompok.",
   ],
  },
 },
 "TEA-02": {
  "nama": "Merefleksikan (Reflection)",
  "cp_target": "Murid mengapresiasi dan memberikan umpan balik mengenai pesan, kualitas akting, tata artistik, teknologi, dan elaborasi genre pada suatu karya, dengan menggunakan kosakata seni teater yang tepat dan argumentasi berdasarkan teori yang dipelajari (Fase E dan Fase F); serta menganalisis pengalaman, latar belakang, dan ingatan emosi tokoh yang diperankan atau proses eksperimen dengan ragam teknik/genre teater.",
  "suggested_profil": ["Penalaran Kritis", "Komunikasi", "Kewargaan"],
  "suggested_asesmen_formatif": ["Jurnal Refleksi Mandiri", "Rubrik Observasi Kinerja Kelompok"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Menganalisis pengalaman dan emosi tokoh dalam lakon": sub(bab_x="Buku X Bab II — Menciptakan Lakon"),
   "Mengapresiasi dan memberikan umpan balik atas karya teater": sub(bab_x="Buku X Bab IV — Mempersiapkan Pementasan"),
   "Analisis isu sosial dalam cerita dan penokohan": sub(bab_xi="Buku XI Bab I — Lakon"),
   "Menganalisis pengalaman dan emosi tokoh dalam teater tradisional": sub(bab_xi="Buku XI Bab III — Teater Tradisional Indonesia"),
   "Mengevaluasi proses berkarya pementasan teater kontemporer": sub(bab_xi="Buku XI Bab IV — Teater Kontemporer"),
   "Mengapresiasi dan memberikan umpan balik atas pertunjukan teater": sub(bab_xii="Buku XII Bab 1 — Mengapresiasi Seni Teater"),
  },
  "sub_materi": {
   "Menganalisis pengalaman dan emosi tokoh dalam lakon": [
    "Murid mampu menjelaskan pengertian pengalaman, latar belakang, dan ingatan emosi tokoh dalam lakon melalui diskusi dan analisis naskah.",
    "Murid mampu menganalisis pengalaman tokoh yang diperankan berdasarkan latar belakang sosialnya melalui diskusi kelompok.",
    "Murid mampu menganalisis ingatan emosi tokoh yang diperankan dalam proses eksperimen teater melalui pengamatan dan diskusi.",
    "Murid mampu menyajikan hasil analisis pengalaman dan emosi tokoh melalui dramatic reading di depan kelas.",
   ],
   "Mengapresiasi dan memberikan umpan balik atas karya teater": [
    "Murid mampu menjelaskan kosakata seni teater yang tepat dalam mengapresiasi pertunjukan melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu mengapresiasi pesan, kualitas akting, dan tata artistik suatu karya teater melalui pengamatan pertunjukan.",
    "Murid mampu memberikan umpan balik yang konstruktif atas suatu karya teater melalui diskusi kelompok dengan argumentasi berdasarkan teori yang dipelajari.",
    "Murid mampu menilai elaborasi genre dan dukungan teknologi dalam suatu karya teater melalui pengamatan dan analisis pertunjukan.",
   ],
   "Analisis isu sosial dalam cerita dan penokohan": [
    "Murid mampu mengidentifikasi isu sosial yang diangkat dalam cerita teater melalui analisis naskah dan diskusi kelompok.",
    "Murid mampu menganalisis keterkaitan isu sosial dengan penokohan dalam lakon melalui diskusi dan analisis naskah.",
    "Murid mampu menyajikan hasil analisis isu sosial dan penokohan melalui presentasi kelompok.",
   ],
   "Menganalisis pengalaman dan emosi tokoh dalam teater tradisional": [
    "Murid mampu menganalisis pengalaman, latar belakang, dan ingatan emosi tokoh yang diperankan dalam teater tradisional melalui diskusi dan pengamatan.",
    "Murid mampu menganalisis isu yang diangkat dalam cerita teater tradisional melalui diskusi kelompok.",
    "Murid mampu menyajikan hasil analisis pengalaman tokoh dan isu cerita melalui presentasi kelompok.",
   ],
   "Mengevaluasi proses berkarya pementasan teater kontemporer": [
    "Murid mampu menjelaskan kriteria evaluasi proses berkarya pementasan teater melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu mengevaluasi proses berkarya pementasan teater kontemporer yang dilakukan melalui pengamatan dan diskusi kelompok.",
    "Murid mampu menyusun rekomendasi perbaikan berdasarkan hasil evaluasi proses berkarya melalui diskusi dan presentasi kelompok.",
   ],
   "Mengapresiasi dan memberikan umpan balik atas pertunjukan teater": [
    "Murid mampu mengapresiasi pesan dan kualitas akting suatu karya teater melalui pengamatan pertunjukan secara langsung atau digital.",
    "Murid mampu mengapresiasi tata artistik dan teknologi dalam suatu karya teater melalui pengamatan dan analisis pertunjukan.",
    "Murid mampu memberikan umpan balik mengenai elaborasi genre pada suatu karya dengan kosakata seni teater yang tepat melalui diskusi kelompok.",
    "Murid mampu menyusun argumentasi apresiasi berdasarkan teori yang dipelajari melalui penulisan tanggapan tertulis.",
   ],
  },
 },
 "TEA-03": {
  "nama": "Berpikir dan Bekerja Artistik (Thinking and Working Artistically)",
  "cp_target": "Murid mengeksplorasi berbagai peran dan tata artistik panggung yang sesuai dengan cerita/genre yang dipertunjukkan di panggung maupun secara digital (Fase E); dan merancang tata artistik berdasarkan peran dan cerita untuk produksi, serta mengeksplorasi, merancang, dan memproduksi pertunjukan teater secara kolaboratif dengan memanfaatkan teknologi digital (Fase F).",
  "suggested_profil": ["Kreativitas", "Kolaborasi", "Kemandirian"],
  "suggested_asesmen_formatif": ["Rubrik Produk Kreatif (Poster/Video)", "LKPD"],
  "suggested_asesmen_sumatif": ["Pilihan Ganda Kontekstual (HOTS)", "Esai Studi Kasus (SOLO Taxonomy)"],
  "buku": {
   "Mengeksplorasi proses perancangan dan produksi pertunjukan teater": sub(bab_x="Buku X Bab IV — Mempersiapkan Pementasan"),
   "Tata artistik panggung: panggung, cahaya, busana, rias, dan suara": sub(bab_x="Buku X Bab IV — Mempersiapkan Pementasan"),
   "Merancang produksi pertunjukan teater monolog": sub(bab_xi="Buku XI Bab II — Mementaskan Monolog"),
   "Manajemen produksi teater: tim artistik dan tim produksi": sub(bab_xi="Buku XI Bab II — Mementaskan Monolog"),
   "Merancang konsep pertunjukan teater kontemporer": sub(bab_xi="Buku XI Bab IV — Teater Kontemporer"),
   "Merancang tata artistik berdasarkan peran dan cerita untuk produksi": sub(bab_xii="Buku XII Bab 4 — Memproduksi Pementasan Teater Musikal"),
   "Produksi pertunjukan teater secara kolaboratif dengan teknologi digital": sub(bab_xii="Buku XII Bab 4 — Memproduksi Pementasan Teater Musikal"),
  },
  "sub_materi": {
   "Mengeksplorasi proses perancangan dan produksi pertunjukan teater": [
    "Murid mampu menjelaskan tahapan perancangan dan produksi sebuah pertunjukan teater melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu mengeksplorasi proses perancangan pertunjukan berdasarkan naskah lakon yang dibuat melalui kerja kelompok.",
    "Murid mampu menyusun desain produksi pementasan berdasarkan hasil eksplorasi melalui presentasi dan diskusi kelompok.",
   ],
   "Tata artistik panggung: panggung, cahaya, busana, rias, dan suara": [
    "Murid mampu menjelaskan fungsi tata artistik panggung dalam pertunjukan teater melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu mengeksplorasi unsur tata panggung, tata cahaya, dan tata suara berdasarkan cerita yang dipertunjukkan melalui kerja kelompok.",
    "Murid mampu merancang tata busana dan tata rias berdasarkan karakter tokoh melalui diskusi dan latihan perancangan.",
    "Murid mampu menerapkan tata artistik panggung dalam pementasan lakon melalui kerja kelompok dan pemanfaatan multimedia.",
   ],
   "Merancang produksi pertunjukan teater monolog": [
    "Murid mampu menjelaskan konsep pertunjukan teater berdasarkan potensi pemanggungannya melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu merancang produksi pertunjukan teater monolog berdasarkan naskah yang dibuat melalui kerja kelompok.",
    "Murid mampu mengeksplorasi peran dan tata artistik panggung yang sesuai dengan cerita monolog melalui latihan pemeranan.",
    "Murid mampu menyajikan rancangan produksi pertunjukan monolog melalui presentasi kelompok.",
   ],
   "Manajemen produksi teater: tim artistik dan tim produksi": [
    "Murid mampu menjelaskan pembagian tugas tim artistik dan tim produksi dalam pertunjukan teater melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu menyusun rencana manajemen produksi pertunjukan teater melalui kerja kelompok.",
    "Murid mampu menerapkan manajemen produksi dalam persiapan pementasan monolog melalui kerja kelompok.",
   ],
   "Merancang konsep pertunjukan teater kontemporer": [
    "Murid mampu merancang konsep pertunjukan dengan memadukan konsep teater Barat dan teater tradisional Indonesia melalui diskusi kelompok.",
    "Murid mampu merangkaikan unsur pendukung pemanggungan (setting, kostum, dan properti) berdasarkan referensi teater tradisional dan Barat melalui kerja kelompok.",
    "Murid mampu menyajikan rancangan pertunjukan teater kontemporer melalui presentasi kelompok.",
   ],
   "Merancang tata artistik berdasarkan peran dan cerita untuk produksi": [
    "Murid mampu menjelaskan fungsi tata artistik dalam mendukung peran dan cerita produksi teater musikal melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu merancang tata artistik berdasarkan peran dalam naskah teater musikal melalui kerja kelompok.",
    "Murid mampu merancang tata artistik berdasarkan cerita untuk produksi pertunjukan teater musikal melalui kerja kelompok.",
    "Murid mampu menyajikan desain tata artistik produksi teater musikal melalui presentasi dan miniatur panggung.",
   ],
   "Produksi pertunjukan teater secara kolaboratif dengan teknologi digital": [
    "Murid mampu menjelaskan pemanfaatan teknologi digital dalam produksi pertunjukan teater melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu mengeksplorasi, merancang, dan memproduksi pertunjukan teater secara kolaboratif melalui kerja kelompok dan platform digital.",
    "Murid mampu menyajikan pertunjukan teater hasil produksi kolaboratif secara digital melalui live streaming atau rekaman video.",
   ],
  },
 },
 "TEA-04": {
  "nama": "Menciptakan (Making/Creating)",
  "cp_target": "Murid mengeksplorasi beragam peran realis, penulisan naskah orisinal, dan penyusunan cerita/alur pertunjukan yang memperlihatkan kejelasan alur dan dinamika cerita/emosi (Fase E); dan menciptakan peran baru, naskah orisinal, serta menyusun kembali cerita/alur pertunjukan yang memperlihatkan kejelasan alur dan dinamika cerita/emosi di panggung maupun secara digital (Fase F).",
  "suggested_profil": ["Kreativitas", "Penalaran Kritis", "Kemandirian"],
  "suggested_asesmen_formatif": ["Rubrik Produk Kreatif (Poster/Video)", "LKPD"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Eksperimen menggabungkan dua gaya seni teater": sub(bab_x="Buku X Bab I — Selisik Teater"),
   "Menyusun sinopsis lakon berbasis riset masyarakat": sub(bab_x="Buku X Bab I — Selisik Teater"),
   "Struktur dan jenis lakon": sub(bab_x="Buku X Bab II — Menciptakan Lakon"),
   "Membuat lakon utuh: kerangka dan tekstur cerita": sub(bab_x="Buku X Bab II — Menciptakan Lakon"),
   "Menyusun naskah orisinal berdasarkan isu sosial": sub(bab_xi="Buku XI Bab I — Lakon"),
   "Menciptakan berbagai peran dalam pertunjukan monolog": sub(bab_xi="Buku XI Bab II — Mementaskan Monolog"),
   "Menulis naskah teater orisinal: ide, alur, tokoh, dan dialog": sub(bab_xii="Buku XII Bab 2 — Menulis Naskah Teater"),
   "Teknik pemeranan melalui eksplorasi pementasan teater": sub(bab_xii="Buku XII Bab 3 — Teknik Pemeranan melalui Eksplorasi Pementasan Teater"),
  },
  "sub_materi": {
   "Eksperimen menggabungkan dua gaya seni teater": [
    "Murid mampu menjelaskan pengertian gaya seni teater dan contohnya melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu melakukan eksperimen dengan menggabungkan dua gaya seni teater melalui latihan permainan peran.",
    "Murid mampu menyajikan hasil eksperimen penggabungan dua gaya seni teater melalui pertunjukan singkat di kelas.",
   ],
   "Menyusun sinopsis lakon berbasis riset masyarakat": [
    "Murid mampu menjelaskan pengertian sinopsis lakon dan fungsinya melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu menyusun sinopsis lakon berdasarkan hasil riset lapangan melalui observasi dan wawancara di masyarakat.",
    "Murid mampu mempresentasikan sinopsis lakon hasil riset dalam diskusi kelas melalui presentasi kelompok.",
   ],
   "Struktur dan jenis lakon": [
    "Murid mampu menjelaskan struktur lakon (struktur dan tekstur) melalui analisis bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengidentifikasi jenis-jenis lakon berdasarkan strukturnya melalui analisis contoh naskah.",
    "Murid mampu membandingkan struktur lakon dari berbagai jenis lakon melalui diskusi kelompok.",
    "Murid mampu menyusun kerangka lakon berdasarkan struktur yang dipelajari melalui kerja kelompok.",
   ],
   "Membuat lakon utuh: kerangka dan tekstur cerita": [
    "Murid mampu menjelaskan kelengkapan nilai struktur dan tekstur dalam lakon utuh melalui analisis bahan bacaan dan diskusi kelompok.",
    "Murid mampu mengembangkan sinopsis berbasis riset menjadi kerangka lakon melalui kerja kelompok.",
    "Murid mampu menulis lakon utuh yang memiliki kelengkapan nilai struktur dan tekstur melalui kerja kelompok.",
    "Murid mampu mempresentasikan lakon yang dibuat dalam bentuk pembacaan dramatik (dramatic reading) melalui pertunjukan kelas.",
   ],
   "Menyusun naskah orisinal berdasarkan isu sosial": [
    "Murid mampu menjelaskan langkah-langkah menulis lakon berdasarkan cerita/alur pertunjukan melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu menentukan ide dan tema lakon berdasarkan isu sosial yang terjadi di masyarakat melalui diskusi kelompok.",
    "Murid mampu menyusun naskah orisinal berdasarkan cerita/alur pertunjukan yang memperlihatkan kejelasan alur melalui kerja kelompok.",
    "Murid mampu menghasilkan naskah/lakon teater monolog berdasarkan minat dan pengetahuan melalui kerja kelompok.",
   ],
   "Menciptakan berbagai peran dalam pertunjukan monolog": [
    "Murid mampu menjelaskan unsur pembentuk peran dalam pertunjukan monolog melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu menciptakan berbagai peran dalam sebuah pertunjukan teater melalui latihan pemeranan.",
    "Murid mampu menyajikan peran yang diciptakan dalam pertunjukan monolog melalui pementasan di kelas.",
   ],
   "Menulis naskah teater orisinal: ide, alur, tokoh, dan dialog": [
    "Murid mampu menentukan ide dan tema naskah teater berdasarkan peristiwa aktual dan pengalaman melalui diskusi kelompok.",
    "Murid mampu menyusun kerangka dan alur plot naskah teater yang memperlihatkan kejelasan alur melalui kerja kelompok.",
    "Murid mampu menciptakan latar, tokoh, dan karakter serta menyusun dialog naskah teater melalui kerja kelompok.",
    "Murid mampu menyempurnakan naskah teater orisinal berdasarkan umpan balik melalui diskusi dan revisi kelompok.",
   ],
   "Teknik pemeranan melalui eksplorasi pementasan teater": [
    "Murid mampu menjelaskan teknik pemeranan berdasarkan eksplorasi monolog melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu melakukan eksperimen dengan beragam gaya seni teater (teater gerak, musikalisasi puisi, teater boneka) melalui latihan pemeranan.",
    "Murid mampu mendemonstrasikan eksperimen ragam teknik dan genre teater melalui pertunjukan singkat di kelas.",
    "Murid mampu mengeksplorasi teknik pemeranan teater musikal melalui latihan vokal dan gerak.",
   ],
  },
 },
 "TEA-05": {
  "nama": "Berdampak (Impacting)",
  "cp_target": "Murid menghasilkan naskah atau pertunjukan berdasarkan minat, pengetahuan, peristiwa aktual, pengalaman, empati, kreativitas, dan respons terhadap isu sosial dalam masyarakat, sehingga memberi dampak positif bagi dirinya dan lingkungan sekitarnya (Fase E); dan menghasilkan naskah atau pertunjukan berdasarkan minat, pengetahuan, peristiwa aktual, pengalaman, empati, kreativitas, dan respons terhadap ragam topik yang dipilihnya, sehingga memberi dampak positif bagi dirinya dan lingkungan sekitarnya (Fase F).",
  "suggested_profil": ["Kewargaan", "Kreativitas", "Kolaborasi", "Komunikasi"],
  "suggested_asesmen_formatif": ["Rubrik Produk Kreatif (Poster/Video)", "Rubrik Observasi Kinerja Kelompok"],
  "suggested_asesmen_sumatif": ["Esai Studi Kasus (SOLO Taxonomy)", "Pilihan Ganda Kontekstual (HOTS)"],
  "buku": {
   "Menghasilkan karya teater (naskah/lakon) tentang isu sosial": sub(bab_x="Buku X Bab II — Menciptakan Lakon"),
   "Mementaskan lakon di lingkungan sekolah dan masyarakat": sub(bab_x="Buku X Bab IV — Mempersiapkan Pementasan"),
   "Menghasilkan naskah/lakon teater monolog tentang isu sosial": sub(bab_xi="Buku XI Bab I — Lakon"),
   "Mementaskan monolog": sub(bab_xi="Buku XI Bab II — Mementaskan Monolog"),
   "Mementaskan teater tradisional Indonesia": sub(bab_xi="Buku XI Bab III — Teater Tradisional Indonesia"),
   "Mementaskan teater kontemporer": sub(bab_xi="Buku XI Bab IV — Teater Kontemporer"),
   "Menampilkan repertoar teater musikal": sub(bab_xii="Buku XII Bab 1 — Mengapresiasi Seni Teater"),
   "Memproduksi dan mementaskan teater musikal": sub(bab_xii="Buku XII Bab 4 — Memproduksi Pementasan Teater Musikal"),
  },
  "sub_materi": {
   "Menghasilkan karya teater (naskah/lakon) tentang isu sosial": [
    "Murid mampu menghasilkan karya teater (naskah/lakon) berdasarkan minat dan pengetahuan melalui kerja kelompok.",
    "Murid mampu mengaitkan peristiwa aktual dan pengalaman dengan isu sosial dalam karya teater melalui diskusi kelompok.",
    "Murid mampu mengekspresikan empati dan kreativitas dalam karya teater tentang isu sosial melalui kerja kelompok.",
    "Murid mampu menyajikan karya teater yang memberi dampak positif bagi dirinya melalui pembacaan dramatik.",
   ],
   "Mementaskan lakon di lingkungan sekolah dan masyarakat": [
    "Murid mampu merencanakan pementasan lakon di lingkungan sekolah melalui kerja kelompok.",
    "Murid mampu mementaskan lakon hasil karya kelompok di lingkungan sekolah melalui pertunjukan.",
    "Murid mampu mengevaluasi pementasan lakon berdasarkan respons audiens melalui diskusi dan refleksi kelompok.",
   ],
   "Menghasilkan naskah/lakon teater monolog tentang isu sosial": [
    "Murid mampu menghasilkan naskah/lakon teater monolog berdasarkan minat, pengetahuan, dan peristiwa aktual melalui kerja kelompok.",
    "Murid mampu mengaitkan pengalaman dan empati dengan ragam topik yang dipilih dalam naskah monolog melalui diskusi kelompok.",
    "Murid mampu mengekspresikan kreativitas dalam naskah monolog tentang isu sosial melalui kerja kelompok.",
    "Murid mampu menyajikan naskah monolog yang memberi dampak positif bagi dirinya dan lingkungan sekitarnya melalui pembacaan dramatik.",
   ],
   "Mementaskan monolog": [
    "Murid mampu merencanakan pementasan monolog berdasarkan naskah yang dibuat melalui kerja kelompok.",
    "Murid mampu mementaskan monolog dengan teknik keaktoran yang tepat melalui pertunjukan di kelas atau sekolah.",
    "Murid mampu mengevaluasi pementasan monolog berdasarkan respons audiens melalui diskusi dan refleksi kelompok.",
   ],
   "Mementaskan teater tradisional Indonesia": [
    "Murid mampu merencanakan pementasan teater tradisional sederhana (lenong) melalui kerja kelompok.",
    "Murid mampu mementaskan teater tradisional dengan unsur pendukung sederhana melalui pertunjukan di kelas atau sekolah.",
    "Murid mampu merefleksikan nilai-nilai budaya dalam pementasan teater tradisional melalui diskusi dan refleksi kelompok.",
   ],
   "Mementaskan teater kontemporer": [
    "Murid mampu merencanakan pementasan teater kontemporer berdasarkan rancangan yang dibuat melalui kerja kelompok.",
    "Murid mampu mementaskan teater kontemporer hasil perpaduan teater Barat dan tradisional melalui pertunjukan di kelas atau sekolah.",
    "Murid mampu mengevaluasi pementasan teater kontemporer berdasarkan respons audiens melalui diskusi dan refleksi kelompok.",
   ],
   "Menampilkan repertoar teater musikal": [
    "Murid mampu menjelaskan pengertian repertoar teater musikal melalui diskusi dan analisis bahan bacaan.",
    "Murid mampu mengaktualisasikan gagasan sederhana dalam pertunjukan repertoar teater musikal berbasis teks puisi melalui kerja kelompok.",
    "Murid mampu menampilkan hasil karya teater musikal di depan kelas melalui pertunjukan.",
   ],
   "Memproduksi dan mementaskan teater musikal": [
    "Murid mampu mengolah ide kreatif dan merancang karya teater musikal secara kolaboratif melalui curah pendapat kelompok.",
    "Murid mampu menata elemen pertunjukan dan mengemas pertunjukan teater musikal melalui kerja kelompok.",
    "Murid mampu melakukan uji coba pertunjukan teater musikal berdasarkan umpan balik melalui latihan dan revisi kelompok.",
    "Murid mampu mementaskan karya teater musikal di lingkungan sekolah melalui pertunjukan.",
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
            assert len(real) == 1, f"{mk} | {sk} | bab khusus harus tepat 1, ditemukan {real}"
    h = hashlib.sha256("\n".join(tps).encode("utf-8")).hexdigest()[:16]
    print(f"materi: {len(CACHE)} | sub-materi: {n_sub} | TP: {len(tps)}")
    print(f"TP tanpa awalan 'Murid': {len(bad_start)} | TP tanpa 'melalui': {len(bad_melalui)}")
    print(f"TP hash: {h}")
    print("tersimpan:", out)
