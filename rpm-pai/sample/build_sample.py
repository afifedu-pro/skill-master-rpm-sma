#!/usr/bin/env python3
"""Build contoh RPM PAI dan Budi Pekerti SMA Fase F (Skill Master RPM SMA v1.0).
Sub-materi: Berpikir Kritis dan Semangat Mencintai Iptek (PAI-01) — 4 TP, 4 pertemuan @ 2 JP (45 menit),
model Inquiry Learning. TP dibaca dari references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-PAI-Berpikir-Kritis-Iptek.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-PAI-Berpikir-Kritis-Iptek.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-PAI-Berpikir-Kritis-Iptek.docx')

SUB = 'Berpikir Kritis dan Semangat Mencintai Iptek'
MAT = 'PAI-01'
TOPIK = "Al-Qur'an Hadis"
CP = json.load(open(CACHE, encoding='utf-8'))[MAT]['cp_target']
TPS = json.load(open(CACHE, encoding='utf-8'))[MAT]['sub_materi'][SUB]
SEKOLAH = 'SMA Negeri 6 Kendari'
GURU = 'Herwin Hamid, S.Pd., M.Pd.'
NIP = '198204302006041007'
KOTA = 'Kendari'
KELAS = 'XI'
FASE = 'Fase F'
N_PERT = 4
JP = [2, 2, 2, 2]  # 2 JP @ 45 menit = 90 menit per pertemuan
MODEL = 'Inquiry Learning'
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Penalaran Kritis',
             'Komunikasi', 'Kemandirian'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Pendidikan Agama Islam dan Budi Pekerti'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku XI Bab 1 — Membiasakan Berpikir Kritis dan Semangat Mencintai Iptek')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari fenomena hoaks dan ujaran kebencian di media sosial, menelaah Q.S. Āli \'Imrān/3: 190–191 dan Q.S. ar-Raḥmān/55: 33 beserta hadis terkait, lalu menganalisis kandungan ayat dan mengomunikasikan kesimpulan. Guru memfasilitasi dengan pertanyaan pemantik, tadarus bersama, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Informatika untuk literasi digital dan verifikasi informasi; orang tua dilibatkan lewat tugas observasi pemakaian gawai di rumah; narasumber dari penyuluh agama atau pegiat literasi digital bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Kelas ditata berkelompok dengan sudut telaah (mushaf Al-Qur\'an, buku tafsir ringkas, dan gawai untuk verifikasi informasi); suasana aman untuk bertanya, berbeda pendapat, dan memperbaiki pemahaman.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Aplikasi Al-Qur\'an digital untuk tadarus dan tajwid, situs pemeriksa fakta untuk verifikasi berita, serta pengolahan hasil telaah dengan slide; hasil telaah dipresentasikan lewat poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid menerima berita yang belum jelas kebenarannya (Lampiran 1). Asesmen Formatif: LKPD telaah ayat dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus literasi digital di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa (menelaah ayat dengan tartil dan mengamalkan kandungannya), Penalaran Kritis (menganalisis kandungan ayat dan memverifikasi informasi), Komunikasi (menyampaikan hasil telaah secara santun), dan Kemandirian (menelaah dan menghafal ayat secara mandiri).')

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

G1 = ['"Anak-anak, perhatikan tangkapan layar berita ini. Judulnya heboh, tetapi apakah isinya benar?"',
      '"Coba kalian ingat: pernahkah kalian menerima berita yang ternyata hoaks? Bagaimana kalian mengetahuinya?"',
      '"Hari ini kita menyelidiki apa kata Al-Qur\'an tentang berpikir kritis dan menuntut ilmu. Siapa yang mau menebak ayatnya?"']
M1 = ['Murid mengamati contoh berita dan menyampaikan dugaan awal tentang kebenarannya.',
      'Murid berdiskusi tentang pengalaman menerima berita yang belum jelas kebenarannya.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 2 JP) — Orientasi dan Telaah Awal Q.S. Āli \'Imrān/3: 190–191', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan contoh berita hoaks dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang cara membedakan informasi benar dan hoaks menurut Al-Qur\'an.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: bagaimana Al-Qur\'an mengajarkan kita berpikir kritis?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat ditelaah."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk ditelaah lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (10, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan jawaban sementara tentang ciri berpikir kritis menurut Islam.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: apa saja ciri orang yang berpikir kritis menurut Al-Qur\'an?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang ciri berpikir kritis menurut Islam.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Mengumpulkan data: murid membaca Q.S. Āli \'Imrān/3: 190–191 dengan tartil dan benar.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Mari kita tadarus bersama Q.S. Āli \'Imrān ayat 190–191. Perhatikan tajwidnya."',
          '"Guru membimbing bacaan murid dan memperbaiki kesalahan tajwid."'],
         ['Murid membaca Q.S. Āli \'Imrān/3: 190–191 secara berkelompok dan individu.',
          'Murid mencatat kata-kata sulit dan menandai hukum tajwidnya.'],
         '(keimanan dan ketakwaan kepada Tuhan Yang Maha Esa, kemandirian)'),
        (25, 'Sintaks 4 (lanjutan) — Mengumpulkan data: murid menelaah terjemah dan tafsir Q.S. Āli \'Imrān/3: 190–191.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Apa pesan ayat ini tentang orang yang berpikir? Coba temukan kata kuncinya."',
          '"Guru berkeliling, mengamati cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid menelaah terjemah dan tafsir ayat serta mencatat kandungan ayatnya.',
          'Murid mendiskusikan hubungan ayat dengan sikap berpikir kritis.'],
         '(penalaran kritis, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan kandungan awal Q.S. Āli \'Imrān/3: 190–191; asesmen formatif (exit ticket) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: satu pertanyaan singkat tentang kandungan ayat."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Telaah Q.S. ar-Raḥmān/55: 33 dan Hadis tentang Iptek', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat tayangan penemuan teknologi luar angkasa.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat ayat tentang berpikir? Perhatikan tayangan teleskop ini — bagaimana manusia bisa menembus langit?"',
          '"Guru mengaitkan tayangan dengan Q.S. ar-Raḥmān/55: 33."'],
         ['Murid mengamati tayangan dan menjelaskan keterkaitannya dengan ayat yang dipelajari.',
          'Murid menyampaikan contoh teknologi yang bermanfaat bagi kehidupan.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 4 (lanjutan) — Mengumpulkan data: murid membaca dan menelaah Q.S. ar-Raḥmān/55: 33.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bacalah Q.S. ar-Raḥmān ayat 33 dengan tartil, lalu temukan terjemah dan tafsirnya."',
          '"Guru membimbing murid memahami makna menembus penjuru langit dan bumi."'],
         ['Murid membaca Q.S. ar-Raḥmān/55: 33 dan menelaah terjemah serta tafsirnya.',
          'Murid mencatat kandungan ayat tentang semangat menuntut ilmu dan teknologi.'],
         '(keimanan dan ketakwaan kepada Tuhan Yang Maha Esa, penalaran kritis)'),
        (25, 'Sintaks 5 — Menguji hipotesis: murid menganalisis hadis tentang menuntut ilmu dan semangat mencintai iptek.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Hadis apa yang memerintahkan kita menuntut ilmu? Bagaimana kaitannya dengan teknologi?"',
          '"Guru membimbing murid menelaah hadis dan mengaitkannya dengan hipotesis pertemuan 1."'],
         ['Murid menelaah hadis tentang menuntut ilmu dan mencatat kandungannya.',
          'Murid membandingkan hipotesis kelompoknya dengan kandungan ayat dan hadis.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 5 (lanjutan) — Menguji hipotesis: murid menganalisis contoh penerapan iptek dalam kehidupan.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Sebutkan teknologi di sekitar kalian yang lahir dari semangat menuntut ilmu!"',
          '"Guru meminta tiap kelompok menyajikan satu contoh penerapan iptek yang maslahat."'],
         ['Murid menganalisis contoh penerapan iptek dan menilai manfaatnya.',
          'Murid berdiskusi tentang iptek yang bermanfaat dan yang merugikan.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan kandungan Q.S. ar-Raḥmān/55: 33 dan hadis tentang iptek; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hubungan berpikir kritis dengan semangat menuntut ilmu menurut ayat dan hadis tadi?"',
          '"Guru memberikan kuis singkat: menuliskan kandungan kedua ayat yang dipelajari."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Refleksi: Berpikir Kritis dan Iptek dalam Kehidupan', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan kasus berita hoaks tentang kesehatan dan mengaitkannya dengan ayat yang dipelajari.',
         'MEMAHAMI — BERKESADARAN',
         ['"Berita ini viral kemarin, tetapi ternyata hoaks. Di mana letak kesalahan berpikir penyebarnya?"',
          '"Guru menyampaikan tujuan: merefleksikan berpikir kritis dan iptek dalam kehidupan."'],
         ['Murid mengamati kasus dan menyampaikan dugaan tentang kesalahan berpikirnya.',
          'Murid mengaitkan kasus dengan kandungan ayat yang dipelajari.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 5 (lanjutan) — Menguji hipotesis: murid menganalisis kasus hoaks dengan kandungan ayat dan hadis.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Ujilah berita ini dengan tiga pertanyaan kritis: siapa sumbernya, apa buktinya, dan apa dalilnya?"',
          '"Guru membimbing murid menerapkan kandungan ayat pada kasus nyata."'],
         ['Murid menganalisis kasus hoaks dengan pertanyaan kritis dan kandungan ayat.',
          'Murid memeriksa hasil analisisnya bersama kelompok.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 6 — Merumuskan kesimpulan: murid merumuskan pentingnya berpikir kritis dan iptek bagi kehidupan beragama.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Tuliskan kesimpulan kalian: mengapa seorang muslim wajib berpikir kritis dan mencintai ilmu?"',
          '"Guru memeriksa rumusan tiap kelompok dan meluruskan pemahaman yang keliru."'],
         ['Murid menuliskan kesimpulan tentang berpikir kritis dan iptek.',
          'Murid mempresentasikan kesimpulan kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 6 (lanjutan) — Merumuskan kesimpulan: murid menyusun gagasan aksi literasi digital di sekolah.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Aksi nyata apa yang bisa kalian lakukan agar teman-teman tidak mudah percaya hoaks?"',
          '"Guru memandu kelas menyusun gagasan aksi literasi digital."'],
         ['Murid menyusun gagasan aksi literasi digital untuk lingkungan sekolah.',
          'Murid membandingkan gagasan antar kelompok dan memilih yang paling mungkin dijalankan.'],
         '(kreativitas, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan pentingnya berpikir kritis dan iptek; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari cara kalian menerima berita setelah mempelajari ayat ini?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Evaluasi: Presentasi Gagasan dan Asesmen Sumatif', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 3 dan menyampaikan agenda presentasi gagasan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Hari ini tiap kelompok mempresentasikan gagasan aksi literasi digitalnya. Kelompok lain siap menanggapi?"',
          '"Guru menyampaikan kriteria presentasi yang baik."'],
         ['Murid menyiapkan bahan presentasi gagasan kelompoknya.',
          'Murid mengingat kembali kandungan ayat yang menjadi dasar gagasannya.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 6 (lanjutan) — Merumuskan kesimpulan: kelompok mempresentasikan gagasan aksi literasi digital.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan gagasan kalian: apa aksinya, siapa sasarannya, dan apa dalilnya?"',
          '"Guru memandu kelas menilai gagasan tiap kelompok."'],
         ['Murid mempresentasikan gagasan aksi literasi digital kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
        (20, 'Sintaks 6 (lanjutan) — Diskusi evaluasi: kelas mengevaluasi gagasan terbaik berdasarkan kandungan ayat dan hadis.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Gagasan mana yang paling sesuai dengan kandungan ayat yang kita pelajari? Mengapa?"',
          '"Guru menegaskan kriteria evaluasi: ketepatan dalil, kelayakan, dan dampak."'],
         ['Murid mengevaluasi gagasan kelompok lain dengan kriteria yang disepakati.',
          'Murid menyepakati gagasan terbaik untuk dijalankan di sekolah.'],
         '(penalaran kritis, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (35, 'Penutup: asesmen sumatif 25 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 25 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian sebagai muslim yang berpikir kritis?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen berpikir kritis dan mencintai ilmu di jurnal refleksi.'],
         '(kemandirian, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid menerima berita yang belum jelas kebenarannya.',
             'Asesmen Formatif: LKPD telaah ayat dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus literasi digital.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Pernahkah kalian menerima berita di media sosial yang ternyata tidak benar? Bagaimana kalian mengetahuinya dan apa yang kalian lakukan setelah itu?',
          'Menurut kalian, mengapa Allah Swt. memerintahkan manusia untuk berpikir dan menuntut ilmu? Sebutkan satu contoh manfaat berpikir kritis dalam kehidupan sehari-hari.',
          'Teknologi apa yang paling sering kalian gunakan setiap hari? Menurut kalian, apakah teknologi itu lebih banyak membantu atau justru merugikan, dan mengapa?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menelaah Q.S. Āli \'Imrān/3: 190–191 tentang Berpikir Kritis', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: XI  Tanggal: __________')
doc.add_paragraph('Tujuan: Menelaah kandungan Q.S. Āli \'Imrān/3: 190–191 tentang pentingnya berpikir kritis melalui tadarus, terjemah, dan tafsir.')
doc.add_paragraph('Alat dan bahan: mushaf Al-Qur\'an, buku tafsir ringkas, dan gawai untuk verifikasi informasi.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Bacalah Q.S. Āli \'Imrān/3: 190–191 dengan tartil dan benar, lalu tandai hukum tajwid yang kalian temukan.',
          'Tuliskan terjemah ayat per kata, lalu susun terjemah utuh ayat tersebut dengan bahasa kalian sendiri.',
          'Carilah tafsir ayat tersebut dari buku tafsir ringkas dan catat kandungan ayatnya.',
          'Diskusikan hubungan kandungan ayat dengan sikap berpikir kritis dan catat hasilnya pada tabel pengamatan.',
          'Susun kesimpulan kelompok dan siapkan bahan presentasi singkat.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=4, cols=3)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Aspek Telaah', 'Hasil Telaah Kelompok'])
for i, row in enumerate([
    ['1', 'Bacaan dan tajwid', '...'],
    ['2', 'Terjemah ayat', '...'],
    ['3', 'Kandungan ayat', '...'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(lkpd.cell(i, j), t)
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan tafsir yang kalian baca, siapa yang dimaksud dengan ulul albab pada Q.S. Āli \'Imrān/3: 190–191 dan apa ciri-cirinya?',
          'Bagaimana kandungan ayat tersebut mendorong seorang muslim untuk berpikir kritis ketika menerima informasi dari media sosial?',
          'Tuliskan satu contoh penerapan berpikir kritis dalam kehidupan kalian berdasarkan kandungan ayat tersebut, dan jelaskan langkah-langkahnya.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan telaah dalil', 'Telaah ayat dan hadis benar, lengkap, dan disertai alasan', 'Telaah ayat dan hadis benar tetapi kurang lengkap', 'Telaah ayat dan hadis sebagian benar', 'Tidak dapat menelaah dalil'],
    ['Ketepatan analisis kasus', 'Analisis kasus benar, lengkap, dan disertai dalil', 'Analisis kasus benar tetapi kurang lengkap', 'Analisis kasus sebagian benar', 'Tidak dapat menganalisis kasus'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai dalil.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Seorang murid menerima pesan berantai yang mengklaim sebuah minuman dapat menyembuhkan segala penyakit. Berdasarkan Q.S. Āli \'Imrān/3: 190–191, sikap yang paling tepat adalah ....',
     ['Langsung meneruskan pesan itu agar banyak orang sembuh',
      'Memverifikasi kebenaran pesan itu dari sumber yang dapat dipercaya sebelum mempercayai atau menyebarkannya',
      'Mengabaikan pesan itu tanpa mencari tahu kebenarannya',
      'Memercayai pesan itu karena pengirimnya adalah orang yang dikenal']),
    ('Q.S. ar-Raḥmān/55: 33 menegaskan bahwa manusia tidak dapat menembus penjuru langit dan bumi kecuali dengan kekuatan (sulṭān). Kandungan ayat ini yang paling tepat adalah ....',
     ['Manusia dilarang mempelajari ilmu pengetahuan dan teknologi',
      'Ilmu pengetahuan dan teknologi adalah karunia Allah yang harus dipelajari dengan sungguh-sungguh',
      'Hanya para nabi yang boleh mempelajari ilmu pengetahuan',
      'Teknologi tidak ada kaitannya dengan ajaran agama Islam']),
    ('Di media sosial beredar video yang menuduh sebuah kelompok masyarakat melakukan perbuatan buruk tanpa bukti yang jelas. Tindakan yang paling sesuai dengan ajaran berpikir kritis dalam Islam adalah ....',
     ['Ikut menyebarkan video itu agar kebenaran cepat terungkap',
      'Menahan diri, memeriksa kebenaran video itu, dan tidak menyebarkannya sebelum ada bukti yang jelas',
      'Membalas video itu dengan video tuduhan balasan',
      'Menghapus aplikasi media sosial agar tidak melihat video itu']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: di sekolah kalian beredar kabar bahwa salah satu guru akan diganti karena dituduh melakukan pelanggaran, padahal kabar itu hanya bersumber dari satu tangkapan layar tanpa bukti. Analisislah peristiwa ini dengan kandungan Q.S. Āli \'Imrān/3: 190–191 dan hadis tentang menuntut ilmu: sikap berpikir kritis apa saja yang dilanggar penyebar kabar itu, apa dampaknya bagi guru dan sekolah, dan langkah apa yang harus dilakukan murid yang bijak? Jelaskan dengan dalil dan alasan yang jelas.',
          'Studi kasus: sebuah desa menolak pembangunan menara telekomunikasi karena beredar kabar bahwa radiasinya membahayakan, padahal hasil kajian ilmiah menyatakan radiasinya berada di bawah ambang aman. Evaluasilah sikap warga desa itu dari sudut pandang Q.S. ar-Raḥmān/55: 33 tentang semangat mencintai ilmu pengetahuan dan teknologi, lalu susunlah rekomendasi langkah yang dapat dilakukan tokoh agama setempat agar warga mengambil keputusan berdasarkan ilmu, bukan ketakutan.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — Memverifikasi kebenaran pesan itu dari sumber yang dapat dipercaya sebelum mempercayai atau menyebarkannya (berpikir kritis: memeriksa kebenaran sebelum bertindak).',
          'B — Ilmu pengetahuan dan teknologi adalah karunia Allah yang harus dipelajari dengan sungguh-sungguh (sulṭān dimaknai sebagai ilmu dan kekuatan yang diberikan Allah).',
          'B — Menahan diri, memeriksa kebenaran video itu, dan tidak menyebarkannya sebelum ada bukti yang jelas (tabayyun: memeriksa berita sebelum menyebarkannya).']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji penerapan berpikir kritis pada informasi kesehatan. Soal 2 menguji pemahaman kandungan Q.S. ar-Raḥmān/55: 33 tentang iptek. Soal 3 menguji sikap tabayyun terhadap tuduhan tanpa bukti — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan ayat.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep atau dalil yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan kandungan ayat, hadis, dan kasus secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi sikap, dan merumuskan rekomendasi yang dapat diterapkan.')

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
