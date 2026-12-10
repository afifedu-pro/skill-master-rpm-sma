#!/usr/bin/env python3
"""Build contoh RPM Bahasa Inggris SMA Fase F (Skill Master RPM SMA v1.0).
Sub-materi: Eksposisi Analitis tentang Hidup Sehat (ENG-05) — 4 TP, 4 pertemuan @ 2 JP (45 menit),
model Inquiry Learning. TP dibaca dari references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Bahasa-Inggris-Eksposisi-Analitis-Hidup-Sehat.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Bahasa-Inggris-Eksposisi-Analitis-Hidup-Sehat.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-Bahasa-Inggris-Eksposisi-Analitis-Hidup-Sehat.docx')

SUB = 'Eksposisi Analitis tentang Hidup Sehat'
MAT = 'ENG-05'
TOPIK = 'Teks Eksposisi'
CP = json.load(open(CACHE, encoding='utf-8'))[MAT]['cp_target']
TPS = json.load(open(CACHE, encoding='utf-8'))[MAT]['sub_materi'][SUB]
SEKOLAH = 'SMA Negeri 6 Kendari'
GURU = 'Herwin Hamid, S.Pd., M.Pd.'
NIP = '198204302006041007'
KOTA = 'Kendari'
KELAS = 'XI'
FASE = 'Fase F'
N_PERT = 4
JP = [2, 2, 2, 2]  # 2 JP @ 45 menit = 90 menit per pertemuan
MODEL = 'Inquiry Learning'
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Komunikasi', 'Kolaborasi', 'Kewargaan'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Bahasa Inggris'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku XI Unit 3 — Healthy Life for a Healthy Future')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning yang dipadukan dengan siklus berbasis teks (BKoF–MoT–JCoT–ICoT): murid membangun konteks tentang hidup sehat, menganalisis model teks eksposisi analitis, membangun teks bersama, lalu menulis dan mendebatkan teksnya secara mandiri. Guru memfasilitasi dengan pertanyaan pemantik, model teks, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru PJOK untuk data kebiasaan hidup sehat murid dan guru Biologi untuk kandungan gizi makanan; orang tua dilibatkan lewat tugas observasi pola makan dan aktivitas fisik di rumah; narasumber dari puskesmas atau komunitas kesehatan bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Kelas ditata berkelompok dengan sudut baca berisi model teks eksposisi analitis, poster infografik kesehatan, dan kamus; suasana aman untuk berpendapat, salah, dan memperbaiki; pajangan karya teks murid di dinding kelas.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Video dan artikel daring tentang gaya hidup sehat, pencarian data gizi dari sumber tepercaya, serta penulisan dan presentasi teks lewat slide dan poster digital; debat direkam untuk refleksi bersama.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang kebiasaan makan dan berolahraga murid (Lampiran 1). Asesmen Formatif: LKPD analisis teks eksposisi analitis dan rubrik observasi debat di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus tentang gaya hidup sehat di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis thesis dan argumen teks eksposisi dari data), Komunikasi (menyampaikan dan mempertahankan pendapat dalam bahasa Inggris), Kolaborasi (menulis teks dan berdebat secara berkelompok), dan Kewargaan (mengambil sikap bertanggung jawab atas kesehatan diri dan lingkungan).')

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

G1 = ['"Good morning, everyone! Look at this photo of a teenager eating fast food every day. What do you think will happen to her?"',
      '"What do you usually eat for breakfast? Is it healthy? How do you know?"',
      '"Today we are going to investigate how writers convince readers to live healthily. Who wants to guess what makes an argument strong?"']
M1 = ['Murid mengamati foto dan menyampaikan dugaan awal tentang dampak makanan cepat saji terhadap kesehatan.',
      'Murid berbagi kebiasaan makan dan berolahraga dalam diskusi pasangan.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 2 JP) — Membangun Konteks dan Mengenal Teks Eksposisi Analitis', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan foto dan video pendek tentang gaya hidup remaja, lalu menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang cara penulis meyakinkan pembaca untuk hidup sehat.',
         'MEMAHAMI — BERKESADARAN',
         ['"Write your questions: how does a writer convince readers that healthy life matters?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki dari teks."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (10, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan tentang ciri teks eksposisi analitis yang meyakinkan.',
         'MEMAHAMI — BERKESADARAN',
         ['"What do you think makes an exposition text convincing: facts, examples, or strong words?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang ciri teks eksposisi analitis yang kuat.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Merancang penyelidikan: murid merancang cara menganalisis model teks eksposisi analitis tentang hidup sehat.',
         'MENGAPLIKASI — BERMAKNA',
         ['"What parts of the text should we check first: the thesis, the arguments, or the language?"',
          '"Guru memeriksa rancangan tiap kelompok dan memberi masukan."'],
         ['Murid menyusun langkah kerja analisis teks dan membagi peran dalam kelompok.',
          'Murid menyiapkan LKPD dan dua model teks eksposisi analitis dari buku.'],
         '(kolaborasi, kemandirian)'),
        (20, 'Sintaks 4 (lanjutan) — Mengumpulkan data: murid membaca model teks dan mencatat thesis serta argumennya.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Read the text carefully. Underline the thesis and number each argument you find."',
          '"Guru berkeliling, mengamati cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid membaca model teks dan mencatat thesis serta argumen pada LKPD.',
          'Murid menandai kata penghubung (conjunctions) yang dipakai penulis.'],
         '(kolaborasi, kemandirian, kesehatan)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan ciri awal teks eksposisi analitis; asesmen formatif (exit ticket) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"What is the most important thing you learned about exposition texts today?"',
          '"Guru memberikan exit ticket: tuliskan thesis dari model teks yang kita baca."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Menganalisis Struktur dan Unsur Kebahasaan Teks', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat kuis cepat tentang thesis dan argumen.',
         'MEMAHAMI — BERKESADARAN',
         ['"Who still remembers the thesis of the text we read yesterday?"',
          '"Guru mengaitkan kuis dengan tujuan hari ini: menganalisis unsur kebahasaan teks."'],
         ['Murid menjawab kuis cepat tentang thesis dan argumen model teks.',
          'Murid menyampaikan contoh thesis yang mereka ingat.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 4 (lanjutan) — Melanjutkan penyelidikan: murid menyelesaikan analisis struktur teks (thesis–arguments–reiteration).',
         'MENGAPLIKASI — BERMAKNA',
         ['"Complete your analysis table. Which argument is the strongest, and why?"',
          '"Guru memeriksa tabel analisis tiap kelompok dan meluruskan kesalahan."'],
         ['Murid melengkapi tabel analisis struktur teks eksposisi analitis.',
          'Murid menilai kekuatan tiap argumen berdasarkan bukti yang dipakai.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 5 — Menganalisis data: murid menganalisis simple present tense dan conjunction dalam teks.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Find five conjunctions in the text. What do they connect: ideas, reasons, or examples?"',
          '"Guru menampilkan kalimat contoh dan meminta murid mengklasifikasikan conjunction-nya."'],
         ['Murid mengidentifikasi simple present tense dan conjunction pada model teks.',
          'Murid berdiskusi tentang fungsi tiap conjunction dalam argumen.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan hasil analisis teksnya.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Which group wants to present their analysis first? Other groups, please give feedback."',
          '"Guru menegaskan kriteria analisis teks eksposisi yang baik."'],
         ['Murid mempresentasikan hasil analisis struktur dan bahasa teks kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan struktur dan unsur kebahasaan teks eksposisi analitis; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Mention the three parts of an analytical exposition text and one language feature of each."',
          '"Guru memberikan kuis singkat: mengidentifikasi thesis dan conjunction dalam paragraf baru."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Membangun Teks Bersama (Joint Construction)', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan data kebiasaan jajan murid sekolah dan mengaitkannya dengan topik teks yang akan ditulis.',
         'MEMAHAMI — BERKESADARAN',
         ['"Look at this data: most students here buy fried snacks every day. What should our text say about it?"',
          '"Guru menyampaikan tujuan: menulis teks eksposisi analitis bersama."'],
         ['Murid mengamati data dan menyampaikan pendapat tentang kebiasaan jajan.',
          'Murid mengaitkan data dengan pengalaman mereka sendiri.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 4 — Mengumpulkan data: murid merumuskan thesis dan mengumpulkan argumen tentang hidup sehat.',
         'MENGAPLIKASI — BERMAKNA',
         ['"What is our thesis? What three arguments can support it? Find facts from the articles."',
          '"Guru membimbing murid memilih argumen yang paling kuat dan relevan."'],
         ['Murid merumuskan thesis kelompok dan mengumpulkan argumen beserta bukti.',
          'Murid memeriksa kekuatan bukti dari artikel dan video yang disediakan.'],
         '(penalaran kritis, kolaborasi)'),
        (25, 'Sintaks 4 (lanjutan) — Membangun teks bersama: murid menyusun draf teks eksposisi analitis dengan bimbingan guru.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Let us write the first argument together. Who can give me a good topic sentence?"',
          '"Guru menulis draf bersama di papan tulis dan meminta murid melengkapi kalimatnya."'],
         ['Murid menyusun draf teks eksposisi analitis bersama kelompok dan guru.',
          'Murid memilih conjunction yang tepat untuk menghubungkan argumen.'],
         '(kolaborasi, kemandirian, kesehatan)'),
        (15, 'Sintaks 5 — Menganalisis data: murid merevisi draf berdasarkan umpan balik teman.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Exchange your draft with another group. Is their thesis clear? Are the arguments strong?"',
          '"Guru membimbing murid memberi umpan balik yang spesifik dan santun."'],
         ['Murid merevisi draf teksnya berdasarkan umpan balik kelompok lain.',
          'Murid memperbaiki struktur dan pilihan kata pada drafnya.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan langkah menulis teks eksposisi analitis; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"What changed in your draft after the feedback? What did you learn from it?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Menulis Mandiri dan Debat', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan pernyataan kontroversial tentang makanan cepat saji untuk memantik debat.',
         'MEMAHAMI — BERKESADARAN',
         ['"Some people say fast food should be banned at school. Do you agree or disagree? Why?"',
          '"Guru menyampaikan tujuan: menulis teks mandiri dan mendebatkannya."'],
         ['Murid mengamati pernyataan dan menyampaikan pendapat awalnya.',
          'Murid mengaitkan pernyataan dengan teks yang telah mereka tulis.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 5 — Menganalisis data: murid menyempurnakan teks eksposisi analitis mandiri tentang hidup sehat.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Finish your own text now. Check your thesis, your arguments, and your conjunctions."',
          '"Guru berkeliling dan memberi umpan balik individual atas draf murid."'],
         ['Murid menyelesaikan teks eksposisi analitis mandiri tentang hidup sehat.',
          'Murid memeriksa struktur dan unsur kebahasaan teksnya sendiri.'],
         '(penalaran kritis, kemandirian)'),
        (25, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mendebatkan teks eksposisi analitis tentang hidup sehat.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Present your argument. Remember: defend your opinion politely, with evidence."',
          '"Guru memandu debat dan menilai ketepatan argumen serta kesantunan bahasa."'],
         ['Murid mempresentasikan teksnya dan mempertahankan pendapat dalam debat.',
          'Murid lain menanggapi dengan argumen tandingan yang santun.'],
         '(komunikasi, kolaborasi, kewargaan)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Do the summative assessment honestly and carefully. You have 30 minutes."',
          '"Guru menutup dengan refleksi: apa komitmen kalian untuk hidup sehat minggu ini?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen hidup sehat di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang kebiasaan makan dan berolahraga murid.',
             'Asesmen Formatif: LKPD analisis teks eksposisi analitis dan rubrik observasi debat.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus tentang gaya hidup sehat.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['What do you usually eat for breakfast, and do you think it is healthy? Why or why not?',
          'Some teenagers say that exercising is boring. What do you think? Give one reason for your opinion.',
          'Have you ever tried to convince a friend to live more healthily? What did you say, and did it work?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menganalisis Teks Eksposisi Analitis tentang Hidup Sehat', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: XI  Tanggal: __________')
doc.add_paragraph('Tujuan: Menganalisis struktur organisasi (thesis–arguments–reiteration) dan unsur kebahasaan teks eksposisi analitis tentang hidup sehat.')
doc.add_paragraph('Teks model: "The Problem of Being Too Fat" (Buku XI Unit 3) dan satu teks eksposisi analitis lain dari artikel daring yang disediakan guru.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Bacalah teks model dengan saksama bersama kelompok kalian.',
          'Tuliskan thesis penulis pada tabel analisis di bawah ini.',
          'Identifikasi setiap argumen dan bukti yang mendukungnya, lalu tuliskan pada tabel.',
          'Tandai conjunction dan simple present tense yang dipakai penulis.',
          'Diskusikan argumen mana yang paling kuat dan mengapa, lalu tuliskan kesimpulan kelompok.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Bagian Teks', 'Isi', 'Bukti / Contoh Bahasa'])
for i, row in enumerate([
    ['1', 'Thesis', '...', '...'],
    ['2', 'Argument 1', '...', '...'],
    ['3', 'Argument 2', '...', '...'],
    ['4', 'Reiteration', '...', '...'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(lkpd.cell(i, j), t)
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan tabel analisis kalian, bagaimana thesis penulis didukung oleh argumen-argumennya? Argumen mana yang paling kuat dan mengapa?',
          'Conjunction apa saja yang dipakai penulis untuk menghubungkan argumennya? Berikan dua contoh beserta fungsinya.',
          'Tuliskan satu thesis baru tentang hidup sehat beserta dua argumen pendukungnya, dengan struktur dan unsur kebahasaan yang tepat.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Debat (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Ketepatan argumen', 'Argumen logis, relevan, dan didukung bukti yang kuat', 'Argumen logis dan relevan, bukti kurang kuat', 'Argumen sebagian relevan, bukti lemah', 'Argumen tidak logis atau tanpa bukti'],
    ['Penggunaan bahasa Inggris', 'Bahasa Inggris akurat, lancar, dan santun', 'Bahasa Inggris cukup akurat dengan sedikit kesalahan', 'Sering salah memakai struktur dan kosakata', 'Sulit dipahami karena banyak kesalahan bahasa'],
    ['Kerja sama kelompok', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Kesantunan berdebat', 'Menyampaikan pendapat dan menanggapi dengan sangat santun', 'Menyampaikan pendapat dengan cukup santun', 'Kadang memotong pembicaraan atau bernada menyerang', 'Tidak santun dalam berdebat'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Read the thesis below. "Obesity is a serious problem among teenagers because it increases the risk of disease and lowers self-confidence." Which of the following is the BEST argument to support this thesis?',
     ['Obesity is caused by eating too much fast food and rarely exercising, as shown by health surveys in big cities.',
      'Many teenagers like fried chicken because it is delicious.',
      'Obesity has existed for a long time in many countries.',
      'Teenagers should wear comfortable clothes when they exercise.']),
    ('A writer wants to convince readers to drink more water. Which sentence uses a conjunction most effectively to connect a reason to the thesis?',
     ['Water is important because it helps our body stay hydrated and supports our organs to work well.',
      'Water is important. Water is blue. Water is cold.',
      'Drink water every day or you will be thirsty.',
      'Water is important because water is important.']),
    ('The school canteen sells mostly fried food and sweet drinks. The principal asks students to propose a solution. Which proposal shows the BEST analytical exposition thinking?',
     ['Ban all food in the canteen so students bring food from home.',
      'Replace some fried food with healthy options and explain the benefits with data, so students can choose wisely.',
      'Close the canteen and let students eat outside the school.',
      'Ask the canteen to sell the same food but at a higher price.']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: kantin sekolah kalian menjual sebagian besar makanan gorengan dan minuman manis. Banyak murid mengeluh mudah mengantuk di kelas setelah makan siang. Tulislah teks eksposisi analitis singkat (thesis, dua argumen dengan bukti, dan reiteration) yang meyakinkan kepala sekolah untuk mengubah menu kantin menjadi lebih sehat, dengan simple present tense dan conjunction yang tepat.',
          'Studi kasus: seorang teman kalian menghabiskan lebih dari lima jam sehari bermain gim dan jarang berolahraga. Ia berpendapat bahwa hidup sehat tidak penting selama ia merasa senang. Evaluasilah pendapatnya dari sudut pandang teks eksposisi analitis: susunlah thesis, argumen, dan rekomendasi yang dapat meyakinkannya untuk mengubah kebiasaan, lalu jelaskan strategi koreksi penulisan yang kalian pakai saat merevisi teks kalian.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['A — argumen ini langsung mendukung thesis (penyebab obesitas + bukti survei kesehatan) dan relevan dengan risiko penyakit serta kepercayaan diri.',
          'A — conjunction "because" menghubungkan alasan (membantu tubuh terhidrasi) dengan thesis secara logis; pilihan lain tidak menghubungkan alasan dengan thesis.',
          'B — proposal ini menyajikan solusi yang masuk akal, didukung penjelasan manfaat dan data, serta menghormati pilihan murid; pilihan lain ekstrem atau tidak menyelesaikan masalah.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji kemampuan memilih argumen yang relevan dengan thesis. Soal 2 menguji penggunaan conjunction untuk menghubungkan alasan dengan thesis. Soal 3 menguji penalaran tingkat tinggi: menilai proposal berdasarkan kelayakan, bukti, dan dampaknya. Murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan struktur teks.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu unsur teks yang relevan; Multistructural (2) — menyebut beberapa unsur tetapi belum terhubung; Relational (3) — menghubungkan thesis, argumen, dan bukti secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi solusi, dan merumuskan rekomendasi yang dapat diterapkan.')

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
