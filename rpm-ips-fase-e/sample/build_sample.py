#!/usr/bin/env python3
"""Build contoh RPM IPS SMA Fase E (Skill Master RPM SMA).
Sub-materi: Menyusun Laporan Keuangan Pribadi dan Ekonomi Digital (IPS-05) — 4 TP,
4 pertemuan @ 2 JP (45 menit), model Inquiry Learning. TP dibaca dari
references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-IPS-Menyusun-Laporan-Keuangan-Pribadi-dan-Ekonomi-Digital.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-IPS-Menyusun-Laporan-Keuangan-Pribadi-dan-Ekonomi-Digital.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-IPS-Menyusun-Laporan-Keuangan-Pribadi-dan-Ekonomi-Digital.docx')

SUB = 'Menyusun Laporan Keuangan Pribadi dan Ekonomi Digital'
MAT = 'IPS-05'
TOPIK = 'Risiko Keuangan dan Laporan Keuangan Pribadi'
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
DIM_PILIH = {'Penalaran Kritis', 'Kemandirian', 'Kreativitas', 'Komunikasi'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'IPS'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku X Bab 4 — Keragaman Sosial, Budaya, dan Ekonomi Masyarakat Indonesia (§E.5 Membuat Laporan Keuangan Pribadi dan Ekonomi Digital)')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan pertanyaan tentang ke mana larinya uang saku mereka, menyelidiki catatan pengeluaran sendiri, mengolahnya menjadi laporan keuangan pribadi, lalu menilai pemanfaatan ekonomi digital secara kritis. Guru memfasilitasi dengan pertanyaan pemantik, contoh laporan keuangan, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Matematika untuk perhitungan persentase dan penyajian data keuangan dalam bentuk diagram; orang tua dilibatkan lewat pendampingan pencatatan uang saku di rumah; narasumber dari bank atau koperasi bila memungkinkan untuk berbagi praktik keuangan yang sehat.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Kelas ditata berkelompok dengan sudut literasi keuangan (contoh laporan keuangan, brosur produk bank, dan artikel tentang pinjaman online); kantin dan koperasi sekolah sebagai laboratorium pengamatan perilaku konsumsi; suasana aman untuk berdiskusi jujur tentang kebiasaan belanja tanpa saling menghakimi.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Aplikasi pencatatan keuangan dan spreadsheet untuk menyusun laporan keuangan pribadi, kalkulator anggaran daring, serta dompet elektronik sebagai bahan kajian; hasil laporan dipresentasikan lewat slide dan infografis digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang kebiasaan mengatur uang saku (Lampiran 1). Asesmen Formatif: LKPD penyusunan laporan keuangan pribadi dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus tentang laporan keuangan pribadi dan ekonomi digital di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis data keuangan dan menilai risiko produk keuangan digital), Kemandirian (menyusun dan mengelola laporan keuangan pribadi secara disiplin), Kreativitas (menyajikan laporan keuangan dalam bentuk infografis yang menarik), dan Komunikasi (menyampaikan rekomendasi keuangan dengan argumen yang jelas).')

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

G1 = ['"Anak-anak, coba ingat-ingat: uang saku kalian minggu lalu habis untuk apa saja? Adakah yang masih tersisa?"',
      '"Bayangkan kalian menerima uang saku Rp50.000,00 untuk seminggu. Apa saja yang harus dibeli, dan apa yang bisa ditunda?"',
      '"Hari ini kita menyelidiki ke mana larinya uang saku kita, dan belajar mencatatnya seperti seorang bendahara."']
M1 = ['Murid mengingat dan menyampaikan secara lisan rincian pengeluaran uang sakunya selama seminggu terakhir.',
      'Murid berdiskusi tentang kebutuhan dan keinginan berdasarkan pengalaman belanjanya.',
      'Murid menuliskan pertanyaan penyelidikan tentang pengelolaan uang saku di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 2 JP) — Mengenal Laporan Keuangan Pribadi', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan contoh laporan keuangan pribadi sederhana dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang komponen laporan keuangan pribadi dan fungsinya.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa saja yang harus ada dalam sebuah laporan keuangan pribadi? Mengapa pemasukan dan pengeluaran harus dicatat terpisah?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki dari data keuangan nyata."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan jawaban sementara tentang komponen laporan keuangan pribadi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: apa saja komponen laporan keuangan pribadi, dan apa bedanya aset dengan kewajiban?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang komponen laporan keuangan pribadi.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (25, 'Sintaks 4 — Mengumpulkan data: murid mengumpulkan contoh transaksi keuangan pelajar dari buku dan sumber digital.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Transaksi apa saja yang biasa dilakukan pelajar? Kelompokkan ke dalam pemasukan, pengeluaran, aset, dan kewajiban."',
          '"Guru membagikan contoh struk belanja, catatan uang saku, dan tangkapan layar riwayat dompet elektronik."'],
         ['Murid mengumpulkan contoh transaksi keuangan pelajar dan mencatat asal tiap contoh.',
          'Murid membagi peran: pencari contoh, pencatat, dan penyusun tabel.'],
         '(kolaborasi, kemandirian)'),
        (15, 'Sintaks 5 — Menganalisis data: murid menguji pengelompokan transaksi dengan membandingkan klasifikasi tiap kelompok.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Apakah semua kelompok sepakat mengelompokkan transaksi ini? Di mana letak perbedaannya, dan mengapa bisa berbeda?"',
          '"Guru membimbing murid menyepakati kriteria pengelompokan transaksi."'],
         ['Murid membandingkan klasifikasi transaksi antar kelompok dan mencatat perbedaannya.',
          'Murid menilai klasifikasi mana yang paling tepat beserta alasannya.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan komponen laporan keuangan pribadi; asesmen formatif (exit ticket) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: satu pertanyaan singkat tentang perbedaan aset dan kewajiban."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Menyusun Laporan Keuangan Pribadi', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat contoh laporan keuangan yang sudah dikelompokkan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat komponen laporan keuangan pribadi? Hari ini kita menyusun laporan dari data uang saku kalian sendiri."',
          '"Guru menampilkan contoh laporan keuangan satu bulan dan meminta murid menebak pola pengeluarannya."'],
         ['Murid mengamati contoh laporan dan menyampaikan dugaan tentang pola pengeluaran pemiliknya.',
          'Murid mengaitkan contoh itu dengan catatan pengeluaran pribadinya.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 4 (lanjutan) — Mengumpulkan data: murid mencatat pemasukan dan pengeluaran uang saku selama satu bulan terakhir.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Catat semua pemasukan dan pengeluaranmu selama sebulan. Jangan ada yang terlewat, sekecil apa pun."',
          '"Guru membimbing murid menyusun tabel pencatatan dengan kolom tanggal, uraian, pemasukan, dan pengeluaran."'],
         ['Murid mencatat pemasukan dan pengeluaran uang sakunya selama satu bulan.',
          'Murid mengelompokkan pengeluarannya ke dalam kebutuhan dan keinginan.'],
         '(kolaborasi, kemandirian)'),
        (25, 'Sintaks 5 — Menganalisis data: murid menghitung total pemasukan, total pengeluaran, dan selisihnya, lalu menilai kebiasaan konsumtifnya.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Berapa persen pengeluaranmu untuk keinginan? Apa yang terjadi bila pola ini berlanjut tiga bulan?"',
          '"Guru meminta murid menghitung persentase tiap kelompok pengeluaran dengan spreadsheet."'],
         ['Murid menghitung total dan persentase pengeluaran per kelompok.',
          'Murid menilai kebiasaan konsumtifnya berdasarkan angka yang diperoleh.'],
         '(penalaran kritis, komunikasi)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan laporan keuangan pribadi satu anggotanya (tanpa nama).',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan laporannya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan kriteria laporan keuangan yang baik: lengkap, jujur, dan rapi."'],
         ['Murid mempresentasikan laporan keuangan pribadi tanpa nama.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan cara menyusun laporan keuangan pribadi; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang uang saku setelah mencatatnya sebulan penuh?"',
          '"Guru memberikan kuis singkat: menghitung selisih pemasukan dan pengeluaran dari sebuah contoh laporan."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Ekonomi Digital dan Dompet Elektronik', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan tangkapan layar dompet elektronik dan mengaitkannya dengan pencatatan keuangan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Siapa di sini yang pernah memakai dompet elektronik? Apa bedanya dengan uang tunai saat mencatat pengeluaran?"',
          '"Guru menyampaikan tujuan: menilai pemanfaatan ekonomi digital secara bijak."'],
         ['Murid mengamati contoh riwayat transaksi dompet elektronik dan menyampaikan pendapatnya.',
          'Murid mengaitkan dompet elektronik dengan laporan keuangan yang sudah disusun.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 4 — Mengumpulkan data: murid mengkaji fitur-fitur dompet elektronik dan layanan keuangan digital yang dipakai remaja.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Fitur apa saja yang ditawarkan dompet elektronik ini? Mana yang membantu mencatat, mana yang mendorong belanja?"',
          '"Guru membimbing murid membandingkan dua aplikasi dompet elektronik dari sisi fitur dan biaya."'],
         ['Murid mencatat fitur dan biaya dua aplikasi dompet elektronik.',
          'Murid mengidentifikasi fitur yang membantu dan yang mendorong belanja impulsif.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 5 — Menganalisis data: murid menilai risiko dan manfaat ekonomi digital (kemudahan, biaya tersembunyi, keamanan data).',
         'MENGAPLIKASI — BERMAKNA',
         ['"Apa risikonya bila semua transaksi dilakukan lewat ponsel? Bagaimana cara melindungi data keuangan kalian?"',
          '"Guru membimbing murid menyusun daftar risiko dan cara mengatasinya."'],
         ['Murid menyusun daftar manfaat dan risiko ekonomi digital.',
          'Murid mendiskusikan cara melindungi data dan kata sandi keuangan.'],
         '(penalaran kritis, komunikasi)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: murid menyajikan infografis rencana penggunaan dompet elektronik secara bijak.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Sekarang, buatlah infografis: kapan dompet elektronik membantu, kapan uang tunai lebih baik."',
          '"Guru meminta tiap kelompok mempresentasikan infografisnya."'],
         ['Murid membuat infografis rencana penggunaan dompet elektronik.',
          'Murid mempresentasikan infografis kelompoknya.'],
         '(komunikasi, kewargaan, kreativitas)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan pemanfaatan ekonomi digital yang bijak; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang paling berkesan dari pembahasan ekonomi digital bagi kalian?"',
          '"Guru meminta murid menuliskan refleksi dan satu aturan pribadi memakai dompet elektronik."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid menuliskan satu aturan pribadi dalam memakai dompet elektronik.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Presentasi Laporan dan Rencana Keuangan', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan contoh rencana keuangan pelajar selama satu semester dan mengaitkannya dengan tujuan keuangan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Setelah sebulan mencatat, apa target keuangan kalian semester ini? Menabung untuk apa?"',
          '"Guru menyampaikan tujuan: menyusun rencana keuangan pribadi yang realistis."'],
         ['Murid mengamati contoh rencana keuangan dan menyampaikan pendapat tentang target menabung.',
          'Murid mengaitkan rencana itu dengan laporan keuangan pribadinya.'],
         '(kewargaan, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 5 — Menganalisis data: murid menyusun rencana keuangan pribadi (target tabungan, anggaran mingguan, dana darurat).',
         'MENGAPLIKASI — BERMAKNA',
         ['"Berapa yang bisa kalian tabung tiap minggu tanpa mengganggu kebutuhan sekolah? Hitung dari laporan kalian."',
          '"Guru membimbing murid menyusun anggaran mingguan berdasarkan data pengeluaran sebenarnya."'],
         ['Murid menyusun rencana keuangan pribadi dengan target tabungan yang terukur.',
          'Murid menyusun anggaran mingguan berdasarkan laporan keuangannya.'],
         '(penalaran kritis, kewargaan)'),
        (20, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan laporan keuangan dan rencana keuangan pribadi dalam pameran mini.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan laporan dan rencana keuangan kalian: data, analisis, dan target tabungan."',
          '"Guru memandu kelas menilai presentasi tiap kelompok."'],
         ['Murid mempresentasikan laporan dan rencana keuangan kelompoknya.',
          'Murid lain memberikan masukan dan menilai presentasi teman.'],
         '(komunikasi, kolaborasi, kreativitas)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian dalam mengelola uang saku mulai minggu depan?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen mengelola uang saku di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang kebiasaan mengatur uang saku.',
             'Asesmen Formatif: LKPD penyusunan laporan keuangan pribadi dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus tentang laporan keuangan pribadi dan ekonomi digital.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengetahuan dan pengalaman kalian. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Apakah kalian pernah mencatat pemasukan dan pengeluaran uang saku? Bila pernah, bagaimana cara kalian mencatatnya?',
          'Menurut kalian, apa bedanya kebutuhan dan keinginan? Berikan masing-masing dua contoh dari kehidupan kalian sehari-hari.',
          'Pernahkah kalian memakai dompet elektronik? Apa keuntungan dan kerugiannya dibandingkan uang tunai?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menyusun Laporan Keuangan Pribadi', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: X  Tanggal: __________')
doc.add_paragraph('Tujuan: Menyusun laporan keuangan pribadi sederhana dari data uang saku selama satu bulan, lalu menilai kebiasaan konsumtif dan merencanakan keuangan secara bijak.')
doc.add_paragraph('Bahan yang tersedia: catatan uang saku satu bulan, contoh format laporan keuangan pribadi, dan kalkulator atau spreadsheet.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Kumpulkan seluruh pemasukan dan pengeluaran uang saku selama satu bulan dari catatan harian, struk belanja, dan riwayat dompet elektronik, lalu catat pada tabel pencatatan keuangan.',
          'Kelompokkan setiap pengeluaran ke dalam kebutuhan dan keinginan, lalu hitung total pemasukan, total pengeluaran, dan selisihnya.',
          'Hitung persentase pengeluaran untuk kebutuhan dan untuk keinginan, lalu bandingkan dengan patokan yang wajar menurut kelompokmu.',
          'Tuliskan penilaian atas kebiasaan konsumtifmu berdasarkan angka yang diperoleh, sertakan bukti dari tabel.',
          'Susun rencana keuangan pribadi untuk bulan berikutnya: target tabungan, anggaran mingguan, dan satu kebiasaan belanja yang akan diubah.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Tanggal / Uraian', 'Pemasukan (Rp)', 'Pengeluaran (Rp)'])
for i in range(1, 5):
    _cell_text(lkpd.cell(i, 0), str(i))
    _cell_text(lkpd.cell(i, 1), '...')
    _cell_text(lkpd.cell(i, 2), '...')
    _cell_text(lkpd.cell(i, 3), '...')
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan tabel yang kalian susun, berapa persen pengeluaranmu untuk keinginan? Apakah persentase itu wajar menurut kelompokmu? Jelaskan alasanmu.',
          'Apa yang terjadi pada keuanganmu bila pola pengeluaran bulan ini berlanjut selama tiga bulan? Tunjukkan dengan perhitungan sederhana.',
          'Tuliskan penilaian kalian: kebiasaan belanja apa yang paling perlu diubah, dan bagaimana rencana keuangan bulan depan akan mengubahnya?']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan pencatatan keuangan', 'Seluruh transaksi tercatat lengkap, rapi, dan terkelompok dengan benar', 'Sebagian besar transaksi tercatat dengan benar', 'Pencatatan tidak lengkap dan banyak kesalahan kelompok', 'Tidak dapat mencatat transaksi dengan benar'],
    ['Ketepatan analisis data', 'Analisis data benar, lengkap, dan disertai alasan', 'Analisis data benar tetapi kurang lengkap', 'Analisis data sebagian benar', 'Tidak dapat menganalisis data'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Rani menerima uang saku Rp200.000,00 per minggu. Setelah mencatat selama sebulan, ia menemukan 60% pengeluarannya untuk jajan dan gim daring, sementara kebutuhan sekolahnya sering kekurangan dana. Tindakan yang paling tepat bagi Rani adalah ....',
     ['menambah uang saku dengan berutang kepada teman agar kebutuhan sekolah terpenuhi',
      'menyusun anggaran mingguan dengan memisahkan dana kebutuhan sekolah sebelum membelanjakan untuk keinginan',
      'berhenti mencatat pengeluaran karena pencatatan tidak mengubah jumlah uang saku',
      'memindahkan seluruh uang saku ke dompet elektronik agar lebih mudah dibelanjakan']),
    ('Perhatikan data laporan keuangan pribadi Dito selama sebulan: pemasukan Rp800.000,00; pengeluaran kebutuhan Rp450.000,00; pengeluaran keinginan Rp300.000,00; sisa Rp50.000,00. Bila Dito ingin menabung Rp150.000,00 per bulan tanpa menambah pemasukan, langkah yang paling tepat adalah ....',
     ['mengurangi pengeluaran keinginan sebesar Rp100.000,00',
      'mengurangi pengeluaran kebutuhan sebesar Rp100.000,00',
      'menambah pengeluaran keinginan agar sisa uang habis',
      'tidak mencatat pengeluaran agar sisa uang tidak terlihat']),
    ('Seorang pelajar ditawari pinjaman online dengan proses sangat mudah, tanpa dokumen, dan pencairan dalam hitungan menit. Sikap yang paling tepat adalah ....',
     ['menerima tawaran itu karena prosesnya cepat dan mudah',
      'memeriksa izin lembaga tersebut di OJK sebelum memutuskan, dan menolak bila tidak berizin',
      'menerima tawaran itu lalu meminjam atas nama teman agar risikonya terbagi',
      'mengabaikan tawaran itu tanpa mencari tahu karena semua pinjaman online pasti aman']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: Sinta memiliki uang saku Rp150.000,00 per minggu. Ia memakai dompet elektronik untuk semua transaksinya dan merasa uangnya cepat habis tanpa ia sadari untuk apa. Analisislah penyebab masalah Sinta berdasarkan laporan keuangan pribadi: komponen apa yang perlu ia catat, bagaimana dompet elektronik memengaruhi perilakunya, dan susunlah rencana keuangan mingguan yang realistis untuknya.',
          'Studi kasus: sebuah sekolah akan menggelar kampanye literasi keuangan bertema "Bijak Berdompet Digital" untuk seluruh murid kelas X. Evaluasilah rancangan kampanye yang hanya berisi ceramah tentang bahaya pinjaman online tanpa praktik pencatatan keuangan, lalu susunlah rekomendasi perbaikan agar kampanye itu benar-benar mengubah kebiasaan keuangan murid.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — menyusun anggaran mingguan dengan memisahkan dana kebutuhan sekolah sebelum membelanjakan untuk keinginan (kebutuhan didahulukan; keinginan diatur setelah kebutuhan terpenuhi).',
          'A — mengurangi pengeluaran keinginan sebesar Rp100.000,00 (sisa Rp50.000,00 + penghematan Rp100.000,00 = tabungan Rp150.000,00; kebutuhan tidak boleh dikurangi).',
          'B — memeriksa izin lembaga tersebut di OJK sebelum memutuskan, dan menolak bila tidak berizin (pinjaman tanpa izin OJK berisiko bunga tidak wajar dan penagihan yang merugikan).']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji kemampuan menyusun anggaran dengan mendahulukan kebutuhan. Soal 2 menguji kemampuan menghitung ulang anggaran untuk mencapai target tabungan. Soal 3 menguji kemampuan menilai risiko produk keuangan digital dan peran OJK — murid yang menjawab benar menunjukkan penalaran kritis, bukan sekadar hafalan definisi.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan data keuangan, perilaku, dan solusi secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi berbagai sudut pandang, dan merumuskan rekomendasi yang dapat diterapkan.')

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
