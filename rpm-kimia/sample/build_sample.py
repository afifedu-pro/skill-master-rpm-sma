#!/usr/bin/env python3
"""Build contoh RPM Kimia SMA Fase F (Skill Master RPM SMA v1.0).
Sub-materi: Faktor yang Memengaruhi Laju Reaksi (KIM-04) — 4 TP, 4 pertemuan @ 3 JP (45 menit),
model Inquiry Learning. TP dibaca dari references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Kimia-Faktor-Laju-Reaksi.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Kimia-Faktor-Laju-Reaksi.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-Kimia-Faktor-Laju-Reaksi.docx')

SUB = 'Faktor yang Memengaruhi Laju Reaksi'
MAT = 'KIM-04'
TOPIK = 'Laju Reaksi'
CP = json.load(open(CACHE, encoding='utf-8'))[MAT]['cp_target']
TPS = json.load(open(CACHE, encoding='utf-8'))[MAT]['sub_materi'][SUB]
SEKOLAH = '[Nama SMA]'
GURU = '[Nama Guru, Gelar]'
NIP = '[NIP/NIPPPK]'
KOTA = '[Kota]'
KELAS = 'XI'
FASE = 'Fase F'
N_PERT = 4
JP = [3, 3, 3, 3]  # 3 JP @ 45 menit = 135 menit per pertemuan
MODEL = 'Inquiry Learning'
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Kolaborasi', 'Komunikasi', 'Kemandirian'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Kimia'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku XI Bab 6 — Kinetika Kimia')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari fenomena laju reaksi sehari-hari, merancang dan melakukan penyelidikan pengaruh konsentrasi, suhu, luas permukaan, dan katalis, lalu menganalisis data dan mengomunikasikan kesimpulan berdasarkan teori tumbukan. Guru memfasilitasi dengan pertanyaan pemantik, demonstrasi, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Biologi untuk kaitan laju reaksi dengan metabolisme dan pengawetan makanan; orang tua dilibatkan lewat tugas observasi laju reaksi di dapur rumah (misalnya pelarutan gula dan pemasakan); narasumber dari apotek atau industri pangan bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Laboratorium Kimia sebagai arena penyelidikan; kelas ditata berkelompok dengan sudut alat (tabung reaksi, gelas ukur, stopwatch, termometer, neraca); keselamatan kerja laboratorium ditegakkan (kacamata pelindung, sarung tangan, dan penanganan asam sesuai prosedur).')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Simulasi PhET untuk teori tumbukan dan laju reaksi, perekaman video reaksi untuk mengukur waktu reaksi, serta pengolahan data dengan spreadsheet; hasil penyelidikan dipresentasikan lewat slide dan poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid dengan reaksi cepat dan lambat (Lampiran 1). Asesmen Formatif: LKPD penyelidikan faktor laju reaksi dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus pengawetan makanan dan katalis di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis pengaruh tiap faktor terhadap laju reaksi dari data), Kolaborasi (penyelidikan dan presentasi kelompok), Komunikasi (menyampaikan argumen ilmiah), dan Kemandirian (merancang dan melaksanakan penyelidikan secara mandiri).')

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

G1 = ['"Anak-anak, perhatikan dua video ini: kembang api yang menyala sekejap dan besi pagar yang berkarat perlahan. Mengapa ada reaksi yang sangat cepat dan ada yang sangat lambat?"',
      '"Coba kalian amati: apa yang terjadi ketika pita magnesium dimasukkan ke dalam larutan asam?"',
      '"Hari ini kita menyelidiki apa saja yang memengaruhi cepat lambatnya suatu reaksi. Siapa yang mau menebak faktor-faktornya?"']
M1 = ['Murid mengamati video dan menyampaikan dugaan awal tentang perbedaan cepat lambatnya reaksi.',
      'Murid berdiskusi tentang pengalaman sehari-hari dengan reaksi cepat dan lambat di dapur dan lingkungan rumah.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 3 JP) — Konsep Laju Reaksi dan Teori Tumbukan', [
    ('Kegiatan Pendahuluan', [
        (15, 'Sintaks 1 — Orientasi: guru menampilkan fenomena reaksi cepat dan lambat serta menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang faktor yang memengaruhi cepat lambatnya reaksi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: mengapa reaksi yang satu cepat dan yang lain lambat?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan tentang pengaruh konsentrasi terhadap laju reaksi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: bila larutan asamnya lebih pekat, pita magnesium habis lebih cepat atau lebih lambat?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang pengaruh konsentrasi terhadap laju reaksi.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Merancang penyelidikan: murid merancang percobaan pita magnesium dengan larutan asam berbagai konsentrasi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Variabel apa yang kalian ubah, yang kalian ukur, dan yang kalian jaga tetap?"',
          '"Guru memeriksa rancangan tiap kelompok dan memberi masukan, termasuk aspek keselamatan."'],
         ['Murid menyusun langkah kerja penyelidikan dan membagi peran dalam kelompok.',
          'Murid menyiapkan alat dan bahan: pita magnesium, larutan HCl berbagai konsentrasi, stopwatch, dan gelas ukur.'],
         '(kolaborasi, kemandirian)'),
        (35, 'Sintaks 4 (lanjutan) — Melakukan penyelidikan: murid mengukur waktu habisnya pita magnesium pada berbagai konsentrasi HCl.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Catat waktu reaksi kalian dengan teliti di LKPD. Perhatikan keselamatan saat menuang asam."',
          '"Guru berkeliling, mengamati cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid melakukan percobaan dan mencatat waktu reaksi pada tabel LKPD.',
          'Murid mengulang pengukuran untuk memastikan data dapat dipercaya.'],
         '(kolaborasi, kemandirian, kesehatan)'),
        (15, 'Sintaks 5 — Menganalisis data: murid mengolah data waktu reaksi menjadi grafik dan mengaitkannya dengan teori tumbukan.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Dari data kalian, bagaimana hubungan konsentrasi asam dengan cepat lambatnya reaksi?"',
          '"Guru membimbing murid menjelaskan hasil dengan teori tumbukan."'],
         ['Murid membuat grafik dan menganalisis pola hubungan konsentrasi dan laju reaksi.',
          'Murid membandingkan hasil kelompoknya dengan kelompok lain.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan pengaruh konsentrasi terhadap laju reaksi; asesmen formatif (exit ticket) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: satu soal singkat tentang pengaruh konsentrasi terhadap laju reaksi."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 3 JP) — Pengaruh Konsentrasi dan Suhu terhadap Laju Reaksi', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat demonstrasi pelarutan gula pada air dingin dan air panas.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat pengaruh konsentrasi? Sekarang perhatikan: gula lebih cepat larut di air panas atau air dingin?"',
          '"Guru mengaitkan demonstrasi dengan pengaruh suhu terhadap laju reaksi."'],
         ['Murid mengamati demonstrasi dan menjelaskan dugaan tentang pengaruh suhu.',
          'Murid menyampaikan contoh pengaruh suhu dari kehidupan sehari-hari.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 4 (lanjutan) — Melanjutkan penyelidikan: murid menyelesaikan analisis data pertemuan 1 dan merumuskan pengaruh konsentrasi secara utuh.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lengkapi analisis data kalian, lalu tuliskan rumusan pengaruh konsentrasi dengan kata-kata kalian sendiri."',
          '"Guru memeriksa rumusan tiap kelompok dan meluruskan miskonsepsi."'],
         ['Murid menyelesaikan grafik dan menuliskan rumusan pengaruh konsentrasi terhadap laju reaksi.',
          'Murid mempresentasikan hasil analisis kelompoknya.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 5 — Menganalisis data: murid menganalisis pengaruh suhu berdasarkan teori tumbukan dan energi aktivasi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Mengapa reaksi berjalan lebih cepat pada suhu yang lebih tinggi? Apa yang terjadi pada partikelnya?"',
          '"Guru menampilkan simulasi tumbukan partikel pada berbagai suhu."'],
         ['Murid menjelaskan pengaruh suhu terhadap energi kinetik partikel dan frekuensi tumbukan efektif.',
          'Murid berdiskusi tentang konsep energi aktivasi.'],
         '(penalaran kritis, kolaborasi)'),
        (25, 'Sintaks 4 — Mengumpulkan data: murid melakukan percobaan reaksi pada berbagai suhu.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Ukur waktu reaksi pada suhu 30, 40, dan 50 derajat Celsius. Jaga konsentrasi dan jumlah zatnya tetap."',
          '"Guru memastikan tiap kelompok mengendalikan variabel dan bekerja dengan aman."'],
         ['Murid melakukan percobaan pada berbagai suhu dan mencatat waktu reaksi.',
          'Murid membandingkan hasil pengukuran antar kelompok.'],
         '(kolaborasi, kemandirian, kesehatan)'),
        (20, 'Sintaks 5 — Menganalisis data: murid mengolah data suhu menjadi grafik waktu reaksi terhadap suhu.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Dari grafik kalian, bagaimana pola pengaruh suhu terhadap laju reaksi?"',
          '"Guru membimbing murid merumuskan pengaruh suhu berdasarkan teori tumbukan."'],
         ['Murid membuat grafik dan menganalisis pola hubungan suhu dan laju reaksi.',
          'Murid memeriksa kewajaran hasil pengukuran (satuan dan orde besar).'],
         '(penalaran kritis, kemandirian)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan hasil penyelidikan suhu.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan hasil penyelidikan suhunya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan kaitan suhu, energi kinetik, dan tumbukan efektif."'],
         ['Murid mempresentasikan hasil penyelidikan pengaruh suhu.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan pengaruh konsentrasi dan suhu terhadap laju reaksi; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan dua faktor laju reaksi yang sudah kita pelajari dan jelaskan masing-masing dengan teori tumbukan."',
          '"Guru memberikan kuis singkat: membandingkan laju reaksi pada dua kondisi berbeda."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 3 JP) — Pengaruh Luas Permukaan dan Katalis terhadap Laju Reaksi', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan video knalpot kendaraan dan mengaitkannya dengan katalis, serta contoh gula batu dan gula pasir.',
         'MEMAHAMI — BERKESADARAN',
         ['"Mengapa gula pasir lebih cepat larut daripada gula batu? Dan apa fungsi katalis pada knalpot kendaraan?"',
          '"Guru menyampaikan tujuan: menyelidiki pengaruh luas permukaan dan katalis."'],
         ['Murid mengamati contoh dan menyampaikan dugaan tentang luas permukaan dan katalis.',
          'Murid mengaitkan peristiwa dengan pengalaman di dapur dan kendaraan.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 4 — Mengumpulkan data: murid melakukan percobaan pengaruh luas permukaan (serbuk dan bongkahan kapur dengan HCl) dan katalis (penguraian H2O2 dengan dan tanpa MnO2).',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Bandingkan waktu reaksi kapur serbuk dan kapur bongkahan. Apa yang berbeda pada permukaannya?"',
          '"Guru memastikan tiap kelompok bekerja aman dan mencatat data dengan teliti."'],
         ['Murid melakukan percobaan luas permukaan dan katalis serta mencatat waktu reaksi.',
          'Murid mengamati perbedaan kecepatan munculnya gelembung gas.'],
         '(kolaborasi, kemandirian, kesehatan)'),
        (25, 'Sintaks 4 (lanjutan) — Melanjutkan penyelidikan katalis: murid mengulang percobaan dengan jumlah katalis berbeda dan mencatat hasilnya.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Apakah katalis ikut habis dalam reaksi? Bagaimana kalian membuktikannya?"',
          '"Guru membimbing murid membedakan katalis dengan reaktan."'],
         ['Murid mengulang percobaan katalis dan mencatat hasil pengamatan.',
          'Murid memeriksa apakah katalis berubah setelah reaksi.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 5 — Menganalisis data: murid menjelaskan keempat faktor laju reaksi dengan teori tumbukan.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Jelaskan keempat faktor yang kita pelajari dengan satu teori yang sama: teori tumbukan."',
          '"Guru membimbing murid menyusun peta konsep keempat faktor laju reaksi."'],
         ['Murid menyusun peta konsep pengaruh konsentrasi, suhu, luas permukaan, dan katalis.',
          'Murid memeriksa konsistensi penjelasan tiap faktor dengan teori tumbukan.'],
         '(penalaran kritis, kemandirian)'),
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan untuk merancang percobaan sendiri pada pertemuan berikutnya.',
         'MEMAHAMI — BERKESADARAN',
         ['"Faktor mana yang paling menarik untuk kalian uji sendiri? Apa yang ingin kalian buktikan?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diuji."'],
         ['Murid merumuskan pertanyaan untuk rancangan percobaan kelompoknya.',
          'Murid memilih satu faktor untuk diuji pada pertemuan berikutnya.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan rancangan percobaan awalnya.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan rancangannya? Kelompok lain silakan menanggapi."',
          '"Guru memberi masukan atas rancangan tiap kelompok."'],
         ['Murid mempresentasikan rancangan percobaan kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan pengaruh luas permukaan dan katalis; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang katalis setelah percobaan ini?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 3 JP) — Evaluasi: Merancang Percobaan Laju Reaksi', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan data pengawetan makanan dan mengaitkannya dengan laju reaksi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Mengapa makanan lebih awet di kulkas daripada di suhu ruang? Apa kaitannya dengan laju reaksi?"',
          '"Guru menyampaikan tujuan: mengevaluasi pemahaman lewat perancangan percobaan."'],
         ['Murid mengamati data dan menyampaikan pendapat tentang kaitan suhu dan pembusukan makanan.',
          'Murid mengaitkan data dengan faktor-faktor laju reaksi yang sudah dipelajari.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 5 — Menganalisis data: murid menyusun rancangan percobaan lengkap untuk menguji satu faktor laju reaksi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Tuliskan variabel bebas, variabel terikat, dan variabel kontrol rancangan kalian. Bagaimana cara mengukurnya?"',
          '"Guru membimbing murid menyusun prosedur yang runtut dan aman."'],
         ['Murid menyusun rancangan percobaan lengkap dengan variabel dan prosedur.',
          'Murid menyiapkan tabel pengamatan untuk rancangannya.'],
         '(penalaran kritis, kemandirian)'),
        (25, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan rancangan percobaan dan menanggapi rancangan kelompok lain.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan rancangan kalian: apa yang diuji, bagaimana mengukurnya, dan apa yang kalian prediksi?"',
          '"Guru memandu kelas menilai rancangan tiap kelompok."'],
         ['Murid mempresentasikan rancangan percobaan kelompoknya.',
          'Murid lain memberikan masukan dan menilai rancangan teman.'],
         '(komunikasi, kolaborasi, kewargaan)'),
        (30, 'Sintaks 6 (lanjutan) — Diskusi evaluasi: kelas mengevaluasi rancangan terbaik berdasarkan teori tumbukan.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Rancangan mana yang paling baik menurut teori tumbukan? Mengapa?"',
          '"Guru menegaskan kriteria evaluasi: ketepatan variabel, keamanan, dan kejelasan pengukuran."'],
         ['Murid mengevaluasi rancangan kelompok lain dengan kriteria yang disepakati.',
          'Murid menyepakati rancangan terbaik untuk dilaksanakan di pertemuan praktikum berikutnya.'],
         '(penalaran kritis, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: bagaimana kalian memanfaatkan pemahaman laju reaksi dalam kehidupan sehari-hari?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen memanfaatkan pemahaman laju reaksi di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid dengan reaksi cepat dan lambat.',
             'Asesmen Formatif: LKPD penyelidikan faktor laju reaksi dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus pengawetan makanan dan katalis.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Mengapa besi pagar berkarat perlahan selama berbulan-bulan, sedangkan kembang api menyala habis dalam hitungan detik?',
          'Gula pasir lebih cepat larut dalam teh panas daripada dalam teh dingin. Menurut kalian, apa yang memengaruhi cepat lambatnya peristiwa itu?',
          'Mengapa makanan lebih cepat basi bila dibiarkan di suhu ruang daripada disimpan di dalam kulkas?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menyelidiki Faktor yang Memengaruhi Laju Reaksi', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: XI  Tanggal: __________')
doc.add_paragraph('Tujuan: Menyelidiki pengaruh konsentrasi, suhu, luas permukaan, dan katalis terhadap laju reaksi melalui percobaan pita magnesium dengan larutan asam, serta penguraian hidrogen peroksida.')
doc.add_paragraph('Alat dan bahan: pita magnesium, larutan HCl berbagai konsentrasi, serbuk dan bongkahan kapur, larutan H2O2, serbuk MnO2, tabung reaksi, gelas ukur, stopwatch, termometer, dan kacamata pelindung.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Siapkan larutan HCl dengan konsentrasi 0,5 M, 1 M, dan 2 M pada tiga gelas ukur yang berbeda.',
          'Masukkan pita magnesium yang sama panjang ke dalam tiap larutan, lalu catat waktu sampai pita magnesium habis bereaksi.',
          'Ulangi percobaan pada suhu 30, 40, dan 50 derajat Celsius dengan konsentrasi HCl yang sama.',
          'Bandingkan waktu reaksi kapur serbuk dan kapur bongkahan dengan massa yang sama dalam larutan HCl.',
          'Teteskan larutan H2O2 ke dalam dua tabung reaksi; tambahkan serbuk MnO2 pada salah satunya dan bandingkan kecepatan munculnya gelembung gas.',
          'Catat semua hasil pengamatan pada tabel, buat grafik, lalu tarik kesimpulan.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Kondisi percobaan', 'Waktu reaksi (detik)', 'Laju reaksi (relatif)'])
for i in range(1, 5):
    _cell_text(lkpd.cell(i, 0), str(i))
    _cell_text(lkpd.cell(i, 1), '...')
    _cell_text(lkpd.cell(i, 2), '...')
    _cell_text(lkpd.cell(i, 3), '...')
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan data percobaan, bagaimana pengaruh konsentrasi HCl terhadap laju reaksi pita magnesium? Jelaskan dengan teori tumbukan.',
          'Berdasarkan data percobaan suhu, bagaimana pengaruh suhu terhadap laju reaksi? Apa yang terjadi pada partikel saat suhu dinaikkan?',
          'Mengapa kapur serbuk bereaksi lebih cepat daripada kapur bongkahan? Jelaskan dengan konsep luas permukaan sentuh.',
          'Apa peran MnO2 dalam penguraian H2O2? Apakah MnO2 ikut habis dalam reaksi? Jelaskan.']:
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
    ('Sebuah percobaan mereaksikan pita magnesium dengan larutan HCl. Bila konsentrasi HCl digandakan sedangkan suhu dan ukuran pita magnesium tetap, laju reaksi akan ....',
     ['tetap karena jumlah magnesium tidak berubah', 'bertambah karena tumbukan efektif antar partikel lebih sering terjadi', 'berkurang karena larutan menjadi lebih pekat', 'tetap karena katalis tidak ditambahkan']),
    ('Perhatikan data waktu reaksi berikut. Pita magnesium yang sama habis bereaksi dalam 120 detik pada HCl 0,5 M, 60 detik pada HCl 1 M, dan 30 detik pada HCl 2 M. Kesimpulan yang paling tepat dari data tersebut adalah ....',
     ['laju reaksi berbanding lurus dengan konsentrasi HCl', 'laju reaksi berbanding terbalik dengan konsentrasi HCl', 'laju reaksi tidak dipengaruhi konsentrasi HCl', 'laju reaksi hanya dipengaruhi suhu']),
    ('Makanan lebih cepat basi bila dibiarkan di suhu ruang daripada disimpan di dalam kulkas. Penjelasan yang paling tepat berdasarkan teori tumbukan adalah ....',
     ['suhu rendah membuat bakteri tidak dapat hidup sama sekali',
      'pada suhu tinggi, energi kinetik partikel bertambah sehingga tumbukan efektif lebih sering terjadi dan reaksi pembusukan berjalan lebih cepat',
      'suhu ruang mengandung lebih banyak oksigen daripada kulkas',
      'kulkas menambah katalis yang menghentikan reaksi pembusukan']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: sebuah usaha makanan ringan mengawetkan produknya dengan tiga cara sekaligus — menyimpan di ruang berpendingin, mengemas dalam kemasan kedap udara, dan mengeringkan bahan baku sebelum diolah. Analisislah ketiga cara pengawetan itu dengan faktor-faktor yang memengaruhi laju reaksi, lalu susunlah rekomendasi tambahan agar produk lebih awet tanpa menambah bahan pengawet kimia.',
          'Studi kasus: knalpot kendaraan bermotor dilengkapi katalis yang mengubah gas buang beracun menjadi gas yang lebih aman. Evaluasilah peran katalis tersebut dari sudut pandang laju reaksi dan energi aktivasi, lalu susunlah rekomendasi perawatan agar katalis pada knalpot tetap bekerja optimal.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — bertambah karena tumbukan efektif antar partikel lebih sering terjadi (konsentrasi lebih besar berarti jumlah partikel per satuan volume lebih banyak).',
          'A — laju reaksi berbanding lurus dengan konsentrasi HCl (waktu reaksi menjadi setengahnya setiap kali konsentrasi digandakan).',
          'B — pada suhu tinggi, energi kinetik partikel bertambah sehingga tumbukan efektif lebih sering terjadi dan reaksi pembusukan berjalan lebih cepat.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji pemahaman pengaruh konsentrasi melalui teori tumbukan. Soal 2 menguji kemampuan membaca pola data waktu reaksi dan menarik kesimpulan kuantitatif. Soal 3 menguji penerapan teori tumbukan pada fenomena sehari-hari — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan faktor laju reaksi.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan konsep faktor laju reaksi dan teori tumbukan secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi solusi, dan merumuskan rekomendasi yang dapat diterapkan.')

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
