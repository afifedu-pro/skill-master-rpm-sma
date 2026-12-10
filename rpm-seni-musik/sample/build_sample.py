#!/usr/bin/env python3
"""Build contoh RPM Seni Musik SMA Fase E (Skill Master RPM SMA v1.0).
Sub-materi: Nada, irama, dan melodi (MUS-01) — 4 TP, 4 pertemuan @ 2 JP (45 menit),
model Discovery Learning (P1), Inquiry Learning (P2), Cooperative Learning (P3),
Project Based Learning (P4). TP dibaca dari references/tp-cache.json (sumber tunggal).
Sub-materi dan TP sama dengan sample lama (RPM-Seni-Musik-X-Nada-Irama-dan-Melodi.docx)
agar bisa dibandingkan; sample baru ini mengikuti prompt yang sudah diselaraskan
(Kerangka Teoritis Modul 3.1 & 3.2).
Jalankan: python3 build_sample.py  ->  RPM-Seni-Musik-X-Nada-Irama-dan-Melodi.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Seni-Musik-X-Nada-Irama-dan-Melodi.docx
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
OUT = os.path.join(BASE, 'RPM-Seni-Musik-X-Nada-Irama-dan-Melodi.docx')

SUB = 'Nada, irama, dan melodi'
MAT = 'MUS-01'
TOPIK = 'Unsur-unsur musik (nada, irama, melodi, harmoni, timbre, tempo, dan dinamika)'
CP = json.load(open(CACHE, encoding='utf-8'))[MAT]['cp_target']
TPS = json.load(open(CACHE, encoding='utf-8'))[MAT]['sub_materi'][SUB]
SEKOLAH = 'SMA Negeri 6 Kendari'
GURU = 'Herwin Hamid, S.Pd., M.Pd.'
NIP = '198204302006041007'
KOTA = 'Kendari'
KELAS = 'X'
FASE = 'Fase E'
N_PERT = 4
JP = [2, 2, 2, 2]  # 2 JP @ 45 menit = 90 menit per pertemuan
MODELS = ['Discovery Learning', 'Inquiry Learning', 'Cooperative Learning', 'Project Based Learning']
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Kolaborasi', 'Kreativitas'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Seni Musik'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku X Bab I — Eksplorasi Bunyi dalam Musik')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai empat model secara berurutan: Discovery Learning (P1) untuk menemukan nada dan irama dari rangsangan bunyi; Inquiry Learning (P2) untuk menyelidiki hubungan nada, irama, dan melodi; Cooperative Learning (P3) untuk berlatih memainkan pola melodi secara berkelompok; Project Based Learning (P4) untuk mencipta variasi melodi pendek sebagai karya. Guru memfasilitasi dengan pertanyaan pemantik, contoh audio, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Guru Seni Musik sebagai fasilitator; murid antar kelompok sebagai teman berlatih dan penilai sejawat; orang tua/wali dilibatkan lewat tugas mendengarkan lagu daerah di rumah; narasumber musisi daerah bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Ruang kelas dan ruang musik; alat musik melodis (pianika, recorder) dan ritmis yang tersedia di sekolah; sudut mendengarkan dengan contoh audio lagu daerah dan modern; suasana aman untuk mencoba, salah, dan memperbaiki.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Kanal musik dan konten belajar interaktif untuk contoh audio lagu; aplikasi alat musik digital (pianika virtual, metronom) untuk latihan mandiri; perekam audio untuk mendokumentasikan karya variasi melodi murid.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang lagu yang sering didengar murid dan pengalaman bermain alat musik (Lampiran 1). Asesmen Formatif: LKPD identifikasi nada dan irama, rubrik observasi kinerja kelompok, dan Jurnal Refleksi Mandiri di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus tentang nada, irama, dan melodi di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis hubungan nada, irama, dan melodi dari contoh lagu), Kolaborasi (latihan ansambel dan penciptaan karya berkelompok), dan Kreativitas (menciptakan variasi melodi pendek dari pola nada yang diberikan).')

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
        (10, 'Sintaks 1 — Orientasi: guru memutar potongan lagu daerah dan lagu modern, lalu menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN',
         ['"Anak-anak, dengarkan potongan lagu ini. Apa yang kalian rasakan? Unsur musik apa yang paling menonjol di telinga kalian?"',
          '"Hari ini kita menemukan sendiri apa itu nada dan irama. Perhatikan baik-baik setiap bunyi yang kalian dengar."'],
         ['Murid mendengarkan potongan lagu daerah dan lagu modern dengan saksama.',
          'Murid menyampaikan kesan awal tentang lagu yang didengar dan menebak unsur musiknya.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Stimulation — murid dikenalkan pada rangsangan bunyi: guru memainkan tangga nada diatonis dan pola irama.',
         'MEMAHAMI — BERKESADARAN',
         ['"Dengarkan tangga nada do–re–mi–fa–sol ini. Nada mana yang paling tinggi? Nada mana yang paling rendah?"',
          '"Guru memainkan pola irama panjang-pendek dengan tepuk tangan dan meminta murid menirukannya."'],
         ['Murid mendengarkan dan menirukan tangga nada diatonis yang dimainkan guru.',
          'Murid menirukan pola irama panjang-pendek dengan tepuk tangan dan alat ritmis.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Problem Statement — murid merumuskan pertanyaan tentang nada dan irama.',
         'MEMAHAMI — BERKESADARAN',
         ['"Pertanyaan apa yang muncul di benak kalian tentang tinggi-rendah nada dan panjang-pendek irama ini?"',
          '"Guru membimbing murid merumuskan pertanyaan yang dapat diselidiki lewat mendengarkan."'],
         ['Murid merumuskan pertanyaan tentang nada dan irama secara berkelompok.',
          'Murid memilih satu pertanyaan kelompok untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Data Collection — murid mengumpulkan data bunyi: mendengarkan lagu dan mencatat pola nada serta iramanya.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Dengarkan lagu ini sekali lagi dan catat pola tinggi-rendah nada serta panjang-pendek iramanya."',
          '"Guru memutar lagu dua kali dan memastikan tiap kelompok mencatat dengan teliti."'],
         ['Murid mendengarkan lagu dan mencatat pola tinggi-rendah nada pada LKPD.',
          'Murid mencatat pola panjang-pendek irama dan menandai bagian lagu yang berubah tempo.'],
         '(kolaborasi, kemandirian)'),
        (10, 'Data Processing — murid mengolah data: mengelompokkan nada tinggi/rendah dan irama panjang/pendek.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Kelompokkan catatan kalian: nada mana yang tinggi, mana yang rendah? Irama mana yang panjang, mana yang pendek?"',
          '"Guru memeriksa pengelompokan tiap kelompok dan meluruskan yang masih keliru."'],
         ['Murid mengelompokkan nada berdasarkan tinggi-rendahnya dan irama berdasarkan panjang-pendeknya.',
          'Murid membandingkan hasil pengelompokan kelompoknya dengan kelompok lain.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan pengertian nada dan irama; asesmen formatif (exit ticket) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian temukan hari ini tentang nada dan irama?"',
          '"Guru memberikan exit ticket: tuliskan satu contoh nada tinggi dan satu contoh irama pendek dari lagu yang didengar."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat di jurnal.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Inquiry Learning — TP 2', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat permainan tebak nada dan tebak irama.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat nada dan irama? Mari kita bermain tebak nada: dengarkan bunyi ini, tinggi atau rendah?"',
          '"Guru menyampaikan tujuan: menyelidiki bagaimana nada dan irama membentuk melodi."'],
         ['Murid mengikuti permainan tebak nada dan tebak irama dari potongan lagu.',
          'Murid menyampaikan dugaan tentang hubungan nada, irama, dan melodi.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (10, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang pembentukan melodi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Bagaimana nada dan irama bergabung menjadi sebuah melodi yang enak didengar?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki lewat analisis notasi."'],
         ['Murid merumuskan pertanyaan penyelidikan tentang pembentukan melodi secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (10, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan tentang hubungan nada, irama, dan melodi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: bila iramanya diubah, apakah melodinya tetap sama?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang hubungan nada, irama, dan melodi.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (25, 'Sintaks 4 — Mengumpulkan data: murid menganalisis notasi lagu dan menyanyikan melodinya.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Perhatikan notasi lagu ini. Nyanyikan melodinya, lalu tandai motif yang berulang."',
          '"Guru berkeliling, mendengarkan nyanyian tiap kelompok, dan memberi umpan balik."'],
         ['Murid menganalisis notasi lagu dan menyanyikan melodinya secara berkelompok.',
          'Murid menandai motif melodi yang berulang dan mencatat pola nadanya pada LKPD.'],
         '(kolaborasi, kemandirian, kreativitas)'),
        (15, 'Sintaks 5 — Menganalisis data: murid membandingkan melodi lagu daerah dan lagu modern.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bandingkan melodi lagu daerah dan lagu modern ini: apa persamaan dan perbedaannya?"',
          '"Guru membimbing murid menghubungkan pola nada dan irama dengan karakter lagu."'],
         ['Murid membandingkan melodi dua lagu berdasarkan pola nada dan iramanya.',
          'Murid menjelaskan hubungan nada dan irama dalam pembentukan melodi dengan contoh.'],
         '(penalaran kritis, komunikasi)'),
        (10, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan hasil penyelidikan.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan hasil penyelidikannya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan cara menjelaskan hubungan nada, irama, dan melodi dengan istilah musik yang tepat."'],
         ['Murid mempresentasikan hasil analisis melodi kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan hubungan nada dan irama dalam pembentukan melodi; asesmen formatif (kuis singkat) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Jelaskan dengan kata-kata kalian sendiri: bagaimana melodi terbentuk dari nada dan irama?"',
          '"Guru memberikan kuis singkat: tuliskan motif melodi dari lagu yang sudah dianalisis."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Cooperative Learning — TP 3', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengajak murid menyanyikan lagu bersama dan mengaitkannya dengan latihan ansambel.',
         'MEMAHAMI — BERKESADARAN',
         ['"Mari kita nyanyikan lagu ini bersama. Perhatikan iramanya — siapa yang bisa menjaga ketukan dengan tepat?"',
          '"Guru menyampaikan tujuan: memainkan pola melodi sederhana dengan irama yang tepat secara berkelompok."'],
         ['Murid menyanyikan lagu bersama sambil menjaga ketukan irama.',
          'Murid menyampaikan pengalaman berlatih alat musik secara berkelompok.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (10, 'Sintaks 2 — Menyampaikan tujuan dan memotivasi: guru menjelaskan tugas ansambel kelompok.',
         'MEMAHAMI — BERKESADARAN',
         ['"Hari ini tiap kelompok memainkan pola melodi lagu ini: ada yang memegang melodi, ada yang mengiringi."',
          '"Guru menunjukkan contoh sajian ansambel sederhana lewat rekaman audio."'],
         ['Murid mendengarkan contoh sajian ansambel dan memperhatikan pembagian perannya.',
          'Murid menyampaikan pertanyaan tentang tugas kelompoknya.'],
         '(penalaran kritis, kolaborasi)'),
        (10, 'Sintaks 3 — Menyajikan informasi: guru menunjukkan pola melodi dan pembagian peran alat musik.',
         'MEMAHAMI — BERKESADARAN',
         ['"Perhatikan pola melodi ini di notasi. Pianika memegang melodi, sedangkan alat ritmis menjaga irama."',
          '"Guru mendemonstrasikan cara memainkan pola melodi dengan irama yang tepat."'],
         ['Murid memperhatikan demonstrasi guru dan mencatat pola melodi kelompoknya.',
          'Murid bertanya tentang bagian yang belum dipahami dari pola melodi itu.'],
         '(penalaran kritis, kemandirian)'),
        (5, 'Sintaks 4 — Mengorganisasikan kelompok: murid membagi peran dalam kelompok.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bagilah peran: siapa memegang melodi, siapa mengiringi, siapa menjaga tempo?"',
          '"Guru memastikan tiap kelompok memiliki pembagian peran yang jelas."'],
         ['Murid membagi peran dalam kelompok sesuai alat musik yang dikuasai.',
          'Murid menyiapkan alat musik dan notasi pola melodi kelompoknya.'],
         '(kolaborasi, kemandirian)'),
        (30, 'Sintaks 5 — Membimbing kerja kelompok: murid berlatih memainkan pola melodi dengan irama yang tepat.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Berlatihlah perlahan dulu, lalu naikkan tempo sedikit demi sedikit. Dengarkan teman sekelompokmu."',
          '"Guru berkeliling, mendengarkan latihan tiap kelompok, dan memberi masukan tentang ketepatan irama."'],
         ['Murid berlatih memainkan pola melodi sederhana dengan alat musik melodis secara berkelompok.',
          'Murid menyesuaikan irama dan tempo permainan dengan kelompoknya hingga selaras.'],
         '(kolaborasi, kemandirian, kreativitas)'),
        (15, 'Sintaks 6 — Evaluasi: tiap kelompok menampilkan pola melodinya dan teman memberi tanggapan.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau tampil duluan? Kelompok lain, dengarkan dan beri tanggapan yang membangun."',
          '"Guru memandu kelas menilai ketepatan irama dan kekompakan tiap sajian."'],
         ['Murid menampilkan pola melodi kelompoknya di depan kelas.',
          'Murid lain memberikan tanggapan dan saran perbaikan atas sajian teman.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan cara memainkan pola melodi dengan irama yang tepat; asesmen formatif (jurnal refleksi) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang paling sulit saat berlatih bersama kelompok? Bagaimana kalian mengatasinya?"',
          '"Guru meminta murid menuliskan refleksi latihan di jurnal kemajuan bermusik."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi latihan di jurnal.',
          'Murid menuliskan rencana latihan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Project Based Learning — TP 4', [
    ('Kegiatan Pendahuluan', [
        (5, 'Sintaks 1 — Orientasi: guru mengajukan pertanyaan mendasar tentang penciptaan variasi melodi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Pernahkah kalian mengubah sedikit melodi lagu yang dikenal, lalu terdengar berbeda tetapi tetap enak? Bagaimana caranya?"',
          '"Guru menyampaikan tujuan: mencipta variasi melodi pendek dari pola nada yang diberikan."'],
         ['Murid menyampaikan pengalaman mengubah melodi lagu yang dikenal.',
          'Murid menyampaikan dugaan tentang cara menciptakan variasi melodi.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (10, 'Sintaks 2 — Menentukan pertanyaan mendasar: murid merumuskan proyek variasi melodi kelompoknya.',
         'MEMAHAMI — BERKESADARAN',
         ['"Variasi melodi seperti apa yang akan kalian ciptakan dari pola nada do–mi–sol ini?"',
          '"Guru membimbing murid merumuskan pertanyaan proyek yang jelas dan dapat dikerjakan."'],
         ['Murid merumuskan pertanyaan proyek variasi melodi secara berkelompok.',
          'Murid memilih pola nada dasar untuk variasinya.'],
         '(penalaran kritis, kolaborasi)'),
        (10, 'Sintaks 3 — Mendesain rencana proyek: murid merancang variasi melodi dari tangga nada diatonis dan kromatis.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Rancang dulu variasinya di notasi: nada mana yang diubah, irama mana yang dipertahankan?"',
          '"Guru memeriksa rancangan tiap kelompok dan memberi masukan."'],
         ['Murid merancang variasi melodi pendek pada notasi dan membagi tugas penciptaan.',
          'Murid menentukan tangga nada dan alat musik yang dipakai untuk karyanya.'],
         '(kreativitas, kolaborasi)'),
        (15, 'Sintaks 4 — Menyusun jadwal dan mencipta karya: murid mencipta dan merekam variasi melodinya.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Ciptakan variasinya sekarang, mainkan, dengarkan, lalu perbaiki bila ada nada yang janggal."',
          '"Guru berkeliling, mendengarkan karya tiap kelompok, dan memberi umpan balik."'],
         ['Murid mencipta variasi melodi pendek dan memainkannya dengan alat musik.',
          'Murid merekam karyanya dengan perekam audio sebagai dokumentasi.'],
         '(kreativitas, kemandirian, kolaborasi)'),
        (10, 'Sintaks 5 — Menguji hasil dan presentasi: kelompok menampilkan variasi melodi dan menerima umpan balik.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Tampilkan variasi melodi kalian. Kelompok lain, beri tanggapan: apa yang menarik dari variasi itu?"',
          '"Guru memandu kelas menilai keaslian dan keselarasan variasi tiap kelompok."'],
         ['Murid menampilkan variasi melodi kelompoknya di depan kelas.',
          'Murid lain memberikan tanggapan dan saran perbaikan atas karya teman.'],
         '(komunikasi, kolaborasi, kreativitas)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: variasi melodi apa yang paling kalian banggakan, dan apa rencana latihan kalian minggu depan?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan refleksi dan komitmen latihan bermusik di jurnal refleksi.'],
         '(kemandirian, penalaran kritis, kreativitas)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang lagu yang sering didengar murid dan pengalaman bermain alat musik.',
             'Asesmen Formatif: LKPD identifikasi nada dan irama, rubrik observasi kinerja kelompok, dan Jurnal Refleksi Mandiri.',
             'Asesmen Sumatif: 3 soal Pilihan Ganda Kontekstual (HOTS) tentang nada, irama, dan melodi beserta kunci jawaban dan pembahasan.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara lisan sebelum kegiatan inti dimulai. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Lagu apa yang paling sering kamu dengarkan minggu ini? Menurutmu, apa yang membuat lagu itu enak didengar?',
          'Pernahkah kamu memainkan alat musik? Alat musik apa dan lagu apa yang kamu mainkan?',
          'Menurutmu, apa bedanya lagu yang dinyanyikan dengan tempo cepat dan lagu yang dinyanyikan dengan tempo lambat?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Identifikasi Nada, Irama, dan Melodi', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: X  Tanggal: __________')
doc.add_paragraph('Tujuan: Mengidentifikasi tinggi-rendah nada dan panjang-pendek irama dalam sebuah lagu melalui kegiatan mendengarkan dan menirukan melodi sederhana.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Dengarkan lagu yang diputar guru dan catat pola tinggi-rendah nada serta panjang-pendek iramanya.',
          'Tandai bagian lagu yang menggunakan tempo cepat dan tempo lambat beserta dinamikanya.',
          'Mainkan pola melodi lagu tersebut dengan pianika atau alat musik melodis yang tersedia.',
          'Diskusikan hasil pengamatan kelompokmu dan presentasikan di depan kelas.']:
    list_para(doc, s, lk_num)
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Bagaimana hubungan antara nada dan irama dalam membentuk melodi lagu yang kamu dengarkan?',
          'Apa yang terjadi pada karakter lagu bila temponya diubah dari lambat menjadi cepat? Jelaskan dengan contoh.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Ketepatan memainkan melodi', 'Melodi dimainkan tepat nada dan iramanya', 'Melodi dimainkan dengan sedikit kesalahan', 'Melodi sering salah nada atau irama', 'Tidak dapat memainkan melodi'],
    ['Ketepatan irama', 'Irama dijaga dengan konsisten sepanjang lagu', 'Irama kadang tidak konsisten', 'Irama sering berubah tanpa sengaja', 'Tidak dapat menjaga irama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan musikal. Waktu 30 menit; ketuntasan 75; komposisi nilai 40% produk + 60% tes HOTS (dapat disesuaikan).')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Seorang murid memainkan melodi lagu daerah dengan pianika. Pada bagian reff, ia memainkan nada-nada dengan irama yang lebih cepat dan suara yang lebih keras daripada bagian awal. Perubahan irama dan dinamika tersebut menunjukkan bahwa murid ....',
     ['belum memahami tinggi-rendah nada dalam lagu tersebut.',
      'mengekspresikan karakter lagu melalui tempo dan dinamika.',
      'memainkan lagu tanpa memperhatikan harmoni yang digunakan.',
      'mengubah tangga nada lagu menjadi tangga nada kromatis.']),
    ('Dalam sebuah lagu, pola nada do–mi–sol dimainkan berulang dengan irama yang sama, lalu diakhiri dengan pola nada do–re–mi–fa–sol yang berbeda. Pola nada yang berulang tersebut dalam unsur musik disebut ....',
     ['motif melodi.', 'akor diminished.', 'timbre vokal.', 'birama irregular.']),
    ('Kelompok murid diminta menyajikan lagu modern Indonesia di depan kelas. Sebelum tampil, mereka berlatih menentukan tempo yang sesuai dengan karakter lagu dan membagi peran vokal serta alat musik. Langkah yang dilakukan kelompok tersebut paling tepat menunjukkan penerapan unsur musik ....',
     ['nada dan irama saja.',
      'tempo, dinamika, dan harmoni dalam penyajian.',
      'timbre tanpa memperhatikan tempo.',
      'tangga nada kromatis tanpa irama.']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: sebuah kelompok ansambel sekolah diminta menyajikan lagu daerah pada acara peringatan hari besar, tetapi saat latihan melodinya terdengar datar dan iramanya sering tidak kompak. Analisislah penyebabnya dari sudut unsur nada, irama, dan melodi, lalu susunlah rencana latihan perbaikan yang konkret untuk kelompok itu.',
          'Studi kasus: seorang murid menciptakan variasi melodi dari lagu daerah yang dikenal, tetapi teman-temannya merasa variasinya sulit dikenali lagi sebagai lagu itu. Evaluasilah variasi tersebut: bagian mana yang masih menjaga identitas lagu dan bagian mana yang sudah terlalu jauh menyimpang, lalu berikan rekomendasi perbaikan.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — mengekspresikan karakter lagu melalui tempo dan dinamika (irama yang lebih cepat berkaitan dengan tempo, sedangkan suara yang lebih keras berkaitan dengan dinamika).',
          'A — motif melodi (pola nada yang berulang dengan irama yang sama adalah motif, yaitu unit melodi terkecil yang menjadi bahan pengembangan lagu).',
          'B — tempo, dinamika, dan harmoni dalam penyajian (menentukan tempo, mengatur dinamika, dan membagi peran vokal serta alat musik berarti menerapkan tempo, dinamika, dan harmoni secara bersamaan dalam penyajian).']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji penerapan tempo dan dinamika dalam ekspresi lagu. Soal 2 menguji pemahaman motif sebagai unsur pembentuk melodi. Soal 3 menguji penerapan unsur musik secara bersamaan dalam penyajian — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan istilah.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu unsur musik yang relevan; Multistructural (2) — menyebut beberapa unsur musik tetapi belum terhubung; Relational (3) — menghubungkan nada, irama, dan melodi secara koheren dengan contoh; Extended Abstract (4) — menganalisis kasus, mengevaluasi sajian atau karya, dan merumuskan rekomendasi yang dapat diterapkan.')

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
