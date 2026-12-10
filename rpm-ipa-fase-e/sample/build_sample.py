#!/usr/bin/env python3
"""Build contoh RPM IPA SMA Fase E (Skill Master RPM SMA).
Sub-materi: Hukum Dasar Kimia (IPA-07) — 3 TP, 3 pertemuan @ 3 JP (45 menit),
model Inquiry Learning. TP dibaca dari references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-IPA-Hukum-Dasar-Kimia.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-IPA-Hukum-Dasar-Kimia.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-IPA-Hukum-Dasar-Kimia.docx')

SUB = 'Hukum Dasar Kimia'
MAT = 'IPA-07'
TOPIK = 'Stoikiometri'
CP = json.load(open(CACHE, encoding='utf-8'))[MAT]['cp_target']
TPS = json.load(open(CACHE, encoding='utf-8'))[MAT]['sub_materi'][SUB]
SEKOLAH = 'SMA Negeri 6 Kendari'
GURU = 'Herwin Hamid, S.Pd., M.Pd.'
NIP = '198204302006041007'
KOTA = 'Kendari'
KELAS = 'X'
FASE = 'Fase E'
N_PERT = 3
JP = [3, 3, 3]  # 3 JP @ 45 menit = 135 menit per pertemuan
MODEL = 'Inquiry Learning'
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Kemandirian', 'Komunikasi'}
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

SUB = 'Hukum Dasar Kimia'
MAT = 'IPA-07'
TOPIK = 'Stoikiometri'
CP = json.load(open(CACHE, encoding='utf-8'))[MAT]['cp_target']
TPS = json.load(open(CACHE, encoding='utf-8'))[MAT]['sub_materi'][SUB]
SEKOLAH = 'SMA Negeri 6 Kendari'
GURU = 'Herwin Hamid, S.Pd., M.Pd.'
NIP = '198204302006041007'
KOTA = 'Kendari'
KELAS = 'X'
FASE = 'Fase E'
N_PERT = 3
JP = [3, 3, 3]  # 3 JP @ 45 menit = 135 menit per pertemuan
MODEL = 'Inquiry Learning'
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Kemandirian', 'Komunikasi'}
BIRU = '2F5597'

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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'IPA'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku X Bab 4 — Hukum Dasar Kimia di Sekitar Kita (§B Empat Hukum Dasar Kimia; §C Hukum Dasar Kimia untuk Menyelesaikan Kasus dalam Kehidupan Sehari-Hari)')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari fenomena reaksi kimia sehari-hari, merancang dan melakukan penyelidikan hukum dasar kimia, lalu menganalisis data dan mengomunikasikan kesimpulan. Guru memfasilitasi dengan pertanyaan pemantik, demonstrasi, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Matematika untuk penguatan perbandingan dan perhitungan stoikiometri; orang tua dilibatkan lewat tugas observasi reaksi kimia di dapur rumah; narasumber dari apotek atau industri pangan bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Laboratorium IPA dan dapur sekolah sebagai arena penyelidikan; kelas ditata berkelompok dengan sudut alat (neraca digital, gelas ukur, tabung reaksi, pembakar spiritus); suasana aman untuk mencoba, salah, dan memperbaiki.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Simulasi PhET untuk reaksi kimia dan hukum dasar kimia, perekaman video reaksi untuk analisis frame demi frame, serta pengolahan data dengan spreadsheet; hasil penyelidikan dipresentasikan lewat slide dan poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid melihat reaksi kimia di dapur (Lampiran 1). Asesmen Formatif: LKPD penyelidikan hukum kekekalan massa dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus penerapan hukum dasar kimia di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis hukum dasar kimia dari data percobaan), Kemandirian (merancang dan melaksanakan penyelidikan secara mandiri), dan Komunikasi (menyampaikan argumen ilmiah).')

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

G1 = ['"Anak-anak, perhatikan video lilin yang menyala di dalam stoples tertutup ini. Apa yang terjadi pada massanya setelah lilin padam?"',
      '"Coba kalian amati: apakah massa benda berubah setelah terjadi reaksi kimia?"',
      '"Hari ini kita menyelidiki hukum dasar kimia. Siapa yang mau menebak apa yang tetap dan apa yang berubah dalam reaksi kimia?"']
M1 = ['Murid mengamati video dan menyampaikan dugaan awal tentang massa zat sebelum dan sesudah reaksi.',
      'Murid berdiskusi tentang pengalaman sehari-hari, misalnya memasak dan pembakaran.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 3 JP) — Hukum Kekekalan Massa (Lavoisier)', [
    ('Kegiatan Pendahuluan', [
        (15, 'Sintaks 1 — Orientasi: guru menampilkan fenomena pembakaran lilin dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang massa zat sebelum dan sesudah reaksi kimia.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: apakah massa zat sebelum reaksi sama dengan sesudah reaksi?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan jawaban sementara tentang kekekalan massa.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: massa zat bertambah, berkurang, atau tetap setelah bereaksi?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang kekekalan massa dalam reaksi kimia.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Merancang penyelidikan: murid merancang percobaan penimbangan reaksi dalam sistem tertutup.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Alat apa saja yang kalian butuhkan? Bagaimana cara memastikan tidak ada zat yang lolos?"',
          '"Guru memeriksa rancangan tiap kelompok dan memberi masukan."'],
         ['Murid menyusun langkah kerja penyelidikan dan membagi peran dalam kelompok.',
          'Murid menyiapkan alat dan bahan: neraca digital, tabung reaksi, larutan, dan wadah tertutup.'],
         '(kolaborasi, kemandirian)'),
        (35, 'Sintaks 4 (lanjutan) — Melakukan penyelidikan: murid menimbang pereaksi dan hasil reaksi dalam sistem tertutup.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Catat data kalian dengan teliti di LKPD. Perhatikan satuan dan angka pentingnya."',
          '"Guru berkeliling, mengamati cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid melakukan percobaan dan mencatat data massa pada tabel LKPD.',
          'Murid mengulang pengukuran untuk memastikan data dapat dipercaya.'],
         '(kolaborasi, kemandirian, kesehatan)'),
        (15, 'Sintaks 5 — Menganalisis data: murid membandingkan massa sebelum dan sesudah reaksi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Dari data kalian, bagaimana massa sebelum dan sesudah reaksi?"',
          '"Guru membimbing murid merumuskan Hukum Kekekalan Massa (Lavoisier)."'],
         ['Murid mengolah data dan menganalisis pola hubungan massa pereaksi dan hasil reaksi.',
          'Murid membandingkan hasil kelompoknya dengan kelompok lain.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan Hukum Kekekalan Massa; asesmen formatif (exit ticket) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: satu soal singkat tentang massa sebelum dan sesudah reaksi."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 3 JP) — Hukum Perbandingan Tetap (Proust) dan Hukum Perbandingan Berganda (Dalton)', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat demonstrasi penimbangan reaksi sederhana.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat Hukum Lavoisier? Perhatikan penimbangan reaksi ini."',
          '"Guru mengaitkan demonstrasi dengan massa yang tetap dalam reaksi kimia."'],
         ['Murid mengamati demonstrasi dan menjelaskan hukum kekekalan massa.',
          'Murid menyampaikan contoh reaksi kimia dari kehidupan sehari-hari.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 4 (lanjutan) — Melanjutkan penyelidikan: murid menyelesaikan analisis data pertemuan 1 dan merumuskan Hukum Lavoisier secara utuh.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lengkapi analisis data kalian, lalu tuliskan rumusan Hukum Lavoisier dengan kata-kata kalian sendiri."',
          '"Guru memeriksa rumusan tiap kelompok dan meluruskan miskonsepsi."'],
         ['Murid menyelesaikan tabel data dan menuliskan rumusan Hukum Kekekalan Massa.',
          'Murid mempresentasikan hasil analisis kelompoknya.'],
         '(penalaran kritis, komunikasi)'),
        (30, 'Sintaks 5 — Menganalisis data: murid menganalisis data komposisi senyawa dari berbagai sumber.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bandingkan data ini: air dari sumur, dari laut, dan dari laboratorium. Bagaimana perbandingan massa hidrogen dan oksigennya?"',
          '"Guru membimbing murid menemukan pola perbandingan tetap (Proust)."'],
         ['Murid mengolah data komposisi senyawa dan menemukan pola perbandingan tetap.',
          'Murid berdiskusi tentang data senyawa karbon monoksida dan karbon dioksida untuk menemukan perbandingan berganda (Dalton).'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang perbandingan massa unsur dalam senyawa.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apakah perbandingan massa unsur dalam suatu senyawa selalu sama, dari mana pun senyawa itu berasal?"',
          '"Guru memperkenalkan hukum perbandingan tetap dan perbandingan berganda."'],
         ['Murid merumuskan pertanyaan tentang perbandingan massa unsur dalam senyawa.',
          'Murid mencoba memprediksi perbandingan massa pada senyawa lain.'],
         '(penalaran kritis, kemandirian)'),
        (25, 'Sintaks 4 — Mengumpulkan data: murid menghitung perbandingan massa unsur dalam beberapa senyawa.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Hitung perbandingan massa hidrogen dan oksigen dalam air, lalu bandingkan dengan hidrogen peroksida."',
          '"Guru memberi umpan balik atas perhitungan tiap kelompok."'],
         ['Murid menghitung perbandingan massa unsur dalam berbagai senyawa.',
          'Murid membandingkan hasilnya dengan kelompok lain dan memperbaikinya.'],
         '(kolaborasi, penalaran kritis)'),
        (10, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan temuan perbandingan tetap dan berganda.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan temuannya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan rumusan Hukum Proust dan Hukum Dalton."'],
         ['Murid mempresentasikan temuan analisis data komposisi senyawa.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan Hukum Proust dan Hukum Dalton; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan tiga hukum dasar kimia yang sudah kita pelajari dan bunyinya masing-masing."',
          '"Guru memberikan kuis singkat: menentukan perbandingan massa unsur dalam senyawa."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 3 JP) — Hukum Perbandingan Volume (Gay-Lussac), Hipotesis Avogadro, dan Penerapan', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan video reaksi gas hidrogen dan oksigen membentuk air dan mengaitkannya dengan volume gas.',
         'MEMAHAMI — BERKESADARAN',
         ['"Perhatikan reaksi gas ini: 2 liter hidrogen bereaksi dengan 1 liter oksigen. Berapa liter uap air yang terbentuk?"',
          '"Guru menyampaikan tujuan: menganalisis hukum perbandingan volume."'],
         ['Murid mengamati video dan menyampaikan dugaan tentang volume gas hasil reaksi.',
          'Murid mengaitkan peristiwa dengan pengalaman memasak memakai gas.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 5 — Menganalisis data: murid menganalisis data volume gas dalam berbagai reaksi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bandingkan data volume gas-gas ini. Apa polanya?"',
          '"Guru membimbing murid merumuskan Hukum Gay-Lussac dan hipotesis Avogadro."'],
         ['Murid mengolah data volume gas dan menemukan pola perbandingan bilangan bulat sederhana.',
          'Murid memeriksa hasil analisisnya bersama kelompok.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan rumusan Hukum Gay-Lussac.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan rumusan kalian: bagaimana volume gas pereaksi dan hasil reaksi berhubungan?"',
          '"Guru memandu kelas menilai rumusan tiap kelompok."'],
         ['Murid mempresentasikan rumusan Hukum Gay-Lussac dan hipotesis Avogadro.',
          'Murid lain memberikan masukan dan menilai rumusan teman.'],
         '(komunikasi, kolaborasi)'),
        (25, 'Sintaks 5 (lanjutan) — Menganalisis data: murid menerapkan keempat hukum dasar kimia pada kasus kehidupan sehari-hari.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Mengapa komposisi obat harus tepat? Hukum dasar kimia apa yang menjaminnya?"',
          '"Guru membimbing murid menghubungkan hukum dasar kimia dengan dosis obat dan resep masakan."'],
         ['Murid menganalisis kasus dosis obat dan resep masakan dengan hukum dasar kimia.',
          'Murid menghitung kebutuhan bahan berdasarkan hukum perbandingan tetap.'],
         '(penalaran kritis, kemandirian)'),
        (10, 'Sintaks 6 (lanjutan) — Diskusi evaluasi: kelas mengevaluasi penerapan hukum dasar kimia yang paling relevan bagi kehidupan.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Hukum dasar kimia mana yang paling sering kalian jumpai dalam kehidupan sehari-hari? Mengapa?"',
          '"Guru menegaskan keterkaitan keempat hukum dasar kimia."'],
         ['Murid mengevaluasi penerapan hukum dasar kimia dalam kehidupan sehari-hari.',
          'Murid menyepakati contoh penerapan terbaik untuk dipresentasikan.'],
         '(penalaran kritis, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: bagaimana hukum dasar kimia membantu kalian memahami dunia?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen belajar kimia di jurnal refleksi.'],
         '(kemandirian, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid melihat reaksi kimia di dapur.',
             'Asesmen Formatif: LKPD penyelidikan hukum kekekalan massa dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus penerapan hukum dasar kimia.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Ketika ibu memasak nasi, apakah massa beras dan air yang dimasukkan sama dengan massa nasi yang dihasilkan? Mengapa?',
          'Sebuah lilin dibakar hingga habis. Ke mana perginya lilin itu? Apakah massanya hilang begitu saja?',
          'Obat yang dijual di apotek selalu memiliki komposisi yang sama, dari mana pun obat itu dibuat. Menurut kalian, mengapa hal itu bisa terjadi?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menyelidiki Hukum Kekekalan Massa', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: X  Tanggal: __________')
doc.add_paragraph('Tujuan: Menyelidiki hukum kekekalan massa (Lavoisier) melalui percobaan reaksi dalam sistem tertutup.')
doc.add_paragraph('Alat dan bahan: neraca digital, tabung reaksi, gelas kimia, larutan natrium hidroksida, larutan tembaga(II) sulfat, dan wadah tertutup.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Timbang wadah tertutup berisi kedua larutan yang belum dicampurkan, lalu catat massanya.',
          'Campurkan kedua larutan di dalam wadah tertutup, amati perubahan yang terjadi, lalu timbang kembali wadah itu.',
          'Ulangi percobaan dengan jumlah larutan yang berbeda.',
          'Catat semua hasil penimbangan pada tabel pengamatan.',
          'Bandingkan massa sebelum dan sesudah reaksi, lalu tarik kesimpulan.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Massa sebelum reaksi (g)', 'Massa sesudah reaksi (g)', 'Selisih (g)'])
for i in range(1, 5):
    _cell_text(lkpd.cell(i, 0), str(i))
    _cell_text(lkpd.cell(i, 1), '...')
    _cell_text(lkpd.cell(i, 2), '...')
    _cell_text(lkpd.cell(i, 3), '...')
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan data kalian, bagaimana massa sebelum dan sesudah reaksi? Apa kesimpulannya?',
          'Mengapa percobaan ini harus dilakukan dalam wadah tertutup? Apa yang terjadi bila wadahnya terbuka?',
          'Tuliskan rumusan Hukum Kekekalan Massa berdasarkan hasil penyelidikan kalian, dan jelaskan satu contoh penerapannya dalam kehidupan sehari-hari.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan manipulasi alat', 'Menggunakan alat dengan benar dan aman', 'Menggunakan alat dengan benar, kadang perlu diingatkan', 'Sering salah memakai alat', 'Menggunakan alat dengan cara yang membahayakan'],
    ['Ketepatan analisis data', 'Analisis data benar, lengkap, dan disertai alasan', 'Analisis data benar tetapi kurang lengkap', 'Analisis data sebagian benar', 'Tidak dapat menganalisis data'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan kimia.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Sebanyak 10 gram kalsium karbonat dipanaskan hingga terurai sempurna menjadi kalsium oksida dan karbon dioksida. Massa kalsium oksida yang dihasilkan 5,6 gram. Massa karbon dioksida yang dihasilkan adalah ....',
     ['4,4 gram', '5,6 gram', '10 gram', '15,6 gram']),
    ('Air (H2O) yang berasal dari sumur, laut, dan laboratorium selalu mengandung hidrogen dan oksigen dengan perbandingan massa 1 : 8. Fakta ini merupakan contoh penerapan hukum ....',
     ['kekekalan massa (Lavoisier)', 'perbandingan tetap (Proust)', 'perbandingan berganda (Dalton)', 'perbandingan volume (Gay-Lussac)']),
    ('Pada suhu dan tekanan yang sama, 2 liter gas hidrogen bereaksi dengan 1 liter gas oksigen menghasilkan 2 liter uap air. Pernyataan yang paling tepat menjelaskan hal ini adalah ....',
     ['Massa gas hidrogen sama dengan massa gas oksigen',
      'Volume gas-gas yang bereaksi dan hasil reaksi berbanding sebagai bilangan bulat sederhana',
      'Jumlah molekul hidrogen sama dengan jumlah molekul uap air',
      'Massa uap air yang terbentuk sama dengan massa oksigen']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: sebuah pabrik obat memproduksi tablet parasetamol. Setiap tablet harus mengandung parasetamol dan bahan tambahan dengan komposisi yang persis sama. Analisislah kasus ini dengan hukum dasar kimia: hukum apa saja yang menjamin komposisi tablet selalu sama, apa akibatnya bila perbandingan bahan berubah, dan rancangan pengendalian mutu apa yang dapat diterapkan pabrik itu?',
          'Studi kasus: seorang koki membuat kue dengan resep yang sama setiap hari, tetapi suatu hari kuenya gagal mengembang. Evaluasilah kasus ini dari sudut pandang hukum dasar kimia: bagaimana perbandingan bahan memengaruhi hasil reaksi, mengapa penimbangan yang tepat penting, dan rekomendasi apa yang dapat diberikan agar kue selalu berhasil?']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['A — 4,4 gram (massa hasil reaksi = massa pereaksi; 10 − 5,6 = 4,4 gram).',
          'B — perbandingan tetap (Proust): perbandingan massa unsur dalam suatu senyawa selalu tetap.',
          'B — volume gas-gas yang bereaksi dan hasil reaksi berbanding sebagai bilangan bulat sederhana (Hukum Gay-Lussac).']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji penerapan langsung Hukum Kekekalan Massa. Soal 2 menguji pemahaman Hukum Perbandingan Tetap. Soal 3 menguji pemahaman Hukum Perbandingan Volume — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan rumus.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan konsep hukum dasar kimia secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi solusi, dan merumuskan rekomendasi yang dapat diterapkan.')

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
