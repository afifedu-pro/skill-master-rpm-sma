#!/usr/bin/env python3
"""Build contoh RPM Bahasa Indonesia SMA Fase E/F (Skill Master RPM SMA v1.0).
Sub-materi: Menulis dan Mempresentasikan Teks Laporan Hasil Observasi (BIN-01) — 4 TP,
4 pertemuan @ 2 JP (45 menit), model Inquiry Learning. TP dibaca dari
references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Bahasa-Indonesia-Menulis-Teks-Laporan-Hasil-Observasi.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Bahasa-Indonesia-Menulis-Teks-Laporan-Hasil-Observasi.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-Bahasa-Indonesia-Menulis-Teks-Laporan-Hasil-Observasi.docx')

SUB = 'Menulis dan Mempresentasikan Teks Laporan Hasil Observasi'
MAT = 'BIN-01'
TOPIK = 'Teks Laporan Hasil Observasi'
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
MODEL = 'Inquiry Learning'
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Kreativitas', 'Komunikasi'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Bahasa Indonesia'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku X Bab I — Mengungkap Fakta Alam Secara Objektif (Teks Laporan Hasil Observasi)')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari fenomena alam di sekitar sekolah, merancang dan melakukan observasi lapangan, lalu menganalisis data dan menulis laporan hasil observasi. Guru memfasilitasi dengan pertanyaan pemantik, contoh teks laporan hasil observasi, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Biologi untuk penguatan pengamatan objek alam; orang tua dilibatkan lewat tugas observasi lingkungan rumah; narasumber dari komunitas pecinta alam atau pengelola taman kota bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Taman dan lingkungan sekolah sebagai arena observasi; kelas ditata berkelompok dengan sudut rujukan (contoh teks laporan, kamus, dan tesaurus daring); suasana aman untuk mengamati, bertanya, dan memperbaiki tulisan.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Kamus Besar Bahasa Indonesia daring dan tesaurus daring untuk memeriksa makna kata; perekaman foto dan video objek observasi; pengolahan data dengan spreadsheet; laporan disajikan sebagai buku tempel digital dan presentasi slide.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid mengamati alam (Lampiran 1). Asesmen Formatif: LKPD menulis laporan hasil observasi dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus tentang laporan hasil observasi di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (membandingkan dan menilai keakuratan informasi observasi), Kreativitas (menyajikan laporan dalam buku tempel dan presentasi yang menarik), dan Komunikasi (mempresentasikan hasil observasi secara sistematis).')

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

G1 = ['"Anak-anak, perhatikan foto taman sekolah kita ini. Apa saja yang bisa kalian amati dari pohon tabebuya dan serangga di sekitarnya?"',
      '"Pernahkah kalian membaca laporan hasil observasi? Apa bedanya dengan cerita biasa?"',
      '"Hari ini kita akan belajar menulis laporan hasil observasi yang objektif. Siapa yang mau menebak, apa syarat laporan yang baik?"']
M1 = ['Murid mengamati foto taman sekolah dan menyampaikan hasil pengamatan awal tentang objek yang terlihat.',
      'Murid berdiskusi tentang pengalaman membaca teks laporan dan membedakannya dari teks cerita.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 2 JP) — Mengamati Objek dan Merancang Observasi', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan foto taman sekolah dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (10, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang objek yang akan diamati di taman sekolah.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: ciri apa saja yang perlu dicatat dari pohon tabebuya itu?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diobservasi."'],
         ['Murid merumuskan pertanyaan observasi secara berkelompok.',
          'Murid memilih satu objek pengamatan untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan tentang ciri dan manfaat objek yang diamati.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: mengapa kupu-kupu banyak hinggap di bunga tabebuya?"',
          '"Guru meminta tiap kelompok menuliskan dugaan beserta alasannya."'],
         ['Murid menyusun dugaan tentang ciri dan perilaku objek pengamatan.',
          'Murid mempresentasikan dugaan kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (15, 'Sintaks 4 — Merancang observasi: murid merancang langkah pengamatan dan menyusun lembar pencatatan data.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Data apa saja yang harus kalian catat? Bagaimana cara mencatatnya agar objektif?"',
          '"Guru memeriksa rancangan tiap kelompok dan memberi masukan."'],
         ['Murid menyusun langkah kerja observasi dan membagi peran dalam kelompok.',
          'Murid menyiapkan lembar pencatatan, kamera, dan alat ukur sederhana.'],
         '(kolaborasi, kemandirian)'),
        (15, 'Sintaks 4 (lanjutan) — Melakukan observasi awal: murid mengamati objek di taman sekolah dan mencatat data.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Amati dengan saksama, catat apa yang kalian lihat, bukan yang kalian kira."',
          '"Guru berkeliling, mengamati cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid melakukan pengamatan dan mencatat data ciri objek pada lembar pencatatan.',
          'Murid memotret objek sebagai bukti pengamatan.'],
         '(kolaborasi, kemandirian, kesehatan)'),
        (10, 'Sintaks 5 — Menganalisis data: murid membandingkan informasi dari hasil observasi dengan sumber lain.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bandingkan catatan kalian dengan informasi di buku dan internet. Mana yang akurat?"',
          '"Guru membimbing murid memeriksa makna kata sulit dengan kamus daring."'],
         ['Murid membandingkan data observasi dengan sumber lain dan menilai keakuratannya.',
          'Murid mencatat kata dan istilah yang perlu dijelaskan dalam laporan.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan langkah observasi yang baik; asesmen formatif (exit ticket) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari tentang observasi hari ini?"',
          '"Guru memberikan exit ticket: tuliskan satu ciri objek yang kalian amati dan buktinya."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Kaidah Kebahasaan dan Kerangka Laporan', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat contoh laporan hasil observasi tentang kunang-kunang.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat ciri laporan yang objektif? Perhatikan teks tentang kunang-kunang ini."',
          '"Guru mengaitkan contoh teks dengan data observasi murid."'],
         ['Murid membaca contoh teks dan menyebutkan ciri laporan hasil observasi yang dikenali.',
          'Murid menyampaikan contoh kalimat definisi dan kalimat deskripsi dari teks.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 4 (lanjutan) — Melanjutkan observasi: murid melengkapi data pengamatan dan memverifikasi informasi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lengkapi data kalian, lalu periksa kembali: apakah semua informasi sudah faktual?"',
          '"Guru memeriksa data tiap kelompok dan meluruskan informasi yang keliru."'],
         ['Murid melengkapi catatan observasi dan memeriksa fakta dengan sumber terpercaya.',
          'Murid memperbaiki data yang belum akurat.'],
         '(penalaran kritis, kemandirian)'),
        (20, 'Sintaks 5 — Menganalisis data: murid menganalisis kaidah kebahasaan teks laporan hasil observasi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Temukan kalimat definisi dan kalimat deskripsi pada teks ini. Apa bedanya?"',
          '"Guru menampilkan contoh kalimat dan meminta murid mengidentifikasi kaidahnya."'],
         ['Murid mengidentifikasi kalimat definisi, kalimat deskripsi, dan kata baku dalam contoh teks.',
          'Murid berdiskusi tentang fungsi tiap kaidah dalam laporan.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 5 (lanjutan) — Menganalisis data: murid menyusun kerangka laporan hasil observasi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Susun kerangka laporan kalian: pernyataan umum, deskripsi bagian, deskripsi manfaat."',
          '"Guru membimbing murid mengelompokkan data ke dalam kerangka."'],
         ['Murid menyusun kerangka laporan dari data observasi kelompoknya.',
          'Murid membandingkan kerangkanya dengan kelompok lain.'],
         '(penalaran kritis, kolaborasi)'),
        (10, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan kerangka laporannya.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan kerangkanya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan kriteria kerangka laporan yang baik."'],
         ['Murid mempresentasikan kerangka laporan kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan kaidah kebahasaan dan struktur laporan; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan tiga kaidah kebahasaan laporan hasil observasi dan contohnya."',
          '"Guru memberikan kuis singkat: perbaiki kalimat laporan yang tidak baku."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Menulis Teks Laporan Hasil Observasi', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan kerangka laporan terbaik dari pertemuan 2 sebagai model.',
         'MEMAHAMI — BERKESADARAN',
         ['"Perhatikan kerangka kelompok ini. Apa yang membuatnya jelas dan lengkap?"',
          '"Guru menyampaikan tujuan: menulis teks laporan hasil observasi yang utuh."'],
         ['Murid mengamati kerangka model dan menyampaikan pendapat tentang kelebihannya.',
          'Murid mengaitkan kerangka model dengan kerangka kelompoknya.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 4 — Mengumpulkan data: murid mengolah data observasi menjadi paragraf deskripsi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Ubah catatan kalian menjadi paragraf yang runtut. Mulai dari pernyataan umum."',
          '"Guru membimbing murid menulis paragraf pernyataan umum."'],
         ['Murid mengolah catatan observasi menjadi paragraf pernyataan umum.',
          'Murid memeriksa kembali fakta pada setiap kalimat yang ditulis.'],
         '(penalaran kritis, kemandirian)'),
        (30, 'Sintaks 4 (lanjutan) — Menulis teks: murid mengembangkan kerangka menjadi teks laporan hasil observasi yang utuh.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Tuliskan deskripsi bagian dan deskripsi manfaat dengan bahasa yang baku dan objektif."',
          '"Guru berkeliling, membaca draf tiap kelompok, dan memberi masukan."'],
         ['Murid menulis teks laporan hasil observasi secara berkelompok.',
          'Murid menyisipkan foto hasil observasi sebagai ilustrasi.'],
         '(kolaborasi, kreativitas, kemandirian)'),
        (20, 'Sintaks 5 — Menganalisis data: murid melakukan telaah sejawat dan menyunting teks laporan.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Tukarkan draf kalian dengan kelompok lain. Periksa struktur, fakta, dan bahasanya."',
          '"Guru membimbing murid memberi umpan balik yang spesifik dan santun."'],
         ['Murid menelaah draf kelompok lain dan memberi saran perbaikan.',
          'Murid menyunting teksnya berdasarkan masukan telaah sejawat.'],
         '(penalaran kritis, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan ciri teks laporan yang baik; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari tulisan kalian setelah disunting teman?"',
          '"Guru meminta murid menuliskan refleksi dan satu hal yang masih perlu diperbaiki."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid menyerahkan draf akhir laporan untuk dinilai.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Menyajikan Buku Tempel dan Presentasi', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan contoh buku tempel (scrapbook) laporan observasi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Lihat buku tempel ini: teks, foto, dan data tersaji menarik. Apa yang bisa kalian tiru?"',
          '"Guru menyampaikan tujuan: menyajikan dan mempresentasikan laporan."'],
         ['Murid mengamati contoh buku tempel dan menyampaikan pendapat tentang penyajiannya.',
          'Murid mengaitkan contoh dengan laporan kelompoknya.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 4 — Mengumpulkan data: murid menyajikan laporan dalam bentuk buku tempel.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Susun buku tempel kalian: teks laporan, foto observasi, dan tabel data."',
          '"Guru memastikan tiap kelompok menata buku tempel dengan rapi dan kreatif."'],
         ['Murid menyusun buku tempel laporan hasil observasi.',
          'Murid menghias buku tempel dengan visual pendukung.'],
         '(kreativitas, kolaborasi)'),
        (20, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan laporan hasil observasi.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan laporan kalian secara sistematis: objek, ciri, dan manfaatnya."',
          '"Guru memandu kelas menilai presentasi tiap kelompok."'],
         ['Murid mempresentasikan laporan hasil observasi secara sistematis.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
        (10, 'Sintaks 6 (lanjutan) — Diskusi evaluasi: kelas mengevaluasi laporan terbaik berdasarkan kriteria.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Laporan mana yang paling objektif dan lengkap? Mengapa?"',
          '"Guru menegaskan kriteria laporan hasil observasi yang baik."'],
         ['Murid mengevaluasi laporan kelompok lain dengan kriteria yang disepakati.',
          'Murid menyepakati laporan terbaik untuk dipajang di kelas.'],
         '(penalaran kritis, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (30, 'Penutup: asesmen sumatif 20 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 20 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian sebagai pengamat yang objektif?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen menjadi pengamat yang objektif di jurnal refleksi.'],
         '(kemandirian, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid mengamati alam.',
             'Asesmen Formatif: LKPD menulis laporan hasil observasi dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus tentang laporan hasil observasi.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Pernahkah kalian mengamati tumbuhan atau hewan di sekitar rumah atau sekolah dengan saksama? Apa saja yang kalian catat dari pengamatan itu?',
          'Menurut kalian, apa bedanya laporan hasil observasi dengan cerita tentang alam? Berikan satu contoh masing-masing.',
          'Sebuah laporan menulis "Kupu-kupu itu sangat cantik dan menakjubkan." Apakah kalimat itu sudah objektif? Mengapa?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menulis Laporan Hasil Observasi Taman Sekolah', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: X  Tanggal: __________')
doc.add_paragraph('Tujuan: Menulis teks laporan hasil observasi yang objektif, sistematis, dan faktual berdasarkan pengamatan langsung di taman sekolah.')
doc.add_paragraph('Objek pengamatan: pohon tabebuya / kupu-kupu / belalang anggrek di taman sekolah (pilih satu).')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Amati objek yang dipilih selama 15 menit dan catat ciri-cirinya pada tabel pengamatan.',
          'Periksa makna kata sulit dengan kamus daring dan catat definisinya.',
          'Susun kerangka laporan: pernyataan umum, deskripsi bagian, deskripsi manfaat.',
          'Kembangkan kerangka menjadi teks laporan yang utuh dengan bahasa yang baku dan objektif.',
          'Tukarkan draf dengan kelompok lain, lalu sunting berdasarkan masukan telaah sejawat.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Aspek yang diamati', 'Ciri-ciri hasil pengamatan', 'Fungsi/Manfaat'])
for i in range(1, 5):
    _cell_text(lkpd.cell(i, 0), str(i))
    _cell_text(lkpd.cell(i, 1), '...')
    _cell_text(lkpd.cell(i, 2), '...')
    _cell_text(lkpd.cell(i, 3), '...')
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan tabel pengamatan, informasi mana yang paling akurat dan bagaimana kalian membuktikannya?',
          'Temukan satu kalimat definisi dan satu kalimat deskripsi dalam draf laporan kalian, lalu jelaskan fungsinya masing-masing.',
          'Apa perbedaan laporan hasil observasi yang objektif dengan laporan yang masih memuat opini? Berikan contoh dari draf kalian.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan pengamatan', 'Mencatat data secara objektif, lengkap, dan akurat', 'Mencatat data secara objektif tetapi kurang lengkap', 'Data sebagian akurat dan sebagian opini', 'Tidak dapat mencatat data pengamatan'],
    ['Ketepatan analisis teks', 'Analisis teks benar, lengkap, dan disertai alasan', 'Analisis teks benar tetapi kurang lengkap', 'Analisis teks sebagian benar', 'Tidak dapat menganalisis teks'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Bacalah teks berikut, lalu jawablah soal pilihan ganda dan esai di bawah ini.')
doc.add_paragraph('Kunang-kunang adalah serangga yang mampu menghasilkan cahaya dari tubuhnya. Cahaya tersebut dihasilkan oleh organ khusus di bagian perut yang mengandung zat luciferin. Ketika luciferin bereaksi dengan oksigen, terjadilah cahaya hijau kekuningan yang berkedip-kedip. Kunang-kunang umumnya hidup di daerah yang lembap dan banyak tumbuhan, seperti tepi sawah dan hutan. Cahaya kunang-kunang berfungsi sebagai alat komunikasi antar kunang-kunang, terutama untuk menarik pasangan. Sayangnya, populasi kunang-kunang kini menurun karena berkurangnya habitat dan meningkatnya polusi cahaya di perkotaan.')
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Berdasarkan teks di atas, informasi yang paling akurat tentang fungsi cahaya kunang-kunang adalah ....',
     ['Cahaya kunang-kunang berfungsi sebagai alat komunikasi, terutama untuk menarik pasangan',
      'Cahaya kunang-kunang berfungsi untuk menakuti pemangsa di malam hari',
      'Cahaya kunang-kunang berfungsi sebagai penerang jalan bagi manusia',
      'Cahaya kunang-kunang berfungsi untuk menghangatkan tubuh di musim dingin']),
    ('Kalimat berikut yang merupakan kalimat definisi adalah ....',
     ['Kunang-kunang adalah serangga yang mampu menghasilkan cahaya dari tubuhnya',
      'Cahaya kunang-kunang sangat indah dan menakjubkan',
      'Sayangnya, populasi kunang-kunang kini menurun',
      'Kunang-kunang umumnya hidup di daerah yang lembap']),
    ('Seorang murid menulis laporan: "Kunang-kunang adalah hewan paling menakjubkan di dunia karena cahayanya sangat cantik." Kelemahan utama kalimat tersebut sebagai bagian laporan hasil observasi adalah ....',
     ['Kalimat tersebut memuat opini dan penilaian subjektif, bukan fakta hasil pengamatan',
      'Kalimat tersebut terlalu pendek untuk sebuah laporan',
      'Kalimat tersebut tidak menyebutkan nama ilmiah kunang-kunang',
      'Kalimat tersebut tidak diawali dengan pernyataan umum']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: di sekitar sekolah kalian terdapat taman yang dihuni berbagai serangga, tetapi sebagian murid membuang sampah sembarangan di taman itu. Analisislah kondisi taman tersebut dengan konsep laporan hasil observasi: data apa saja yang perlu diamati, bagaimana cara menyajikannya secara objektif, dan rancangan apa yang dapat kalian usulkan agar taman tetap lestari?',
          'Studi kasus: dua laporan hasil observasi tentang pohon tabebuya di taman sekolah memberikan informasi yang berbeda: laporan pertama menyebut tinggi pohon 8 meter, laporan kedua menyebut 12 meter. Evaluasilah perbedaan ini: faktor apa saja yang dapat menyebabkan perbedaan data, bagaimana cara memeriksa keakuratan kedua laporan itu, dan laporan mana yang sebaiknya dipakai sebagai rujukan?']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['A — cahaya kunang-kunang berfungsi sebagai alat komunikasi, terutama untuk menarik pasangan (dinyatakan eksplisit pada teks).',
          'A — "Kunang-kunang adalah serangga yang mampu menghasilkan cahaya dari tubuhnya" adalah kalimat definisi (menjelaskan pengertian).',
          'A — kalimat tersebut memuat opini dan penilaian subjektif ("paling menakjubkan", "sangat cantik"), bukan fakta hasil pengamatan.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji kemampuan menemukan informasi faktual yang tersurat. Soal 2 menguji pemahaman kaidah kebahasaan laporan hasil observasi (kalimat definisi). Soal 3 menguji kemampuan menilai objektivitas laporan — murid yang menjawab benar menunjukkan pemahaman bahwa laporan hasil observasi harus faktual, bukan opini.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan konsep observasi, objektivitas, dan solusi secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi data, dan merumuskan rekomendasi yang dapat diterapkan.')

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
