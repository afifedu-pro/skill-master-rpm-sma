#!/usr/bin/env python3
"""Build contoh RPM Biologi SMA Fase F (Skill Master RPM SMA — Biologi).
Sub-materi: Transpor dan Pertukaran Zat pada Manusia (BIO-03) — 4 TP, 4 pertemuan @ 2 JP
(45 menit), model Inquiry Learning. TP dibaca dari references/tp-cache.json (sumber tunggal).
Identitas memakai placeholder (contoh ini dibagikan ke guru lain — bukan identitas pribadi).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Biologi-Transpor-Pertukaran-Zat-Manusia.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Biologi-Transpor-Pertukaran-Zat-Manusia.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-Biologi-Transpor-Pertukaran-Zat-Manusia.docx')

SUB = 'Transpor dan Pertukaran Zat pada Manusia'
MAT = 'BIO-03'
TOPIK = 'Sistem Organ'
CP = json.load(open(CACHE, encoding='utf-8'))[MAT]['cp_target']
TPS = json.load(open(CACHE, encoding='utf-8'))[MAT]['sub_materi'][SUB]
SEKOLAH = '[Nama SMA]'
GURU = '[Nama Guru, Gelar]'
NIP = '[NIP/NIPPPK]'
KOTA = '[Kota]'
KELAS = 'XI'
FASE = 'Fase F'
N_PERT = 4
JP = [2, 2, 2, 2]  # 2 JP @ 45 menit = 90 menit per pertemuan
MODEL = 'Inquiry Learning'
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Kemandirian', 'Kesehatan', 'Kolaborasi'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Biologi'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku XI Bab 4 — Transpor dan Pertukaran Zat pada Manusia')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari fenomena tubuh sehari-hari (napas memburu setelah berlari, jantung berdebar), merancang dan melakukan penyelidikan denyut nadi dan pertukaran zat, lalu menganalisis data dan mengomunikasikan kesimpulan. Guru memfasilitasi dengan pertanyaan pemantik, demonstrasi, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru PJOK untuk pengukuran denyut nadi dan kebugaran; orang tua dilibatkan lewat tugas observasi pola makan dan aktivitas fisik di rumah; narasumber dari puskesmas atau tenaga kesehatan bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Laboratorium Biologi dan lapangan sekolah sebagai arena penyelidikan; kelas ditata berkelompok dengan sudut alat (stetoskop sederhana, stopwatch, tensimeter bila tersedia, model jantung dan paru-paru); suasana aman untuk mencoba, salah, dan memperbaiki.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Video animasi peredaran darah dan pertukaran gas di alveolus, aplikasi pengukur denyut nadi di gawai, serta pengolahan data dengan spreadsheet; hasil penyelidikan dipresentasikan lewat slide dan poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid berlari dan jantung berdebar (Lampiran 1). Asesmen Formatif: LKPD penyelidikan denyut nadi dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus gangguan transpor zat di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis keterkaitan sistem organ dari data denyut nadi), Kemandirian (merancang dan melaksanakan penyelidikan secara mandiri), Kesehatan (menilai dan menjaga kesehatan sistem transpor tubuh sendiri), dan Kolaborasi (penyelidikan dan presentasi kelompok).')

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

activity_table('Pertemuan 1 (P1 2 JP) — Struktur Organ Pertukaran dan Transpor Zat', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan video jantung berdetak dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN',
         ['"Anak-anak, perhatikan video jantung yang berdetak ini. Mengapa jantung bisa memompa darah tanpa henti?"',
          '"Coba kalian rasakan denyut nadi di pergelangan tangan kalian. Apa yang kalian rasakan?"',
          '"Hari ini kita menyelidiki bagaimana zat diangkut dan dipertukarkan di dalam tubuh kita."'],
         ['Murid mengamati video dan menyampaikan dugaan awal tentang kerja jantung.',
          'Murid merasakan denyut nadinya sendiri dan menghitungnya selama 15 detik.',
          'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang organ yang berperan dalam pertukaran dan transpor zat.',
         'MEMAHAMI — BERKESADARAN',
         ['"Organ apa saja yang terlibat ketika oksigen dari udara sampai ke sel-sel tubuh kalian?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan tentang jalur perjalanan oksigen dan sari makanan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: ke mana perginya oksigen setelah masuk ke paru-paru?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang jalur transpor oksigen dan sari makanan.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Mengumpulkan data: murid mengkaji struktur paru-paru, jantung, pembuluh darah, dan usus halus dari model dan gambar.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Amati model jantung ini: bagian mana yang memompa darah ke paru-paru, dan ke seluruh tubuh?"',
          '"Guru memeriksa hasil pengamatan tiap kelompok dan memberi masukan."'],
         ['Murid mengidentifikasi bagian-bagian jantung, paru-paru, dan pembuluh darah pada model.',
          'Murid mencatat struktur dan fungsi tiap organ pada LKPD.'],
         '(kolaborasi, kemandirian)'),
        (15, 'Sintaks 5 — Menganalisis data: murid menyusun peta perjalanan oksigen dan sari makanan dari organ ke sel.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Susunlah peta perjalanan oksigen dari hidung sampai ke sel otot. Organ apa saja yang dilalui?"',
          '"Guru membimbing murid mengaitkan struktur organ dengan fungsinya."'],
         ['Murid membuat peta perjalanan zat dan menganalisis kaitan antar organ.',
          'Murid membandingkan peta kelompoknya dengan kelompok lain.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan struktur organ pertukaran dan transpor zat; asesmen formatif (exit ticket) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: sebutkan tiga organ transpor zat dan fungsinya."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Proses Pertukaran dan Transpor Zat', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat demonstrasi denyut nadi sebelum dan sesudah naik-turun tangga.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat jalur perjalanan oksigen? Perhatikan denyut nadi teman kalian ini sebelum dan sesudah naik tangga."',
          '"Guru mengaitkan perubahan denyut nadi dengan kebutuhan oksigen tubuh."'],
         ['Murid mengamati demonstrasi dan menjelaskan mengapa denyut nadi berubah.',
          'Murid menyampaikan contoh perubahan denyut nadi dari pengalaman berolahraga.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang hubungan aktivitas tubuh dan kecepatan transpor zat.',
         'MEMAHAMI — BERKESADARAN',
         ['"Mengapa denyut jantung meningkat ketika kita berlari? Apa hubungannya dengan kebutuhan sel?"',
          '"Guru membimbing murid merumuskan pertanyaan yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan tentang denyut nadi dan kebutuhan oksigen.',
          'Murid memilih satu rumusan masalah untuk diselidiki.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan tentang perubahan denyut nadi pada berbagai aktivitas.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: berapa denyut nadi setelah berlari satu menit dibanding saat duduk?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang perubahan denyut nadi.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Melakukan penyelidikan: murid mengukur denyut nadi pada kondisi istirahat, setelah aktivitas, dan setelah pemulihan.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Ukur denyut nadi teman kalian selama 15 detik, lalu kalikan empat. Catat dengan teliti di LKPD."',
          '"Guru berkeliling, mengamati cara pengukuran kelompok, dan memberi umpan balik."'],
         ['Murid mengukur denyut nadi pada tiga kondisi dan mencatat datanya.',
          'Murid mengulang pengukuran untuk memastikan data dapat dipercaya.'],
         '(kolaborasi, kemandirian, kesehatan)'),
        (10, 'Sintaks 5 — Menganalisis data: murid membuat grafik denyut nadi dan mengaitkannya dengan transpor oksigen.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Dari grafik kalian, bagaimana hubungan aktivitas tubuh dengan denyut nadi?"',
          '"Guru membimbing murid mengaitkan denyut nadi dengan kebutuhan oksigen sel."'],
         ['Murid membuat grafik denyut nadi dan menganalisis polanya.',
          'Murid membandingkan hasil kelompoknya dengan kelompok lain.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan proses pertukaran dan transpor zat; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Jelaskan dengan kata-kata kalian sendiri mengapa jantung berdetak lebih cepat saat berolahraga."',
          '"Guru memberikan kuis singkat: urutan perjalanan oksigen dari hidung ke sel."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Kelainan pada Pertukaran dan Transpor Zat', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan data kasus anemia dan hipertensi di masyarakat dan mengaitkannya dengan transpor zat.',
         'MEMAHAMI — BERKESADARAN',
         ['"Data puskesmas menunjukkan banyak remaja mengalami anemia. Apa kaitannya dengan transpor oksigen?"',
          '"Guru menyampaikan tujuan: mengevaluasi kelainan pada pertukaran dan transpor zat."'],
         ['Murid mengamati data dan menyampaikan pendapat tentang penyebab anemia.',
          'Murid mengaitkan data dengan pengalaman keluarga atau lingkungan sekitar.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang dampak kelainan darah dan pembuluh darah.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa yang terjadi pada tubuh bila darah kekurangan hemoglobin? Bila pembuluh darah menyempit?"',
          '"Guru membimbing murid merumuskan pertanyaan yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan tentang kelainan transpor zat.',
          'Murid memilih satu rumusan masalah untuk dikaji kelompoknya.'],
         '(penalaran kritis, kolaborasi)'),
        (25, 'Sintaks 4 — Mengumpulkan data: murid mengkaji studi kasus anemia, hipertensi, dan asma dari berbagai sumber.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bacalah studi kasus ini: sistem organ apa saja yang terganggu, dan bagaimana keterkaitannya?"',
          '"Guru membimbing murid mengaitkan kelainan satu sistem dengan sistem organ lain."'],
         ['Murid menganalisis studi kasus dan mencatat organ serta sistem yang terganggu.',
          'Murid mendiskusikan keterkaitan antar sistem organ pada kasus yang dikaji.'],
         '(penalaran kritis, kolaborasi, kesehatan)'),
        (15, 'Sintaks 5 — Menganalisis data: murid membandingkan kondisi normal dan kondisi sakit pada sistem transpor zat.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bandingkan kadar hemoglobin normal dengan penderita anemia. Apa dampaknya bagi sel-sel tubuh?"',
          '"Guru membimbing murid menyusun tabel perbandingan kondisi normal dan sakit."'],
         ['Murid menyusun tabel perbandingan dan menganalisis dampak kelainan.',
          'Murid memeriksa kewajaran analisisnya bersama kelompok.'],
         '(penalaran kritis, kemandirian)'),
        (10, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan analisis studi kasusnya.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan analisis kasusnya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan keterkaitan antar sistem organ dalam setiap kasus."'],
         ['Murid mempresentasikan analisis studi kasus kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan kelainan pada pertukaran dan transpor zat; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang anemia setelah mengkaji kasus ini?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Evaluasi: Kampanye Pola Hidup Sehat untuk Sistem Transpor Tubuh', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan poster kampanye kesehatan jantung dan mengaitkannya dengan sistem transpor zat.',
         'MEMAHAMI — BERKESADARAN',
         ['"Poster ini mengajak kita menjaga kesehatan jantung. Apa kaitannya dengan transpor zat di tubuh kita?"',
          '"Guru menyampaikan tujuan: merancang kampanye pola hidup sehat."'],
         ['Murid mengamati poster dan menyampaikan pendapat tentang pesannya.',
          'Murid mengaitkan pesan poster dengan materi tiga pertemuan sebelumnya.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 5 — Menganalisis data: murid menganalisis data pola makan dan aktivitas fisik remaja serta risikonya bagi sistem transpor zat.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lihat data ini: remaja yang jarang berolahraga dan sering mengonsumsi makanan tinggi garam. Apa risikonya?"',
          '"Guru membimbing murid menghubungkan data dengan risiko hipertensi dan penyakit jantung."'],
         ['Murid menganalisis data pola hidup dan menentukan risiko bagi sistem transpor.',
          'Murid membandingkan hasil analisis antar kelompok.'],
         '(penalaran kritis, kemandirian, kesehatan)'),
        (20, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan rancangan kampanye pola hidup sehat.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan rancangan kampanye kalian: poster, video pendek, atau gerakan sekolah sehat."',
          '"Guru memandu kelas menilai rancangan tiap kelompok."'],
         ['Murid mempresentasikan rancangan kampanye pola hidup sehat.',
          'Murid lain memberikan masukan dan menilai rancangan teman.'],
         '(komunikasi, kolaborasi, kewargaan)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian menjaga kesehatan sistem transpor tubuh?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen pola hidup sehat di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid berlari dan jantung berdebar.',
             'Asesmen Formatif: LKPD penyelidikan denyut nadi dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus gangguan transpor zat.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Mengapa napas kalian menjadi cepat dan jantung berdebar setelah berlari, dan mengapa keduanya kembali normal setelah beristirahat?',
          'Ketika kalian makan, sari makanan harus sampai ke seluruh sel tubuh. Menurut kalian, organ apa saja yang dilalui sari makanan itu?',
          'Seseorang yang kekurangan darah (anemia) mudah lelah dan pucat. Menurut kalian, apa hubungannya dengan pengangkutan oksigen di dalam tubuh?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menyelidiki Denyut Nadi dan Transpor Oksigen', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: XI  Tanggal: __________')
doc.add_paragraph('Tujuan: Menyelidiki hubungan antara aktivitas tubuh dan denyut nadi sebagai cerminan kecepatan transpor oksigen oleh darah.')
doc.add_paragraph('Alat dan bahan: stopwatch atau jam dengan penunjuk detik, dan tangga atau ruang terbuka untuk aktivitas ringan.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Tentukan satu anggota kelompok sebagai subjek percobaan; anggota lain bertugas mengukur dan mencatat.',
          'Ukur denyut nadi subjek saat istirahat (duduk tenang 2 menit) selama 15 detik, lalu kalikan empat untuk mendapatkan denyut per menit.',
          'Minta subjek naik-turun tangga selama 1 menit, lalu segera ukur denyut nadinya selama 15 detik.',
          'Biarkan subjek beristirahat 2 menit, lalu ukur kembali denyut nadinya selama 15 detik.',
          'Catat semua hasil pada tabel pengamatan, buat grafik, lalu tarik kesimpulan.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Kondisi', 'Denyut 15 detik', 'Denyut per menit'])
for i, row in enumerate([
    ['1', 'Istirahat (duduk tenang)', '...', '...'],
    ['2', 'Segera setelah naik-turun tangga 1 menit', '...', '...'],
    ['3', 'Setelah istirahat 1 menit', '...', '...'],
    ['4', 'Setelah istirahat 2 menit', '...', '...'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(lkpd.cell(i, j), t)
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan grafik denyut nadi kelompok kalian, bagaimana hubungan antara aktivitas tubuh dan denyut nadi? Jelaskan kaitannya dengan kebutuhan oksigen sel.',
          'Mengapa denyut nadi kembali menurun setelah beristirahat? Sistem organ apa saja yang terlibat dalam pemulihan itu?',
          'Seorang penderita anemia memiliki denyut nadi istirahat yang lebih tinggi dari orang sehat. Jelaskan mengapa hal itu terjadi berdasarkan peran darah dalam mengangkut oksigen.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan pengukuran', 'Mengukur denyut nadi dengan benar dan mencatat data secara akurat', 'Mengukur dengan benar, kadang perlu diingatkan', 'Sering salah mengukur atau mencatat', 'Pengukuran tidak dapat dipercaya'],
    ['Ketepatan analisis data', 'Analisis data benar, lengkap, dan disertai alasan', 'Analisis data benar tetapi kurang lengkap', 'Analisis data sebagian benar', 'Tidak dapat menganalisis data'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan biologis.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Pertukaran gas antara udara di alveolus dan darah di kapiler paru-paru terjadi secara difusi. Pernyataan yang paling tepat menjelaskan arah perpindahan oksigen adalah ....',
     ['Oksigen berpindah dari alveolus ke darah karena tekanan parsial oksigen di alveolus lebih tinggi',
      'Oksigen berpindah dari darah ke alveolus karena darah mengandung lebih banyak oksigen',
      'Oksigen berpindah karena dipompa oleh jantung dari paru-paru ke seluruh tubuh',
      'Oksigen berpindah karena alveolus menyerap oksigen secara aktif dengan energi ATP']),
    ('Setelah berlari, denyut nadi seseorang meningkat dari 72 menjadi 120 kali per menit. Penjelasan yang paling tepat untuk perubahan ini adalah ....',
     ['Jantung melemah sehingga harus berdetak lebih cepat untuk memompa darah',
      'Sel-sel otot membutuhkan lebih banyak oksigen sehingga jantung memompa darah lebih cepat',
      'Paru-paru mengembang sehingga menekan jantung dan mempercepat detaknya',
      'Darah menjadi lebih kental setelah berolahraga sehingga jantung bekerja lebih keras']),
    ('Seorang remaja didiagnosis anemia: kadar hemoglobinnya jauh di bawah normal. Dampak yang paling tepat dari kondisi ini terhadap transpor zat di tubuhnya adalah ....',
     ['Darah mengangkut oksigen lebih lambat karena jantung berdetak lebih pelan',
      'Kapasitas darah mengangkut oksigen menurun sehingga sel kekurangan oksigen dan tubuh mudah lelah',
      'Paru-paru tidak dapat menyerap oksigen dari udara karena alveolus rusak',
      'Sari makanan tidak dapat diserap usus halus karena kekurangan hemoglobin']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: seorang penderita diabetes melitus memiliki kadar gula darah tinggi yang tidak terkontrol. Analisislah keterkaitan antar sistem organ pada kasus ini: sistem organ apa saja yang terganggu, bagaimana gangguan pada satu sistem memengaruhi sistem lain (pencernaan, sirkulasi, ekskresi, dan hormon), serta rancangan pencegahan apa yang dapat dilakukan sejak remaja?',
          'Studi kasus: sebuah sekolah mencatat banyak murid yang jarang berolahraga, sering mengonsumsi makanan cepat saji tinggi garam dan lemak, serta begadang. Evaluasilah risiko kondisi ini terhadap sistem transpor dan pertukaran zat (jantung, pembuluh darah, dan paru-paru), lalu susunlah rekomendasi program sekolah sehat yang dapat menurunkan risiko tersebut.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['A — oksigen berdifusi dari tekanan parsial tinggi (alveolus) ke tekanan parsial rendah (darah kapiler).',
          'B — sel-sel otot membutuhkan lebih banyak oksigen saat beraktivitas sehingga jantung memompa darah lebih cepat.',
          'B — hemoglobin adalah pengangkut oksigen; kadarnya yang rendah menurunkan kapasitas angkut oksigen darah sehingga sel kekurangan oksigen.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji pemahaman difusi gas berdasarkan perbedaan tekanan parsial. Soal 2 menguji kaitan aktivitas tubuh, kebutuhan oksigen sel, dan denyut jantung. Soal 3 menguji pemahaman peran hemoglobin dalam transpor oksigen — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan istilah.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan konsep antar sistem organ secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi solusi, dan merumuskan rekomendasi yang dapat diterapkan.')

# ---------------- tanda tangan ----------------
doc.add_paragraph('')
doc.add_paragraph(f'{KOTA}, ............................')
doc.add_paragraph('Guru Mata Pelajaran')
doc.add_paragraph('')
doc.add_paragraph('')
doc.add_paragraph(GURU)
doc.add_paragraph(NIP)
doc.add_paragraph('')
doc.add_paragraph('Catatan: Asumsi ketuntasan 75 dan komposisi nilai 40% produk + 60% tes HOTS (dapat disesuaikan dengan kebijakan sekolah).')

doc.save(OUT)
print('Tersimpan:', OUT)
print('TP:', len(TPS), '| Pertemuan:', N_PERT, '| JP per pertemuan:', JP, '| Total menit/pertemuan:', [j * 45 for j in JP])
