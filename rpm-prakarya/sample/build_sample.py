#!/usr/bin/env python3
"""Build contoh RPM Prakarya dan Kewirausahaan (Budi Daya) SMA Fase E
(Skill Master RPM SMA v1.0).
Sub-materi: Keragaman teknik budi daya tanaman pangan (MAT-01) — 4 TP,
4 pertemuan @ 3 JP (45 menit), model Inquiry Learning. TP dibaca dari
references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Prakarya-X-Keragaman-Teknik-Budi-Daya-Tanaman-Pangan.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Prakarya-X-Keragaman-Teknik-Budi-Daya-Tanaman-Pangan.docx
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
OUT = os.path.join(BASE, 'RPM-Prakarya-X-Keragaman-Teknik-Budi-Daya-Tanaman-Pangan.docx')

SUB = 'Keragaman teknik budi daya tanaman pangan'
MAT = 'MAT-01'
TOPIK = 'Keragaman teknik budi daya tanaman, ternak, dan ikan'
CP = json.load(open(CACHE, encoding='utf-8'))[MAT]['cp_target']
TPS = json.load(open(CACHE, encoding='utf-8'))[MAT]['sub_materi'][SUB]
SEKOLAH = 'SMA Negeri 6 Kendari'
GURU = 'Herwin Hamid, S.Pd., M.Pd.'
NIP = '198204302006041007'
KOTA = 'Kendari'
KELAS = 'X'
FASE = 'Fase E'
N_PERT = 4
JP = [3, 3, 3, 3]  # 3 JP @ 45 menit = 135 menit per pertemuan
MODEL = 'Inquiry Learning'
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Kreativitas', 'Kewargaan', 'Komunikasi'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Prakarya dan Kewirausahaan (Budi Daya)'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku Panduan Guru X Unit I — Budi Daya Tanaman Pangan dan Pemanfaatan Limbahnya')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari keragaman teknik budi daya tanaman pangan di lingkungan sekitar, mengumpulkan data lewat pengamatan dan studi literatur, lalu menganalisis kesesuaian teknik dengan potensi wilayah serta nilai ekonomisnya. Guru memfasilitasi dengan pertanyaan pemantik, contoh kasus nyata dari petani setempat, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Biologi untuk penguatan proses pertumbuhan tanaman dan guru Matematika untuk perhitungan hasil panen dan harga pasar; orang tua dilibatkan lewat tugas pengamatan budi daya tanaman pangan di pekarangan rumah; narasumber petani sayuran atau pengelola kebun di sekitar sekolah bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Kebun sekolah dan lahan pekarangan sekitar sebagai arena pengamatan; kelas ditata berkelompok dengan sudut contoh (benih padi dan sayuran, media tanam, contoh mulsa, foto teknik budi daya); suasana aman untuk mengamati, bertanya, dan mencoba.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Video teknik budi daya padi sawah, padi gogo, dan sayuran dataran tinggi; pencarian harga pasar lewat aplikasi belanja daring dan media sosial; pengolahan data survei harga dengan spreadsheet; hasil analisis dipresentasikan lewat slide dan infografis digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid menanam tanaman pangan di rumah (Lampiran 1). Asesmen Formatif: LKPD keragaman teknik budi daya tanaman pangan dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus pemilihan teknik budi daya di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis kesesuaian teknik budi daya dengan potensi wilayah dan nilai ekonomisnya), Kreativitas (merumuskan rekomendasi teknik yang sesuai kondisi setempat), Kewargaan (peduli pada ketahanan pangan dan kesejahteraan petani di wilayahnya), dan Komunikasi (menyampaikan hasil analisis dan rekomendasi secara lisan dan tertulis).')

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

activity_table('Pertemuan 1 (P1 3 JP) — Mengenal Keragaman Teknik Budi Daya Tanaman Pangan', [
    ('Kegiatan Pendahuluan', [
        (15, 'Sintaks 1 — Orientasi: guru menampilkan foto dan video budi daya padi sawah, padi gogo, serta sayuran di dataran tinggi dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN',
         ['"Anak-anak, perhatikan foto ini: padi yang ditanam di sawah berair dan padi yang ditanam di lahan kering. Apa bedanya?"',
          '"Guru menampilkan video singkat budi daya sayuran di dataran tinggi dan dataran rendah."'],
         ['Murid mengamati foto dan video, lalu menyampaikan dugaan awal tentang perbedaan teknik budi daya yang terlihat.',
          'Murid berbagi pengalaman menanam tanaman pangan di rumah atau di pekarangan.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang keragaman teknik budi daya tanaman pangan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: mengapa cara menanam padi di sawah berbeda dengan cara menanam padi di lahan kering?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan jawaban sementara tentang keragaman teknik budi daya.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: mengapa petani dataran tinggi menanam sayuran yang berbeda dengan petani dataran rendah?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang pengaruh ketinggian tempat dan ketersediaan air terhadap teknik budi daya.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (30, 'Sintaks 4 — Mengumpulkan data: murid mengamati contoh teknik budi daya tanaman pangan dari berbagai sumber.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Amati gambar dan bahan bacaan ini: catat teknik budi daya padi sawah, padi gogo, dan sayuran beserta ciri-cirinya."',
          '"Guru berkeliling, mengamati cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid mengamati gambar, video, dan bahan bacaan tentang teknik budi daya tanaman pangan.',
          'Murid mencatat ciri-ciri tiap teknik pada tabel pengamatan LKPD.'],
         '(kolaborasi, kemandirian)'),
        (25, 'Sintaks 5 — Menganalisis data: murid mengelompokkan teknik budi daya tanaman pangan berdasarkan ciri-cirinya.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Kelompokkan teknik-teknik yang kalian temukan: mana yang cocok untuk lahan basah, mana untuk lahan kering?"',
          '"Guru membimbing murid menyusun pengelompokan yang logis dan memberi contoh tambahan."'],
         ['Murid mengelompokkan teknik budi daya tanaman pangan dan menjelaskan dasar pengelompokannya.',
          'Murid membandingkan hasil pengelompokan kelompoknya dengan kelompok lain.'],
         '(penalaran kritis, komunikasi)'),
        (10, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan pengelompokan teknik budi daya tanaman pangan.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan hasil pengelompokannya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan keragaman teknik budi daya tanaman pangan yang benar."'],
         ['Murid mempresentasikan hasil pengelompokan teknik budi daya tanaman pangan.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan keragaman teknik budi daya tanaman pangan; asesmen formatif (exit ticket) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan tiga teknik budi daya tanaman pangan beserta satu ciri khasnya masing-masing."',
          '"Guru memberikan exit ticket: menuliskan satu teknik budi daya beserta ciri khasnya."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 3 JP) — Membandingkan Teknik Budi Daya Tanaman Pangan di Berbagai Dataran', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat contoh sayuran yang ditanam dengan dan tanpa mulsa.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat teknik budi daya yang kita kelompokkan kemarin? Perhatikan bedengan cabai dengan mulsa dan tanpa mulsa ini."',
          '"Guru menyampaikan tujuan: membandingkan teknik budi daya di dataran tinggi, sedang, dan rendah."'],
         ['Murid mengamati contoh dan mengingat kembali pengelompokan teknik pertemuan 1.',
          'Murid menyampaikan dugaan tentang fungsi mulsa pada budi daya sayuran.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang perbedaan teknik budi daya antar dataran.',
         'MEMAHAMI — BERKESADARAN',
         ['"Mengapa tomat dataran tinggi ditanam berbeda dengan tomat dataran rendah? Apa yang memengaruhi perbedaan itu?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan tentang teknik budi daya di berbagai dataran.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (30, 'Sintaks 4 — Mengumpulkan data: murid mengumpulkan data teknik budi daya dari studi literatur dan pengamatan.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Carilah dari bahan bacaan dan video: bagaimana teknik budi daya sayuran di dataran tinggi, sedang, dan rendah?"',
          '"Guru memastikan tiap kelompok mencatat sumber datanya dengan benar."'],
         ['Murid mengumpulkan data teknik budi daya tanaman pangan di tiga ketinggian dataran.',
          'Murid mencatat data pada tabel perbandingan LKPD.'],
         '(kolaborasi, kemandirian)'),
        (30, 'Sintaks 5 — Menganalisis data: murid membandingkan teknik budi daya antar dataran berdasarkan suhu, air, dan jenis tanaman.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Bandingkan data kalian: teknik apa yang berubah ketika ketinggian tempat berubah, dan mengapa?"',
          '"Guru membimbing murid menghubungkan suhu, ketersediaan air, dan pilihan teknik."'],
         ['Murid membandingkan teknik budi daya di dataran tinggi, sedang, dan rendah.',
          'Murid menjelaskan alasan perbedaan teknik berdasarkan kondisi lingkungan.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan tabel perbandingan teknik budi daya antar dataran.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Presentasikan tabel perbandingan kalian dan jelaskan satu perbedaan teknik yang paling menarik."',
          '"Guru memandu kelas menilai ketepatan perbandingan tiap kelompok."'],
         ['Murid mempresentasikan tabel perbandingan teknik budi daya antar dataran.',
          'Murid lain menanggapi dan mengajukan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan perbandingan teknik budi daya di berbagai dataran; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan satu perbedaan teknik budi daya sayuran di dataran tinggi dan dataran rendah beserta alasannya."',
          '"Guru memberikan kuis singkat: membandingkan dua teknik budi daya."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 3 JP) — Menganalisis Kesesuaian Teknik Budi Daya dengan Potensi Wilayah', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan peta potensi wilayah Kendari dan mengaitkannya dengan pilihan teknik budi daya.',
         'MEMAHAMI — BERKESADARAN',
         ['"Perhatikan peta ini: wilayah kita punya lahan kering, lahan basah, dan pekarangan sempit. Teknik apa yang cocok untuk masing-masing?"',
          '"Guru menyampaikan tujuan: menganalisis kesesuaian teknik dengan potensi wilayah."'],
         ['Murid mengamati peta dan menyampaikan dugaan tentang teknik yang cocok untuk tiap wilayah.',
          'Murid mengaitkan peta dengan kondisi lingkungan tempat tinggalnya.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang kesesuaian teknik dengan potensi wilayah.',
         'MEMAHAMI — BERKESADARAN',
         ['"Bagaimana cara menentukan teknik budi daya yang paling sesuai untuk suatu wilayah?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan tentang kesesuaian teknik dan potensi wilayah.',
          'Murid memilih satu wilayah contoh untuk dianalisis.'],
         '(penalaran kritis, kolaborasi)'),
        (35, 'Sintaks 4 — Mengumpulkan data: murid mengumpulkan data potensi wilayah (tanah, air, iklim, lahan) lewat pengamatan dan studi literatur.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Kumpulkan data potensi wilayah kalian: jenis tanah, ketersediaan air, curah hujan, dan luas lahan."',
          '"Guru memastikan tiap kelompok mencatat data dari sumber yang dapat dipercaya."'],
         ['Murid mengumpulkan data potensi wilayah dari pengamatan lingkungan dan studi literatur.',
          'Murid mencatat data pada lembar pengamatan kelompok.'],
         '(kolaborasi, kemandirian, kewargaan)'),
        (30, 'Sintaks 5 — Menganalisis data: murid menganalisis kesesuaian teknik budi daya tanaman pangan dengan data potensi wilayah.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Teknik mana yang paling sesuai dengan data potensi wilayah kalian? Jelaskan alasannya."',
          '"Guru membimbing murid menimbang kelebihan dan kekurangan tiap teknik untuk wilayahnya."'],
         ['Murid menganalisis kesesuaian teknik budi daya dengan potensi wilayahnya.',
          'Murid memeriksa kewajaran analisisnya bersama kelompok.'],
         '(penalaran kritis, kemandirian)'),
        (20, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan analisis kesesuaian teknik dengan potensi wilayah.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Presentasikan analisis kalian: teknik apa yang kalian pilih untuk wilayah kalian dan mengapa?"',
          '"Guru memandu diskusi kelas tentang perbedaan pilihan teknik antar kelompok."'],
         ['Murid mempresentasikan analisis kesesuaian teknik dengan potensi wilayah.',
          'Murid lain menanggapi dan membandingkan pilihan tekniknya.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan cara menganalisis kesesuaian teknik dengan potensi wilayah; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang memilih teknik budi daya setelah menganalisis potensi wilayah?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 3 JP) — Menganalisis Nilai Ekonomis Teknik Budi Daya Tanaman Pangan', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan data harga sayuran di pasar Kendari dan mengaitkannya dengan nilai ekonomis teknik budi daya.',
         'MEMAHAMI — BERKESADARAN',
         ['"Harga cabai minggu ini naik, sedangkan harga tomat turun. Apa kaitannya dengan teknik budi daya yang dipakai petani?"',
          '"Guru menyampaikan tujuan: menganalisis nilai ekonomis teknik budi daya tanaman pangan."'],
         ['Murid mengamati data harga dan menyampaikan pendapat tentang nilai ekonomis budi daya.',
          'Murid mengaitkan data harga dengan pengalaman berbelanja di pasar.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 4 — Mengumpulkan data: murid mengumpulkan data hasil panen dan harga jual tanaman pangan dari survei pasar.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Kumpulkan data hasil panen per meter persegi dan harga jualnya dari survei pasar atau wawancara pedagang."',
          '"Guru membimbing murid mencatat data survei dengan rapi dan jujur."'],
         ['Murid mengumpulkan data hasil panen dan harga jual tanaman pangan.',
          'Murid mencatat data survei pada tabel LKPD.'],
         '(kolaborasi, kemandirian)'),
        (30, 'Sintaks 5 — Menganalisis data: murid menghitung nilai ekonomis teknik budi daya dari hasil panen dan harga jual.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Hitung nilai ekonomisnya: hasil panen dikali harga jual, lalu bandingkan antar teknik."',
          '"Guru membimbing murid menghitung dengan teliti dan memeriksa kewajaran hasilnya."'],
         ['Murid menghitung nilai ekonomis beberapa teknik budi daya tanaman pangan.',
          'Murid membandingkan nilai ekonomis antar teknik.'],
         '(penalaran kritis, kemandirian)'),
        (20, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan rekomendasi teknik budi daya berdasarkan nilai ekonomisnya.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan rekomendasi kalian: teknik mana yang paling bernilai ekonomis untuk wilayah kita dan mengapa?"',
          '"Guru memandu kelas menilai rekomendasi tiap kelompok."'],
         ['Murid mempresentasikan rekomendasi teknik budi daya berdasarkan nilai ekonomis.',
          'Murid lain memberikan masukan dan menilai rekomendasi teman.'],
         '(komunikasi, kolaborasi, kewargaan)'),
    ]),
    ('Kegiatan Penutup', [
        (50, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 20 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: teknik budi daya apa yang akan kalian coba di rumah?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen mencoba satu teknik budi daya di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid menanam tanaman pangan di rumah.',
             'Asesmen Formatif: LKPD keragaman teknik budi daya tanaman pangan dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus pemilihan teknik budi daya.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Apakah kalian pernah menanam tanaman pangan di rumah, misalnya cabai, tomat, atau sayuran di pekarangan? Bagaimana cara kalian menanam dan merawatnya?',
          'Menurut kalian, mengapa cara menanam padi di sawah yang berair berbeda dengan cara menanam padi di lahan kering?',
          'Di pasar, harga sayuran kadang naik dan kadang turun. Menurut kalian, apa hubungannya dengan cara petani membudidayakan sayuran itu?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Mengenal Keragaman Teknik Budi Daya Tanaman Pangan', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: X  Tanggal: __________')
doc.add_paragraph('Tujuan: Mengenal keragaman teknik budi daya tanaman pangan dan menganalisis kesesuaian teknik dengan potensi wilayah serta nilai ekonomisnya melalui pengamatan, studi literatur, dan survei harga.')
doc.add_paragraph('Alat dan bahan: gambar dan video teknik budi daya tanaman pangan, bahan bacaan tentang padi sawah, padi gogo, dan sayuran dataran tinggi/rendah, data harga pasar, dan tabel pengamatan.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Amati gambar dan video teknik budi daya tanaman pangan, lalu catat ciri-ciri tiap teknik pada tabel pengamatan.',
          'Kelompokkan teknik budi daya yang kalian temukan berdasarkan lahan yang cocok (basah atau kering) dan ketinggian dataran.',
          'Kumpulkan data potensi wilayah kalian (jenis tanah, ketersediaan air, curah hujan, luas lahan) dari pengamatan dan studi literatur.',
          'Analisis kesesuaian tiap teknik dengan data potensi wilayah, lalu tentukan teknik yang paling sesuai.',
          'Kumpulkan data hasil panen dan harga jual dari survei pasar, hitung nilai ekonomis tiap teknik, dan tuliskan rekomendasi kelompok kalian.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Teknik budi daya', 'Lahan dan dataran yang cocok', 'Ciri khas teknik'])
for i, row in enumerate([
    ['1', 'Padi sawah', 'Lahan basah, dataran rendah', 'Membutuhkan air menggenang'],
    ['2', 'Padi gogo', 'Lahan kering, tadah hujan', 'Tanam di lahan kering tanpa genangan'],
    ['3', 'Sayuran dataran tinggi', 'Dataran tinggi, suhu sejuk', 'Contoh: kubis, wortel, kentang'],
    ['4', 'Sayuran dengan mulsa', 'Dataran rendah, lahan kering', 'Mulsa menjaga kelembapan tanah'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(lkpd.cell(i, j), t)
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan tabel pengamatan kalian, apa perbedaan utama teknik budi daya padi sawah dan padi gogo?',
          'Teknik budi daya apa yang paling sesuai dengan potensi wilayah tempat tinggal kalian? Jelaskan alasan kalian berdasarkan data potensi wilayah.',
          'Berdasarkan perhitungan nilai ekonomis, teknik budi daya tanaman pangan mana yang paling menguntungkan untuk wilayah kalian? Jelaskan dengan data hasil panen dan harga jual.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan pengamatan', 'Mencatat ciri teknik dengan benar dan lengkap', 'Mencatat ciri teknik dengan benar tetapi kurang lengkap', 'Catatan pengamatan sebagian benar', 'Tidak dapat mencatat ciri teknik'],
    ['Ketepatan analisis data', 'Analisis data benar, lengkap, dan disertai alasan', 'Analisis data benar tetapi kurang lengkap', 'Analisis data sebagian benar', 'Tidak dapat menganalisis data'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Seorang petani di dataran tinggi menanam kubis dan wortel, sedangkan petani di dataran rendah menanam cabai dan tomat. Perbedaan pilihan tanaman ini paling tepat dijelaskan oleh ....',
     ['harga benih yang berbeda di tiap daerah',
      'perbedaan suhu dan ketersediaan air antar dataran',
      'jumlah anggota keluarga petani',
      'warna tanah di tiap daerah']),
    ('Pak Budi memiliki lahan kering tadah hujan seluas 500 m². Teknik budi daya padi yang paling sesuai untuk lahan Pak Budi adalah ....',
     ['padi sawah dengan penggenangan air',
      'padi gogo karena ditanam di lahan kering tanpa genangan',
      'padi rawa karena membutuhkan air dalam',
      'padi sawah dengan sistem mina padi']),
    ('Dari survei pasar diperoleh data: teknik A menghasilkan 40 kg sayuran per petak dengan harga jual Rp8.000 per kg, sedangkan teknik B menghasilkan 25 kg sayuran per petak dengan harga jual Rp15.000 per kg. Kesimpulan yang paling tepat tentang nilai ekonomis kedua teknik adalah ....',
     ['teknik A lebih menguntungkan karena hasil panennya lebih banyak',
      'teknik B lebih menguntungkan karena nilai jual totalnya lebih besar (Rp375.000 dibanding Rp320.000)',
      'kedua teknik sama menguntungkannya karena sama-sama menghasilkan sayuran',
      'teknik A lebih menguntungkan karena harga jualnya lebih murah']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: keluarga Sari tinggal di lahan sempit di perkotaan dengan pekarangan berukuran 2 m x 3 m. Mereka ingin membudidayakan tanaman pangan yang bernilai ekonomis untuk kebutuhan keluarga dan dijual ke tetangga. Analisislah teknik budi daya tanaman pangan yang paling sesuai untuk keluarga Sari berdasarkan potensi lahan, ketersediaan air, dan nilai ekonomisnya, lalu susunlah rekomendasi kalian.',
          'Studi kasus: dua petani di desa yang sama menanam cabai dengan teknik yang berbeda. Petani pertama memakai mulsa plastik dan memperoleh panen 60 kg, sedangkan petani kedua tanpa mulsa memperoleh panen 35 kg, padahal luas lahan dan benihnya sama. Evaluasilah perbedaan hasil kedua petani itu dari sudut pandang teknik budi daya dan potensi wilayah, lalu susunlah saran perbaikan untuk petani kedua.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — perbedaan suhu dan ketersediaan air antar dataran.',
          'B — padi gogo karena ditanam di lahan kering tanpa genangan.',
          'B — teknik B lebih menguntungkan karena nilai jual totalnya lebih besar (Rp375.000 dibanding Rp320.000).']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji pemahaman keragaman teknik budi daya berdasarkan kondisi dataran. Soal 2 menguji kesesuaian teknik dengan potensi lahan. Soal 3 menguji perhitungan nilai ekonomis dari hasil panen dan harga jual — murid yang menjawab benar menunjukkan kemampuan menganalisis data, bukan sekadar hafalan.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan teknik, potensi wilayah, dan nilai ekonomis secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi pilihan teknik, dan merumuskan rekomendasi yang dapat diterapkan.')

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
