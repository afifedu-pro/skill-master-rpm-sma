#!/usr/bin/env python3
"""Build contoh RPM Seni Tari SMA Fase E (Skill Master RPM SMA v1.0).
Sub-materi: Makna Tari Tradisi (MAT-01) — 3 TP, 3 pertemuan @ 3 JP (45 menit),
model Discovery Learning. TP dibaca dari references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Seni-Tari-Makna-Tari-Tradisi.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Seni-Tari-Makna-Tari-Tradisi.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-Seni-Tari-Makna-Tari-Tradisi.docx')

SUB = 'Makna Tari Tradisi'
MAT = 'MAT-01'
TOPIK = 'Makna dan Simbol Tari'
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
MODEL = 'Discovery Learning'
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Komunikasi', 'Kemandirian'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Seni Tari'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku X Bab I — Makna dan Simbol pada Tari Tradisi')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Discovery Learning: murid mengamati pertunjukan tari tradisi, menemukan sendiri pengertian makna tari dari pengamatan gerak, ekspresi, dan elemen tari, lalu mengolah dan membuktikan temuannya dalam presentasi. Guru memfasilitasi dengan pertanyaan pemantik, rekaman pertunjukan, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Bahasa Indonesia untuk penguatan membaca dan menulis teks tanggapan; orang tua dan komunitas seni dilibatkan lewat tugas mengamati pertunjukan tari tradisi di lingkungan rumah atau desa; narasumber penari atau pelaku seni tradisi daerah bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Ruang kelas dan aula sekolah sebagai arena pengamatan dan peragaan gerak; kelas ditata berkelompok dengan sudut tayang (layar dan pengeras suara untuk rekaman pertunjukan); suasana aman untuk mencoba gerak, salah, dan memperbaiki.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Rekaman video pertunjukan tari tradisi dari kanal resmi dan arsip budaya, pencarian informasi makna tari dari sumber daring yang tepercaya, serta dokumentasi peragaan gerak murid dengan gawai untuk bahan refleksi.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid menonton tari tradisi (Lampiran 1). Asesmen Formatif: LKPD pengamatan makna tari tradisi dan jurnal refleksi mandiri di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus makna tari tradisi di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis makna gerak dan elemen tari dari pengamatan), Komunikasi (menyampaikan hasil analisis dan presentasi), dan Kemandirian (mengamati, mengolah, dan menyimpulkan secara mandiri).')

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

activity_table('Pertemuan 1 (P1 3 JP) — Pengertian Makna Tari Tradisi', [
    ('Kegiatan Pendahuluan', [
        (15, 'Sintaks 1 — Stimulasi: guru menampilkan rekaman tari tradisi daerah dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN',
         ['"Anak-anak, perhatikan rekaman tari ini. Gerakan apa yang paling menarik perhatian kalian?"',
          '"Guru menyampaikan tujuan: menemukan pengertian makna tari tradisi dari pengamatan."'],
         ['Murid mengamati rekaman pertunjukan tari tradisi dan menyampaikan kesan pertama tentang gerakannya.',
          'Murid berdiskusi tentang pengalaman menonton tari tradisi di daerahnya.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 2 — Identifikasi masalah: murid merumuskan pertanyaan tentang pesan yang disampaikan gerak tari.',
         'MEMAHAMI — BERKESADARAN',
         ['"Gerakan menunduk itu kira-kira menyampaikan pesan apa? Bagaimana dengan gerakan tangan yang terbuka?"',
          '"Guru membimbing murid menyusun pertanyaan yang dapat dijawab lewat pengamatan."'],
         ['Murid merumuskan pertanyaan tentang makna gerak tari secara berkelompok.',
          'Murid memilih satu pertanyaan untuk dijawab lewat pengamatan lanjutan.'],
         '(penalaran kritis, kolaborasi)'),
        (55, 'Sintaks 3 — Pengumpulan data: murid mengamati gerak, ekspresi, dan elemen tari pada rekaman dan mencatat temuannya di LKPD.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Amati gerakan kepala, tangan, dan kaki penari. Catat di LKPD: gerak apa, dan pesan apa yang kalian tangkap?"',
          '"Guru memutar ulang bagian penting rekaman dan berkeliling memeriksa catatan tiap kelompok."'],
         ['Murid mengamati rekaman tari dan mencatat gerak beserta pesan yang ditangkapnya pada LKPD.',
          'Murid mendiskusikan catatan pengamatannya dengan anggota kelompok.'],
         '(penalaran kritis, kemandirian)'),
    ]),
    ('Kegiatan Penutup', [
        (35, 'Penutup: murid menyampaikan temuan awal pengamatan; asesmen formatif (exit ticket) 10 menit dan jurnal refleksi.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Gerak apa yang paling jelas pesannya menurut kalian? Mengapa?"',
          '"Guru memberikan exit ticket: tuliskan satu gerak tari dan pesan yang disampaikannya."'],
         ['Murid menyampaikan temuan awal pengamatan secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat di jurnal.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 3 JP) — Makna Gerak, Ekspresi, dan Elemen Tari', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 3 (lanjutan) — Pengumpulan data: guru mengulas temuan pertemuan 1 lewat peragaan ulang gerak tari.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat gerak menunduk tadi? Coba peragakan lagi dan ceritakan pesannya."',
          '"Guru mengaitkan temuan pertemuan 1 dengan pengamatan elemen tari yang lebih rinci."'],
         ['Murid memperagakan kembali gerak tari yang diamati dan menjelaskan pesannya.',
          'Murid menyampaikan contoh gerak tari lain yang pesannya dikenal dari daerah asal.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (50, 'Sintaks 3 (lanjutan) — Pengumpulan data: murid mengamati makna gerak, ekspresi wajah, dan elemen tari (rias, busana, musik, properti) pada dua rekaman tari tradisi yang berbeda.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bandingkan dua rekaman ini: gerak, ekspresi, dan properti apa yang berbeda? Pesannya sama atau berbeda?"',
          '"Guru membimbing murid mencatat perbedaan elemen tari pada LKPD pengamatan."'],
         ['Murid mengamati dua rekaman tari tradisi dan mencatat makna gerak, ekspresi, dan elemen tarinya.',
          'Murid membandingkan temuan kelompoknya dengan kelompok lain.'],
         '(penalaran kritis, kolaborasi)'),
        (40, 'Sintaks 4 — Pengolahan data: murid mengolah catatan pengamatan menjadi pengertian makna tari tradisi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Dari semua catatan kalian, apa pengertian makna tari tradisi menurut kelompok kalian?"',
          '"Guru membimbing murid merumuskan pengertian dengan kata-kata sendiri."'],
         ['Murid menyusun pengertian makna tari tradisi berdasarkan catatan pengamatan.',
          'Murid mengidentifikasi pesan, gagasan, dan emosi yang disampaikan gerak tari.'],
         '(penalaran kritis, kemandirian)'),
    ]),
    ('Kegiatan Penutup', [
        (35, 'Penutup: murid menyajikan pengertian makna tari tradisi versi kelompoknya; asesmen formatif (kuis singkat) 10 menit dan jurnal refleksi.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau membacakan pengertian makna tari versinya?"',
          '"Guru memberikan kuis singkat: sebutkan tiga unsur yang menyampaikan makna tari."'],
         ['Murid menyajikan pengertian makna tari tradisi hasil olahan kelompoknya.',
          'Murid mengerjakan kuis singkat dan menuliskan refleksi di jurnal.'],
         '(komunikasi, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 3 JP) — Menginterpretasi Makna Tari Tradisi dalam Pertunjukan', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 4 (lanjutan) — Pengolahan data: guru mengulas pengertian makna tari hasil pertemuan 2.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa pengertian makna tari tradisi yang sudah kalian rumuskan kemarin?"',
          '"Guru menyampaikan tujuan: menginterpretasi makna tari dalam bentuk karya seni pertunjukan."'],
         ['Murid menyampaikan kembali pengertian makna tari tradisi hasil kelompoknya.',
          'Murid mengaitkan pengertian itu dengan rekaman tari yang akan diinterpretasi.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 5 — Pembuktian: murid membuktikan pengertian makna tari dengan menafsirkan satu pertunjukan tari tradisi secara utuh.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Tafsirkan pertunjukan ini dari awal sampai akhir: pesan apa yang disampaikan penari lewat gerak dan elemen tarinya?"',
          '"Guru meminta tiap kelompok menafsirkan bagian pertunjukan yang berbeda."'],
         ['Murid menafsirkan makna pertunjukan tari tradisi bagian demi bagian.',
          'Murid memeriksa apakah tafsirannya didukung bukti gerak dan elemen tari yang diamati.'],
         '(penalaran kritis, kolaborasi)'),
        (30, 'Sintaks 6 — Menarik kesimpulan (generalisasi): murid merumuskan interpretasi makna tari tradisi dan mempresentasikannya.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sampaikan interpretasi kelompok kalian: apa pesan utama pertunjukan ini, dan bukti gerak apa yang mendukungnya?"',
          '"Guru memandu kelas menanggapi dan membandingkan interpretasi tiap kelompok."'],
         ['Murid mempresentasikan interpretasi makna pertunjukan tari tradisi.',
          'Murid lain memberikan tanggapan dan pertanyaan atas interpretasi yang disajikan.'],
         '(komunikasi, penalaran kritis)'),
    ]),
    ('Kegiatan Penutup', [
        (65, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), penguatan kesimpulan oleh guru 25 menit, lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: apa makna tari tradisi yang paling berkesan bagi kalian?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menyampaikan kesimpulan pembelajaran dan menuliskan refleksi di jurnal.'],
         '(kemandirian, penalaran kritis, komunikasi)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid menonton tari tradisi di daerahnya.',
             'Asesmen Formatif: LKPD pengamatan makna tari tradisi dan jurnal refleksi mandiri.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus makna tari tradisi.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian. Jawaban ini membantu guru mengetahui pemahaman awal kalian tentang tari tradisi.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Tari tradisi apa yang pernah kalian tonton atau pelajari? Di mana dan pada kesempatan apa kalian menontonnya?',
          'Menurut kalian, apakah setiap gerakan dalam tari tradisi memiliki pesan? Berikan satu contoh gerakan tari yang kalian ketahui pesannya.',
          'Selain gerak, unsur apa saja dalam pertunjukan tari yang menurut kalian ikut menyampaikan pesan kepada penonton?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Mengamati Makna Tari Tradisi', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: X  Tanggal: __________')
doc.add_paragraph('Tujuan: Mengamati pertunjukan tari tradisi dan menafsirkan makna gerak, ekspresi, dan elemen tarinya.')
doc.add_paragraph('Bahan: rekaman video pertunjukan tari tradisi yang ditayangkan guru.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Amati rekaman pertunjukan tari tradisi dari awal sampai akhir dengan saksama.',
          'Catat gerak tari yang menarik perhatian kalian beserta pesan yang kalian tangkap pada tabel pengamatan.',
          'Amati ekspresi wajah penari serta unsur pendukung tari (rias, busana, musik, properti) dan catat maknanya.',
          'Diskusikan catatan pengamatan dengan anggota kelompok dan sepakati tafsiran makna tiap gerak.',
          'Tuliskan pengertian makna tari tradisi menurut kelompok kalian berdasarkan hasil pengamatan.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Gerak / Elemen Tari yang Diamati', 'Ekspresi / Suasana', 'Makna yang Ditafsirkan'])
for i in range(1, 5):
    _cell_text(lkpd.cell(i, 0), str(i))
    _cell_text(lkpd.cell(i, 1), '...')
    _cell_text(lkpd.cell(i, 2), '...')
    _cell_text(lkpd.cell(i, 3), '...')
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Gerak tari apa yang pesannya paling jelas menurut kelompok kalian? Jelaskan buktinya dari pengamatan.',
          'Bagaimana ekspresi wajah dan iringan musik membantu menyampaikan makna tari yang kalian amati?',
          'Tuliskan pengertian makna tari tradisi menurut kelompok kalian, dan berikan satu contoh gerak beserta maknanya.']:
    list_para(doc, q, an_num)

doc.add_heading('Jurnal Refleksi Mandiri', level=3)
doc.add_paragraph('Tuliskan jawaban kalian pada jurnal ini di akhir setiap pertemuan: (1) Apa hal paling penting yang kalian pelajari tentang makna tari tradisi hari ini? (2) Gerak tari apa yang maknanya paling berkesan bagi kalian, dan mengapa? (3) Apa yang masih membingungkan dan ingin kalian tanyakan pada pertemuan berikutnya?')

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan pengamatan', 'Mengamati gerak dan elemen tari dengan teliti dan mencatat lengkap', 'Mengamati dengan cukup teliti', 'Pengamatan kurang teliti dan catatan tidak lengkap', 'Tidak melakukan pengamatan'],
    ['Ketepatan penafsiran makna', 'Tafsiran makna tepat, didukung bukti gerak, dan disampaikan runtut', 'Tafsiran makna tepat tetapi bukti kurang lengkap', 'Tafsiran makna sebagian tepat', 'Tidak dapat menafsirkan makna tari'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Sebuah tari tradisi daerah menampilkan gerak tangan yang lambat dan menunduk sebagai tanda penghormatan kepada tamu. Makna gerak tersebut paling tepat ditafsirkan sebagai ....',
     ['kegembiraan menyambut panen raya', 'penghormatan dan kerendahan hati penari', 'kekuatan dan keberanian penari', 'kesedihan karena perpisahan']),
    ('Pada bagian klimaks, penari menampilkan gerak melompat tinggi dengan iringan musik yang cepat dan sorakan penonton. Makna yang paling mungkin ingin disampaikan koreografer pada bagian itu adalah ....',
     ['kesedihan dan penyesalan', 'ketenangan dan kedamaian', 'semangat dan kegembiraan yang memuncak', 'ketakutan menghadapi musuh']),
    ('Dua tari tradisi dari daerah yang berbeda sama-sama memakai properti kipas, tetapi maknanya berbeda: di daerah A kipas melambangkan keanggunan, di daerah B kipas melambangkan perlawanan. Pernyataan yang paling tepat tentang makna dalam tari adalah ....',
     ['makna tari selalu sama di semua daerah', 'makna tari ditentukan oleh latar belakang budaya masyarakatnya', 'properti tari tidak memiliki makna apa pun', 'makna tari hanya ditentukan oleh iringan musiknya']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: di desamu akan digelar pertunjukan tari tradisi untuk menyambut tamu dari luar daerah. Sebagai penari, jelaskan makna gerak, ekspresi, dan elemen tari (rias, busana, musik, properti) yang akan kalian tampilkan agar tamu memahami pesan penyambutan itu, serta alasan pemilihan tiap elemen tersebut.',
          'Studi kasus: seorang murid berpendapat bahwa tari tradisi hanya hiburan tanpa pesan. Evaluasilah pendapat itu berdasarkan pengertian makna tari tradisi yang telah kalian pelajari, lalu susunlah argumen yang menunjukkan bahwa tari tradisi menyampaikan pesan, gagasan, dan emosi.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — penghormatan dan kerendahan hati penari (gerak lambat dan menunduk adalah simbol penghormatan).',
          'C — semangat dan kegembiraan yang memuncak (gerak melompat tinggi dengan musik cepat menandai klimaks yang bersemangat).',
          'B — makna tari ditentukan oleh latar belakang budaya masyarakatnya (simbol yang sama dapat bermakna berbeda di budaya yang berbeda).']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji kemampuan menafsirkan makna gerak tari dari pengamatan. Soal 2 menguji kemampuan mengaitkan gerak, tempo musik, dan suasana dengan makna yang disampaikan. Soal 3 menguji pemahaman bahwa makna tari bersifat kontekstual dan ditentukan latar belakang budaya — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan pengertian.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan gerak, ekspresi, dan elemen tari dengan makna secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi pendapat, dan merumuskan argumen atau rancangan yang dapat diterapkan.')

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
