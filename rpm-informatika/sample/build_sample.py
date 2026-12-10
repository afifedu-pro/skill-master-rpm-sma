#!/usr/bin/env python3
"""Build contoh RPM Informatika SMA Fase E (Skill Master RPM SMA v1.0).
Sub-materi: Algoritma pencarian: sekuensial dan biner (INF-02) — 3 TP,
3 pertemuan @ 2 JP (45 menit), model Discovery Learning (P1), Inquiry Learning (P2),
Problem Based Learning (P3). TP dibaca dari references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Informatika-Algoritma-Pencarian-Sekuensial-dan-Biner.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Informatika-Algoritma-Pencarian-Sekuensial-dan-Biner.docx
Pola kode mengikuti references/layout-standard.md (fresh_num_id + startOverride=1,
merge Tahap sekali tulis, opsi PG teks biasa)."""
import json, os
from copy import deepcopy
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(BASE)
CACHE = os.path.join(SKILL, 'references', 'tp-cache.json')
OUT = os.path.join(BASE, 'RPM-Contoh-Informatika-Algoritma-Pencarian-Sekuensial-dan-Biner.docx')

SUB = 'Algoritma pencarian: sekuensial dan biner'
MAT = 'INF-02'
TOPIK = 'Konsep dan Implementasi Struktur Data Dasar'
_cache = json.load(open(CACHE, encoding='utf-8'))
CP = _cache[MAT]['cp_target']
TPS = _cache[MAT]['sub_materi'][SUB]
SEKOLAH = 'SMA Negeri 6 Kendari'
GURU = 'Herwin Hamid, S.Pd., M.Pd.'
NIP = '198204302006041007'
KOTA = 'Kendari'
KELAS = 'X'
FASE = 'Fase E'
N_PERT = 3
JP = [2, 2, 2]  # 2 JP @ 45 menit = 90 menit per pertemuan
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = set(_cache[MAT]['suggested_profil'])  # Penalaran Kritis, Kreativitas, Kemandirian
BIRU = '2F5597'

# ---------------- helpers (sesuai layout-standard.md) ----------------
def _numbering(doc):
    return doc.part.numbering_part.numbering_definitions._numbering

def _abstract_of_num(doc, num_id):
    num = next(n for n in _numbering(doc).findall(qn('w:num'))
               if int(n.get(qn('w:numId'))) == num_id)
    return int(num.find(qn('w:abstractNumId')).get(qn('w:val')))

def fresh_num_id(doc, abstract_num_id):
    numbering = _numbering(doc)
    nums = numbering.findall(qn('w:num'))
    new_id = max(int(n.get(qn('w:numId'))) for n in nums) + 1
    same = [n for n in nums
            if int(n.find(qn('w:abstractNumId')).get(qn('w:val'))) == abstract_num_id]
    if same:
        new_num = deepcopy(same[0])
        for _ov in new_num.findall(qn('w:lvlOverride')):
            new_num.remove(_ov)
    else:
        new_num = OxmlElement('w:num')
        abs_el = OxmlElement('w:abstractNumId')
        abs_el.set(qn('w:val'), str(abstract_num_id))
        new_num.append(abs_el)
    _ovr = OxmlElement('w:lvlOverride'); _ovr.set(qn('w:ilvl'), '0')
    _so = OxmlElement('w:startOverride'); _so.set(qn('w:val'), '1')
    _ovr.append(_so); new_num.append(_ovr)
    new_num.set(qn('w:numId'), str(new_id))
    numbering.append(new_num)
    return new_id

def list_para(container, text, num_id, indent_pt=18, bold=False):
    if hasattr(container, 'add_paragraph'):
        p = container.add_paragraph()
    else:
        p = container.paragraphs[0] if container.paragraphs and not container.paragraphs[0].text else container.add_paragraph()
    p.paragraph_format.left_indent = Pt(indent_pt)
    p.paragraph_format.first_line_indent = Pt(-indent_pt)
    numPr = p._p.get_or_add_pPr().get_or_add_numPr()
    numPr.get_or_add_numId().set(qn('w:val'), str(num_id))
    r = p.add_run(text)
    r.bold = bold
    return p

def bullet_para(cell, text, num_id):
    p = cell.add_paragraph()
    p.paragraph_format.left_indent = Pt(18)
    p.paragraph_format.first_line_indent = Pt(-18)
    numPr = p._p.get_or_add_pPr().get_or_add_numPr()
    numPr.get_or_add_numId().set(qn('w:val'), str(num_id))
    p.add_run(text)
    return p

def _set_font(style, name='Cambria', size_pt=None, bold=None):
    style.font.name = name
    if size_pt is not None:
        style.font.size = Pt(size_pt)
    if bold is not None:
        style.font.bold = bold
    rPr = style._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.insert(0, rFonts)
    for _a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        rFonts.set(qn(_a), name)

def _shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), fill)
    tcPr.append(shd)

