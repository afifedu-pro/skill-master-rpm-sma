#!/usr/bin/env python3
"""Build contoh RPM Pendidikan Pancasila SMA Fase E (Skill Master RPM SMA v1.0).
Sub-materi: Cara Pandang Para Pendiri Negara tentang Dasar Negara (PAN-01) — 4 TP,
4 pertemuan @ 2 JP (45 menit), model Inquiry Learning. TP dibaca dari
references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Pendidikan-Pancasila-Cara-Pandang-Para-Pendiri-Negara.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Pendidikan-Pancasila-Cara-Pandang-Para-Pendiri-Negara.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-Pendidikan-Pancasila-Cara-Pandang-Para-Pendiri-Negara.docx')

SUB = 'Cara Pandang Para Pendiri Negara tentang Dasar Negara'
MAT = 'PAN-01'
TOPIK = 'Pancasila'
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
DIM_PILIH = {'Kewargaan', 'Penalaran Kritis', 'Kolaborasi', 'Komunikasi'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Pendidikan Pancasila'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku X Bab 1 — Pancasila sebagai Pemersatu Bangsa (§A–B)')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan masalah dari perbedaan gagasan para pendiri bangsa tentang dasar negara, menyelidiki pidato dan risalah Sidang BPUPK, lalu menganalisis cara pandang para perumus dan mengomunikasikan kesimpulan. Guru memfasilitasi dengan pertanyaan pemantik, kutipan pidato, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Sejarah untuk konteks Sidang BPUPK dan Proklamasi; orang tua dilibatkan lewat tugas wawancara tentang nilai musyawarah di keluarga; narasumber dari tokoh masyarakat atau pegiat literasi kebangsaan bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Ruang kelas ditata berkelompok dengan sudut baca (kutipan pidato 1 Juni 1945, risalah sidang, dan Pembukaan UUD NRI Tahun 1945); suasana aman untuk berpendapat, berbeda pandangan, dan bermusyawarah.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Rekaman pidato dan arsip digital Sidang BPUPK, lini masa interaktif perumusan dasar negara, serta pengolahan gagasan kelompok dengan dokumen kolaboratif; hasil penyelidikan dipresentasikan lewat slide dan poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang pengalaman murid bermusyawarah dan perbedaan pendapat (Lampiran 1). Asesmen Formatif: LKPD penyelidikan gagasan para pendiri bangsa dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus perilaku yang bertentangan dengan nilai Pancasila di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Kewargaan (memahami dan menghayati cara pandang para pendiri bangsa tentang dasar negara), Penalaran Kritis (membandingkan gagasan para perumus dan menilai proses musyawarah), Kolaborasi (penyelidikan dan simulasi sidang berkelompok), dan Komunikasi (menyampaikan argumentasi tentang dasar negara secara santun).')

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
G1 = ['"Anak-anak, bayangkan kalian hidup pada tahun 1945. Bangsa Indonesia baru saja merdeka, tetapi belum punya dasar negara. Menurut kalian, apa yang harus diputuskan lebih dulu?"',
      '"Coba kalian ingat: pernahkah kalian berbeda pendapat dengan teman, lalu menyelesaikannya dengan musyawarah?"',
      '"Hari ini kita menyelidiki bagaimana para pendiri bangsa yang berbeda pandangan bisa sepakat merumuskan dasar negara."']
M1 = ['Murid menyimak pertanyaan pemantik dan menyampaikan pendapat awal tentang pentingnya dasar negara bagi bangsa yang baru merdeka.',
      'Murid berbagi pengalaman bermusyawarah di kelas, keluarga, atau organisasi.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 2 JP) — Gagasan Para Pendiri Bangsa dalam Sidang BPUPK', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan foto Sidang BPUPK dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(kewargaan, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang perbedaan gagasan para pendiri bangsa mengenai dasar negara.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: mengapa para pendiri bangsa mengusulkan dasar negara yang berbeda-beda?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (10, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan jawaban sementara tentang alasan perbedaan gagasan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: mengapa Sukarno, Soepomo, dan Moh. Yamin mengusulkan rumusan yang berbeda?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang latar belakang perbedaan gagasan para pendiri bangsa.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (20, 'Sintaks 4 — Merancang penyelidikan: murid merancang cara mengkaji pidato dan risalah Sidang BPUPK.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Sumber apa saja yang kalian butuhkan? Bagaimana cara membandingkan tiga gagasan itu secara adil?"',
          '"Guru memeriksa rancangan tiap kelompok dan memberi masukan."'],
         ['Murid menyusun langkah kerja penyelidikan dan membagi peran dalam kelompok.',
          'Murid menyiapkan bahan: kutipan pidato 1 Juni 1945, usulan Soepomo, dan usulan Moh. Yamin.'],
         '(kolaborasi, kemandirian)'),
        (20, 'Sintaks 4 (lanjutan) — Mengumpulkan data: murid membaca kutipan pidato dan mencatat gagasan tiap tokoh.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Catat gagasan tiap tokoh di LKPD dengan kata-kata kalian sendiri. Perhatikan nilai apa yang ditekankan masing-masing."',
          '"Guru berkeliling, mengamati cara kerja kelompok, dan memberi umpan balik."'],
         ['Murid membaca kutipan pidato dan mencatat gagasan Sukarno, Soepomo, dan Moh. Yamin pada tabel LKPD.',
          'Murid menandai persamaan dan perbedaan gagasan ketiga tokoh.'],
         '(kolaborasi, kemandirian)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan gagasan tiap tokoh; asesmen formatif (exit ticket) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: sebutkan satu gagasan Sukarno dan satu gagasan Moh. Yamin tentang dasar negara."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Membandingkan Cara Pandang Para Perumus Pancasila', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat kuis kilat tentang tiga tokoh perumus.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat tiga tokoh yang mengusulkan dasar negara? Siapa yang mengusulkan lima dasar dalam pidato 1 Juni 1945?"',
          '"Guru mengaitkan jawaban murid dengan tujuan hari ini: membandingkan cara pandang ketiganya."'],
         ['Murid menjawab kuis kilat dan menjelaskan gagasan tiap tokoh secara singkat.',
          'Murid menyampaikan contoh nilai luhur bangsa yang tercermin dalam gagasan para tokoh.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (30, 'Sintaks 4 (lanjutan) — Melanjutkan penyelidikan: murid melengkapi tabel perbandingan gagasan ketiga tokoh.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lengkapi tabel perbandingan kalian: apa persamaan gagasan ketiganya, dan di mana letak perbedaannya?"',
          '"Guru memeriksa tabel tiap kelompok dan meluruskan kekeliruan penafsiran."'],
         ['Murid menyelesaikan tabel perbandingan gagasan Sukarno, Soepomo, dan Moh. Yamin.',
          'Murid mendiskusikan nilai luhur bangsa apa yang menjadi jiwa bersama ketiga gagasan itu.'],
         '(penalaran kritis, kolaborasi)'),
        (25, 'Sintaks 5 — Menganalisis data: murid menganalisis mengapa perbedaan gagasan itu wajar dan bagaimana para pendiri menyikapinya.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Mengapa perbedaan gagasan itu tidak memecah belah mereka? Sikap apa yang mereka tunjukkan?"',
          '"Guru membimbing murid menemukan sikap musyawarah dan menghargai keragaman pandangan."'],
         ['Murid menganalisis sikap para pendiri bangsa dalam menghadapi perbedaan pandangan.',
          'Murid mengaitkan sikap itu dengan pengalaman musyawarah di kehidupan sehari-hari.'],
         '(penalaran kritis, kewargaan)'),
        (10, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan hasil perbandingan gagasan.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan tabel perbandingannya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan cara membandingkan gagasan secara adil dan santun."'],
         ['Murid mempresentasikan hasil perbandingan gagasan kelompoknya.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan cara pandang para perumus Pancasila; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan satu persamaan dan satu perbedaan gagasan Sukarno dan Soepomo."',
          '"Guru memberikan kuis singkat tentang cara pandang para perumus."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Musyawarah Para Pendiri Negara dan Gagasan Solutif', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan kisah dinamika Sidang BPUPK pertama dan mengaitkannya dengan musyawarah.',
         'MEMAHAMI — BERKESADARAN',
         ['"Para pendiri bangsa berdebat keras di sidang, tetapi akhirnya sepakat. Apa rahasia mereka?"',
          '"Guru menyampaikan tujuan: mengevaluasi proses musyawarah dan merumuskan gagasan solutif."'],
         ['Murid menyimak kisah sidang dan menyampaikan dugaan tentang kunci kesepakatan para pendiri.',
          'Murid mengaitkan kisah itu dengan pengalaman musyawarah di kelas.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang perilaku yang bertentangan dengan nilai Pancasila di sekitar mereka.',
         'MEMAHAMI — BERKESADARAN',
         ['"Perilaku apa di sekitar kita yang bertentangan dengan nilai Pancasila? Tuliskan satu contoh nyata."',
          '"Guru membimbing murid memilih satu perilaku untuk dicari solusinya."'],
         ['Murid merumuskan pertanyaan tentang perilaku yang bertentangan dengan nilai Pancasila.',
          'Murid memilih satu contoh perilaku dari lingkungan sekolah atau masyarakat.'],
         '(penalaran kritis, kemandirian)'),
        (25, 'Sintaks 4 — Mengumpulkan data: murid menyelidiki perilaku yang dipilih dan nilai Pancasila yang dilanggarnya.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Nilai Pancasila mana yang dilanggar perilaku itu? Apa akibatnya bagi kebersamaan kita?"',
          '"Guru membimbing murid mengaitkan perilaku dengan sila yang relevan."'],
         ['Murid menyelidiki contoh perilaku dan menganalisis sila Pancasila yang dilanggar.',
          'Murid mencatat temuan penyelidikan pada LKPD.'],
         '(penalaran kritis, kolaborasi)'),
        (25, 'Sintaks 5 — Menganalisis data dan merumuskan gagasan solutif: murid merancang aksi nyata mengatasi perilaku tersebut.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Apa gagasan solutif kalian? Bagaimana cara mengajak teman berperilaku sesuai nilai Pancasila?"',
          '"Guru memeriksa rancangan aksi tiap kelompok dan memberi masukan."'],
         ['Murid merancang gagasan solutif berupa aksi nyata di lingkungan sekolah.',
          'Murid menyusun langkah pelaksanaan aksi dan pembagian peran.'],
         '(kreativitas, kolaborasi, kewargaan)'),
    ]),
    ('Kegiatan Penutup', [
        (15, 'Penutup: murid menyimpulkan nilai musyawarah para pendiri bangsa; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang musyawarah setelah mempelajari sidang para pendiri bangsa?"',
          '"Guru meminta murid menuliskan refleksi dan satu komitmen bermusyawarah."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Evaluasi: Presentasi Gagasan Solutif', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas rancangan aksi kelompok dan mengaitkannya dengan semangat musyawarah para pendiri bangsa.',
         'MEMAHAMI — BERKESADARAN',
         ['"Hari ini tiap kelompok mempresentasikan gagasan solutifnya. Ingat semangat para pendiri: berbeda pandangan, tetap bersatu."',
          '"Guru menyampaikan kriteria penilaian presentasi."'],
         ['Murid menyimak kriteria penilaian dan menyiapkan presentasi kelompoknya.',
          'Murid mengaitkan rancangan aksinya dengan nilai musyawarah.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 5 — Menganalisis data: murid mengevaluasi rancangan aksi kelompoknya berdasarkan nilai Pancasila.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Periksa lagi rancangan kalian: apakah aksinya sungguh mencerminkan nilai Pancasila? Apa yang perlu diperbaiki?"',
          '"Guru membimbing murid menilai rancangannya dengan kriteria yang disepakati."'],
         ['Murid mengevaluasi rancangan aksi kelompoknya dan memperbaikinya.',
          'Murid menyiapkan bahan presentasi: poster atau slide sederhana.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan gagasan solutif mengatasi perilaku yang bertentangan dengan nilai Pancasila.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan gagasan solutif kalian: perilaku apa yang diatasi, dan aksi nyata apa yang diusulkan?"',
          '"Guru memandu kelas menilai presentasi tiap kelompok."'],
         ['Murid mempresentasikan gagasan solutif kelompoknya.',
          'Murid lain memberikan masukan dan menilai presentasi teman.'],
         '(komunikasi, kolaborasi, kewargaan)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian sebagai warga negara yang menghayati Pancasila?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen mengamalkan nilai Pancasila di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang pengalaman murid bermusyawarah dan berbeda pendapat.',
             'Asesmen Formatif: LKPD penyelidikan gagasan para pendiri bangsa dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus perilaku yang bertentangan dengan nilai Pancasila.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Pernahkah kalian berbeda pendapat dengan teman satu kelompok? Bagaimana cara kalian menyelesaikannya, dan apakah semua anggota kelompok merasa didengar?',
          'Menurut kalian, mengapa bangsa Indonesia yang baru merdeka pada tahun 1945 membutuhkan dasar negara? Apa yang terjadi bila sebuah negara tidak punya dasar negara?',
          'Sebutkan satu contoh perilaku di lingkungan sekolah yang menurut kalian sesuai dengan nilai Pancasila, dan satu contoh yang bertentangan dengannya.']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menyelidiki Gagasan Para Pendiri Bangsa tentang Dasar Negara', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: X  Tanggal: __________')
doc.add_paragraph('Tujuan: Menyelidiki gagasan-gagasan para pendiri bangsa tentang dasar negara melalui kajian pidato dan risalah Sidang BPUPK.')
doc.add_paragraph('Bahan: kutipan pidato Sukarno 1 Juni 1945, usulan dasar negara Soepomo, dan usulan dasar negara Moh. Yamin.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Baca kutipan pidato dan usulan tiap tokoh secara berkelompok, lalu catat gagasan pokok masing-masing pada tabel pengamatan.',
          'Bandingkan gagasan ketiga tokoh: tuliskan persamaan dan perbedaannya pada kolom yang tersedia.',
          'Diskusikan sikap para pendiri bangsa dalam menghadapi perbedaan pandangan, lalu tuliskan kesimpulan kelompok.',
          'Rumuskan satu gagasan solutif untuk mengatasi perilaku di lingkungan sekolah yang bertentangan dengan nilai Pancasila.',
          'Presentasikan hasil penyelidikan kelompok di depan kelas dan tanggapi hasil kelompok lain.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Tokoh', 'Gagasan pokok tentang dasar negara', 'Nilai luhur yang ditekankan'])
for i, row in enumerate([
    ['1', 'Sukarno', '...', '...'],
    ['2', 'Soepomo', '...', '...'],
    ['3', 'Moh. Yamin', '...', '...'],
    ['4', 'Kesimpulan kelompok', '...', '...'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(lkpd.cell(i, j), t)
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan tabel perbandingan kalian, apa persamaan gagasan Sukarno, Soepomo, dan Moh. Yamin tentang dasar negara?',
          'Mengapa perbedaan gagasan para pendiri bangsa tidak memecah belah mereka? Sikap apa yang mereka tunjukkan dalam bermusyawarah?',
          'Tuliskan gagasan solutif kelompok kalian untuk mengatasi satu perilaku di lingkungan sekolah yang bertentangan dengan nilai Pancasila, dan jelaskan sila mana yang menjadi landasannya.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan analisis gagasan', 'Analisis gagasan tokoh benar, lengkap, dan disertai alasan', 'Analisis gagasan benar tetapi kurang lengkap', 'Analisis gagasan sebagian benar', 'Tidak dapat menganalisis gagasan'],
    ['Sikap musyawarah', 'Menghargai perbedaan pendapat dan bermusyawarah dengan santun', 'Menghargai perbedaan pendapat, kadang perlu diingatkan', 'Sering memaksakan pendapat sendiri', 'Menolak bermusyawarah dan memaksakan pendapat'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan yang berlandaskan nilai Pancasila.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Dalam Sidang BPUPK pertama, Sukarno, Soepomo, dan Moh. Yamin mengusulkan rumusan dasar negara yang berbeda-beda. Sikap para pendiri bangsa menghadapi perbedaan itu yang paling sesuai dengan nilai Pancasila adalah ....',
     ['memaksakan gagasan sendiri karena merasa paling benar', 'bermusyawarah untuk mencapai mufakat dengan menghargai keragaman pandangan', 'menunda sidang sampai semua tokoh sepakat tanpa diskusi', 'memilih gagasan tokoh yang paling senior tanpa mempertimbangkan gagasan lain']),
    ('Sebuah kelas akan menentukan destinasi karyawisata. Sebagian murid ingin ke pantai, sebagian ingin ke museum sejarah. Tindakan yang paling mencerminkan cara pandang para pendiri bangsa dalam merumuskan dasar negara adalah ....',
     ['guru memutuskan sendiri tanpa bertanya kepada murid', 'kelompok terbanyak memaksakan pilihannya kepada kelompok lain', 'murid bermusyawarah, mendengarkan alasan tiap pihak, lalu menyepakati pilihan bersama', 'pemungutan suara dilakukan tanpa diskusi terlebih dahulu']),
    ('Di media sosial, seorang murid menyebarkan ujaran yang merendahkan suku lain. Perilaku itu bertentangan dengan nilai Pancasila, dan gagasan solutif yang paling tepat untuk mengatasinya adalah ....',
     ['membalas ujaran itu dengan ujaran yang sama kerasnya', 'mengabaikan ujaran itu karena bukan urusan kita', 'mengajak pelaku berdiskusi, menjelaskan nilai persatuan, dan mengampanyekan toleransi di sekolah', 'melarang pelaku memakai media sosial selamanya tanpa pembinaan']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: di sebuah sekolah, pemilihan ketua OSIS diwarnai ujaran kebencian antarkelompok pendukung di media sosial. Analisislah peristiwa ini dengan cara pandang para pendiri bangsa tentang dasar negara: nilai Pancasila mana saja yang dilanggar, mengapa musyawarah menjadi kunci penyelesaiannya, dan gagasan solutif apa yang dapat kalian rancang agar pemilihan berikutnya berlangsung damai dan demokratis?',
          'Studi kasus: sekelompok murid menolak bekerja sama dengan teman yang berbeda suku dan agama dalam tugas kelompok. Evaluasilah perilaku itu berdasarkan cara pandang para pendiri bangsa yang merumuskan dasar negara di tengah keragaman pandangan, lalu susunlah rekomendasi langkah nyata agar kerja sama dalam keragaman dapat terwujud di kelas kalian.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — bermusyawarah untuk mencapai mufakat dengan menghargai keragaman pandangan (para pendiri bangsa berbeda gagasan tetapi tetap bermusyawarah hingga sepakat).',
          'C — murid bermusyawarah, mendengarkan alasan tiap pihak, lalu menyepakati pilihan bersama (mencerminkan musyawarah para pendiri bangsa).',
          'C — mengajak pelaku berdiskusi, menjelaskan nilai persatuan, dan mengampanyekan toleransi di sekolah (solusi edukatif yang berlandaskan sila Persatuan Indonesia dan Kemanusiaan yang Adil dan Beradab).']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji pemahaman sikap para pendiri bangsa dalam menghadapi perbedaan gagasan. Soal 2 menguji penerapan nilai musyawarah dalam kehidupan sekolah. Soal 3 menguji kemampuan merumuskan gagasan solutif atas perilaku yang bertentangan dengan nilai Pancasila — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan nama tokoh.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan cara pandang para pendiri bangsa, nilai Pancasila, dan solusi secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi solusi, dan merumuskan rekomendasi yang dapat diterapkan.')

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
