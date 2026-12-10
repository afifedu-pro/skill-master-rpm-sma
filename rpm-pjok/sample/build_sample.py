#!/usr/bin/env python3
"""Build contoh RPM PJOK SMA Fase E (Skill Master RPM SMA v1.0).
Sub-materi: Penerapan keterampilan gerak spesifik dalam berbagai situasi
menantang (PJOK-01) — 4 TP, 4 pertemuan @ 2 JP (45 menit), model Inquiry
Learning, konteks cabang olahraga bola voli. TP dibaca dari
references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-PJOK-Penerapan-Keterampilan-Gerak-Spesifik.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-PJOK-Penerapan-Keterampilan-Gerak-Spesifik.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-PJOK-Penerapan-Keterampilan-Gerak-Spesifik.docx')

SUB = 'Penerapan keterampilan gerak spesifik dalam berbagai situasi menantang'
MAT = 'PJOK-01'
TOPIK = 'Keterampilan Gerak'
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
DIM_PILIH = {'Penalaran Kritis', 'Kolaborasi', 'Kesehatan', 'Kemandirian'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'PJOK'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku X Bab 1 — Menyempurnakan Keterampilan Gerak')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari situasi permainan bola voli, merancang dan melakukan penyelidikan teknik passing dan servis, lalu menganalisis data kinerja gerak dan mengomunikasikan kesimpulan. Guru memfasilitasi dengan pertanyaan pemantik, demonstrasi teknik, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan pelatih ekstrakurikuler bola voli sekolah untuk penguatan teknik dasar; orang tua dilibatkan lewat tugas observasi aktivitas fisik murid di lingkungan rumah; narasumber dari klub bola voli setempat bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Lapangan bola voli sekolah sebagai arena praktik; kelas ditata berkelompok dengan sudut alat (bola voli, net, cone, dan matras); suasana aman untuk mencoba, salah, dan memperbaiki; cek kondisi lapangan dan alas kaki sebelum praktik.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Perekaman video gerakan passing dan servis untuk analisis frame demi frame, pengolahan data kinerja dengan spreadsheet, serta presentasi hasil penyelidikan lewat slide dan poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid bermain bola voli (Lampiran 1). Asesmen Formatif: LKPD observasi keterampilan gerak passing dan servis serta rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus strategi permainan bola voli di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis kesesuaian teknik passing dan servis dengan situasi permainan), Kolaborasi (latihan berpasangan dan permainan beregu), Kesehatan (menjaga kebugaran dan keselamatan saat berlatih), dan Kemandirian (merancang dan melaksanakan latihan perbaikan teknik secara mandiri).')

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

G1 = ['"Anak-anak, perhatikan video rally bola voli ini. Mengapa ada passing yang sampai tepat ke pengumpan, ada yang melenceng jauh?"',
      '"Coba kalian amati: apa bedanya posisi lengan dan sikap tubuh pada passing yang berhasil dan yang gagal?"',
      '"Hari ini kita menyelidiki teknik passing bawah bola voli. Siapa yang mau menebak apa kunci passing yang akurat?"']
M1 = ['Murid mengamati video dan menyampaikan dugaan awal tentang kunci passing yang akurat.',
      'Murid berdiskusi tentang pengalaman bermain bola voli dan kesulitan yang pernah dialami.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 2 JP) — Mengamati dan Merumuskan Masalah Passing Bawah', [
    ('Kegiatan Pendahuluan', [
        (15, 'Sintaks 1 — Orientasi: guru menampilkan video rally bola voli, menyampaikan tujuan pembelajaran, dan memimpin pemanasan.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang teknik passing bawah yang akurat.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: bagaimana posisi lengan memengaruhi arah bola pada passing bawah?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki lewat praktik."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan jawaban sementara tentang teknik passing bawah.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: bila kedua lengan dirapatkan lurus, bola akan mengarah ke mana?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang posisi lengan dan arah bola pada passing bawah.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Merancang penyelidikan: murid merancang latihan passing bawah berpasangan dengan variasi jarak.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bagaimana cara kalian menguji hipotesis itu? Jarak berapa yang kalian coba?"',
          '"Guru memeriksa rancangan tiap kelompok dan memastikan lapangan aman."'],
         ['Murid menyusun langkah latihan passing berpasangan dan membagi peran (pengumpan, pengamat, pencatat).',
          'Murid menyiapkan alat: bola voli, cone penanda jarak, dan lembar observasi.'],
         '(kolaborasi, kemandirian)'),
        (15, 'Sintaks 4 (lanjutan) — Melakukan penyelidikan: murid mencoba passing bawah berpasangan pada jarak dekat.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Lakukan passing sepuluh kali, catat berapa yang sampai tepat ke sasaran."',
          '"Guru berkeliling, mengamati posisi lengan murid, dan memberi umpan balik."'],
         ['Murid melakukan passing bawah berpasangan dan mencatat hasil pada LKPD.',
          'Murid mengulang latihan dengan memperbaiki posisi lengan sesuai umpan balik.'],
         '(kolaborasi, kemandirian, kesehatan)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: pendinginan dan murid menyimpulkan ciri passing bawah yang baik; asesmen formatif (exit ticket) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari tentang passing bawah hari ini?"',
          '"Guru memberikan exit ticket: sebutkan dua ciri posisi lengan yang benar saat passing bawah."'],
         ['Murid melakukan pendinginan, menyampaikan kesimpulan, dan mengerjakan exit ticket.',
          'Murid menuliskan satu hal yang masih sulit di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Menganalisis Passing Bawah dan Passing Atas', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat demonstrasi passing bawah dan memimpin pemanasan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat ciri passing bawah yang baik? Perhatikan demonstrasi ini."',
          '"Guru mengaitkan demonstrasi dengan hipotesis yang diuji pertemuan lalu."'],
         ['Murid mengamati demonstrasi dan menjelaskan ciri passing bawah yang baik.',
          'Murid melakukan pemanasan: lari ringan dan peregangan dinamis.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 4 (lanjutan) — Melanjutkan penyelidikan: murid menyelesaikan analisis data passing bawah dan merumuskan kesimpulan teknik yang benar.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lengkapi tabel pengamatan kalian, lalu tuliskan kesimpulan tentang posisi lengan dan arah bola."',
          '"Guru memeriksa kesimpulan tiap kelompok dan meluruskan miskonsepsi."'],
         ['Murid menyelesaikan tabel pengamatan dan menuliskan kesimpulan teknik passing bawah.',
          'Murid mempresentasikan hasil analisis kelompoknya.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 5 — Menganalisis data: murid membandingkan passing bawah dan passing atas dari video dan praktik langsung.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Kapan passing atas lebih tepat dipakai daripada passing bawah? Perhatikan posisi bola dan jari tangan."',
          '"Guru menampilkan video passing atas dan meminta murid mengidentifikasi perbedaan tekniknya."'],
         ['Murid mengidentifikasi perbedaan sikap tubuh, posisi tangan, dan arah bola pada kedua jenis passing.',
          'Murid mencoba passing atas berpasangan pada jarak dekat.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang cara memilih passing yang tepat dalam permainan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Bagaimana kalian memutuskan memakai passing bawah atau passing atas saat bola datang?"',
          '"Guru memperkenalkan situasi permainan sederhana sebagai bahan keputusan."'],
         ['Murid merumuskan pertanyaan tentang pemilihan jenis passing.',
          'Murid berdiskusi tentang situasi yang menuntut passing bawah dan passing atas.'],
         '(penalaran kritis, kemandirian)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mendemonstrasikan passing bawah dan passing atas.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mendemonstrasikan kedua passing itu? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan kriteria passing yang baik pada kedua teknik."'],
         ['Murid mendemonstrasikan passing bawah dan passing atas di depan kelas.',
          'Murid lain memberikan tanggapan dan saran perbaikan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: pendinginan dan murid menyimpulkan kapan memakai passing bawah dan passing atas; asesmen formatif (kuis singkat) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan satu situasi yang menuntut passing bawah dan satu yang menuntut passing atas."',
          '"Guru memberikan kuis singkat: memilih jenis passing untuk tiga situasi permainan."'],
         ['Murid melakukan pendinginan, menyimpulkan pembelajaran, dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Servis dan Modifikasi Permainan', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan video servis bawah dan mengaitkannya dengan awal serangan; pemanasan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Mengapa servis yang baik bisa menjadi senjata? Perhatikan arah dan kecepatan bola servis ini."',
          '"Guru menyampaikan tujuan: menerapkan teknik servis dalam permainan yang dimodifikasi."'],
         ['Murid mengamati video dan menyampaikan dugaan tentang ciri servis yang efektif.',
          'Murid melakukan pemanasan: lari ringan, peregangan, dan lempar tangkap bola.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 4 — Mengumpulkan data: murid berlatih servis bawah ke sasaran cone dengan variasi jarak.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Arahkan servis kalian ke cone itu. Catat berapa dari sepuluh servis yang mengenai sasaran."',
          '"Guru membimbing murid memperbaiki ayunan lengan dan posisi kaki saat servis."'],
         ['Murid berlatih servis bawah ke sasaran dan mencatat hasilnya pada LKPD.',
          'Murid memeriksa hasil catatannya bersama kelompok.'],
         '(penalaran kritis, kolaborasi)'),
        (25, 'Sintaks 4 (lanjutan) — Permainan yang dimodifikasi: murid bermain bola voli 3 lawan 3 dengan aturan servis bergiliran dan passing pertama wajib diterima pemain belakang.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Aturan hari ini: servis bergiliran, dan bola pertama harus diterima pemain belakang. Mengapa aturan itu membantu?"',
          '"Guru memastikan tiap kelompok menerapkan aturan modifikasi dan bermain dengan sportif."'],
         ['Murid bermain 3 lawan 3 dengan aturan modifikasi dan menerapkan passing serta servis yang dilatih.',
          'Murid mencatat situasi permainan yang menuntut keputusan passing yang cepat.'],
         '(kolaborasi, kemandirian, kesehatan)'),
        (25, 'Sintaks 5 — Menganalisis data: murid menganalisis efektivitas strategi penempatan servis dari hasil permainan.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Servis ke arah mana yang paling sulit diterima lawan? Apa buktinya dari catatan kalian?"',
          '"Guru membimbing murid menghubungkan penempatan servis dengan kelemahan posisi lawan."'],
         ['Murid menganalisis data servis dan menentukan strategi penempatan servis yang efektif.',
          'Murid menyusun rekomendasi strategi servis untuk pertandingan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: pendinginan dan murid menyimpulkan strategi servis yang efektif; asesmen formatif (refleksi tertulis) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang servis setelah permainan tadi?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid melakukan pendinginan, menyampaikan kesimpulan, dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Evaluasi: Permainan Utuh dan Asesmen Sumatif', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan situasi pertandingan dan mengaitkannya dengan strategi passing dan servis; pemanasan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Hari ini kita bermain utuh. Strategi apa yang akan kalian pakai sejak servis pertama?"',
          '"Guru menyampaikan tujuan: mengevaluasi penerapan keterampilan gerak dalam permainan utuh."'],
         ['Murid mengamati situasi pertandingan dan menyampaikan rencana strategi timnya.',
          'Murid melakukan pemanasan dan memeriksa kondisi lapangan serta alas kaki.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 5 — Menganalisis data: murid bermain bola voli 6 lawan 6 (lapangan kecil) dan mencatat penerapan passing serta servis.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Mainkan strategi yang sudah kalian rancang. Pengamat mencatat passing yang berhasil dan servis yang mengenai sasaran."',
          '"Guru berkeliling, mengamati penerapan teknik, dan memberi umpan balik."'],
         ['Murid bermain utuh 6 lawan 6 dan menerapkan passing bawah, passing atas, dan servis.',
          'Murid pengamat mencatat data kinerja gerak tim pada lembar observasi.'],
         '(penalaran kritis, kemandirian)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan evaluasi strategi permainan dan rencana perbaikannya.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan evaluasi kalian: strategi apa yang berhasil dan apa yang perlu diperbaiki?"',
          '"Guru memandu kelas menilai presentasi tiap kelompok."'],
         ['Murid mempresentasikan evaluasi strategi permainan kelompoknya.',
          'Murid lain memberikan masukan dan menilai presentasi teman.'],
         '(komunikasi, kolaborasi, kewargaan)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu pendinginan, refleksi, dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian untuk terus berlatih bola voli?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid melakukan pendinginan dan menuliskan komitmen latihan di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid bermain bola voli.',
             'Asesmen Formatif: LKPD observasi keterampilan gerak passing dan servis serta rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus strategi permainan bola voli.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Pernahkah kalian bermain bola voli? Teknik apa yang paling sulit kalian kuasai, dan mengapa?',
          'Ketika menerima servis yang keras, apa yang kalian lakukan agar bola tidak terpental jauh? Jelaskan posisi tubuh dan lengan kalian.',
          'Dalam satu tim bola voli, mengapa kerja sama antar pemain lebih menentukan kemenangan daripada kemampuan satu pemain saja?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Mengobservasi Keterampilan Gerak Passing Bawah Bola Voli', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: X  Tanggal: __________')
doc.add_paragraph('Tujuan: Mengobservasi dan menilai keterampilan gerak passing bawah bola voli melalui praktik berpasangan dan pencatatan data kinerja gerak.')
doc.add_paragraph('Alat dan bahan: bola voli, cone penanda jarak, net, dan lembar observasi.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Pasangkan murid berhadapan pada jarak 3 meter, lalu lakukan passing bawah sepuluh kali secara bergantian.',
          'Pengamat mencatat jumlah passing yang sampai tepat ke sasaran dan posisi lengan pengumpan pada tiap percobaan.',
          'Ulangi latihan pada jarak 5 meter dan bandingkan hasilnya dengan jarak 3 meter.',
          'Catat hasil pada tabel pengamatan, lalu diskusikan faktor yang memengaruhi ketepatan passing.',
          'Tuliskan kesimpulan tentang teknik passing bawah yang baik dan rencana perbaikan diri.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Jarak (m)', 'Passing tepat sasaran (dari 10)', 'Catatan posisi lengan'])
for i in range(1, 5):
    _cell_text(lkpd.cell(i, 0), str(i))
    _cell_text(lkpd.cell(i, 1), '...')
    _cell_text(lkpd.cell(i, 2), '...')
    _cell_text(lkpd.cell(i, 3), '...')
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan tabel pengamatan, bagaimana pengaruh jarak terhadap ketepatan passing bawah? Jelaskan dengan data kalian.',
          'Posisi lengan seperti apa yang menghasilkan passing paling akurat menurut pengamatan kelompok kalian?',
          'Tuliskan dua hal yang perlu kalian perbaiki pada teknik passing bawah kalian, dan latihan apa yang akan kalian lakukan untuk memperbaikinya.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan teknik gerak', 'Teknik passing dan servis dilakukan dengan benar dan konsisten', 'Teknik dilakukan dengan benar, kadang perlu diingatkan', 'Teknik sering salah dan tidak konsisten', 'Teknik dilakukan dengan cara yang membahayakan diri atau teman'],
    ['Sportivitas', 'Bermain adil, menghargai lawan, dan menerima hasil dengan sportif', 'Bermain adil, kadang perlu diingatkan', 'Sering melanggar aturan permainan', 'Tidak sportif dan tidak menghargai lawan'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Dalam permainan bola voli, seorang pemain menerima bola servis yang datang rendah dan cepat. Teknik passing yang paling tepat dan alasannya adalah ....',
     ['Passing atas, karena jari-jari tangan lebih kuat menahan bola cepat',
      'Passing bawah, karena kedua lengan yang dirapatkan memberi bidang pantul yang stabil untuk bola rendah',
      'Smash, karena bola cepat harus segera dikembalikan dengan keras',
      'Blok, karena bola servis harus dihadang di dekat net']),
    ('Sebuah tim selalu kehilangan poin saat menerima servis ke arah sudut lapangan yang kosong. Strategi yang paling tepat untuk mengatasi hal ini adalah ....',
     ['Meminta semua pemain berdiri di tengah lapangan',
      'Menempatkan pemain bertahan untuk melindungi area kosong dan melatih passing dari berbagai arah datangnya bola',
      'Melarang lawan melakukan servis ke sudut lapangan',
      'Mengganti semua pemain bertahan dengan pemain penyerang']),
    ('Seorang murid berlatih passing bawah selama dua minggu. Data catatannya menunjukkan ketepatan passing naik dari 4 dari 10 menjadi 8 dari 10 setelah ia memperbaiki posisi lengan. Kesimpulan yang paling tepat dari data ini adalah ....',
     ['Jarak latihan tidak memengaruhi ketepatan passing sama sekali',
      'Perbaikan posisi lengan berkontribusi pada peningkatan ketepatan passing, tetapi perlu data lanjutan untuk memastikan hubungan sebab-akibatnya',
      'Passing bawah tidak dapat ditingkatkan dengan latihan',
      'Ketepatan passing hanya ditentukan oleh kekuatan otot lengan']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: dalam pertandingan antarkelas, tim kalian tertinggal 10–18 dan sering kehilangan poin karena passing pertama yang tidak akurat, sehingga pengumpan kesulitan mengatur serangan. Analisislah situasi ini: faktor teknik dan strategi apa saja yang menyebabkan passing pertama tidak akurat, dan rancangan perbaikan apa yang dapat kalian terapkan pada pertandingan berikutnya?',
          'Studi kasus: sebuah sekolah ingin mengadakan liga bola voli antarkelas yang diikuti semua murid, termasuk murid yang belum pernah bermain bola voli. Evaluasilah rancangan liga ini dari sudut pandang fair play dan partisipasi yang setara, lalu susunlah rekomendasi aturan modifikasi agar semua murid dapat bermain dengan nyaman dan percaya diri.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — Passing bawah, karena kedua lengan yang dirapatkan memberi bidang pantul yang stabil untuk bola rendah.',
          'B — Menempatkan pemain bertahan untuk melindungi area kosong dan melatih passing dari berbagai arah datangnya bola.',
          'B — Perbaikan posisi lengan berkontribusi pada peningkatan ketepatan passing, tetapi perlu data lanjutan untuk memastikan hubungan sebab-akibatnya.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji penerapan langsung teknik passing pada situasi permainan. Soal 2 menguji strategi bertahan dan perlindungan area. Soal 3 menguji penalaran berbasis data: murid yang menjawab benar menunjukkan pemahaman bahwa korelasi dari satu data latihan belum cukup untuk klaim sebab-akibat yang mutlak — sikap ilmiah yang penting dalam evaluasi kinerja gerak.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan teknik, strategi, dan kerja tim secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi solusi, dan merumuskan rekomendasi yang dapat diterapkan.')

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