def _tanpa_border(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'), 'none'); el.set(qn('w:sz'), '0')
        el.set(qn('w:space'), '0'); el.set(qn('w:color'), 'auto')
        borders.append(el)
    tblPr.append(borders)

def _header_row(table, texts):
    for i, t in enumerate(texts):
        c = table.cell(0, i)
        _shade(c, BIRU)
        p = c.paragraphs[0]
        r = p.add_run(t)
        r.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

def _cell_text(cell, text, bold=False, italic=False):
    p = cell.paragraphs[0]
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    return p

# ---------------- dokumen ----------------
doc = Document()
_set_font(doc.styles['Normal'], 'Cambria', 11)
for _h in ('Heading 1', 'Heading 2', 'Heading 3'):
    _set_font(doc.styles[_h], 'Cambria', bold=True)
for sec in doc.sections:
    sec.page_width = Mm(210)
    sec.page_height = Mm(330)
ABS_DEC = _abstract_of_num(doc, int(doc.styles['List Number']._element.pPr.numPr.numId.val))
ABS_BUL = _abstract_of_num(doc, int(doc.styles['List Bullet']._element.pPr.numPr.numId.val))

judul_p = doc.add_paragraph()
judul_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = judul_p.add_run('RENCANA PEMBELAJARAN')
r.bold = True
r.font.size = Pt(16)

# --- tabel identitas 2x7 ---
alokasi = f"{N_PERT} Pertemuan ( {JP[0]} JP @ 45 Menit )" if len(set(JP)) == 1 else \
    f"{N_PERT} Pertemuan ( {', '.join(str(j) for j in JP)} JP @ 45 Menit )"
ident = doc.add_table(rows=7, cols=2)
_tanpa_border(ident)
for i, (label, nilai) in enumerate([
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Informatika'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku X Bab 2 — Algoritma dan Struktur Data')]):
    ident.cell(i, 0).paragraphs[0].add_run(label).bold = True
    ident.cell(i, 1).paragraphs[0].add_run(nilai)
judul_p._p.addnext(ident._tbl)

doc.add_heading('A. Capaian Pembelajaran', level=1)
doc.add_paragraph(CP)
doc.add_heading('B. Identifikasi', level=1)

# --- tabel identifikasi 8x3 ---
t = doc.add_table(rows=8, cols=3)
t.style = 'Table Grid'
_header_row(t, ['Komponen', 'Sub-komponen', 'Uraian'])
_cell_text(t.cell(1, 0), 'Identifikasi')
_cell_text(t.cell(1, 1), 'Dimensi Profil Lulusan')
dim_cell = t.cell(1, 2)
for i, d in enumerate(DIMENSI):
    mark = '✅' if d in DIM_PILIH else '☐'
    if i == 0:
        dim_cell.paragraphs[0].add_run(f'{mark} {d}')
    else:
        dim_cell.add_paragraph().add_run(f'{mark} {d}')
_cell_text(t.cell(2, 0), 'Desain Pembelajaran')
_cell_text(t.cell(2, 1), 'Tujuan Pembelajaran')
tp_cell = t.cell(2, 2)
tp_num = fresh_num_id(doc, ABS_DEC)
for i, tp in enumerate(TPS):
    if i == 0:
        list_para(tp_cell, tp, tp_num)
    else:
        p = tp_cell.add_paragraph()
        p.paragraph_format.left_indent = Pt(18)
        p.paragraph_format.first_line_indent = Pt(-18)
        numPr = p._p.get_or_add_pPr().get_or_add_numPr()
        numPr.get_or_add_numId().set(qn('w:val'), str(tp_num))
        p.add_run(tp)
_cell_text(t.cell(3, 1), 'Praktik Pedagogis')
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Discovery Learning (Pertemuan 1), Inquiry Learning (Pertemuan 2), dan Problem Based Learning (Pertemuan 3): murid menemukan perbedaan pencarian sekuensial dan biner lewat simulasi unplugged dengan kartu, membandingkan efisiensinya dari data langkah, lalu merancang pseudocode pencarian untuk kasus nyata. Guru memfasilitasi dengan pertanyaan pemantik, permainan kartu, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Matematika untuk penguatan logaritma basis dua; orang tua/wali dilibatkan lewat tugas observasi contoh pencarian di rumah, seperti mencari buku di rak dan kontak di ponsel.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Ruang kelas ditata berkelompok 4–5 murid; tersedia kartu nama acak, kartu angka terurut, dan area presentasi; suasana aman untuk mencoba, salah, dan memperbaiki.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Lembar kerja digital untuk merekam jumlah langkah pencarian tiap kelompok dan memberi umpan balik antarkelompok; kalkulator untuk menghitung logaritma basis dua; hasil simulasi dipresentasikan lewat slide.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: tiga pertanyaan pemantik tentang cara menemukan data (Lampiran 1). Asesmen Formatif: LKPD simulasi pencarian, rubrik observasi kinerja kelompok, dan rubrik produk rancangan pencarian di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus tentang pencarian sekuensial dan biner di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (membandingkan efisiensi algoritma dari data langkah), Kreativitas (merancang pseudocode dan solusi pencarian untuk kasus nyata), dan Kemandirian (menguji dan memperbaiki pseudocode secara mandiri).')

