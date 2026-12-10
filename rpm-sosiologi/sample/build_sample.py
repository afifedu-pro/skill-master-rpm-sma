#!/usr/bin/env python3
"""Build contoh RPM Sosiologi SMA Fase F (Skill Master RPM SMA v1.0).
Sub-materi: Penanganan Konflik Sosial untuk Menciptakan Perdamaian (SOS-02) — 4 TP,
4 pertemuan @ 3 JP (45 menit), model Problem-Based Learning (PBL).
TP dibaca dari references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Sosiologi-Penanganan-Konflik-Sosial.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Sosiologi-Penanganan-Konflik-Sosial.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-Sosiologi-Penanganan-Konflik-Sosial.docx')

SUB = 'Penanganan Konflik Sosial untuk Menciptakan Perdamaian'
MAT = 'SOS-02'
TOPIK = 'Konflik dan Integrasi Sosial'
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
MODEL = 'Problem-Based Learning (PBL)'
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Kolaborasi', 'Komunikasi', 'Kewargaan'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Sosiologi'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku XI Bab 2 — Konflik Sosial (§B Penanganan Konflik Sosial untuk Menciptakan Perdamaian)')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Problem-Based Learning (PBL): murid dihadapkan pada kasus konflik sosial nyata di lingkungan sekolah, merumuskan masalah, menyelidiki strategi penanganan (dialog, negosiasi, mediasi, arbitrase, adjudikasi), lalu merancang dan menyimulasikan penyelesaian konflik. Guru memfasilitasi dengan pertanyaan pemantik, studi kasus, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Bimbingan dan Konseling serta wali kelas untuk pendampingan penyelesaian konflik murid; orang tua dilibatkan lewat diskusi pola komunikasi di rumah; narasumber dari tokoh masyarakat atau mediator komunitas bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Ruang kelas yang ditata berkelompok sebagai arena diskusi dan simulasi mediasi; sudut baca berisi artikel dan berita tentang konflik sosial; suasana aman untuk berpendapat, berbeda, dan berdamai.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Pencarian berita dan data konflik sosial dari media daring tepercaya, perekaman video simulasi mediasi untuk refleksi, serta pengolahan data survei sederhana dengan spreadsheet; hasil penyelidikan dipresentasikan lewat slide dan poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid menyaksikan atau mengalami konflik di lingkungan sekolah (Lampiran 1). Asesmen Formatif: LKPD analisis strategi penanganan konflik dan rubrik observasi simulasi mediasi di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus konflik sosial di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis strategi penanganan konflik dari studi kasus), Kolaborasi (penyelidikan dan simulasi mediasi berkelompok), Komunikasi (menyampaikan argumen dan bernegosiasi secara empatik), dan Kewargaan (menyelesaikan konflik secara damai dan menjaga harmoni sosial sebagai warga yang bertanggung jawab).')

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

activity_table('Pertemuan 1 (P1 3 JP) — Mengenal Strategi Penanganan Konflik Sosial', [
    ('Kegiatan Pendahuluan', [
        (15, 'Sintaks 1 — Orientasi pada masalah: guru menampilkan kasus konflik antar kelompok murid yang dipicu kesalahpahaman di media sosial.',
         'MEMAHAMI — BERKESADARAN',
         ['"Anak-anak, perhatikan tangkapan layar percakapan ini. Dua kelompok murid berselisih karena komentar di media sosial. Apa yang kalian rasakan membaca percakapan ini?"',
          '"Guru menyampaikan tujuan pembelajaran: menganalisis strategi penanganan konflik sosial."',
          '"Coba kalian ingat: pernahkah kalian menyaksikan konflik serupa di sekolah? Bagaimana akhirnya?"'],
         ['Murid mengamati kasus dan menyampaikan kesan awal tentang konflik yang ditampilkan.',
          'Murid berbagi pengalaman menyaksikan konflik di lingkungan sekolah.',
          'Murid menuliskan pertanyaan awal tentang cara menyelesaikan konflik.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 1 (lanjutan) — Orientasi pada masalah: murid merumuskan masalah dari kasus konflik yang ditampilkan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa masalah utama dalam kasus ini? Siapa saja pihak yang terlibat dan apa kepentingan masing-masing?"',
          '"Guru membimbing murid merumuskan masalah dalam kalimat yang jelas dan dapat diselidiki."'],
         ['Murid merumuskan masalah konflik secara berkelompok.',
          'Murid mengidentifikasi pihak-pihak yang terlibat dan kepentingannya.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 2 — Mengorganisasikan murid untuk belajar: guru membagi kelompok dan membagikan LKPD analisis strategi penanganan konflik.',
         'MEMAHAMI — BERKESADARAN',
         ['"Setiap kelompok akan menyelidiki satu strategi penanganan konflik. Bacalah LKPD kalian dengan teliti."',
          '"Guru menjelaskan pembagian tugas dan kriteria hasil penyelidikan."'],
         ['Murid menerima pembagian kelompok dan memahami tugas penyelidikan.',
          'Murid membagi peran dalam kelompok: pencari data, pencatat, dan penyaji.'],
         '(kolaborasi, kemandirian)'),
        (40, 'Sintaks 3 — Membimbing penyelidikan: murid mengkaji lima strategi penanganan konflik (dialog, negosiasi, mediasi, arbitrase, adjudikasi) dari berbagai sumber.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Apa perbedaan mediasi dan arbitrase? Kapan negosiasi lebih tepat daripada adjudikasi?"',
          '"Guru berkeliling, memeriksa sumber yang dipakai kelompok, dan memberi umpan balik."'],
         ['Murid mengumpulkan informasi tentang strategi penanganan konflik dari buku dan artikel daring.',
          'Murid mencatat pengertian, kelebihan, dan kelemahan tiap strategi di LKPD.'],
         '(penalaran kritis, kolaborasi, kemandirian)'),
        (30, 'Sintaks 3 (lanjutan) — Membimbing penyelidikan: murid menerapkan strategi yang dikaji pada kasus konflik di awal pertemuan.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Strategi mana yang paling cocok untuk kasus percakapan media sosial tadi? Mengapa?"',
          '"Guru meminta tiap kelompok menuliskan alasan pemilihan strateginya."'],
         ['Murid mendiskusikan strategi yang paling tepat untuk kasus yang ditampilkan.',
          'Murid menuliskan alasan pemilihan strategi beserta langkah penerapannya.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan lima strategi penanganan konflik; asesmen formatif (exit ticket) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan lima strategi penanganan konflik dan satu contoh penerapannya masing-masing."',
          '"Guru memberikan exit ticket: satu soal singkat tentang perbedaan mediasi dan negosiasi."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 3 JP) — Simulasi Mediasi Konflik', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi pada masalah: guru mengulas kesimpulan pertemuan 1 lewat tayangan singkat simulasi mediasi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat lima strategi kemarin? Perhatikan tayangan mediasi ini — apa peran mediator di dalamnya?"',
          '"Guru mengaitkan tayangan dengan peran pihak ketiga dalam penyelesaian konflik."'],
         ['Murid mengamati tayangan dan menjelaskan peran mediator yang terlihat.',
          'Murid menyampaikan contoh peran pihak ketiga dari pengalaman sehari-hari.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (45, 'Sintaks 3 (lanjutan) — Membimbing penyelidikan: murid menyimulasikan mediasi atas kasus konflik antar kelompok murid.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Kelompok mediator, dengarkan kedua pihak tanpa memihak. Kelompok pihak yang berkonflik, sampaikan kepentingan kalian dengan jujur."',
          '"Guru mengamati simulasi dengan rubrik observasi dan memberi isyarat bila diskusi menyimpang."'],
         ['Murid memainkan peran mediator, pihak yang berkonflik, dan pengamat dalam simulasi mediasi.',
          'Murid mempraktikkan dialog, negosiasi, dan penyusunan kesepakatan bersama.'],
         '(kolaborasi, komunikasi, kewargaan)'),
        (40, 'Sintaks 4 — Mengembangkan dan menyajikan hasil karya: murid menyusun rencana mediasi tertulis untuk konflik di lingkungan sekolah.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Tuliskan rencana mediasi kalian: siapa mediatornya, apa langkahnya, dan bagaimana kesepakatan diukur?"',
          '"Guru memeriksa rencana tiap kelompok dan memberi masukan."'],
         ['Murid menyusun rencana mediasi tertulis berdasarkan hasil simulasi.',
          'Murid menyiapkan bahan presentasi rencana mediasi kelompoknya.'],
         '(kolaborasi, kemandirian, penalaran kritis)'),
        (20, 'Sintaks 4 (lanjutan) — Mengembangkan dan menyajikan hasil karya: perwakilan kelompok mempresentasikan rencana mediasi.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan rencananya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan kriteria rencana mediasi yang baik: adil, dapat dijalankan, dan disepakati kedua pihak."'],
         ['Murid mempresentasikan rencana mediasi kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan peran mediator dan arbiter; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa perbedaan mediator dan arbiter? Kapan kita membutuhkan arbiter?"',
          '"Guru memberikan kuis singkat: menentukan strategi yang tepat untuk tiga kasus konflik."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 3 JP) — Merancang Penyelesaian Konflik di Lingkungan Sekolah', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi pada masalah: guru menampilkan berita tentang konflik antarpelajar dan mengaitkannya dengan perdamaian pascakonflik.',
         'MEMAHAMI — BERKESADARAN',
         ['"Berita ini menceritakan dua sekolah yang berdamai setelah tawuran. Apa yang membuat perdamaian itu bertahan?"',
          '"Guru menyampaikan tujuan: merancang penyelesaian konflik di lingkungan sekolah."'],
         ['Murid mengamati berita dan menyampaikan pendapat tentang faktor perdamaian yang bertahan.',
          'Murid mengaitkan berita dengan pengalaman di sekolahnya sendiri.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 5 — Menganalisis dan mengevaluasi proses pemecahan masalah: murid mengevaluasi rencana mediasi pertemuan 2.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa kelemahan rencana mediasi kalian kemarin? Apa yang perlu diperbaiki?"',
          '"Guru membimbing murid menilai rencananya dengan kriteria keadilan dan keterlaksanaan."'],
         ['Murid mengevaluasi rencana mediasi kelompoknya dan mencatat perbaikannya.',
          'Murid membandingkan rencana kelompoknya dengan kelompok lain.'],
         '(penalaran kritis, komunikasi)'),
        (15, 'Sintaks 1 — Orientasi pada masalah baru: murid merumuskan masalah konflik nyata di lingkungan sekolahnya.',
         'MEMAHAMI — BERKESADARAN',
         ['"Konflik apa yang paling sering terjadi di sekolah kita? Pilih satu yang akan kalian selesaikan."',
          '"Guru membantu murid merumuskan masalah yang spesifik dan dapat ditindaklanjuti."'],
         ['Murid memilih satu konflik nyata di lingkungan sekolah untuk diselesaikan.',
          'Murid merumuskan masalah beserta pihak yang terlibat.'],
         '(penalaran kritis, kolaborasi)'),
        (10, 'Sintaks 2 — Mengorganisasikan murid untuk belajar: guru membagi kelompok berdasarkan konflik yang dipilih.',
         'MEMAHAMI — BERKESADARAN',
         ['"Kelompok yang memilih konflik yang sama, bergabunglah dan susun rencana bersama."',
          '"Guru memastikan tiap kelompok memiliki kasus yang berbeda."'],
         ['Murid bergabung dalam kelompok sesuai konflik yang dipilih.',
          'Murid membagi peran: mediator, juru bicara pihak, dan pencatat kesepakatan.'],
         '(kolaborasi, kemandirian)'),
        (40, 'Sintaks 3 — Membimbing penyelidikan: murid menyelidiki akar konflik yang dipilih melalui wawancara singkat dan kajian data.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Wawancarai teman yang terlibat atau yang menyaksikan konflik itu. Catat fakta, bukan gosip."',
          '"Guru memastikan wawancara dilakukan dengan etika dan izin pihak yang diwawancarai."'],
         ['Murid melakukan wawancara singkat dan mengumpulkan data tentang konflik yang dipilih.',
          'Murid menganalisis akar masalah berdasarkan data yang terkumpul.'],
         '(kolaborasi, komunikasi, kemandirian)'),
        (15, 'Sintaks 4 — Mengembangkan dan menyajikan hasil karya: murid menyusun langkah-langkah penyelesaian konflik sekolahnya.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Tuliskan langkah penyelesaian kalian: strategi apa, siapa mediatornya, dan kapan dilaksanakan?"',
          '"Guru memeriksa langkah tiap kelompok dan memberi masukan."'],
         ['Murid menyusun langkah-langkah penyelesaian konflik secara tertulis.',
          'Murid menyiapkan presentasi langkah penyelesaian untuk pertemuan berikutnya.'],
         '(penalaran kritis, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan langkah merancang penyelesaian konflik; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal tersulit dalam merancang penyelesaian konflik nyata di sekolah kita?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 3 JP) — Evaluasi: Membangun Perdamaian Sosial Pascakonflik', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi pada masalah: guru menampilkan data kasus konflik pelajar dan mengaitkannya dengan upaya membangun perdamaian.',
         'MEMAHAMI — BERKESADARAN',
         ['"Data ini menunjukkan konflik pelajar menurun di sekolah yang punya program mediasi sebaya. Apa maknanya bagi kita?"',
          '"Guru menyampaikan tujuan: mengevaluasi upaya membangun perdamaian sosial pascakonflik."'],
         ['Murid mengamati data dan menyampaikan pendapat tentang program mediasi sebaya.',
          'Murid mengaitkan data dengan rencana penyelesaian yang disusun pertemuan 3.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (35, 'Sintaks 4 (lanjutan) — Mengembangkan dan menyajikan hasil karya: kelompok mempresentasikan langkah penyelesaian konflik sekolahnya.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan langkah penyelesaian kalian: strategi, mediator, jadwal, dan cara mengukur keberhasilannya."',
          '"Guru memandu kelas menilai langkah tiap kelompok."'],
         ['Murid mempresentasikan langkah penyelesaian konflik sekolahnya.',
          'Murid lain memberikan masukan dan menilai langkah teman.'],
         '(komunikasi, kolaborasi, kewargaan)'),
        (30, 'Sintaks 5 — Menganalisis dan mengevaluasi proses pemecahan masalah: kelas mengevaluasi efektivitas upaya membangun perdamaian pascakonflik.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Langkah mana yang paling efektif membangun perdamaian yang bertahan lama? Mengapa?"',
          '"Guru menegaskan kriteria evaluasi: keadilan bagi kedua pihak, keterlaksanaan, dan keberlanjutan."'],
         ['Murid mengevaluasi langkah kelompok lain dengan kriteria yang disepakati.',
          'Murid menyepakati langkah terbaik untuk diusulkan ke OSIS dan guru BK.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 5 (lanjutan) — Diskusi evaluasi: kelas merumuskan komitmen menjaga perdamaian di sekolah.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Komitmen apa yang bisa kita pegang bersama agar konflik tidak terulang?"',
          '"Guru mencatat komitmen kelas di papan dan meminta tiap murid menandatanganinya."'],
         ['Murid merumuskan komitmen menjaga perdamaian di sekolah.',
          'Murid menandatangani komitmen kelas secara bersama-sama.'],
         '(kewargaan, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian sebagai penjaga perdamaian di sekolah?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen menjaga perdamaian di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid menyaksikan atau mengalami konflik di lingkungan sekolah.',
             'Asesmen Formatif: LKPD analisis strategi penanganan konflik dan rubrik observasi simulasi mediasi.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus konflik sosial.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Pernahkah kalian menyaksikan konflik antar teman atau antar kelompok di sekolah? Ceritakan secara singkat apa yang terjadi dan bagaimana konflik itu berakhir.',
          'Menurut kalian, mengapa konflik antar kelompok murid bisa terjadi? Sebutkan dua penyebab yang paling sering kalian lihat.',
          'Bila dua teman kalian berselisih, apa yang biasanya kalian lakukan? Apakah kalian pernah mencoba mendamaikan mereka? Bagaimana caranya?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menganalisis Strategi Penanganan Konflik Sosial', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: XI  Tanggal: __________')
doc.add_paragraph('Tujuan: Menganalisis lima strategi penanganan konflik sosial (dialog, negosiasi, mediasi, arbitrase, adjudikasi) dan menentukan strategi yang paling tepat untuk suatu kasus konflik.')
doc.add_paragraph('Kasus: Dua kelompok murid Kelas XI berselisih setelah salah satu kelompok merasa diejek di media sosial. Perselisihan meluas: saling sindir di grup chat, lalu hampir terjadi perkelahian di kantin. Guru BK meminta kedua kelompok menyelesaikan masalah ini secara damai.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Bacalah kasus di atas dengan teliti, lalu identifikasi pihak-pihak yang terlibat dan kepentingan masing-masing pihak.',
          'Lengkapi tabel strategi penanganan konflik di bawah ini berdasarkan kajian dari Buku Sosiologi Kelas XI Bab 2 dan sumber lain yang tepercaya.',
          'Diskusikan strategi mana yang paling tepat untuk kasus ini dan tuliskan alasan kalian.',
          'Susunlah langkah-langkah penerapan strategi yang kalian pilih, termasuk siapa yang menjadi pihak ketiga bila diperlukan.',
          'Presentasikan hasil analisis kelompok kalian di depan kelas.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=6, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['Strategi', 'Pengertian', 'Kelebihan', 'Kelemahan'])
for i, row in enumerate([
    ['Dialog', '...', '...', '...'],
    ['Negosiasi', '...', '...', '...'],
    ['Mediasi', '...', '...', '...'],
    ['Arbitrase', '...', '...', '...'],
    ['Adjudikasi', '...', '...', '...'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(lkpd.cell(i, j), t)
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Strategi penanganan konflik apa yang paling tepat untuk kasus di atas? Jelaskan alasan kalian dengan merujuk pada kelebihan strategi tersebut.',
          'Apa peran pihak ketiga (mediator atau arbiter) dalam kasus ini? Siapa yang paling tepat menjadi pihak ketiga dan mengapa?',
          'Apa yang terjadi bila konflik ini tidak diselesaikan secara damai? Jelaskan dampaknya bagi kedua kelompok dan bagi suasana sekolah.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Simulasi Mediasi (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Mendengarkan aktif', 'Mendengarkan kedua pihak tanpa memotong dan merangkum dengan tepat', 'Mendengarkan dengan cukup baik, kadang memotong', 'Sering memotong pembicaraan pihak lain', 'Tidak mendengarkan pihak yang berbicara'],
    ['Komunikasi empatik', 'Menyampaikan pendapat dengan bahasa yang santun dan memahami perasaan pihak lain', 'Menyampaikan pendapat dengan cukup santun', 'Kadang memakai bahasa yang menyinggung', 'Memakai bahasa yang menyerang pihak lain'],
    ['Peran sebagai mediator', 'Bersikap netral, memandu dialog, dan membantu merumuskan kesepakatan', 'Bersikap cukup netral dan membantu dialog', 'Cenderung memihak salah satu pihak', 'Memihak dan memperkeruh konflik'],
    ['Ketepatan strategi', 'Memilih strategi yang tepat dan menjelaskan alasannya dengan konsep yang benar', 'Memilih strategi yang tepat tetapi alasannya kurang kuat', 'Memilih strategi yang kurang tepat', 'Tidak dapat menentukan strategi penyelesaian'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan fisis.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Dua kelompok murid berselisih karena kesalahpahaman di media sosial. Seorang guru meminta perwakilan kedua kelompok duduk bersama, saling menyampaikan kepentingan, dan mencari kesepakatan tanpa melibatkan pihak ketiga. Strategi yang dipakai guru tersebut adalah ....',
     ['mediasi', 'negosiasi', 'arbitrase', 'adjudikasi']),
    ('Dalam sebuah sengketa lahan antar warga, kedua pihak tidak mencapai kesepakatan setelah bernegosiasi. Mereka lalu meminta seorang tokoh adat yang dipercaya kedua pihak untuk memutuskan penyelesaian yang mengikat. Tokoh adat tersebut berperan sebagai ....',
     ['mediator', 'arbiter', 'fasilitator', 'pengamat']),
    ('Sebuah konflik antarkelompok di sekolah berhasil didamaikan melalui mediasi, tetapi tiga bulan kemudian konflik yang sama terulang. Evaluasi yang paling tepat terhadap upaya perdamaian tersebut adalah ....',
     ['mediasi gagal total sehingga harus diganti adjudikasi',
      'kesepakatan mediasi perlu ditinjau ulang karena tidak menyentuh akar masalah dan tidak ada tindak lanjut',
      'konflik yang terulang membuktikan mediasi tidak pernah berguna',
      'pihak yang berkonflik harus dipisahkan secara permanen']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: di sebuah sekolah, dua kelompok ekstrakurikuler berselisih memperebutkan jadwal penggunaan aula. Perselisihan memanas di media sosial dan hampir berujung perkelahian. Analisislah kasus ini: strategi penanganan konflik apa yang paling tepat dan mengapa, siapa yang dapat menjadi pihak ketiga, serta langkah-langkah apa yang perlu dilakukan agar perdamaian bertahan lama?',
          'Studi kasus: sebuah desa mengalami konflik antara kelompok petani dan perusahaan tambang mengenai lahan. Mediasi oleh pemerintah daerah telah dilakukan, tetapi kelompok petani merasa kesepakatan tidak adil. Evaluasilah proses mediasi tersebut dari sudut pandang keadilan dan keberlanjutan, lalu susunlah rekomendasi langkah berikutnya agar konflik tidak berulang.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — negosiasi (kedua pihak berunding langsung tanpa pihak ketiga untuk mencapai kesepakatan).',
          'B — arbiter (pihak ketiga yang dipercaya kedua pihak dan keputusannya mengikat).',
          'B — kesepakatan mediasi perlu ditinjau ulang karena tidak menyentuh akar masalah dan tidak ada tindak lanjut.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji kemampuan membedakan strategi penanganan konflik berdasarkan ada tidaknya pihak ketiga. Soal 2 menguji pemahaman peran arbiter sebagai pihak ketiga yang keputusannya mengikat. Soal 3 menguji kemampuan mengevaluasi keberlanjutan perdamaian pascakonflik — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan definisi.')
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
