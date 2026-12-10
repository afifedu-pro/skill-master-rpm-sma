#!/usr/bin/env python3
"""Build contoh RPM Geografi SMA Fase F (Skill Master RPM SMA v1.0).
Sub-materi: Letak Astronomis, Geografis, dan Geologis Indonesia (GEO-01) — 4 TP,
4 pertemuan @ 3 JP (45 menit), model Inquiry Learning. TP dibaca dari
references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Geografi-Letak-Indonesia.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Geografi-Letak-Indonesia.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-Geografi-Letak-Indonesia.docx')

SUB = 'Letak Astronomis, Geografis, dan Geologis Indonesia'
MAT = 'GEO-01'
TOPIK = 'Keuntungan Posisi Strategis Wilayah Indonesia dalam Aspek Keruangan dan SDA'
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
DIM_PILIH = {'Kewargaan', 'Penalaran Kritis', 'Kreativitas', 'Kolaborasi'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Geografi'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku XI Bab 1 — Posisi Strategis Indonesia, Potensi Sumber Daya Alam, dan Pengaruhnya Terhadap Kehidupan (§A)')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari fenomena keruangan sehari-hari, merancang dan melakukan penyelidikan letak Indonesia dengan peta dan data geospasial, lalu menganalisis data dan mengomunikasikan kesimpulan. Guru memfasilitasi dengan pertanyaan pemantik, demonstrasi peta, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Sejarah untuk konteks jalur perdagangan dan perbatasan; orang tua dilibatkan lewat tugas observasi pemanfaatan sumber daya alam di lingkungan rumah; narasumber dari BMKG atau BPBD setempat bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Kelas ditata berkelompok dengan sudut peta (peta dunia, peta Indonesia, atlas, globe); lingkungan sekitar sekolah sebagai arena observasi letak dan pemanfaatan lahan; suasana aman untuk mencoba, salah, dan memperbaiki.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Google Earth dan Google Maps untuk penelusuran letak dan jalur pelayaran, pengolahan data koordinat dan curah hujan dengan spreadsheet; hasil penyelidikan dipresentasikan lewat slide dan peta digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang letak Indonesia dan pengalaman murid melihat peta dunia (Lampiran 1). Asesmen Formatif: LKPD pemetaan letak Indonesia dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus posisi strategis Indonesia di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Kewargaan (menumbuhkan rasa cinta tanah air dari pemahaman posisi strategis Indonesia), Penalaran Kritis (menganalisis pengaruh letak terhadap iklim, perdagangan, dan bencana dari data), Kreativitas (merancang peta dan jalur pelayaran alternatif), dan Kolaborasi (penyelidikan dan presentasi kelompok).')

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

G1 = ['"Anak-anak, perhatikan peta dunia ini. Di manakah letak Indonesia? Mengapa negara kita disebut negara kepulauan terbesar di dunia?"',
      '"Coba kalian amati: apa yang terjadi pada iklim suatu tempat bila letaknya dekat dengan garis khatulistiwa?"',
      '"Hari ini kita menyelidiki letak Indonesia dari tiga sisi: astronomis, geografis, dan geologis. Siapa yang mau menebak apa bedanya?"']
M1 = ['Murid mengamati peta dunia dan menyampaikan dugaan awal tentang letak Indonesia.',
      'Murid berdiskusi tentang pengalaman merasakan iklim tropis di daerahnya.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 3 JP) — Letak Astronomis, Geografis, dan Geologis Indonesia', [
    ('Kegiatan Pendahuluan', [
        (15, 'Sintaks 1 — Orientasi: guru menampilkan peta dunia dan globe, lalu menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang letak Indonesia dan pengaruhnya.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: bagaimana letak Indonesia memengaruhi kehidupan kita?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan jawaban sementara.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: bila Indonesia terletak di garis khatulistiwa, bagaimana iklimnya?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang pengaruh letak astronomis terhadap iklim.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Merancang penyelidikan: murid merancang cara membaca peta dan menentukan koordinat wilayah.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Alat apa saja yang kalian butuhkan? Bagaimana cara membaca garis lintang dan bujur pada peta?"',
          '"Guru memeriksa rancangan tiap kelompok dan memberi masukan."'],
         ['Murid menyusun langkah kerja penyelidikan dan membagi peran dalam kelompok.',
          'Murid menyiapkan alat dan bahan: peta Indonesia, atlas, globe, dan penggaris.'],
         '(kolaborasi, kemandirian)'),
        (35, 'Sintaks 4 (lanjutan) — Melakukan penyelidikan: murid menentukan letak astronomis, geografis, dan geologis Indonesia dari peta.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Catat koordinat wilayah Indonesia dengan teliti di LKPD. Perhatikan batas lintang dan bujurnya."',
          '"Guru berkeliling, mengamati cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid membaca peta dan mencatat letak astronomis Indonesia (6°LU–11°LS, 95°BT–141°BT).',
          'Murid menandai posisi Indonesia di antara dua benua dan dua samudra serta tiga lempeng tektonik.'],
         '(kolaborasi, kemandirian, kewargaan)'),
        (15, 'Sintaks 5 — Menganalisis data: murid mengolah data letak menjadi deskripsi posisi strategis Indonesia.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Dari data letak yang kalian kumpulkan, apa keuntungan posisi Indonesia?"',
          '"Guru membimbing murid merumuskan deskripsi letak dari ketiga sisi."'],
         ['Murid menyusun deskripsi letak astronomis, geografis, dan geologis Indonesia.',
          'Murid membandingkan hasil kelompoknya dengan kelompok lain.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan letak Indonesia dari tiga sisi; asesmen formatif (exit ticket) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: satu soal singkat tentang letak astronomis Indonesia."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 3 JP) — Pengaruh Letak Astronomis terhadap Iklim dan Pembagian Waktu', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat peta zona waktu Indonesia.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat letak astronomis Indonesia? Perhatikan peta pembagian waktu ini."',
          '"Guru mengaitkan garis bujur dengan perbedaan waktu WIB, WITA, dan WIT."'],
         ['Murid mengamati peta zona waktu dan menjelaskan perbedaan waktu antarwilayah.',
          'Murid menyampaikan pengalaman menelepon keluarga di zona waktu berbeda.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 4 (lanjutan) — Melanjutkan penyelidikan: murid menyelesaikan analisis data letak pertemuan 1 dan merumuskan deskripsi posisi strategis secara utuh.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lengkapi analisis data kalian, lalu tuliskan deskripsi letak Indonesia dari tiga sisi dengan kata-kata kalian sendiri."',
          '"Guru memeriksa deskripsi tiap kelompok dan meluruskan miskonsepsi."'],
         ['Murid menyelesaikan peta dan menuliskan deskripsi letak Indonesia.',
          'Murid mempresentasikan hasil analisis kelompoknya.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 5 — Menganalisis data: murid mengkaji pengaruh letak astronomis terhadap iklim tropis dan curah hujan.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Mengapa Indonesia beriklim tropis dengan curah hujan tinggi? Apa kaitannya dengan garis khatulistiwa?"',
          '"Guru menampilkan data curah hujan dan meminta murid menganalisis polanya."'],
         ['Murid menganalisis data curah hujan dan mengaitkannya dengan letak astronomis.',
          'Murid berdiskusi tentang dua musim di Indonesia.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang pembagian waktu di Indonesia.',
         'MEMAHAMI — BERKESADARAN',
         ['"Bagaimana cara menentukan perbedaan waktu antara Kendari dan Jakarta?"',
          '"Guru memperkenalkan cara menghitung selisih waktu dari selisih bujur."'],
         ['Murid merumuskan pertanyaan tentang pembagian waktu.',
          'Murid mencoba menghitung selisih waktu dua kota.'],
         '(penalaran kritis, kemandirian)'),
        (25, 'Sintaks 4 — Mengumpulkan data: murid menghitung perbedaan waktu dan mengkaji pola iklim dari data.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Hitung perbedaan waktu Kendari dan Jayapura. Tunjukkan langkah kalian."',
          '"Guru memberi umpan balik atas perhitungan tiap kelompok."'],
         ['Murid menghitung selisih waktu antarwilayah dari data bujur.',
          'Murid membandingkan hasil perhitungannya dengan kelompok lain dan memperbaikinya.'],
         '(kolaborasi, penalaran kritis)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan analisis iklim dan waktu.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan analisisnya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan kaitan letak astronomis dengan iklim dan waktu."'],
         ['Murid mempresentasikan analisis pengaruh letak astronomis kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan pengaruh letak astronomis terhadap iklim dan pembagian waktu; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan tiga pengaruh letak astronomis Indonesia yang kita pelajari hari ini."',
          '"Guru memberikan kuis singkat: menentukan zona waktu suatu kota."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 3 JP) — Letak Geografis dan Jalur Perdagangan Dunia', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan peta pelayaran dunia dan mengaitkannya dengan posisi Indonesia.',
         'MEMAHAMI — BERKESADARAN',
         ['"Mengapa kapal-kapal dagang dunia banyak melintasi perairan Indonesia?"',
          '"Guru menyampaikan tujuan: menganalisis pengaruh letak geografis terhadap perdagangan."'],
         ['Murid mengamati peta pelayaran dunia dan menyampaikan dugaan tentang jalur perdagangan.',
          'Murid mengaitkan peristiwa dengan barang impor yang mereka temui sehari-hari.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 4 — Mengumpulkan data: murid menelusuri jalur perdagangan dunia yang melintasi perairan Indonesia.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Telusuri jalur pelayaran dari Tiongkok ke Eropa. Perairan Indonesia mana saja yang dilewati?"',
          '"Guru membimbing murid membaca peta pelayaran dan menandai alurnya."'],
         ['Murid menelusuri dan menandai jalur perdagangan dunia pada peta.',
          'Murid memeriksa hasil penelusurannya bersama kelompok.'],
         '(penalaran kritis, kolaborasi)'),
        (40, 'Sintaks 4 (lanjutan) — Menganalisis jalur perdagangan: murid menganalisis keuntungan dan kerugian posisi Indonesia pada jalur perdagangan dunia.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Apa keuntungan Indonesia dilintasi jalur perdagangan dunia? Apa pula kerugiannya?"',
          '"Guru memastikan tiap kelompok menganalisis kedua sisi secara berimbang."'],
         ['Murid menganalisis keuntungan dan kerugian posisi Indonesia pada jalur perdagangan.',
          'Murid mencatat hasil analisis pada tabel LKPD.'],
         '(kolaborasi, kemandirian, kewargaan)'),
        (20, 'Sintaks 5 — Menganalisis data: murid mengevaluasi peran Selat Malaka dan ALKI dalam perdagangan global.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Mengapa Selat Malaka disebut jalur tersibuk di dunia? Apa peran ALKI bagi Indonesia?"',
          '"Guru membimbing murid menghubungkan data lalu lintas kapal dengan peran strategis Indonesia."'],
         ['Murid mengevaluasi peran Selat Malaka dan ALKI dari data lalu lintas kapal.',
          'Murid memeriksa kewajaran hasil analisisnya (data dan contoh yang dipakai).'],
         '(penalaran kritis, kemandirian)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan hasil analisis jalur perdagangan.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang menemukan keuntungan terbesar dari posisi Indonesia? Mengapa?"',
          '"Guru memandu diskusi kelas tentang posisi strategis Indonesia."'],
         ['Murid mempresentasikan analisis jalur perdagangan kelompoknya.',
          'Murid lain menanggapi dan mengajukan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan pengaruh letak geografis terhadap perdagangan dan interaksi antarwilayah; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang posisi Indonesia setelah menelusuri peta ini?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 3 JP) — Evaluasi: Letak Geologis, Potensi Bencana, dan Kekayaan Sumber Daya Alam', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan peta lempeng tektonik dan data gempa di Indonesia.',
         'MEMAHAMI — BERKESADARAN',
         ['"Data ini menunjukkan Indonesia sering diguncang gempa. Apa kaitannya dengan letak geologis kita?"',
          '"Guru menyampaikan tujuan: mengevaluasi pengaruh letak geologis terhadap bencana dan sumber daya alam."'],
         ['Murid mengamati peta lempeng dan menyampaikan pendapat tentang penyebab gempa.',
          'Murid mengaitkan data dengan pengalaman gempa di daerahnya.'],
         '(penalaran kritis, kewargaan)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 5 — Menganalisis data: murid menganalisis posisi Indonesia di pertemuan tiga lempeng tektonik.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Tiga lempeng apa yang bertemu di wilayah Indonesia? Apa dampak pertemuannya?"',
          '"Guru membimbing murid menghubungkan pertemuan lempeng dengan gunung api dan gempa."'],
         ['Murid menganalisis peta lempeng tektonik dan mengidentifikasi tiga lempeng yang bertemu.',
          'Murid membandingkan hasil analisisnya untuk wilayah barat, tengah, dan timur Indonesia.'],
         '(penalaran kritis, kemandirian)'),
        (30, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan evaluasi pengaruh letak geologis.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan evaluasi kalian: mengapa letak geologis membuat Indonesia rawan bencana sekaligus kaya sumber daya?"',
          '"Guru memandu kelas menilai evaluasi tiap kelompok."'],
         ['Murid mempresentasikan evaluasi pengaruh letak geologis kelompoknya.',
          'Murid lain memberikan masukan dan menilai evaluasi teman.'],
         '(komunikasi, kolaborasi, kewargaan)'),
        (30, 'Sintaks 6 (lanjutan) — Diskusi evaluasi: kelas mengevaluasi hubungan letak geologis dengan kekayaan sumber daya alam.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sumber daya alam apa saja yang lahir dari aktivitas tektonik dan vulkanik di Indonesia?"',
          '"Guru menegaskan kaitan gunung api dengan kesuburan tanah dan panas bumi."'],
         ['Murid mengevaluasi hubungan aktivitas vulkanik dengan kesuburan tanah dan energi panas bumi.',
          'Murid menyepakati kesimpulan kelas tentang dua sisi letak geologis Indonesia.'],
         '(penalaran kritis, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian sebagai warga negara kepulauan?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen menjaga dan memanfaatkan kekayaan alam Indonesia di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang letak Indonesia dan pengalaman murid membaca peta dunia.',
             'Asesmen Formatif: LKPD pemetaan letak Indonesia dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus posisi strategis Indonesia.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Di manakah letak Indonesia pada peta dunia? Sebutkan benua dan samudra yang mengapit Indonesia.',
          'Mengapa di Indonesia hanya ada dua musim, sedangkan di Eropa ada empat musim? Apa kaitannya dengan letak Indonesia?',
          'Indonesia sering mengalami gempa bumi dan memiliki banyak gunung api. Menurut kalian, apa penyebabnya?']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Memetakan Letak Indonesia dan Pengaruhnya', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: XI  Tanggal: __________')
doc.add_paragraph('Tujuan: Mendeskripsikan letak astronomis, geografis, dan geologis Indonesia melalui analisis peta dan data geospasial.')
doc.add_paragraph('Alat dan bahan: peta Indonesia, peta dunia, atlas, globe, penggaris, dan data curah hujan serta lalu lintas kapal.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Tentukan letak astronomis Indonesia (batas lintang dan bujur) dari peta dan atlas, lalu catat pada tabel pengamatan.',
          'Tandai posisi Indonesia di antara dua benua dan dua samudra pada peta dunia.',
          'Tandai pertemuan tiga lempeng tektonik di wilayah Indonesia pada peta lempeng.',
          'Telusuri satu jalur perdagangan dunia yang melintasi perairan Indonesia dan catat perairan yang dilewati.',
          'Analisis pengaruh letak terhadap iklim, waktu, perdagangan, dan bencana, lalu tarik kesimpulan.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Aspek letak', 'Data dari peta', 'Pengaruhnya'])
for i, row in enumerate([
    ['1', 'Astronomis', '...', '...'],
    ['2', 'Geografis', '...', '...'],
    ['3', 'Geologis', '...', '...'],
    ['4', 'Jalur perdagangan', '...', '...'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(lkpd.cell(i, j), t)
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan data letak astronomis, mengapa Indonesia beriklim tropis dan terbagi dalam tiga zona waktu?',
          'Berdasarkan penelusuran jalur perdagangan, apa keuntungan dan kerugian posisi Indonesia pada jalur perdagangan dunia?',
          'Berdasarkan peta lempeng tektonik, mengapa Indonesia rawan gempa sekaligus kaya sumber daya alam? Jelaskan dua sisi letak geologis Indonesia.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan membaca peta', 'Membaca peta dan data geospasial dengan benar dan teliti', 'Membaca peta dengan benar, kadang perlu diingatkan', 'Sering salah membaca peta', 'Tidak dapat membaca peta'],
    ['Ketepatan analisis data', 'Analisis data benar, lengkap, dan disertai alasan', 'Analisis data benar tetapi kurang lengkap', 'Analisis data sebagian benar', 'Tidak dapat menganalisis data'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan geografis.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Indonesia terletak pada 6°LU–11°LS dan 95°BT–141°BT. Berdasarkan letak astronomis ini, pernyataan yang paling tepat adalah ....',
     ['Indonesia hanya memiliki satu zona waktu',
      'Indonesia beriklim tropis dan terbagi dalam tiga zona waktu',
      'Indonesia mengalami empat musim dalam setahun',
      'Seluruh wilayah Indonesia terletak di belahan bumi selatan']),
    ('Letak geografis Indonesia di antara dua benua (Asia dan Australia) dan dua samudra (Pasifik dan Hindia) menyebabkan ....',
     ['Indonesia terisolasi dari perdagangan dunia',
      'Indonesia menjadi jalur persilangan perdagangan dunia dan kaya keanekaragaman hayati',
      'Indonesia tidak memiliki pelabuhan internasional',
      'Indonesia hanya berdagang dengan negara-negara Asia']),
    ('Indonesia berada di pertemuan tiga lempeng tektonik (Indo-Australia, Eurasia, dan Pasifik). Dampak yang paling tepat dari kondisi ini adalah ....',
     ['Indonesia bebas dari gempa bumi dan gunung api',
      'Indonesia rawan gempa dan gunung api, namun kaya sumber daya mineral dan panas bumi',
      'Indonesia tidak memiliki gunung api aktif',
      'Lempeng tektonik tidak memengaruhi kehidupan di Indonesia']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: sebuah kapal dagang dari Tiongkok menuju Australia memilih melintasi Selat Malaka dan perairan Indonesia. Analisislah peristiwa ini berdasarkan letak geografis Indonesia: keuntungan apa yang diperoleh Indonesia dari lalu lintas kapal ini, kerugian atau risiko apa yang mengikutinya, dan kebijakan apa yang dapat diambil pemerintah untuk memaksimalkan keuntungan sekaligus menekan risikonya?',
          'Studi kasus: gempa bumi mengguncang wilayah di sekitar Sesar Palu-Koro, Sulawesi Tengah. Evaluasilah peristiwa ini dari sudut pandang letak geologis Indonesia: mengapa wilayah itu rawan gempa, bagaimana kaitan aktivitas tektonik dengan kekayaan sumber daya alam di sekitarnya, dan rancangan mitigasi apa yang dapat melindungi penduduk sekaligus memanfaatkan potensi wilayah itu?']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — Indonesia beriklim tropis dan terbagi dalam tiga zona waktu (letak lintang 6°LU–11°LS menempatkan Indonesia di sekitar khatulistiwa; rentang bujur 95°BT–141°BT membagi Indonesia ke dalam WIB, WITA, dan WIT).',
          'B — Indonesia menjadi jalur persilangan perdagangan dunia dan kaya keanekaragaman hayati (posisi silang membuat Indonesia dilintasi jalur pelayaran dunia dan menjadi pertemuan flora-fauna Asia dan Australia).',
          'B — Indonesia rawan gempa dan gunung api, namun kaya sumber daya mineral dan panas bumi (pertemuan tiga lempeng menyebabkan aktivitas tektonik dan vulkanik yang membawa risiko sekaligus kekayaan alam).']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji penerapan langsung letak astronomis terhadap iklim dan pembagian waktu. Soal 2 menguji pemahaman letak geografis sebagai posisi silang. Soal 3 menguji pemahaman dua sisi letak geologis — risiko bencana dan kekayaan sumber daya alam — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan letak.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan konsep letak, perdagangan/bencana, dan kebijakan secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi solusi, dan merumuskan rekomendasi yang dapat diterapkan.')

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