# ---------------- tabel aktivitas per pertemuan ----------------
def detail_block(cell, sintaks, label, guru_items, murid_items, tag):
    """Isi sel Detail: baris sintaks, label pengalaman/prinsip (bold-italic),
    butir Guru (bullet, grup sendiri), butir Murid (bullet, grup sendiri), tag dimensi."""
    p = cell.paragraphs[0]
    r = p.add_run(sintaks)
    r.bold = True
    p2 = cell.add_paragraph()
    r2 = p2.add_run(label)
    r2.bold = True
    r2.italic = True
    p3 = cell.add_paragraph()
    r3 = p3.add_run('Guru:')
    r3.bold = True
    g_num = fresh_num_id(doc, ABS_BUL)
    for it in guru_items:
        bullet_para(cell, it, g_num)
    p4 = cell.add_paragraph()
    r4 = p4.add_run('Murid:')
    r4.bold = True
    m_num = fresh_num_id(doc, ABS_BUL)
    for it in murid_items:
        bullet_para(cell, it, m_num)
    p5 = cell.add_paragraph()
    r5 = p5.add_run(tag)
    r5.italic = True

def activity_table(judul, kelompok):
    """kelompok: list of (nama_tahap, [(durasi_menit, sintaks, label, guru, murid, tag), ...])"""
    doc.add_heading(judul, level=2)
    n_rows = 1 + sum(len(g[1]) for g in kelompok)
    tb = doc.add_table(rows=n_rows, cols=3)
    tb.style = 'Table Grid'
    _header_row(tb, ['Tahap', 'Durasi', 'Detail Kegiatan'])
    r = 1
    for nama_tahap, baris_list in kelompok:
        r_awal = r
        for (dur, sintaks, label, guru, murid, tag) in baris_list:
            _cell_text(tb.cell(r, 1), f'{dur} menit')
            detail_block(tb.cell(r, 2), sintaks, label, guru, murid, tag)
            r += 1
        r_akhir = r - 1
        tb.cell(r_awal, 0).paragraphs[0].add_run(nama_tahap)
        if r_akhir > r_awal:
            tb.cell(r_awal, 0).merge(tb.cell(r_akhir, 0))
        tb.cell(r_awal, 0).vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    return tb

