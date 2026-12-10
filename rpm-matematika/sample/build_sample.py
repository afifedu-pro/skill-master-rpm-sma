#!/usr/bin/env python3
"""Build contoh RPM Matematika SMA Fase E (Skill Master RPM SMA v1.0).
Sub-materi: Sifat-sifat eksponen dan bentuk akar (MAT-01) — 4 TP, 4 pertemuan @ 2 JP
(45 menit), model Discovery Learning / Inquiry Learning / Problem Based Learning.
TP dibaca dari references/tp-cache.json (sumber tunggal). Sub-materi dan TP sama
dengan sample lama (RPM-Matematika-X-Sifat-Sifat-Eksponen-dan-Bentuk-Akar.docx)
agar bisa dibandingkan; skenario kini mengikuti Kerangka Teoritis §1.7
(rp-pm-generator-skills-matematika.md): label pengalaman belajar + prinsip
dipetakan dari sintaks model (Logika wajib §3.2).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Matematika-Sifat-Sifat-Eksponen-dan-Bentuk-Akar.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Matematika-Sifat-Sifat-Eksponen-dan-Bentuk-Akar.docx
Pola kode mengikuti references/layout-standard.md (fresh_num_id + startOverride=1,
merge Tahap sekali tulis, opsi PG teks biasa) dan diadaptasi dari
rpm-fisika/sample/build_sample.py."""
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
OUT = os.path.join(BASE, 'RPM-Contoh-Matematika-Sifat-Sifat-Eksponen-dan-Bentuk-Akar.docx')

SUB = 'Sifat-sifat eksponen dan bentuk akar'
MAT = 'MAT-01'
TOPIK = 'Bilangan'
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
MODELS = ['Discovery Learning', 'Inquiry Learning', 'Discovery Learning',
          'Problem Based Learning']
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Kemandirian', 'Kewargaan'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Matematika'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku X Bab 1 — Eksponen')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Discovery Learning, Inquiry Learning, dan Problem Based Learning secara bergantian per pertemuan: murid menemukan sifat-sifat bilangan berpangkat lewat eksplorasi pola perkalian berulang, menyelidiki pangkat pecahan dan pangkat negatif, menyederhanakan bentuk akar, lalu memodelkan masalah kontekstual (pertumbuhan bakteri dan tabungan berbunga majemuk). Guru memfasilitasi dengan pertanyaan pemantik, LKPD berjenjang, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Informatika untuk pemanfaatan spreadsheet dalam mengolah data pola bilangan; orang tua dilibatkan lewat tugas observasi praktik menabung dan bunga di lingkungan rumah; narasumber dari koperasi sekolah bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Ruang kelas ditata berkelompok dengan sudut alat (kalkulator, kertas lipat, dan kartu pola bilangan); suasana aman untuk mencoba, salah, dan memperbaiki dugaan.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Kalkulator dan spreadsheet untuk menguji dugaan pola pangkat serta menghitung bunga majemuk; hasil penyelidikan dipresentasikan lewat slide dan infografis digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang perkalian berulang dan bentuk akar (Lampiran 1). Asesmen Formatif: LKPD eksplorasi pola bilangan berpangkat dan bentuk akar, rubrik observasi kinerja kelompok, serta jurnal refleksi mandiri di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus literasi finansial di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menemukan dan membuktikan sifat bilangan berpangkat dari pola), Kemandirian (menyelidiki dan menyelesaikan masalah secara mandiri), dan Kewargaan (mengambil keputusan finansial yang bertanggung jawab berdasarkan perhitungan yang benar).')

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

