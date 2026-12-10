#!/usr/bin/env python3
"""Build contoh RPM Ekonomi SMA Fase F (Skill Master RPM SMA v1.0).
Sub-materi: Konsep dan perhitungan pendapatan nasional (EKO-01) — 4 TP, 4 pertemuan @ 3 JP (45 menit),
model Inquiry Learning. TP dibaca dari references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Ekonomi-Konsep-Perhitungan-Pendapatan-Nasional.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Ekonomi-Konsep-Perhitungan-Pendapatan-Nasional.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-Ekonomi-Konsep-Perhitungan-Pendapatan-Nasional.docx')

SUB = 'Konsep dan perhitungan pendapatan nasional'
MAT = 'EKO-01'
TOPIK = 'Pendapatan Nasional, Pertumbuhan, dan Pembangunan Ekonomi'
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
DIM_PILIH = {'Penalaran Kritis', 'Kewargaan', 'Kolaborasi', 'Kemandirian'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Ekonomi'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku XI Bab 1 — Pertumbuhan Ekonomi dan Kemiskinan (§A Pendapatan Nasional)')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari data PDB Indonesia, merancang dan melakukan penyelidikan perhitungan pendapatan nasional dengan tiga metode, lalu menganalisis data dan mengomunikasikan kesimpulan. Guru memfasilitasi dengan pertanyaan pemantik, data BPS, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Matematika untuk penguatan pengolahan data dan grafik; orang tua dilibatkan lewat tugas observasi kegiatan ekonomi keluarga; narasumber dari BPS atau pelaku UMKM di sekitar sekolah bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Ruang kelas yang ditata berkelompok dengan sudut data (tabel PDB, infografis BPS, dan contoh laporan keuangan daerah); perpustakaan dan akses internet untuk penelusuran data resmi; suasana aman untuk bertanya, salah, dan memperbaiki.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Situs resmi BPS dan Bank Indonesia untuk data PDB dan inflasi, pengolahan data dengan spreadsheet, serta penyusunan infografis dengan aplikasi desain; hasil penyelidikan dipresentasikan lewat slide dan poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang kegiatan ekonomi keluarga dan pendapatan (Lampiran 1). Asesmen Formatif: LKPD perhitungan pendapatan nasional dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus pendapatan nasional di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis data PDB dan keterbatasan PDB dari bukti), Kewargaan (memahami peran warga negara dalam perekonomian nasional), Kolaborasi (penyelidikan dan presentasi kelompok), dan Kemandirian (merancang dan melaksanakan penyelidikan data secara mandiri).')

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

G1 = ['"Anak-anak, perhatikan infografis PDB Indonesia triwulan ini. Menurut kalian, apakah negara yang PDB-nya besar pasti warganya sejahtera?"',
      '"Coba kalian amati: kegiatan ekonomi apa saja yang terjadi di pasar dekat sekolah kita pagi ini?"',
      '"Hari ini kita menyelidiki bagaimana pendapatan nasional dihitung. Siapa yang mau menebak apa saja yang dihitung?"']
M1 = ['Murid mengamati infografis PDB dan menyampaikan dugaan awal tentang hubungan PDB dan kesejahteraan.',
      'Murid berdiskusi tentang kegiatan produksi, konsumsi, dan distribusi yang mereka amati di lingkungan sekitar.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 3 JP) — Konsep PDB, PNB, dan Pendapatan per Kapita', [
    ('Kegiatan Pendahuluan', [
        (15, 'Sintaks 1 — Orientasi: guru menampilkan infografis PDB Indonesia dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang cara mengukur pendapatan nasional.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: apa yang dihitung ketika negara mengukur pendapatan nasionalnya?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan jawaban sementara.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: apakah seluruh kegiatan ekonomi masyarakat tercatat dalam PDB?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang cakupan penghitungan PDB.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Merancang penyelidikan: murid merancang cara mengumpulkan data kegiatan ekonomi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Data apa saja yang kalian butuhkan? Dari mana sumber yang dapat dipercaya?"',
          '"Guru memeriksa rancangan tiap kelompok dan memberi masukan."'],
         ['Murid menyusun langkah kerja penyelidikan dan membagi peran dalam kelompok.',
          'Murid menyiapkan tabel pencatatan data kegiatan ekonomi.'],
         '(kolaborasi, kemandirian)'),
        (35, 'Sintaks 4 (lanjutan) — Melakukan penyelidikan: murid mengklasifikasikan kegiatan ekonomi ke dalam komponen PDB.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Kelompokkan kegiatan ekonomi ini: mana yang masuk PDB, mana yang tidak, dan mengapa?"',
          '"Guru berkeliling, mengamati cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid mengklasifikasikan kegiatan produksi, konsumsi, dan jasa ke dalam komponen PDB.',
          'Murid mencatat hasil klasifikasi pada LKPD beserta alasannya.'],
         '(kolaborasi, kemandirian, kewargaan)'),
        (15, 'Sintaks 5 — Menganalisis data: murid membandingkan PDB, PNB, dan pendapatan per kapita.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Apa beda PDB dan PNB? Kapan keduanya berbeda jauh?"',
          '"Guru membimbing murid menghitung pendapatan per kapita dari data PDB dan jumlah penduduk."'],
         ['Murid membedakan PDB, PNB, dan pendapatan per kapita.',
          'Murid menghitung pendapatan per kapita dari data sederhana.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan konsep PDB, PNB, dan pendapatan per kapita; asesmen formatif (exit ticket) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: satu soal singkat tentang perbedaan PDB dan PNB."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 3 JP) — Tiga Metode Perhitungan Pendapatan Nasional', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat pertanyaan tentang data PDB daerah.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat perbedaan PDB dan PNB? Coba sebutkan satu kegiatan yang masuk PDB tetapi tidak masuk PNB."',
          '"Guru mengaitkan ulasan dengan tiga cara menghitung pendapatan nasional."'],
         ['Murid menjawab pertanyaan ulasan dan memberi contoh kegiatan ekonomi.',
          'Murid menyampaikan contoh kegiatan yang tidak tercatat dalam PDB.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 4 (lanjutan) — Melanjutkan penyelidikan: murid menyelesaikan klasifikasi komponen PDB pertemuan 1 dan merumuskan definisi PDB, PNB, dan pendapatan per kapita secara utuh.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lengkapi klasifikasi kalian, lalu tuliskan definisi ketiga konsep itu dengan kata-kata kalian sendiri."',
          '"Guru memeriksa rumusan tiap kelompok dan meluruskan miskonsepsi."'],
         ['Murid menyelesaikan klasifikasi dan menuliskan definisi PDB, PNB, dan pendapatan per kapita.',
          'Murid mempresentasikan hasil analisis kelompoknya.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 5 — Menganalisis data: murid membandingkan tiga metode perhitungan pendapatan nasional.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Apa yang dihitung pada metode produksi? Pada metode pendapatan? Pada metode pengeluaran?"',
          '"Guru menampilkan tabel contoh perhitungan ketiga metode."'],
         ['Murid mengidentifikasi komponen tiap metode perhitungan pendapatan nasional.',
          'Murid berdiskusi tentang kapan tiap metode dipakai.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang konsistensi hasil ketiga metode.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apakah ketiga metode itu menghasilkan angka yang sama? Mengapa bisa berbeda?"',
          '"Guru membimbing murid merumuskan pertanyaan tentang perbedaan hasil perhitungan."'],
         ['Murid merumuskan pertanyaan tentang perbedaan hasil ketiga metode.',
          'Murid menduga penyebab perbedaan hasil perhitungan.'],
         '(penalaran kritis, kemandirian)'),
        (25, 'Sintaks 4 — Mengumpulkan data: murid menghitung pendapatan nasional dengan ketiga metode dari data sederhana.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Hitung pendapatan nasional dari data ini dengan metode produksi, lalu dengan metode pengeluaran. Bandingkan hasilnya."',
          '"Guru memberi umpan balik atas perhitungan tiap kelompok."'],
         ['Murid menghitung pendapatan nasional dengan metode produksi, pendapatan, dan pengeluaran.',
          'Murid membandingkan hasil ketiga metode dan mencatat selisihnya.'],
         '(kolaborasi, penalaran kritis)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan hasil perhitungan.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan hasil perhitungannya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan langkah perhitungan yang benar pada tiap metode."'],
         ['Murid mempresentasikan hasil perhitungan pendapatan nasional kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan tiga metode perhitungan pendapatan nasional; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan tiga metode perhitungan pendapatan nasional dan satu komponen dari masing-masing metode."',
          '"Guru memberikan kuis singkat: menghitung pendapatan nasional dari data sederhana."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 3 JP) — Keterbatasan PDB sebagai Ukuran Kesejahteraan', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan data dua negara dengan PDB per kapita hampir sama tetapi tingkat kesejahteraan berbeda.',
         'MEMAHAMI — BERKESADARAN',
         ['"Dua negara ini PDB per kapitanya hampir sama, tetapi angka harapan hidup dan pendidikannya jauh berbeda. Mengapa?"',
          '"Guru menyampaikan tujuan: menganalisis keterbatasan PDB sebagai ukuran kesejahteraan."'],
         ['Murid mengamati data dan menyampaikan dugaan tentang penyebab perbedaan kesejahteraan.',
          'Murid mengaitkan data dengan pengalaman hidup di lingkungannya.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 4 — Mengumpulkan data: murid mengumpulkan data PDB per kapita dan indikator kesejahteraan beberapa negara.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Carilah data PDB per kapita, angka harapan hidup, dan rata-rata lama sekolah dari tiga negara."',
          '"Guru membimbing murid membaca tabel data BPS dan Bank Dunia."'],
         ['Murid mengumpulkan data PDB per kapita dan indikator kesejahteraan dari sumber resmi.',
          'Murid menyusun data ke dalam tabel perbandingan.'],
         '(penalaran kritis, kolaborasi)'),
        (40, 'Sintaks 4 (lanjutan) — Melakukan penyelidikan: murid menganalisis kegiatan ekonomi yang tidak tercatat dalam PDB.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Kegiatan apa saja di sekitar kita yang bernilai tetapi tidak masuk PDB? Pekerjaan rumah tangga? Ekonomi informal?"',
          '"Guru memastikan tiap kelompok mencatat contoh beserta alasan tidak tercatatnya."'],
         ['Murid mengidentifikasi kegiatan ekonomi yang tidak tercatat dalam PDB.',
          'Murid mendiskusikan dampak tidak tercatatnya kegiatan itu terhadap gambaran kesejahteraan.'],
         '(kolaborasi, kemandirian, kewargaan)'),
        (20, 'Sintaks 5 — Menganalisis data: murid menganalisis keterbatasan PDB dari data yang dikumpulkan.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Dari data kalian, apa saja kelemahan PDB sebagai ukuran kesejahteraan?"',
          '"Guru membimbing murid merumuskan empat keterbatasan PDB."'],
         ['Murid merumuskan keterbatasan PDB: tidak mencatat ekonomi informal, mengabaikan distribusi, mengabaikan kerusakan lingkungan, dan tidak mengukur kualitas hidup.',
          'Murid memeriksa kewajaran kesimpulan dengan data yang ada.'],
         '(penalaran kritis, kemandirian)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan analisis keterbatasan PDB.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang menemukan keterbatasan PDB yang paling mengejutkan? Mengapa?"',
          '"Guru memandu diskusi kelas tentang indikator pelengkap PDB."'],
         ['Murid mempresentasikan analisis keterbatasan PDB kelompoknya.',
          'Murid lain menanggapi dan mengajukan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan keterbatasan PDB sebagai ukuran kesejahteraan; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang PDB setelah menganalisis data ini?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 3 JP) — Evaluasi: Perkembangan PDB Indonesia dan Infografis', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan grafik perkembangan PDB Indonesia lima tahun terakhir.',
         'MEMAHAMI — BERKESADARAN',
         ['"Perhatikan grafik PDB ini. Pada tahun mana pertumbuhannya melambat? Apa yang terjadi saat itu?"',
          '"Guru menyampaikan tujuan: mengevaluasi perkembangan pendapatan nasional Indonesia."'],
         ['Murid mengamati grafik dan menyampaikan pendapat tentang pola perkembangan PDB.',
          'Murid mengaitkan pola grafik dengan peristiwa ekonomi yang mereka ketahui.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 5 — Menganalisis data: murid menganalisis data PDB triwulanan Indonesia.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Hitung laju pertumbuhan PDB triwulan ini dibandingkan triwulan yang sama tahun lalu."',
          '"Guru membimbing murid menghitung laju pertumbuhan dari data BPS."'],
         ['Murid menghitung laju pertumbuhan PDB dari data triwulanan.',
          'Murid membandingkan hasil untuk beberapa triwulan.'],
         '(penalaran kritis, kemandirian)'),
        (30, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan infografis perkembangan PDB Indonesia.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan infografis kalian: sertakan angka PDB, laju pertumbuhan, dan satu catatan tentang kesejahteraan."',
          '"Guru memandu kelas menilai infografis tiap kelompok."'],
         ['Murid mempresentasikan infografis perkembangan PDB Indonesia.',
          'Murid lain memberikan masukan dan menilai infografis teman.'],
         '(komunikasi, kolaborasi, kewargaan)'),
        (30, 'Sintaks 6 (lanjutan) — Diskusi evaluasi: kelas mengevaluasi infografis terbaik berdasarkan ketepatan data dan kejujuran penyajian.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Infografis mana yang paling jujur menyajikan data? Apakah ada yang menyesatkan?"',
          '"Guru menegaskan kriteria evaluasi: ketepatan data, kelengkapan, dan kejujuran penyajian."'],
         ['Murid mengevaluasi infografis kelompok lain dengan kriteria yang disepakati.',
          'Murid menyepakati infografis terbaik untuk dipajang di kelas.'],
         '(penalaran kritis, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian sebagai warga negara yang peduli data ekonomi?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen melek data ekonomi di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang kegiatan ekonomi keluarga dan pendapatan.',
             'Asesmen Formatif: LKPD perhitungan pendapatan nasional dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus pendapatan nasional.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Keluarga kalian memperoleh penghasilan dari kegiatan apa saja? Menurut kalian, apakah seluruh kegiatan itu tercatat sebagai pendapatan nasional?',
          'Sebuah warung makan di dekat sekolah menjual makanan setiap hari. Apakah penjualan warung itu termasuk dalam PDB? Mengapa?',
          'Negara A dan negara B memiliki PDB yang sama besar, tetapi penduduk negara A jauh lebih banyak. Menurut kalian, warga negara mana yang rata-rata lebih sejahtera? Mengapa?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menghitung Pendapatan Nasional dengan Tiga Metode', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: XI  Tanggal: __________')
doc.add_paragraph('Tujuan: Menghitung pendapatan nasional dengan metode produksi, metode pendapatan, dan metode pengeluaran dari data sederhana, lalu membandingkan hasilnya.')
doc.add_paragraph('Alat dan bahan: data kegiatan ekonomi (tersedia di bawah), kalkulator, dan tabel pengamatan.')
doc.add_paragraph('Data: Sebuah perekonomian sederhana memiliki data tahun berjalan (dalam triliun rupiah): nilai tambah pertanian 400, industri 900, jasa 700; upah dan gaji 800, sewa 300, bunga 200, laba 700; konsumsi rumah tangga 1.200, investasi 500, belanja pemerintah 300, ekspor 400, impor 400.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Hitung pendapatan nasional dengan metode produksi: jumlahkan nilai tambah seluruh sektor.',
          'Hitung pendapatan nasional dengan metode pendapatan: jumlahkan upah, sewa, bunga, dan laba.',
          'Hitung pendapatan nasional dengan metode pengeluaran: jumlahkan konsumsi, investasi, belanja pemerintah, dan ekspor neto.',
          'Catat hasil ketiga metode pada tabel pengamatan dan bandingkan hasilnya.',
          'Diskusikan bersama kelompok: mengapa hasil ketiga metode seharusnya sama, dan apa yang terjadi bila berbeda?']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Metode perhitungan', 'Komponen yang dijumlahkan', 'Hasil (Rp triliun)'])
for i, row in enumerate([
    ['1', 'Produksi', 'Nilai tambah pertanian, industri, jasa', '...'],
    ['2', 'Pendapatan', 'Upah, sewa, bunga, laba', '...'],
    ['3', 'Pengeluaran', 'Konsumsi, investasi, belanja pemerintah, ekspor neto', '...'],
    ['4', 'Pendapatan per kapita', 'PDB dibagi jumlah penduduk', '...'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(lkpd.cell(i, j), t)
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan perhitungan kalian, berapa pendapatan nasional menurut ketiga metode? Apakah hasilnya sama? Jelaskan.',
          'Mengapa hasil ketiga metode perhitungan pendapatan nasional seharusnya sama? Apa makna kesamaan itu bagi perekonomian?',
          'Jika jumlah penduduk negara itu 250 juta jiwa, berapa pendapatan per kapitanya? Apakah angka itu sudah menggambarkan kesejahteraan seluruh warga? Jelaskan.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan analisis data', 'Perhitungan benar, lengkap, dan disertai alasan', 'Perhitungan benar tetapi kurang lengkap', 'Perhitungan sebagian benar', 'Tidak dapat menghitung data'],
    ['Ketepatan menyajikan data', 'Infografis dan tabel benar, lengkap, dan jujur', 'Infografis dan tabel benar tetapi kurang lengkap', 'Penyajian data sebagian benar', 'Tidak dapat menyajikan data'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan ekonomi.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Suatu negara memiliki PDB sebesar Rp20.000 triliun dan jumlah penduduk 250 juta jiwa. Pendapatan per kapita negara itu adalah ....',
     ['Rp40 juta', 'Rp80 juta', 'Rp8 juta', 'Rp800 juta']),
    ('Berikut ini kegiatan yang TIDAK tercatat dalam perhitungan PDB adalah ....',
     ['Produksi padi oleh petani untuk dijual ke pasar',
      'Jasa potong rambut di salon',
      'Ibu rumah tangga memasak untuk keluarganya sendiri',
      'Pembangunan jalan tol oleh pemerintah']),
    ('PDB Indonesia tumbuh 5% pada tahun ini, tetapi tingkat kemiskinan hampir tidak berubah. Penjelasan yang paling tepat atas hal ini adalah ....',
     ['PDB bukan ukuran kesejahteraan karena tidak mencatat distribusi pendapatan dan kegiatan ekonomi informal',
      'Pertumbuhan PDB selalu disertai penurunan kemiskinan',
      'Kemiskinan hanya disebabkan oleh jumlah penduduk yang besar',
      'PDB per kapita sudah cukup untuk mengukur kesejahteraan']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: pada tahun 2023, PDB Indonesia tumbuh sekitar 5%, tetapi sebagian masyarakat di daerah pedesaan masih hidup dalam kemiskinan. Analisislah kondisi ini dengan konsep pendapatan nasional dan keterbatasan PDB: mengapa pertumbuhan PDB tidak otomatis mengurangi kemiskinan, indikator apa saja yang perlu dilihat selain PDB, dan kebijakan apa yang dapat pemerintah lakukan agar pertumbuhan ekonomi lebih dirasakan masyarakat miskin?',
          'Studi kasus: sebuah kabupaten mengumumkan PDB daerahnya naik dua kali lipat setelah beroperasinya sebuah tambang besar. Namun, warga setempat mengeluh lapangan kerja tidak bertambah dan lingkungan rusak. Evaluasilah klaim keberhasilan daerah itu dari sudut pandang pendapatan nasional dan kesejahteraan, lalu susunlah rekomendasi agar pembangunan tambang itu benar-benar meningkatkan kesejahteraan warga.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — Rp80 juta (20.000 triliun / 250 juta = 80 juta).',
          'C — ibu rumah tangga memasak untuk keluarganya sendiri (kegiatan non-pasar yang tidak diperjualbelikan tidak tercatat dalam PDB).',
          'A — PDB bukan ukuran kesejahteraan karena tidak mencatat distribusi pendapatan dan kegiatan ekonomi informal.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji perhitungan pendapatan per kapita. Soal 2 menguji batasan pencatatan PDB. Soal 3 menguji pemahaman relasional tentang keterbatasan PDB — murid yang menjawab benar menunjukkan pemahaman bahwa pertumbuhan ekonomi dan kesejahteraan tidak identik.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan konsep pendapatan nasional, distribusi, dan kesejahteraan secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi kebijakan, dan merumuskan rekomendasi yang dapat diterapkan.')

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