activity_table('Pertemuan 1 (P1 2 JP) — Discovery Learning — TP 1', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Stimulasi: guru menampilkan permainan tebak angka 1–100 dan setumpuk kartu nama yang tidak berurutan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Anak-anak, bagaimana cara tercepat menemukan satu nama di tumpukan kartu yang tidak berurutan ini?"',
          '"Bagaimana bila kartunya sudah diurutkan berdasarkan abjad — apakah caramu berubah?"',
          'Guru menyampaikan tujuan pembelajaran, kriteria keberhasilan, serta aturan kerja kelompok.'],
         ['Murid menjawab tebakan awal dan mengemukakan cara mencari yang biasa dilakukan.',
          'Murid menuliskan pengetahuan awal tentang pencarian data di buku catatan kelompok.'],
         '(penalaran kritis, komunikasi, kemandirian)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Identifikasi Masalah: murid mengamati dua set kartu dan merumuskan masalah pencarian.',
         'MEMAHAMI — BERKESADARAN',
         ['Guru membagikan dua set kartu kepada tiap kelompok: satu set kartu nama acak dan satu set kartu angka terurut.',
          '"Carilah kartu tertentu di kedua set itu. Catat berapa langkah yang kalian perlukan dan apa yang kalian lakukan di tiap langkah."'],
         ['Murid mengamati kedua set kartu dan merumuskan pertanyaan tentang perbedaan cara mencari pada data acak dan data terurut.',
          'Murid menyepakati cara mencatat langkah pencarian.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 3 — Pengumpulan Data: murid mencari kartu target pada set acak dan set terurut.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['Guru memandu murid mencari kartu target dengan memeriksa kartu satu per satu pada set acak, lalu dengan menebak kartu tengah pada set terurut.',
          '"Setelah memeriksa kartu tengah, bagian mana yang masih mungkin berisi kartu target? Mengapa bagian lain boleh diabaikan?"'],
         ['Murid melakukan pencarian pada kedua set kartu dan mencatat jumlah langkah tiap pencarian.',
          'Murid mendokumentasikan aturan yang dipakai saat memilih kartu berikutnya.'],
         '(penalaran kritis, kolaborasi, kemandirian)'),
        (15, 'Sintaks 4 — Pengolahan Data: murid membandingkan jumlah langkah kedua cara pencarian.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['Guru meminta kelompok membandingkan jumlah langkah kedua cara pencarian dan mengelompokkan kapan tiap cara lebih cepat.',
          '"Jangan hanya membandingkan angkanya; jelaskan mengapa cara kedua dapat melewati banyak kartu sekaligus."'],
         ['Murid membandingkan data langkah dan menyusun tabel perbandingan.',
          'Murid merumuskan dugaan tentang syarat berlakunya cara kedua.'],
         '(penalaran kritis, kolaborasi, komunikasi)'),
        (10, 'Sintaks 5 — Pembuktian: murid menguji dugaan pada set kartu baru.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['Guru memberi set kartu baru (daftar nilai dan daftar kata) dan meminta kelompok menguji dugaan mereka: apakah cara kedua tetap berhasil bila datanya tidak terurut?',
          '"Buktikan dugaan kalian dengan data, bukan dengan pendapat."'],
         ['Murid menguji kedua cara pencarian pada set kartu baru dan mencatat hasilnya.',
          'Murid menyimpulkan bahwa cara kedua hanya dapat dipakai bila data sudah terurut.'],
         '(penalaran kritis, kolaborasi, kemandirian)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Sintaks 6 — Generalisasi: murid menyimpulkan pencarian sekuensial dan pencarian biner; asesmen formatif (tiket keluar) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['Guru meminta setiap kelompok menyampaikan simpulan tentang pencarian sekuensial dan pencarian biner beserta syaratnya.',
          'Guru menguatkan simpulan bahwa pencarian sekuensial memeriksa data satu per satu sedangkan pencarian biner membagi data terurut menjadi dua di tiap langkah.',
          'Guru menutup dengan tiket keluar: jelaskan perbedaan kedua algoritma dan satu situasi ketika pencarian biner tidak dapat dipakai.'],
         ['Murid menyampaikan simpulan secara singkat dan membandingkan hasil antarkelompok.',
          'Murid menulis tiket keluar beserta satu pertanyaan lanjutan.'],
         '(penalaran kritis, komunikasi, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Inquiry Learning — TP 2', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas simpulan pertemuan 1 lewat tabel jumlah langkah pencarian.',
         'MEMAHAMI — BERKESADARAN',
         ['Guru mengulas simpulan pertemuan sebelumnya dan menampilkan tabel jumlah langkah pencarian pada data berukuran 8, 16, 32, dan 64.',
          '"Bagaimana pertumbuhan jumlah langkahnya ketika ukuran data menjadi dua kali lipat? Pola apa yang kalian lihat?"',
          'Guru menyampaikan bahwa pertemuan ini berfokus pada perbandingan efisiensi kedua algoritma.'],
         ['Murid mengemukakan prediksi awal tentang pertumbuhan langkah.',
          'Murid menyebutkan data yang masih diperlukan dan menetapkan target pribadi untuk menuliskan perbandingan secara lengkap.'],
         '(penalaran kritis, komunikasi, kemandirian)'),
    ]),
    ('Kegiatan Inti', [
        (10, 'Sintaks 2 — Merumuskan Masalah dan Hipotesis: murid merumuskan masalah pertumbuhan langkah kedua algoritma.',
         'MEMAHAMI — BERKESADARAN',
         ['Guru membimbing murid merumuskan masalah: "Seberapa cepat pertumbuhan jumlah langkah pencarian sekuensial dan pencarian biner ketika ukuran data bertambah?"',
          'Guru meminta tiap kelompok menuliskan hipotesisnya beserta alasannya.'],
         ['Murid merumuskan masalah penyelidikan dan menuliskan hipotesis tentang pertumbuhan langkah kedua algoritma.',
          'Murid menyepakati cara menguji hipotesisnya.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 3 — Mengumpulkan Data: murid menjalankan simulasi pencarian pada data berukuran 8, 16, 32, dan 64.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['Guru membagikan LKPD simulasi pencarian dan meminta kelompok menjalankan pencarian sekuensial dan biner pada data berukuran 8, 16, 32, dan 64, baik secara unplugged dengan kartu maupun dengan lembar kerja.',
          '"Catat langkah terburuk tiap ukuran data, bukan hanya langkah yang beruntung."'],
         ['Murid menjalankan simulasi pencarian dan mencatat jumlah langkah terburuk tiap ukuran data.',
          'Murid menyusun tabel hasil secara berkelompok.'],
         '(penalaran kritis, kolaborasi, kemandirian)'),
        (15, 'Sintaks 4 — Menguji Hipotesis: murid membandingkan data dengan hipotesis dan menghitung langkah biner.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['Guru meminta kelompok membandingkan data dengan hipotesisnya dan menghitung perkiraan langkah biner dengan logaritma basis dua.',
          '"Pada data 64 entri, berapa langkah maksimum pencarian biner? Bagaimana dengan pencarian sekuensial?"'],
         ['Murid membandingkan data dengan hipotesis dan menghitung perkiraan langkah.',
          'Murid mengidentifikasi kesalahan hitung atau pencatatan dan menulis evaluasi berbasis data.'],
         '(penalaran kritis, kolaborasi, komunikasi)'),
        (15, 'Sintaks 5 — Merumuskan Kesimpulan: murid menyajikan kesimpulan pertumbuhan linear dan logaritmik.',
         'MEREFLEKSI — BERKESADARAN',
         ['Guru meminta tiap kelompok menyajikan kesimpulannya: pencarian sekuensial tumbuh secara linear sedangkan pencarian biner tumbuh secara logaritmik, sehingga pencarian biner jauh lebih cepat pada data besar tetapi mensyaratkan data terurut.',
          'Guru memberi apresiasi pada argumentasi yang menggunakan data dan perhitungan secara konsisten.'],
         ['Murid menyajikan kesimpulan dan membandingkan hasil antarkelompok.',
          'Murid memperbaiki satu perhitungan jika diperlukan dan menuliskan satu penerapan perbandingan efisiensi dalam kehidupan sehari-hari.'],
         '(penalaran kritis, komunikasi, kemandirian)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Sintaks 6 — Refleksi: kuis cepat tentang langkah maksimum pencarian biner; asesmen formatif 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['Guru mengadakan kuis cepat: "Data 1.000 entri sudah terurut. Berapa langkah maksimum pencarian biner? Mengapa jawabannya bukan 1.000?"',
          'Guru mengundang dua alasan berbeda, meluruskan miskonsepsi, lalu memberi penghargaan pada argumentasi yang menggunakan data secara konsisten.'],
         ['Murid menjawab kuis secara individual dan mendiskusikan perbedaan alasan.',
          'Murid merevisi jawaban dengan konsep pertumbuhan logaritmik dan menuliskan satu aturan pemeriksaan mandiri sebelum memilih algoritma pencarian.'],
         '(penalaran kritis, komunikasi, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Problem Based Learning — TP 3', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi Masalah: guru menampilkan masalah pencarian di perpustakaan dan katalog nilai ujian.',
         'MEMAHAMI — BERKESADARAN',
         ['Guru menampilkan masalah nyata: perpustakaan sekolah memiliki 500 buku yang belum berurutan, sedangkan katalog nilai ujian sudah terurut berdasarkan nomor induk.',
          '"Algoritma pencarian apa yang kalian sarankan untuk masing-masing kasus, dan mengapa?"',
          'Guru menyampaikan target: merancang solusi pencarian beserta pseudocode-nya.'],
         ['Murid mengidentifikasi masalah serta membedakan data terurut dan tidak terurut.',
          'Murid menetapkan kriteria solusi: tepat, efisien, dan dapat dijelaskan langkahnya.'],
         '(penalaran kritis, komunikasi, kemandirian)'),
    ]),
    ('Kegiatan Inti', [
        (5, 'Sintaks 2 — Mengorganisasi Murid: guru membentuk kelompok dan membagikan kartu kasus berbeda.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['Guru membentuk kelompok dan membagikan kartu kasus berbeda: pencarian nilai ujian terurut, pencarian buku di rak acak, dan pencarian kontak di ponsel.',
          '"Bagi peran: analis kasus, penulis pseudocode, penguji, dan penyaji."'],
         ['Murid membagi peran dan memeriksa kasus yang diterima.',
          'Murid menyepakati strategi penyelesaian sebelum menulis pseudocode.'],
         '(kolaborasi, komunikasi, kemandirian)'),
        (20, 'Sintaks 3 — Membimbing Penyelidikan: murid merancang algoritma pencarian dan menuliskan pseudocode.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['Guru memfasilitasi penyelidikan dengan pertanyaan: "Apakah data pada kasus kalian terurut?", "Berapa langkah yang diperlukan pada kasus terburuk?", dan "Bagaimana kalian menuliskan langkah itu dalam pseudocode?"',
          'Guru membantu kelompok menguji pseudocode-nya dengan data contoh tanpa memberikan jawaban akhir.'],
         ['Murid merancang algoritma pencarian untuk kasusnya dan menuliskan pseudocode.',
          'Murid menguji pseudocode dengan data contoh dan memperbaiki kesalahan langkah.'],
         '(penalaran kritis, kolaborasi, kemandirian)'),
        (15, 'Sintaks 4 — Mengembangkan dan Menyajikan Hasil: kelompok mempresentasikan rancangan dan pseudocode.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['Guru meminta tiap kelompok mempresentasikan rancangan dan pseudocode-nya selama dua menit, lalu memandu tanya jawab antarkelompok.',
          '"Apakah pseudocode kalian berhenti pada semua kemungkinan masukan, termasuk ketika data tidak ditemukan?"'],
         ['Murid mempresentasikan rancangan dan pseudocode serta menjawab pertanyaan dengan data dan langkah.',
          'Murid memberi umpan balik santun dan memperbaiki pseudocode yang terlalu umum.'],
         '(penalaran kritis, kolaborasi, komunikasi, kemandirian)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Sintaks 5 — Menganalisis dan Mengevaluasi Proses: murid merefleksikan pemilihan algoritma dan kerja kelompok.',
         'MEREFLEKSI — BERKESADARAN',
         ['Guru memandu refleksi: "Kapan kalian memilih pencarian sekuensial dan kapan memilih pencarian biner? Bagian kerja kelompok mana yang paling membantu pemahamanmu?"',
          'Guru memberi penghargaan pada ketelitian pseudocode dan kontribusi setara.'],
         ['Murid menyampaikan refleksi dan membandingkan rancangan antarkelompok.',
          'Murid menuliskan satu penerapan algoritma pencarian yang akan diamati di rumah atau lingkungan sekitar.'],
         '(penalaran kritis, komunikasi, kemandirian)'),
        (30, 'Sintaks 6 — Asesmen Sumatif: tes HOTS individual 30 menit (Lampiran 3).',
         'MEREFLEKSI — BERKESADARAN',
         ['Guru membagikan tes HOTS individual (Lampiran 3), mengingatkan murid menunjukkan proses berpikirnya, dan mengawasi pelaksanaan tes secara tertib.'],
         ['Murid mengerjakan tes secara mandiri dan memeriksa kewajaran jawaban.',
          'Murid menyerahkan hasil tes beserta refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang cara menemukan data.',
             'Asesmen Formatif: LKPD simulasi pencarian, rubrik observasi kinerja kelompok, dan rubrik produk rancangan pencarian.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus tentang pencarian sekuensial dan biner.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Bagaimana kamu menemukan satu nama di antara 100 nama yang tidak berurutan? Jelaskan cara yang kamu pakai.',
          'Bila daftar nama sudah diurutkan berdasarkan abjad, apakah caramu berubah? Mengapa?',
          'Sebutkan satu aktivitas di rumah atau sekolah yang melibatkan pencarian data. Bagaimana kamu dapat membuktikan bahwa caramu efisien?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Simulasi Pencarian', level=3)
doc.add_paragraph('Nama kelompok: ____________________    Kelas: ________    Tanggal: ____________________')
doc.add_paragraph('Tujuan: Membandingkan efisiensi pencarian sekuensial dan pencarian biner melalui simulasi serta menuliskan pseudocode pencarian.')
doc.add_paragraph('Alat dan bahan: kartu nama acak, kartu angka terurut, lembar kerja, dan kalkulator.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Pilih satu kartu target dari set kartu acak. Cari kartu itu dengan memeriksa kartu satu per satu dan catat jumlah langkahnya.',
          'Pilih satu angka target dari set kartu terurut. Cari angka itu dengan memeriksa kartu tengah, lalu lanjutkan ke separuh yang masih mungkin, dan catat jumlah langkahnya.',
          'Ulangi kedua pencarian pada data berukuran 8, 16, 32, dan 64. Catat jumlah langkah terburuk tiap ukuran data.',
          'Susun tabel perbandingan dan hitung perkiraan langkah biner dengan logaritma basis dua.',
          'Tuliskan pseudocode pencarian sekuensial dan pencarian biner untuk satu kasus yang dipilih kelompok, lalu uji pseudocode itu dengan data contoh.']:
    list_para(doc, s, lk_num)
doc.add_paragraph('Tabel data dan analisis:')
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['Ukuran data (n)', 'Langkah sekuensial (terburuk)', 'Langkah biner (terburuk)', 'Analisis / catatan'])
for i, n in enumerate(['8', '16', '32', '64'], start=1):
    _cell_text(lkpd.cell(i, 0), n)
    _cell_text(lkpd.cell(i, 1), '...')
    _cell_text(lkpd.cell(i, 2), '...')
    _cell_text(lkpd.cell(i, 3), '...')