activity_table('Pertemuan 1 (P1 2 JP) — Discovery Learning — TP 1: Pengertian dan Sifat Operasi Bilangan Berpangkat', [
    ('Kegiatan Pendahuluan', [
        (10, 'Apersepsi dan motivasi: guru mengaitkan perkalian berulang dengan pengalaman murid dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN',
         ['"Anak-anak, tuliskan 3 × 3 × 3 × 3 dalam bentuk yang lebih singkat. Pernahkah kalian menulis perkalian berulang dengan cara singkat?"',
          '"Guru menyampaikan tujuan: hari ini kita menemukan sendiri sifat-sifat bilangan berpangkat."'],
         ['Murid menuliskan perkalian berulang dengan cara singkat sesuai gagasannya.',
          'Murid menyampaikan pengalaman berhitung dengan bilangan yang berulang.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 1 — Stimulasi: guru menampilkan tabel perkalian berulang 2¹ sampai 2⁶ dan meminta murid mengamati polanya.',
         'MEMAHAMI — BERKESADARAN',
         ['"Amati tabel ini. Pola apa yang kalian lihat pada hasil 2¹, 2², 2³, sampai 2⁶?"',
          '"Guru membimbing murid memperhatikan keteraturan hasil perkalian berulang."'],
         ['Murid mengamati tabel perkalian berulang dan mencatat pola yang ditemukan.',
          'Murid menyampaikan dugaan pola kepada kelompoknya.'],
         '(penalaran kritis, kolaborasi)'),
        (10, 'Sintaks 2 — Identifikasi masalah: murid merumuskan pertanyaan tentang cara menulis dan mengalikan bilangan berpangkat.',
         'MEMAHAMI — BERKESADARAN',
         ['"Pertanyaan apa yang muncul dari tabel ini? Bagaimana bila pangkatnya dijumlahkan?"',
          '"Guru membantu murid merumuskan pertanyaan yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 3 — Pengumpulan data: murid melengkapi tabel perkalian berulang dan mencatat hasil operasi bilangan berpangkat.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lengkapi tabel di LKPD: hitung 2³ × 2² dengan perkalian berulang, lalu tuliskan hasilnya sebagai perpangkatan."',
          '"Guru berkeliling, memeriksa cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid melengkapi tabel perkalian berulang pada LKPD secara berkelompok.',
          'Murid mencatat hasil operasi bilangan berpangkat dengan teliti.'],
         '(kolaborasi, kemandirian)'),
        (15, 'Sintaks 4 — Pengolahan data: murid menemukan sifat a^m × a^n = a^(m+n) dari pola data yang dikumpulkan.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Mengapa 2³ × 2² sama dengan 2⁵? Coba jelaskan dengan perkalian berulang!"',
          '"Guru memandu murid merumuskan sifat perkalian bilangan berpangkat dengan kata-kata sendiri."'],
         ['Murid menganalisis pola data dan merumuskan sifat perkalian bilangan berpangkat.',
          'Murid menguji rumusannya pada contoh bilangan berpangkat yang lain.'],
         '(penalaran kritis, kemandirian)'),
        (10, 'Sintaks 5 — Verifikasi: murid menguji sifat yang ditemukan pada soal-soal baru.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Ujilah sifat ini: apakah 3⁴ × 3⁻¹ sama dengan 3³? Buktikan dengan perkalian berulang."',
          '"Guru meminta tiap kelompok mempresentasikan hasil verifikasinya secara singkat."'],
         ['Murid menguji sifat bilangan berpangkat pada beberapa contoh soal.',
          'Murid membandingkan hasil verifikasi antar kelompok.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan pengertian eksponen dan sifat operasinya; asesmen formatif (exit ticket) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: sederhanakan 5² × 5³."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Inquiry Learning — TP 2: Pangkat Pecahan dan Pangkat Negatif', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas sifat perkalian bilangan berpangkat pertemuan 1 lewat soal pemantik pangkat negatif dan pangkat pecahan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat sifat a^m × a^n? Sekarang, berapa nilai 2⁻¹ dan 8^(1/3) menurut kalian?"',
          '"Guru menyampaikan tujuan: menyelidiki arti pangkat negatif dan pangkat pecahan."'],
         ['Murid mengingat kembali sifat bilangan berpangkat dari pertemuan 1.',
          'Murid menyampaikan dugaan awal tentang nilai 2⁻¹ dan 8^(1/3).'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (10, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang arti pangkat negatif dan pangkat pecahan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: apa arti pangkat negatif? Apa arti pangkat pecahan?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (10, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan tentang nilai pangkat negatif dan pangkat pecahan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: apakah 2⁻¹ sama dengan 1/2? Apakah 8^(1/3) sama dengan 2?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang pangkat negatif dan pangkat pecahan.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (10, 'Sintaks 4 — Merancang penyelidikan: murid merancang cara menguji hipotesis dengan pola pembagian berulang dan akar.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bagaimana cara menguji dugaan kalian? Pola pembagian berulang apa yang bisa dipakai?"',
          '"Guru memeriksa rancangan tiap kelompok dan memberi masukan."'],
         ['Murid menyusun langkah penyelidikan dan membagi peran dalam kelompok.',
          'Murid menyiapkan tabel pola dan kalkulator untuk menguji dugaan.'],
         '(kolaborasi, kemandirian)'),
        (25, 'Sintaks 4 (lanjutan) — Melakukan penyelidikan: murid menguji hipotesis lewat pola 2³, 2², 2¹, 2⁰, 2⁻¹ dan hubungan pangkat pecahan dengan akar.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Lanjutkan polanya: 8, 4, 2, 1, lalu berapa? Apa yang terjadi bila pangkatnya terus berkurang?"',
          '"Guru berkeliling, mengamati cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid melengkapi tabel pola pangkat dan mencatat keteraturannya.',
          'Murid menguji hubungan 8^(1/3) dengan akar pangkat tiga dari 8.'],
         '(kolaborasi, kemandirian)'),
        (15, 'Sintaks 5 — Menganalisis data: murid merumuskan definisi pangkat negatif dan pangkat pecahan dari pola yang ditemukan.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Dari pola kalian, apa arti a⁻ⁿ? Apa arti a^(1/n)?"',
          '"Guru membimbing murid merumuskan definisi dengan kata-kata sendiri."'],
         ['Murid merumuskan definisi pangkat negatif dan pangkat pecahan.',
          'Murid membandingkan rumusan kelompoknya dengan kelompok lain.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan arti pangkat negatif dan pangkat pecahan; asesmen formatif (kuis singkat) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan arti 5⁻² dan 27^(1/3) dengan kata-kata kalian sendiri."',
          '"Guru memberikan kuis singkat: tentukan nilai 4⁻¹ dan 16^(1/4)."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Discovery Learning — TP 3: Bentuk Akar dan Merasionalkan Penyebut', [
    ('Kegiatan Pendahuluan', [
        (10, 'Apersepsi dan motivasi: guru mengajukan teka-teki akar — bilangan berapakah yang jika dikuadratkan menghasilkan 50?',
         'MEMAHAMI — BERKESADARAN',
         ['"Bilangan berapakah yang jika dikuadratkan menghasilkan 50? Mengapa jawabannya sulit ditulis sebagai pecahan biasa?"',
          '"Guru menyampaikan tujuan: menemukan bentuk akar dan cara merasionalkan penyebut."'],
         ['Murid mencoba menjawab teka-teki dan menyampaikan gagasannya.',
          'Murid mengaitkan teka-teki dengan pengalaman mengukur sisi persegi.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 1 — Stimulasi: guru menampilkan pendekatan desimal √2 dengan kalkulator dan meminta murid mengamati polanya.',
         'MEMAHAMI — BERKESADARAN',
         ['"Hitung √2 dengan kalkulator: 1,41421356... Apakah desimalnya berhenti atau berulang?"',
          '"Guru membimbing murid menyadari bahwa √2 bukan bilangan rasional."'],
         ['Murid menghitung pendekatan desimal beberapa bentuk akar dengan kalkulator.',
          'Murid mencatat pola desimal yang tidak berhenti dan tidak berulang.'],
         '(penalaran kritis, kemandirian)'),
        (10, 'Sintaks 2 — Identifikasi masalah: murid merumuskan pertanyaan tentang penyederhanaan bentuk akar.',
         'MEMAHAMI — BERKESADARAN',
         ['"Pertanyaan apa yang muncul? Kapan suatu bentuk akar dapat disederhanakan?"',
          '"Guru membantu murid merumuskan pertanyaan yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 3 — Pengumpulan data: murid menyederhanakan bentuk akar dengan memfaktorkan bilangan kuadrat sempurna.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Sederhanakan √72: bilangan kuadrat sempurna apa yang membagi 72?"',
          '"Guru berkeliling, memeriksa cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid menyederhanakan berbagai bentuk akar pada LKPD secara berkelompok.',
          'Murid mencatat langkah penyederhanaan dengan teliti.'],
         '(kolaborasi, kemandirian)'),
        (15, 'Sintaks 4 — Pengolahan data: murid menemukan cara merasionalkan penyebut bentuk akar.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Bagaimana cara menghilangkan akar dari penyebut 1/√3? Kalikan dengan apa?"',
          '"Guru memandu murid menemukan perkalian dengan bentuk sekawan."'],
         ['Murid menganalisis pola dan merumuskan cara merasionalkan penyebut.',
          'Murid menguji rumusannya pada contoh penyebut bentuk akar yang lain.'],
         '(penalaran kritis, kemandirian)'),
        (10, 'Sintaks 5 — Verifikasi: murid menguji cara merasionalkan penyebut pada soal-soal baru.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Ujilah cara ini: rasionalkan 2/(√5) dan 3/(2 + √3). Apakah penyebutnya sudah rasional?"',
          '"Guru meminta tiap kelompok mempresentasikan hasil verifikasinya secara singkat."'],
         ['Murid menguji cara merasionalkan penyebut pada beberapa contoh soal.',
          'Murid membandingkan hasil verifikasi antar kelompok.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan pengertian bentuk akar dan cara merasionalkan penyebut; asesmen formatif (exit ticket) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: sederhanakan √50 dan rasionalkan 1/√2."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Problem Based Learning — TP 4: Masalah Kontekstual Eksponen dan Bentuk Akar', [
    ('Kegiatan Pendahuluan', [
        (5, 'Sintaks 1 — Orientasi pada masalah: guru menampilkan kasus pertumbuhan bakteri dan tabungan berbunga majemuk.',
         'MEMAHAMI — BERKESADARAN',
         ['"Sebuah bakteri membelah menjadi dua setiap 20 menit. Berapa banyak bakteri setelah 2 jam? Dan tabungan siapa yang tumbuh lebih cepat: bunga tunggal atau bunga majemuk?"',
          '"Guru menyampaikan tujuan: menyelesaikan masalah kontekstual dengan eksponen dan bentuk akar."'],
         ['Murid mengamati kasus dan menyampaikan dugaan awal.',
          'Murid mengaitkan kasus dengan pengalaman sehari-hari.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (10, 'Sintaks 1 (lanjutan) — Orientasi pada masalah: murid merumuskan pertanyaan dari kasus yang ditampilkan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Informasi apa yang diketahui dari kasus ini? Apa yang ditanyakan?"',
          '"Guru membimbing murid menuliskan hal yang diketahui dan ditanyakan."'],
         ['Murid merumuskan pertanyaan dari kasus pertumbuhan bakteri dan tabungan.',
          'Murid menuliskan hal yang diketahui dan ditanyakan pada LKPD.'],
         '(penalaran kritis, kemandirian)'),
        (5, 'Sintaks 2 — Mengorganisasikan murid: guru membagi kelompok dan membagikan LKPD masalah kontekstual.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bekerjalah dalam kelompok: satu kelompok menyelesaikan kasus bakteri, kelompok lain kasus tabungan."',
          '"Guru memastikan tiap kelompok memahami tugas dan pembagian perannya."'],
         ['Murid membentuk kelompok dan membagi peran.',
          'Murid membaca LKPD masalah kontekstual dengan saksama.'],
         '(kolaborasi, kemandirian)'),
        (20, 'Sintaks 3 — Penyelidikan: murid memodelkan masalah kontekstual dengan eksponen dan bentuk akar.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Modelkan banyak bakteri dengan perpangkatan: berapa kali pembelahan terjadi dalam 2 jam?"',
          '"Guru berkeliling, mengamati pemodelan tiap kelompok, dan memberi umpan balik."'],
         ['Murid memodelkan masalah dengan bilangan berpangkat dan bentuk akar.',
          'Murid menghitung solusi dengan langkah yang runtut dan memeriksa kewajarannya.'],
         '(kolaborasi, penalaran kritis)'),
        (10, 'Sintaks 4 — Mengembangkan dan menyajikan hasil: perwakilan kelompok mempresentasikan model dan solusi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Kelompok mana yang mau mempresentasikan modelnya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan kriteria model yang benar: tepat, runtut, dan dapat dijelaskan."'],
         ['Murid mempresentasikan model dan solusi kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: murid menganalisis dan mengevaluasi proses pemecahan masalah (Sintaks 5); asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Model mana yang paling efektif untuk kasus ini? Apa yang akan kalian perbaiki dari cara kerja kelompok kalian?"',
          '"Guru menutup dengan refleksi: apa komitmen kalian dalam mengelola tabungan sendiri?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen menabung dan pengelolaan keuangan di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang perkalian berulang dan bentuk akar.',
             'Asesmen Formatif: LKPD eksplorasi pola bilangan berpangkat dan bentuk akar, rubrik observasi kinerja kelompok, dan jurnal refleksi mandiri.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus literasi finansial.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara lisan sebelum kegiatan inti dimulai. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Tuliskan 3 × 3 × 3 × 3 dalam bentuk yang lebih singkat. Pernahkah kamu menulis perkalian berulang dengan cara singkat?',
          'Sebuah kertas dilipat menjadi dua berulang kali. Setelah 5 kali lipatan, berapa lapis kertas itu? Bagaimana kamu menghitungnya?',
          'Bilangan berapakah yang jika dikuadratkan menghasilkan 50? Mengapa jawabannya sulit ditulis sebagai pecahan biasa?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Eksplorasi Sifat Bilangan Berpangkat dan Bentuk Akar', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: X  Tanggal: __________')
doc.add_paragraph('Tujuan: Menemukan sifat-sifat bilangan berpangkat melalui eksplorasi pola perkalian berulang, serta menyederhanakan bentuk akar.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Lengkapi tabel perkalian berulang 2¹ sampai 2⁶ dan amati polanya.',
          'Tuliskan dugaan sifat perkalian bilangan berpangkat dengan kata-kata kalian sendiri.',
          'Ujilah dugaan kalian pada contoh 3⁴ × 3⁻¹ dan 5² × 5³.',
          'Sederhanakan bentuk akar √72 dan √50 dengan memfaktorkan bilangan kuadrat sempurna.',
          'Rasionalkan penyebut 1/√2 dan 2/√5, lalu periksa hasilnya dengan kalkulator.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=3)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Langkah Kerja', 'Uraian'])
for i, row in enumerate([
    ['1', 'Amati pola', 'Lengkapi tabel perkalian berulang 2¹ sampai 2⁶ dan amati pola hasil kalinya.'],
    ['2', 'Tuliskan dugaan', 'Tuliskan dugaan sifat perkalian bilangan berpangkat dengan kata-kata sendiri.'],
    ['3', 'Uji dugaan', 'Ujilah dugaan pada contoh 3⁴ × 3⁻¹ dan 5² × 5³.'],
    ['4', 'Sederhanakan akar', 'Sederhanakan √72 dan √50 dengan memfaktorkan bilangan kuadrat sempurna.'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(lkpd.cell(i, j), t)
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Mengapa a^m × a^n = a^(m+n)? Jelaskan dengan perkalian berulang.',
          'Kapan suatu bentuk akar dapat disederhanakan? Beri dua contoh.',
          'Jelaskan dengan kata-kata kalian sendiri mengapa penyebut bentuk akar perlu dirasionalkan, dan bagaimana caranya.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan penalaran', 'Menggunakan sifat bilangan berpangkat dengan benar dan disertai alasan', 'Menggunakan sifat dengan benar tetapi kurang alasan', 'Sering salah memakai sifat bilangan berpangkat', 'Tidak dapat menggunakan sifat bilangan berpangkat'],
    ['Ketepatan analisis data', 'Analisis data benar, lengkap, dan disertai alasan', 'Analisis data benar tetapi kurang lengkap', 'Analisis data sebagian benar', 'Tidak dapat menganalisis data'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

doc.add_heading('Jurnal Refleksi Mandiri', level=3)
doc.add_paragraph('Lengkapi kalimat berikut di akhir setiap pertemuan: "Sekarang saya paham bahwa ...", "Tantangan terbesar saya adalah ...", dan "Komitmen nyata saya setelah belajar ini adalah ...".')

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan matematis.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Sebuah bakteri membelah menjadi dua setiap 20 menit. Jika mula-mula ada 5 bakteri, banyak bakteri setelah 2 jam adalah ....',
     ['5 × 2³', '5 × 2⁶', '5 × 2⁵', '5 × 2⁴']),
    ('Bentuk sederhana dari √72 adalah ....',
     ['6√2', '8√3', '4√6', '2√18']),
    ('Tabungan Rp1.000.000,00 berbunga majemuk 10% per tahun. Nilai tabungan setelah 2 tahun adalah ....',
     ['Rp1.100.000,00', 'Rp1.200.000,00', 'Rp1.210.000,00', 'Rp1.020.000,00']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: koperasi sekolah menawarkan dua pilihan tabungan untuk dana kelas Rp2.000.000,00 selama 3 tahun — Pilihan A bunga tunggal 8% per tahun, Pilihan B bunga majemuk 7% per tahun. Hitunglah nilai akhir kedua pilihan, tentukan pilihan yang lebih menguntungkan, dan jelaskan alasan matematis serta rekomendasi kalian kepada pengurus kelas.',
          'Studi kasus: seorang murid mengklaim bahwa √(a) + √(b) = √(a + b) untuk semua bilangan a dan b yang tidak negatif. Evaluasilah klaim ini: ujilah dengan dua contoh bilangan, buktikan benar atau salahnya dengan penalaran matematis, dan jelaskan kesalahan konsep yang mungkin mendasari klaim tersebut.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — 5 × 2⁶ = 320 bakteri. Setelah 2 jam terjadi 6 kali pembelahan (120 menit : 20 menit).',
          'A — √72 = √(36 × 2) = 6√2.',
          'C — Rp1.000.000,00 × (1,10)² = Rp1.210.000,00.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji pemodelan pertumbuhan dengan bilangan berpangkat. Soal 2 menguji penyederhanaan bentuk akar dengan bilangan kuadrat sempurna. Soal 3 menguji penerapan rumus bunga majemuk Mₙ = M₀(1 + i)ⁿ dengan n = 2 dan i = 0,10 — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan rumus.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan konsep secara koheren dan menghitung dengan benar; Extended Abstract (4) — menganalisis kasus, mengevaluasi pilihan, dan merumuskan rekomendasi yang dapat diterapkan.')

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
