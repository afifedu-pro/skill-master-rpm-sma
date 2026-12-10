#!/usr/bin/env python3
"""Build contoh RPM Fisika SMA Fase F (Skill Master RPM SMA v1.0).
Sub-materi: Hukum Newton & Jenis Gaya (FIS-01) — 4 TP, 4 pertemuan @ 3 JP (45 menit),
model Inquiry Learning. TP dibaca dari references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Fisika-Hukum-Newton-Jenis-Gaya.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Fisika-Hukum-Newton-Jenis-Gaya.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-Fisika-Hukum-Newton-Jenis-Gaya.docx')

SUB = 'Hukum Newton & Jenis Gaya'
MAT = 'FIS-01'
TOPIK = 'Hubungan Gerak dan Gaya'
CP = json.load(open(CACHE, encoding='utf-8'))[MAT]['cp_target']
TPS = json.load(open(CACHE, encoding='utf-8'))[MAT]['sub_materi'][SUB]
SEKOLAH = 'SMA Negeri 6 Kendari'
GURU = 'Herwin Hamid, S.Pd., M.Pd.'
NIP = '198204302006041007'
KOTA = 'Kendari'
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Fisika'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku XI Bab 3 — Dinamika Gerak Partikel')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari fenomena gerak sehari-hari, merancang dan melakukan penyelidikan Hukum Newton, lalu menganalisis data dan mengomunikasikan kesimpulan. Guru memfasilitasi dengan pertanyaan pemantik, demonstrasi, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Matematika untuk penguatan vektor dan grafik gerak; orang tua dilibatkan lewat tugas observasi keselamatan berkendara di lingkungan rumah; narasumber dari bengkel atau komunitas otomotif bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Laboratorium Fisika dan lapangan sekolah sebagai arena penyelidikan; kelas ditata berkelompok dengan sudut alat (troli, ticker timer, bidang miring, dinamometer); suasana aman untuk mencoba, salah, dan memperbaiki.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Simulasi PhET untuk gerak dan gaya, perekaman video gerak untuk analisis frame demi frame, serta pengolahan data dengan spreadsheet; hasil penyelidikan dipresentasikan lewat slide dan poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid mendorong dan menarik benda (Lampiran 1). Asesmen Formatif: LKPD penyelidikan Hukum Newton dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus keselamatan berkendara di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis hubungan gaya dan gerak dari data), Kolaborasi (penyelidikan dan presentasi kelompok), Komunikasi (menyampaikan argumen ilmiah), dan Kemandirian (merancang dan melaksanakan penyelidikan secara mandiri).')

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

G1 = ['"Anak-anak, perhatikan video mobil yang mengerem mendadak ini. Mengapa penumpang terdorong ke depan?"',
      '"Coba kalian amati: apa yang terjadi pada benda ketika tidak ada gaya yang bekerja padanya?"',
      '"Hari ini kita menyelidiki hubungan gaya, massa, dan percepatan. Siapa yang mau menebak hubungannya?"']
M1 = ['Murid mengamati video dan menyampaikan dugaan awal tentang gerak penumpang saat mobil mengerem.',
      'Murid berdiskusi tentang pengalaman sehari-hari ketika berada di kendaraan yang bergerak.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 3 JP) — Hukum I, II, dan III Newton', [
    ('Kegiatan Pendahuluan', [
        (15, 'Sintaks 1 — Orientasi: guru menampilkan fenomena gerak dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang hubungan gaya, massa, dan percepatan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: bagaimana gaya memengaruhi gerak benda?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan jawaban sementara.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: bila gaya diperbesar, percepatan benda bagaimana?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang hubungan gaya, massa, dan percepatan.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Merancang penyelidikan: murid merancang percobaan troli dan ticker timer.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Alat apa saja yang kalian butuhkan? Bagaimana cara mengendalikan variabelnya?"',
          '"Guru memeriksa rancangan tiap kelompok dan memberi masukan."'],
         ['Murid menyusun langkah kerja penyelidikan dan membagi peran dalam kelompok.',
          'Murid menyiapkan alat dan bahan: troli, ticker timer, beban, dan dinamometer.'],
         '(kolaborasi, kemandirian)'),
        (35, 'Sintaks 4 (lanjutan) — Melakukan penyelidikan: murid mengukur percepatan troli pada berbagai gaya dan massa.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Catat data kalian dengan teliti di LKPD. Perhatikan satuan dan angka pentingnya."',
          '"Guru berkeliling, mengamati cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid melakukan percobaan dan mencatat data percepatan pada tabel LKPD.',
          'Murid mengulang pengukuran untuk memastikan data dapat dipercaya.'],
         '(kolaborasi, kemandirian, kesehatan)'),
        (15, 'Sintaks 5 — Menganalisis data: murid mengolah data menjadi grafik percepatan terhadap gaya.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Dari grafik kalian, bagaimana hubungan percepatan dengan gaya dan massa?"',
          '"Guru membimbing murid membaca pola grafik dan merumuskan Hukum II Newton."'],
         ['Murid membuat grafik dan menganalisis pola hubungan antar variabel.',
          'Murid membandingkan hasil kelompoknya dengan kelompok lain.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan Hukum I, II, dan III Newton; asesmen formatif (exit ticket) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: satu soal singkat tentang Hukum II Newton."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 3 JP) — Jenis-Jenis Gaya dan Diagram Benda Bebas', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat demonstrasi tarik tambang mini.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat Hukum III Newton? Perhatikan dua murid yang saling menarik tali ini."',
          '"Guru mengaitkan demonstrasi dengan pasangan gaya aksi-reaksi."'],
         ['Murid mengamati demonstrasi dan menjelaskan pasangan gaya aksi-reaksi yang terjadi.',
          'Murid menyampaikan contoh pasangan gaya aksi-reaksi dari kehidupan sehari-hari.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 4 (lanjutan) — Melanjutkan penyelidikan: murid menyelesaikan analisis data pertemuan 1 dan merumuskan Hukum I, II, dan III Newton secara utuh.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lengkapi analisis data kalian, lalu tuliskan rumusan ketiga hukum Newton dengan kata-kata kalian sendiri."',
          '"Guru memeriksa rumusan tiap kelompok dan meluruskan miskonsepsi."'],
         ['Murid menyelesaikan grafik dan menuliskan rumusan Hukum Newton.',
          'Murid mempresentasikan hasil analisis kelompoknya.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 5 — Menganalisis data: murid mengklasifikasikan jenis-jenis gaya pada berbagai peristiwa.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Gaya apa saja yang bekerja pada buku di atas meja? Pada mobil yang menanjak?"',
          '"Guru menampilkan gambar peristiwa dan meminta murid mengidentifikasi gayanya."'],
         ['Murid mengidentifikasi gaya berat, gaya normal, gaya gesek, dan gaya sentripetal pada contoh peristiwa.',
          'Murid berdiskusi tentang arah dan besar tiap gaya.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang cara menggambarkan gaya pada benda.',
         'MEMAHAMI — BERKESADARAN',
         ['"Bagaimana cara kita menggambarkan semua gaya yang bekerja pada sebuah benda?"',
          '"Guru memperkenalkan diagram benda bebas sebagai alat analisis."'],
         ['Murid merumuskan pertanyaan tentang penggambaran gaya.',
          'Murid mencoba menggambar diagram benda bebas sederhana.'],
         '(penalaran kritis, kemandirian)'),
        (25, 'Sintaks 4 — Mengumpulkan data: murid menggambar diagram benda bebas untuk benda di bidang datar dan miring.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Gambarkan semua gaya pada balok di bidang miring ini. Jangan ada gaya yang terlewat."',
          '"Guru memberi umpan balik atas diagram tiap kelompok."'],
         ['Murid menggambar diagram benda bebas untuk beberapa kasus.',
          'Murid membandingkan diagramnya dengan kelompok lain dan memperbaikinya.'],
         '(kolaborasi, penalaran kritis)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan diagram benda bebas.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan diagramnya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan kriteria diagram benda bebas yang benar."'],
         ['Murid mempresentasikan diagram benda bebas kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan jenis-jenis gaya dan cara menggambar diagram benda bebas; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan empat jenis gaya yang kita pelajari dan contohnya masing-masing."',
          '"Guru memberikan kuis singkat: menggambar diagram benda bebas."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 3 JP) — Menerapkan Hukum Newton pada Bidang Datar dan Miring', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan video truk yang kesulitan menanjak dan mengaitkannya dengan gaya gesek.',
         'MEMAHAMI — BERKESADARAN',
         ['"Mengapa truk ini sulit menanjak? Gaya apa yang melawannya?"',
          '"Guru menyampaikan tujuan: menerapkan Hukum Newton pada bidang miring."'],
         ['Murid mengamati video dan menyampaikan dugaan tentang gaya yang bekerja.',
          'Murid mengaitkan peristiwa dengan pengalaman menanjak di jalan berbukit.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 4 — Mengumpulkan data: murid menganalisis diagram benda bebas benda pada bidang miring.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Uraikan gaya berat pada bidang miring menjadi komponen sejajar dan tegak lurus bidang."',
          '"Guru membimbing murid menguraikan vektor gaya dengan trigonometri."'],
         ['Murid menguraikan gaya berat dan menentukan resultan gaya pada bidang miring.',
          'Murid memeriksa hasil uraiannya bersama kelompok.'],
         '(penalaran kritis, kolaborasi)'),
        (40, 'Sintaks 4 (lanjutan) — Melakukan penyelidikan gaya gesek: murid mengukur koefisien gesek pada berbagai permukaan.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Bagaimana cara mengukur gaya gesek statis dan kinetis dengan dinamometer?"',
          '"Guru memastikan tiap kelompok mengendalikan variabel permukaan dan beban."'],
         ['Murid melakukan percobaan gaya gesek pada permukaan kayu, kaca, dan kain.',
          'Murid mencatat data dan menghitung koefisien gesek.'],
         '(kolaborasi, kemandirian, kesehatan)'),
        (20, 'Sintaks 5 — Menganalisis data: murid menerapkan Hukum Newton untuk menghitung percepatan benda.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Hitung percepatan balok ini bila gaya geseknya diketahui. Tunjukkan langkah kalian."',
          '"Guru membimbing murid menyusun persamaan gerak dari diagram benda bebas."'],
         ['Murid menghitung percepatan benda pada bidang datar dan miring.',
          'Murid memeriksa kewajaran hasil perhitungan (satuan dan orde besar).'],
         '(penalaran kritis, kemandirian)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan hasil penyelidikan gaya gesek.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang menemukan koefisien gesek terbesar? Mengapa?"',
          '"Guru memandu diskusi kelas tentang faktor yang memengaruhi gaya gesek."'],
         ['Murid mempresentasikan data dan kesimpulan penyelidikan gaya gesek.',
          'Murid lain menanggapi dan mengajukan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan penerapan Hukum Newton pada bidang datar dan miring; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang gaya gesek setelah percobaan ini?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 3 JP) — Evaluasi: Desain Keselamatan Berkendara', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan data kecelakaan lalu lintas dan mengaitkannya dengan Hukum Newton.',
         'MEMAHAMI — BERKESADARAN',
         ['"Data ini menunjukkan banyak kecelakaan terjadi karena jarak henti yang kurang. Apa kaitannya dengan Hukum Newton?"',
          '"Guru menyampaikan tujuan: mengevaluasi desain keselamatan berkendara."'],
         ['Murid mengamati data dan menyampaikan pendapat tentang penyebab kecelakaan.',
          'Murid mengaitkan data dengan konsep jarak henti dan momentum.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 5 — Menganalisis data: murid menganalisis jarak henti kendaraan pada berbagai kecepatan dan kondisi jalan.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Hitung jarak henti mobil pada kecepatan 60 km/jam di jalan kering dan basah."',
          '"Guru membimbing murid menghubungkan gaya gesek, perlambatan, dan jarak henti."'],
         ['Murid menghitung jarak henti dengan Hukum Newton dan persamaan gerak.',
          'Murid membandingkan hasil untuk kondisi jalan kering dan basah.'],
         '(penalaran kritis, kemandirian)'),
        (30, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan rancangan solusi keselamatan berkendara.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan rancangan kalian: rambu, zona perlambatan, atau kampanye keselamatan."',
          '"Guru memandu kelas menilai rancangan tiap kelompok."'],
         ['Murid mempresentasikan rancangan solusi keselamatan berkendara.',
          'Murid lain memberikan masukan dan menilai rancangan teman.'],
         '(komunikasi, kolaborasi, kewargaan)'),
        (30, 'Sintaks 6 (lanjutan) — Diskusi evaluasi: kelas mengevaluasi rancangan terbaik berdasarkan Hukum Newton.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Rancangan mana yang paling efektif menurut Hukum Newton? Mengapa?"',
          '"Guru menegaskan kriteria evaluasi: ketepatan konsep, kelayakan, dan dampak."'],
         ['Murid mengevaluasi rancangan kelompok lain dengan kriteria yang disepakati.',
          'Murid menyepakati rancangan terbaik untuk dikampanyekan di sekolah.'],
         '(penalaran kritis, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian sebagai pengguna jalan yang aman?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen keselamatan berkendara di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid mendorong dan menarik benda.',
             'Asesmen Formatif: LKPD penyelidikan Hukum Newton dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus keselamatan berkendara.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Mengapa penumpang bus terdorong ke depan ketika bus mengerem mendadak, dan terdorong ke belakang ketika bus mulai berjalan?',
          'Sebuah lemari yang berat sulit digeser, tetapi setelah bergerak menjadi lebih mudah didorong. Menurut kalian, gaya apa yang bekerja pada lemari itu?',
          'Dua orang mendorong mobil mogok dengan gaya yang sama. Mobil yang penumpangnya lebih sedikit bergerak lebih cepat. Mengapa hal itu terjadi?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menyelidiki Hubungan Gaya, Massa, dan Percepatan', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: XI  Tanggal: __________')
doc.add_paragraph('Tujuan: Menyelidiki hubungan antara gaya, massa, dan percepatan benda melalui percobaan troli dan ticker timer.')
doc.add_paragraph('Alat dan bahan: troli, ticker timer beserta pita dan kertas karbon, beban gantung, dinamometer, mistar, dan landasan datar.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Susun rangkaian troli dan ticker timer di atas landasan datar sesuai gambar petunjuk.',
          'Gantungkan beban pada troli melalui katrol, lalu lepaskan troli dan catat hasil ketikan ticker timer.',
          'Ulangi percobaan dengan massa troli yang berbeda dan gaya tarik yang berbeda.',
          'Hitung percepatan dari pita ticker timer dan catat hasilnya pada tabel pengamatan.',
          'Buat grafik percepatan terhadap gaya dan percepatan terhadap massa, lalu tarik kesimpulan.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Massa troli (kg)', 'Gaya tarik (N)', 'Percepatan (m/s²)'])
for i in range(1, 5):
    _cell_text(lkpd.cell(i, 0), str(i))
    _cell_text(lkpd.cell(i, 1), '...')
    _cell_text(lkpd.cell(i, 2), '...')
    _cell_text(lkpd.cell(i, 3), '...')
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan grafik percepatan terhadap gaya, bagaimana hubungan antara gaya dan percepatan bila massa tetap?',
          'Berdasarkan grafik percepatan terhadap massa, bagaimana hubungan antara massa dan percepatan bila gaya tetap?',
          'Tuliskan rumusan Hukum II Newton berdasarkan hasil penyelidikan kalian, dan jelaskan satu contoh penerapannya dalam keselamatan berkendara.']:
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
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan fisis.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Sebuah mobil bermassa 1.000 kg bergerak dengan percepatan 2 m/s². Gaya resultan yang bekerja pada mobil adalah ....',
     ['500 N', '2.000 N', '2.000 kg', '500 kg m/s']),
    ('Sebuah balok 5 kg diletakkan di atas lantai licin. Dua gaya mendatar bekerja pada balok: 30 N ke kanan dan 10 N ke kiri. Percepatan balok adalah ....',
     ['2 m/s² ke kanan', '4 m/s² ke kanan', '4 m/s² ke kiri', '8 m/s² ke kanan']),
    ('Pengemudi harus menjaga jarak aman karena jarak henti mobil bertambah secara kuadrat terhadap kecepatan. Pernyataan yang paling tepat menjelaskan hal ini adalah ....',
     ['Gaya gesek membesar sebanding dengan kecepatan mobil',
      'Energi kinetik mobil membesar sebanding dengan kuadrat kecepatan sehingga usaha pengereman yang diperlukan membesar',
      'Massa mobil bertambah ketika kecepatannya bertambah',
      'Gaya normal pada ban berkurang ketika mobil melaju kencang']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: di jalan menurun yang licin setelah hujan, sebuah truk pengangkut barang mengalami rem blong dan menabrak pembatas jalan. Analisislah peristiwa ini dengan Hukum Newton dan konsep gaya gesek: gaya-gaya apa saja yang bekerja pada truk, mengapa jarak henti menjadi lebih panjang di jalan basah, dan rancangan keselamatan apa yang dapat mencegah kecelakaan serupa?',
          'Studi kasus: sebuah sekolah memasang zona perlambatan dan rambu batas kecepatan 20 km/jam di depan gerbang. Evaluasilah kebijakan ini dari sudut pandang Hukum Newton dan jarak henti kendaraan, lalu susunlah rekomendasi tambahan agar zona itu benar-benar aman bagi murid yang menyeberang.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — 2.000 N (F = m × a = 1.000 kg × 2 m/s²).',
          'B — 4 m/s² ke kanan (F resultan = 20 N; a = F/m = 20/5 = 4 m/s²).',
          'B — energi kinetik membesar sebanding dengan kuadrat kecepatan sehingga usaha pengereman yang diperlukan membesar.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji penerapan langsung Hukum II Newton. Soal 2 menguji resultan gaya dan arah percepatan. Soal 3 menguji pemahaman hubungan energi kinetik, usaha pengereman, dan jarak henti — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan rumus.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan konsep gaya, gesek, dan jarak henti secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi solusi, dan merumuskan rekomendasi yang dapat diterapkan.')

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