doc.add_paragraph('Pertanyaan analisis kritis berjenjang:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['(C2 – Memahami) Berdasarkan data, jelaskan dengan kalimatmu sendiri perbedaan pencarian sekuensial dan pencarian biner.',
          '(C3 – Mengaplikasikan) Pilih satu baris data dan tunjukkan langkah pencarian biner secara lengkap, termasuk kartu tengah yang diperiksa.',
          '(C4 – Menganalisis) Bandingkan dua algoritma pada data berukuran 64. Faktor mana yang paling memengaruhi perbedaan jumlah langkah? Gunakan angka dari tabel sebagai bukti.',
          '(C5 – Mengevaluasi) Nilai keandalan data kelompokmu. Jelaskan satu sumber ketidakpastian, pengaruhnya terhadap hasil, dan cara memperbaiki prosedur.']:
    list_para(doc, q, an_num)

doc.add_paragraph('Rubrik Observasi Kinerja Kelompok (skala 1–4):')
doc.add_paragraph('Skor kinerja kelompok = (jumlah skor perolehan ÷ 12) × 100. Observasi dilakukan selama simulasi, analisis, dan presentasi.')
rub = doc.add_table(rows=4, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Aspek', 'Sangat Baik (4)', 'Baik (3)', 'Cukup (2)', 'Perlu Bimbingan (1)'])
for i, row in enumerate([
    ['Kolaborasi', 'Peran terbagi adil; semua anggota aktif, saling membantu, dan menyelesaikan perbedaan secara konstruktif.', 'Sebagian besar anggota aktif; pembagian peran jelas dan kelompok menyelesaikan tugas dengan koordinasi baik.', 'Kontribusi belum merata; satu-dua anggota dominan atau koordinasi sering harus diingatkan.', 'Kelompok pasif; peran tidak jelas atau tugas tidak selesai.'],
    ['Penalaran kritis', 'Data dicatat teliti; perbandingan langkah tepat; pola dijelaskan dengan bukti; ketidakpastian serta perbaikan prosedur dievaluasi logis.', 'Data dan perbandingan umumnya tepat; pola dijelaskan dengan bukti, tetapi evaluasi ketidakpastian belum mendalam.', 'Sebagian data/perbandingan benar; hubungan ukuran data dan jumlah langkah masih umum atau bukti belum konsisten.', 'Data tidak memadai; perbandingan keliru dan simpulan tidak didukung bukti.'],
    ['Komunikasi', 'Gagasan tersusun sistematis; istilah, tabel, data, dan pseudocode digunakan tepat; jawaban terhadap pertanyaan kuat dan santun.', 'Penjelasan jelas dan cukup sistematis; ada kekurangan kecil pada istilah, data, atau respons.', 'Penjelasan terbatas; data kurang terhubung dengan simpulan atau hanya sedikit anggota berbicara.', 'Tidak mampu menjelaskan proses/hasil; komunikasi tidak runtut atau tidak menghargai diskusi.'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

doc.add_paragraph('Rubrik Produk Rancangan Pencarian (skala 1–4):')
doc.add_paragraph('Nilai produk = (jumlah skor perolehan ÷ 12) × 100.')
rub2 = doc.add_table(rows=4, cols=5)
rub2.style = 'Table Grid'
_header_row(rub2, ['Aspek', 'Sangat Baik (4)', 'Baik (3)', 'Cukup (2)', 'Perlu Bimbingan (1)'])
for i, row in enumerate([
    ['Ketepatan konsep', 'Perbedaan sekuensial dan biner sepenuhnya tepat; pseudocode, langkah, dan data konsisten.', 'Konsep utama tepat; terdapat kekurangan kecil yang tidak mengubah simpulan.', 'Konsep sebagian tepat; pseudocode atau data memerlukan perbaikan.', 'Konsep dan pseudocode tidak sesuai atau tidak tersedia.'],
    ['Bukti dan alasan', 'Rancangan membandingkan data kedua algoritma, menyatakan asumsi, serta menjelaskan manfaat dan keterbatasan secara logis.', 'Rancangan didukung data dan alasan yang cukup, tetapi keterbatasan belum jelas.', 'Rancangan memuat data terbatas; alasan masih umum dan belum menunjukkan perbandingan.', 'Rancangan berupa pendapat tanpa data atau alasan.'],
    ['Penyajian', 'Informasi ringkas, sistematis, sangat terbaca, dan dipresentasikan dengan respons berbasis bukti.', 'Informasi jelas dan cukup sistematis; respons terhadap pertanyaan memadai.', 'Tampilan atau alur kurang jelas; respons masih umum.', 'Produk tidak selesai atau tidak dapat dipahami.'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub2.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('(C4 – Menganalisis) Perpustakaan memiliki 200 buku yang tersusun acak di rak dan 200 buku lain yang tersusun berdasarkan nomor katalog secara berurutan. Untuk menemukan satu buku tertentu, pernyataan yang paling tepat adalah ....',
     ['Pencarian biner selalu lebih cepat pada kedua kelompok buku.',
      'Pencarian sekuensial lebih cepat pada buku berurutan karena tidak perlu membagi data.',
      'Pencarian biner hanya dapat dipakai pada buku yang tersusun berurutan, sedangkan pencarian sekuensial dapat dipakai pada keduanya.',
      'Kedua algoritma memerlukan jumlah langkah yang sama pada semua kasus.']),
    ('(C4 – Menganalisis) Sebuah daftar nilai ujian berisi 1.024 entri yang sudah terurut. Dalam kasus terburuk, jumlah langkah maksimum pencarian biner adalah ....',
     ['1.024 langkah, sama seperti pencarian sekuensial.',
      '512 langkah, karena separuh data langsung terbuang.',
      '10 langkah, karena 2 pangkat 10 sama dengan 1.024.',
      '32 langkah, karena akar kuadrat dari 1.024 adalah 32.']),
    ('(C5 – Mengevaluasi) Dua rancangan pencarian dibandingkan untuk data 500 entri yang belum terurut. Rancangan I memakai pencarian sekuensial secara langsung. Rancangan II mengurutkan data terlebih dahulu (memerlukan 500 langkah pengurutan) lalu memakai pencarian biner (maksimum 9 langkah). Evaluasi paling tepat adalah ....',
     ['Rancangan II selalu lebih baik karena pencarian biner lebih cepat.',
      'Rancangan I lebih baik untuk satu kali pencarian karena total langkahnya 500, sedangkan Rancangan II memerlukan 509 langkah; Rancangan II baru menguntungkan bila pencarian dilakukan berulang kali.',
      'Rancangan I lebih buruk karena pencarian sekuensial tidak pernah boleh dipakai.',
      'Kedua rancangan memerlukan langkah yang sama persis.']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: perpustakaan sekolah hendak menata ulang 500 buku yang selama ini tersusun acak agar pencarian buku menjadi lebih cepat. Analisislah dua pilihan penataan itu — membiarkan buku tetap acak dengan pencarian sekuensial, atau mengurutkan buku terlebih dahulu lalu memakai pencarian biner — dengan menghitung total langkah tiap pilihan untuk satu kali pencarian dan untuk pencarian berulang, lalu rekomendasikan pilihan yang paling tepat beserta alasannya.',
          'Studi kasus: sebuah toko daring menyimpan 10.000 data produk yang sudah terurut berdasarkan kode produk, tetapi staf gudang mengeluh pencarian produk baru yang belum masuk katalog sering gagal. Evaluasilah apakah pencarian biner tetap tepat dipakai untuk kedua jenis data itu, jelaskan apa yang terjadi bila pencarian biner dipakai pada data yang belum terurut, dan rancanglah langkah perbaikan agar kedua jenis pencarian berjalan andal.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['C — pencarian biner hanya dapat dipakai pada buku yang tersusun berurutan, sedangkan pencarian sekuensial dapat dipakai pada keduanya.',
          'C — 10 langkah, karena 2 pangkat 10 sama dengan 1.024.',
          'B — rancangan I lebih baik untuk satu kali pencarian karena total langkahnya 500, sedangkan rancangan II memerlukan 509 langkah; rancangan II baru menguntungkan bila pencarian dilakukan berulang kali.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji syarat berlakunya pencarian biner — data harus terurut; pada data acak ia tidak dapat dipakai karena pembagian separuh menjadi tidak bermakna. Soal 2 menguji pemahaman pertumbuhan logaritmik: langkah maksimum pencarian biner adalah logaritma basis dua dari ukuran data, log2 1.024 = 10. Soal 3 menguji evaluasi total biaya: untuk satu kali pencarian, biaya pengurutan harus dihitung (500 + 9 = 509 langkah, lebih besar dari 500 langkah sekuensial), tetapi bila data yang sama dicari berulang kali, biaya pengurutan hanya dibayar sekali dan pencarian biner menjadi jauh lebih cepat.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan konsep syarat terurut, biaya pengurutan, dan jumlah langkah secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi solusi, dan merumuskan rekomendasi yang dapat diterapkan.')
doc.add_paragraph('Pedoman Penskoran, Ketuntasan, dan Tindak Lanjut: Setiap jawaban benar pada tes HOTS bernilai 33; skor maksimum 99, dibulatkan menjadi 100 bila ketiga soal benar. Asumsi ketuntasan adalah 75. Murid dinyatakan tuntas apabila nilai akhir minimal 75; batas ini dapat disesuaikan dengan kebijakan sekolah. Nilai akhir = (40% × nilai produk rancangan pencarian) + (60% × nilai tes HOTS). Komposisi ini merupakan asumsi dan dapat disesuaikan dengan kebijakan sekolah. Murid yang belum tuntas menerima umpan balik pada indikator yang belum dikuasai, memperbaiki pseudocode/LKPD, mengikuti bimbingan terarah, lalu mengerjakan asesmen ulang yang setara. Murid yang telah tuntas memperoleh pengayaan dengan menganalisis pencarian pada data yang lebih besar atau membandingkan pencarian biner dengan pencarian pada struktur data lain.')

# ---------------- tanda tangan ----------------
doc.add_paragraph('')
doc.add_paragraph(f'{KOTA}, ............................')
doc.add_paragraph('Guru Mata Pelajaran')
doc.add_paragraph('')
doc.add_paragraph('')
doc.add_paragraph(GURU)
doc.add_paragraph(f'NIP. {NIP}')
doc.add_paragraph('')
doc.add_paragraph('Catatan: Asumsi ketuntasan 75 dan komposisi nilai 40% produk + 60% tes HOTS (dapat disesuaikan dengan kebijakan sekolah).')

doc.save(OUT)
print('Tersimpan:', OUT)
print('TP:', len(TPS), '| Pertemuan:', N_PERT, '| JP per pertemuan:', JP, '| Total menit/pertemuan:', [j * 45 for j in JP])
