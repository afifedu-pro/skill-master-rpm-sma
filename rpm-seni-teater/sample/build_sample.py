#!/usr/bin/env python3
"""Build contoh RPM Seni Teater SMA Fase E (Skill Master RPM SMA v1.0).
Sub-materi: Teknik keaktoran: olah tubuh, mimik wajah, dan vokal (TEA-01) — 4 TP,
4 pertemuan @ 2 JP (45 menit), model Inquiry Learning, konteks latihan dasar
seni peran berdasarkan unsur luar, unsur dalam, dan kecerdasan aktor.
TP dibaca dari references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Seni-Teater-X-Teknik-Keaktoran.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Seni-Teater-X-Teknik-Keaktoran.docx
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
OUT = os.path.join(BASE, 'RPM-Seni-Teater-X-Teknik-Keaktoran.docx')

SUB = 'Teknik keaktoran: olah tubuh, mimik wajah, dan vokal'
MAT = 'TEA-01'
TOPIK = 'Studi Keaktoran'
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
DIM_PILIH = {'Penalaran Kritis', 'Komunikasi', 'Kemandirian'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Seni Teater'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku X Bab III — Studi Keaktoran')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari pengamatan permainan peran, merancang dan melakukan penyelidikan olah tubuh, mimik wajah, dan vokal, lalu menganalisis data pengamatan dan mengomunikasikan kesimpulan teknik keaktoran. Guru memfasilitasi dengan pertanyaan pemantik, demonstrasi teknik, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan sanggar teater setempat untuk penguatan teknik dasar akting; orang tua dilibatkan lewat tugas observasi permainan peran murid di lingkungan rumah; narasumber seniman teater setempat bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Ruang kelas yang ditata sebagai arena latihan (area pentas dan area penonton); sudut alat berisi cermin, naskah, dan alat peraga sederhana; suasana aman untuk mencoba, salah, dan memperbaiki; cek kondisi lantai dan ruang gerak sebelum latihan olah tubuh.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Perekaman video latihan olah tubuh, mimik wajah, dan vokal untuk analisis frame demi frame, pengolahan data pengamatan dengan spreadsheet, serta presentasi hasil penyelidikan lewat slide dan poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid bermain peran (Lampiran 1). Asesmen Formatif: LKPD observasi teknik keaktoran serta rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus teknik keaktoran di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (menganalisis kesesuaian teknik keaktoran dengan karakter tokoh), Komunikasi (menyampaikan interpretasi dialog dan hasil pengamatan secara runtut), dan Kemandirian (merancang dan melaksanakan latihan olah tubuh, mimik, dan vokal secara mandiri).')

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

G1 = ['"Anak-anak, perhatikan adegan pendek ini. Mengapa aktor yang satu terasa meyakinkan sebagai tokoh yang marah, sedangkan yang lain tidak?"',
      '"Coba kalian amati: apa bedanya gerak tubuh, mimik wajah, dan suara pada kedua penampilan itu?"',
      '"Hari ini kita menyelidiki teknik keaktoran. Siapa yang mau menebak apa kunci pemeranan yang meyakinkan?"']
M1 = ['Murid mengamati adegan dan menyampaikan dugaan awal tentang kunci pemeranan yang meyakinkan.',
      'Murid berdiskusi tentang pengalaman bermain peran dan kesulitan yang pernah dialami.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 2 JP) — Mengamati dan Merumuskan Masalah Teknik Keaktoran', [
    ('Kegiatan Pendahuluan', [
        (15, 'Sintaks 1 — Orientasi: guru menampilkan video adegan pendek, menyampaikan tujuan pembelajaran, dan memimpin pemanasan (konsentrasi, olah pernapasan, dan permainan).',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang teknik keaktoran yang meyakinkan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: bagaimana gerak tubuh dan mimik wajah memengaruhi keyakinan penonton pada tokoh yang diperankan?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki lewat latihan pemeranan."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan jawaban sementara tentang unsur keaktoran.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: bila aktor menguasai olah tubuh dan olah vokal, apakah penampilannya otomatis meyakinkan?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang unsur luar, unsur dalam, dan kecerdasan aktor.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Merancang penyelidikan: murid merancang latihan olah tubuh dan olah mimik wajah berpasangan.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bagaimana cara kalian menguji hipotesis itu? Latihan apa yang kalian coba lebih dulu?"',
          '"Guru memeriksa rancangan tiap kelompok dan memastikan ruang gerak aman."'],
         ['Murid menyusun langkah latihan olah tubuh dan olah mimik wajah serta membagi peran (pelakon, pengamat, pencatat).',
          'Murid menyiapkan alat: cermin, naskah pendek, dan lembar observasi.'],
         '(kolaborasi, kemandirian)'),
        (15, 'Sintaks 4 (lanjutan) — Melakukan penyelidikan: murid mencoba olah tubuh dan olah mimik wajah berpasangan.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Lakukan latihan olah tubuh ini, lalu catat perubahan gerak yang kalian amati pada pasangan kalian."',
          '"Guru berkeliling, mengamati latihan murid, dan memberi umpan balik."'],
         ['Murid melakukan latihan olah tubuh dan olah mimik wajah berpasangan serta mencatat hasil pada LKPD.',
          'Murid mengulang latihan dengan memperbaiki gerak sesuai umpan balik.'],
         '(kolaborasi, kemandirian, kesehatan)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: pendinginan dan murid menyimpulkan unsur keaktoran yang dipelajari; asesmen formatif (exit ticket) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari tentang teknik keaktoran hari ini?"',
          '"Guru memberikan exit ticket: sebutkan dua unsur keaktoran dan contoh latihannya."'],
         ['Murid melakukan pendinginan, menyampaikan kesimpulan, dan mengerjakan exit ticket.',
          'Murid menuliskan satu hal yang masih sulit di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Menganalisis Olah Tubuh dan Mimik Wajah', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat demonstrasi olah tubuh dan memimpin pemanasan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat unsur keaktoran yang kita pelajari? Perhatikan demonstrasi olah tubuh ini."',
          '"Guru mengaitkan demonstrasi dengan hipotesis yang diuji pertemuan lalu."'],
         ['Murid mengamati demonstrasi dan menjelaskan unsur keaktoran yang tampak.',
          'Murid melakukan pemanasan: latihan konsentrasi dan olah pernapasan.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 4 (lanjutan) — Melanjutkan penyelidikan: murid menyelesaikan analisis data olah tubuh dan merumuskan kesimpulan teknik yang benar.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lengkapi tabel pengamatan kalian, lalu tuliskan kesimpulan tentang gerak tubuh yang mendukung penokohan."',
          '"Guru memeriksa kesimpulan tiap kelompok dan meluruskan miskonsepsi."'],
         ['Murid menyelesaikan tabel pengamatan dan menuliskan kesimpulan teknik olah tubuh.',
          'Murid mempresentasikan hasil analisis kelompoknya.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 5 — Menganalisis data: murid membandingkan olah mimik wajah untuk emosi yang berbeda dari video dan praktik langsung.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bagaimana mimik wajah untuk tokoh yang sedih berbeda dengan tokoh yang marah? Perhatikan alis, mata, dan mulut."',
          '"Guru menampilkan video adegan dan meminta murid mengidentifikasi perbedaan mimiknya."'],
         ['Murid mengidentifikasi perbedaan mimik wajah untuk berbagai emosi tokoh.',
          'Murid mencoba olah mimik wajah berpasangan di depan cermin.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang cara memilih teknik keaktoran yang tepat untuk tokoh.',
         'MEMAHAMI — BERKESADARAN',
         ['"Bagaimana kalian memutuskan memakai gerak tubuh yang besar atau yang halus saat memerankan tokoh pemalu?"',
          '"Guru memperkenalkan penggalan naskah sederhana sebagai bahan keputusan."'],
         ['Murid merumuskan pertanyaan tentang pemilihan teknik keaktoran untuk tokoh.',
          'Murid berdiskusi tentang tokoh yang menuntut olah tubuh dan mimik tertentu.'],
         '(penalaran kritis, kemandirian)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mendemonstrasikan olah tubuh dan olah mimik wajah.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mendemonstrasikan olah tubuh dan mimik untuk tokoh yang kalian pilih? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan kriteria olah tubuh dan mimik yang baik."'],
         ['Murid mendemonstrasikan olah tubuh dan olah mimik wajah di depan kelas.',
          'Murid lain memberikan tanggapan dan saran perbaikan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: pendinginan dan murid menyimpulkan kapan memakai gerak tubuh besar dan halus; asesmen formatif (kuis singkat) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan satu tokoh yang menuntut gerak tubuh besar dan satu yang menuntut gerak halus."',
          '"Guru memberikan kuis singkat: memilih teknik keaktoran untuk tiga tokoh berbeda."'],
         ['Murid melakukan pendinginan, menyimpulkan pembelajaran, dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Olah Vokal dan Penerapan Teknik Keaktoran', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan video adegan dengan vokal yang kuat dan mengaitkannya dengan penokohan; pemanasan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Mengapa suara aktor ini terdengar meyakinkan? Perhatikan pernapasan, volume, dan artikulasinya."',
          '"Guru menyampaikan tujuan: menerapkan teknik keaktoran melalui olah vokal dalam penggalan adegan."'],
         ['Murid mengamati video dan menyampaikan dugaan tentang ciri vokal yang efektif.',
          'Murid melakukan pemanasan: latihan pernapasan dan olah vokal.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 4 — Mengumpulkan data: murid berlatih olah vokal (pernapasan, artikulasi, intonasi) dengan variasi emosi tokoh.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Ucapkan dialog ini dengan emosi marah, lalu dengan emosi sedih. Catat perbedaan volume dan intonasinya."',
          '"Guru membimbing murid memperbaiki teknik pernapasan dan artikulasi saat berdialog."'],
         ['Murid berlatih olah vokal dengan variasi emosi dan mencatat hasilnya pada LKPD.',
          'Murid memeriksa hasil catatannya bersama kelompok.'],
         '(penalaran kritis, kolaborasi)'),
        (25, 'Sintaks 4 (lanjutan) — Menerapkan teknik keaktoran: murid memainkan penggalan adegan dengan menggabungkan olah tubuh, mimik wajah, dan vokal.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Mainkan penggalan adegan ini dengan menggabungkan ketiga teknik yang sudah kalian latih. Mengapa gabungan itu penting?"',
          '"Guru memastikan tiap kelompok menerapkan ketiga teknik dan bermain dengan percaya diri."'],
         ['Murid memainkan penggalan adegan dengan menggabungkan olah tubuh, mimik wajah, dan vokal.',
          'Murid mencatat situasi adegan yang menuntut penekanan teknik tertentu.'],
         '(kolaborasi, kemandirian, kesehatan)'),
        (20, 'Sintaks 5 — Menganalisis data: murid menganalisis efektivitas gabungan teknik keaktoran dari hasil penampilan kelompok.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Teknik apa yang paling menentukan keyakinan penonton pada penampilan tadi? Apa buktinya dari catatan kalian?"',
          '"Guru membimbing murid menghubungkan teknik keaktoran dengan karakter tokoh."'],
         ['Murid menganalisis penampilan kelompok dan menentukan teknik keaktoran yang paling efektif.',
          'Murid menyusun rekomendasi perbaikan teknik untuk penampilan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: pendinginan dan murid menyimpulkan gabungan teknik keaktoran yang efektif; asesmen formatif (refleksi tertulis) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang teknik keaktoran setelah memainkan adegan tadi?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid melakukan pendinginan, menyampaikan kesimpulan, dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Evaluasi: Penampilan Penggalan Adegan dan Asesmen Sumatif', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan situasi adegan dan mengaitkannya dengan teknik keaktoran; pemanasan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Hari ini kita tampil utuh. Teknik apa yang akan kalian tonjolkan sejak adegan pertama?"',
          '"Guru menyampaikan tujuan: mengevaluasi penerapan teknik keaktoran dalam penggalan adegan."'],
         ['Murid mengamati situasi adegan dan menyampaikan rencana penampilan kelompoknya.',
          'Murid melakukan pemanasan dan memeriksa kondisi ruang serta alat.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 5 — Menganalisis data: murid menampilkan penggalan adegan dan mencatat penerapan olah tubuh, mimik wajah, dan vokal.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Mainkan adegan yang sudah kalian rancang. Pengamat mencatat penerapan ketiga teknik keaktoran."',
          '"Guru berkeliling, mengamati penerapan teknik, dan memberi umpan balik."'],
         ['Murid menampilkan penggalan adegan dengan menerapkan olah tubuh, mimik wajah, dan vokal.',
          'Murid pengamat mencatat data penerapan teknik keaktoran pada lembar observasi.'],
         '(penalaran kritis, kemandirian)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan evaluasi penampilan dan rencana perbaikannya.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan evaluasi kalian: teknik apa yang berhasil dan apa yang perlu diperbaiki?"',
          '"Guru memandu kelas menilai presentasi tiap kelompok."'],
         ['Murid mempresentasikan evaluasi penampilan kelompoknya.',
          'Murid lain memberikan masukan dan menilai presentasi teman.'],
         '(komunikasi, kolaborasi, kewargaan)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu pendinginan, refleksi, dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian untuk terus berlatih teknik keaktoran?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid melakukan pendinginan dan menuliskan komitmen latihan di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid bermain peran.',
             'Asesmen Formatif: LKPD observasi teknik keaktoran serta rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus teknik keaktoran.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Pernahkah kalian bermain peran? Teknik apa yang paling sulit kalian kuasai, dan mengapa?',
          'Ketika memerankan tokoh yang marah, apa yang kalian lakukan agar penonton percaya? Jelaskan gerak tubuh, mimik wajah, dan suara kalian.',
          'Dalam sebuah pertunjukan teater, mengapa kerja sama antar pemain lebih menentukan keberhasilan daripada kemampuan satu pemain saja?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Mengobservasi Teknik Keaktoran', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: X  Tanggal: __________')
doc.add_paragraph('Tujuan: Mengobservasi dan menilai teknik keaktoran (olah tubuh, mimik wajah, dan vokal) melalui latihan pemeranan berpasangan dan pencatatan data pengamatan.')
doc.add_paragraph('Alat dan bahan: cermin, naskah pendek, dan lembar observasi.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Pasangkan murid berhadapan, lalu lakukan latihan olah tubuh (gerak berjalan, duduk, dan berdiri sebagai tokoh) sebanyak tiga kali secara bergantian.',
          'Pengamat mencatat gerak tubuh yang tampak dan mimik wajah pengumpan pada tiap percobaan.',
          'Ulangi latihan dengan olah vokal: ucapkan dialog pendek dengan emosi marah, sedih, dan gembira, lalu bandingkan hasilnya.',
          'Catat hasil pada tabel pengamatan, lalu diskusikan faktor yang memengaruhi keyakinan penonton pada tokoh yang diperankan.',
          'Tuliskan kesimpulan tentang teknik keaktoran yang baik dan rencana perbaikan diri.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Teknik yang dilatih', 'Tingkat keyakinan (1–4)', 'Catatan pengamatan'])
for i in range(1, 5):
    _cell_text(lkpd.cell(i, 0), str(i))
    _cell_text(lkpd.cell(i, 1), '...')
    _cell_text(lkpd.cell(i, 2), '...')
    _cell_text(lkpd.cell(i, 3), '...')
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan tabel pengamatan, bagaimana pengaruh olah tubuh terhadap keyakinan penonton pada tokoh yang diperankan? Jelaskan dengan data kalian.',
          'Mimik wajah seperti apa yang menghasilkan penokohan paling meyakinkan menurut pengamatan kelompok kalian?',
          'Tuliskan dua hal yang perlu kalian perbaiki pada teknik keaktoran kalian, dan latihan apa yang akan kalian lakukan untuk memperbaikinya.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan teknik keaktoran', 'Olah tubuh, mimik wajah, dan vokal dilakukan dengan benar dan konsisten', 'Teknik dilakukan dengan benar, kadang perlu diingatkan', 'Teknik sering salah dan tidak konsisten', 'Teknik dilakukan dengan cara yang membahayakan diri atau teman'],
    ['Keberanian berekspresi', 'Tampil percaya diri, berani mencoba, dan menerima umpan balik', 'Tampil percaya diri, kadang ragu', 'Sering ragu dan enggan tampil', 'Menolak tampil dan tidak menerima umpan balik'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Dalam sebuah adegan, seorang aktor memerankan tokoh yang sedang ketakutan. Teknik keaktoran yang paling tepat dan alasannya adalah ....',
     ['Olah vokal dengan volume keras, karena tokoh yang ketakutan harus berteriak',
      'Olah tubuh dengan gerak mengecil dan mimik wajah tegang, karena tubuh dan wajah yang mengecil menunjukkan rasa takut tokoh',
      'Olah tubuh dengan gerak besar dan cepat, karena tokoh yang ketakutan harus bergerak cepat',
      'Diam tanpa gerak dan tanpa suara, karena tokoh yang ketakutan tidak boleh bergerak']),
    ('Sebuah kelompok menampilkan adegan dengan dialog yang jelas, tetapi penonton tidak percaya pada tokoh yang diperankan. Penyebab yang paling mungkin dan solusinya adalah ....',
     ['Dialognya terlalu pendek, solusinya memanjangkan dialog',
      'Olah tubuh dan mimik wajah tidak selaras dengan isi dialog, solusinya melatih keselarasan gerak, mimik, dan vokal dengan karakter tokoh',
      'Panggungnya terlalu kecil, solusinya memperbesar panggung',
      'Penontonnya terlalu sedikit, solusinya menambah jumlah penonton']),
    ('Seorang murid berlatih olah vokal selama dua minggu. Data catatannya menunjukkan artikulasi dialognya membaik dari 2 dari 4 menjadi 4 dari 4 setelah ia melatih pernapasan diafragma. Kesimpulan yang paling tepat dari data ini adalah ....',
     ['Latihan pernapasan tidak memengaruhi artikulasi sama sekali',
      'Latihan pernapasan diafragma berkontribusi pada perbaikan artikulasi, tetapi perlu data lanjutan untuk memastikan hubungan sebab-akibatnya',
      'Olah vokal tidak dapat ditingkatkan dengan latihan',
      'Artikulasi hanya ditentukan oleh bakat bawaan aktor']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: dalam pementasan antarkelas, kelompok kalian menampilkan adegan seorang anak yang membela temannya dari perundungan. Penampilan kalian dinilai kurang meyakinkan karena gerak tubuh dan mimik wajah para pemain tidak selaras dengan dialog yang diucapkan. Analisislah situasi ini: faktor teknik keaktoran apa saja yang menyebabkan penampilan kurang meyakinkan, dan rancangan latihan perbaikan apa yang dapat kalian terapkan pada pementasan berikutnya?',
          'Studi kasus: sebuah sekolah ingin mengadakan festival teater yang diikuti semua murid, termasuk murid yang belum pernah bermain peran. Evaluasilah rancangan festival ini dari sudut pandang keberanian berekspresi dan partisipasi yang setara, lalu susunlah rekomendasi latihan dan aturan agar semua murid dapat tampil dengan nyaman dan percaya diri.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — Olah tubuh dengan gerak mengecil dan mimik wajah tegang, karena tubuh dan wajah yang mengecil menunjukkan rasa takut tokoh.',
          'B — Olah tubuh dan mimik wajah tidak selaras dengan isi dialog, solusinya melatih keselarasan gerak, mimik, dan vokal dengan karakter tokoh.',
          'B — Latihan pernapasan diafragma berkontribusi pada perbaikan artikulasi, tetapi perlu data lanjutan untuk memastikan hubungan sebab-akibatnya.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji penerapan langsung teknik keaktoran pada situasi adegan. Soal 2 menguji analisis keselarasan unsur keaktoran dengan dialog. Soal 3 menguji penalaran berbasis data: murid yang menjawab benar menunjukkan pemahaman bahwa korelasi dari satu data latihan belum cukup untuk klaim sebab-akibat yang mutlak — sikap ilmiah yang penting dalam evaluasi teknik keaktoran.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan teknik keaktoran, penokohan, dan kerja tim secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi solusi, dan merumuskan rekomendasi yang dapat diterapkan.')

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
