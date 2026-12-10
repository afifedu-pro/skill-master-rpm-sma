#!/usr/bin/env python3
"""Build contoh RPM Sejarah SMA Fase F (Skill Master RPM SMA v1.0).
Sub-materi: Rengasdengklok dan Detik-Detik Proklamasi (SEJ-05) — 4 TP,
4 pertemuan @ 2 JP (45 menit), model Inquiry Learning. TP dibaca dari
references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Contoh-Sejarah-Rengasdengklok-Detik-Detik-Proklamasi.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Contoh-Sejarah-Rengasdengklok-Detik-Detik-Proklamasi.docx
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
OUT = os.path.join(BASE, 'RPM-Contoh-Sejarah-Rengasdengklok-Detik-Detik-Proklamasi.docx')

SUB = 'Rengasdengklok dan Detik-Detik Proklamasi'
MAT = 'SEJ-05'
TOPIK = 'Proklamasi Kemerdekaan Indonesia'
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
DIM_PILIH = {'Kewargaan', 'Penalaran Kritis', 'Komunikasi', 'Kreativitas'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Sejarah'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku XI Bab 4 — Proklamasi Kemerdekaan (§B Menuju Proklamasi Kemerdekaan; §C Detik-Detik Proklamasi)')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Inquiry Learning: murid merumuskan pertanyaan tentang perbedaan pandangan golongan tua dan golongan muda, melakukan penelitian sejarah (heuristik, kritik sumber, interpretasi) atas peristiwa Rengasdengklok dan detik-detik proklamasi, lalu mengomunikasikan hasil kajiannya. Guru memfasilitasi dengan pertanyaan pemantik, sumber primer (teks proklamasi, foto arsip, kesaksian), dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan guru Bahasa Indonesia untuk penulisan esai reflektif dan pembacaan teks proklamasi; orang tua dilibatkan lewat wawancara keluarga tentang cerita kemerdekaan dari generasi terdahulu; narasumber dari museum atau komunitas sejarah lokal bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Kelas ditata berkelompok dengan sudut sumber (reproduksi teks proklamasi, foto arsip, garis waktu Agustus 1945); perpustakaan sekolah sebagai pusat pencarian sumber; suasana aman untuk berpendapat, berbeda pandangan, dan merevisi kesimpulan berdasarkan bukti.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Arsip digital (foto dan rekaman pembacaan teks proklamasi), garis waktu interaktif Agustus 1945, serta pengolahan sumber dengan dokumen kolaboratif; hasil kajian dipresentasikan lewat slide dan poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang makna kemerdekaan bagi murid (Lampiran 1). Asesmen Formatif: LKPD penelitian sejarah peristiwa Rengasdengklok dan rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus tentang proklamasi di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Kewargaan (memaknai proklamasi sebagai milik seluruh bangsa), Penalaran Kritis (mengkritisi sumber dan membandingkan versi peristiwa), Komunikasi (menyampaikan argumentasi sejarah), dan Kreativitas (menyajikan hasil kajian dalam bentuk pameran mini).')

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

G1 = ['"Anak-anak, dengarkan rekaman pembacaan teks proklamasi ini. Apa yang kalian rasakan?"',
      '"Bayangkan kalian hidup pada 16 Agustus 1945. Jepang sudah kalah, tetapi kemerdekaan belum diproklamasikan. Apa yang akan kalian lakukan?"',
      '"Hari ini kita menyelidiki mengapa golongan tua dan golongan muda berbeda pendapat tentang kapan proklamasi harus dibacakan."']
M1 = ['Murid mendengarkan rekaman pembacaan teks proklamasi dan menyampaikan kesan serta pertanyaan awal.',
      'Murid berdiskusi tentang situasi Indonesia pada Agustus 1945 berdasarkan pengetahuan awalnya.',
      'Murid menuliskan pertanyaan penyelidikan di buku catatan kelompok.']

activity_table('Pertemuan 1 (P1 2 JP) — Golongan Tua dan Golongan Muda', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru memutar rekaman pembacaan teks proklamasi dan menyampaikan tujuan pembelajaran.',
         'MEMAHAMI — BERKESADARAN', G1, M1, '(kewargaan, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (15, 'Sintaks 2 — Merumuskan masalah: murid merumuskan pertanyaan tentang perbedaan pandangan golongan tua dan golongan muda.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: mengapa golongan muda mendesak proklamasi segera dibacakan, sementara golongan tua ingin menunggu?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki dari sumber sejarah."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (15, 'Sintaks 3 — Merumuskan hipotesis: murid menyusun dugaan jawaban sementara tentang motif tiap golongan.',
         'MEMAHAMI — BERKESADARAN',
         ['"Apa dugaan kalian: apa yang ditakutkan golongan tua, dan apa yang diyakini golongan muda?"',
          '"Guru meminta tiap kelompok menuliskan hipotesis beserta alasannya."'],
         ['Murid menyusun hipotesis tentang motif golongan tua dan golongan muda.',
          'Murid mempresentasikan hipotesis kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (25, 'Sintaks 4 — Mengumpulkan data (heuristik): murid mencari sumber tentang peristiwa Rengasdengklok dari buku dan arsip digital.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Sumber apa saja yang bisa menjawab pertanyaan kalian? Bedakan sumber primer dan sumber sekunder."',
          '"Guru membagikan reproduksi sumber: kesaksian pelaku, foto arsip, dan kutipan buku teks."'],
         ['Murid mengumpulkan sumber tentang Rengasdengklok dan mencatat asal tiap sumber.',
          'Murid membagi peran: pencari sumber, pencatat, dan penyusun garis waktu.'],
         '(kolaborasi, kemandirian)'),
        (15, 'Sintaks 5 — Menganalisis data (kritik sumber): murid menguji keabsahan sumber dengan membandingkan beberapa versi peristiwa.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Apakah semua sumber ini sepakat? Di mana letak perbedaannya, dan mengapa bisa berbeda?"',
          '"Guru membimbing murid melakukan koroborasi antar sumber."'],
         ['Murid membandingkan dua versi peristiwa Rengasdengklok dan mencatat perbedaannya.',
          'Murid menilai sumber mana yang lebih dapat dipercaya beserta alasannya.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan perbedaan pandangan kedua golongan; asesmen formatif (exit ticket) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa hal paling penting yang kalian pelajari hari ini?"',
          '"Guru memberikan exit ticket: satu pertanyaan singkat tentang motif golongan muda."'],
         ['Murid menyampaikan kesimpulan pembelajaran secara lisan.',
          'Murid mengerjakan exit ticket dan menuliskan refleksi singkat.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Peristiwa Rengasdengklok', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru mengulas kesimpulan pertemuan 1 lewat garis waktu Agustus 1945.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat perbedaan golongan tua dan golongan muda? Hari ini kita telusuri peristiwa Rengasdengklok."',
          '"Guru menampilkan garis waktu 14–16 Agustus 1945 dan meminta murid menebak kelanjutannya."'],
         ['Murid mengamati garis waktu dan menyampaikan dugaan tentang jalannya peristiwa.',
          'Murid mengaitkan peristiwa dengan hipotesis yang disusun pada pertemuan 1.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 4 (lanjutan) — Mengumpulkan data: murid melengkapi kajian sumber tentang penculikan Sukarno-Hatta ke Rengasdengklok.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Siapa saja yang terlibat dalam peristiwa Rengasdengklok? Apa peran masing-masing?"',
          '"Guru membimbing murid menyusun daftar pelaku dan perannya."'],
         ['Murid melengkapi tabel pelaku dan peran dalam peristiwa Rengasdengklok.',
          'Murid mencatat kronologi peristiwa berdasarkan sumber yang dikumpulkan.'],
         '(kolaborasi, kemandirian)'),
        (25, 'Sintaks 5 — Menganalisis data: murid menafsirkan (interpretasi) mengapa golongan muda memilih Rengasdengklok dan apa hasil perundingan di sana.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Mengapa Rengasdengklok dipilih? Apa yang disepakati dalam perundingan Ahmad Soebardjo dengan para pemuda?"',
          '"Guru meminta murid menafsirkan motif di balik pilihan lokasi dan isi kesepakatan."'],
         ['Murid menafsirkan alasan pemilihan Rengasdengklok dan isi kesepakatan perundingan.',
          'Murid membandingkan tafsirannya dengan tafsiran kelompok lain.'],
         '(penalaran kritis, komunikasi)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: perwakilan kelompok mempresentasikan rekonstruksi peristiwa Rengasdengklok.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kelompok mana yang mau mempresentasikan rekonstruksinya? Kelompok lain silakan menanggapi."',
          '"Guru menegaskan kriteria rekonstruksi sejarah yang baik: kronologis, berbasis sumber, dan jujur terhadap perbedaan versi."'],
         ['Murid mempresentasikan rekonstruksi peristiwa Rengasdengklok.',
          'Murid lain memberikan tanggapan dan pertanyaan.'],
         '(komunikasi, kolaborasi)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan makna Rengasdengklok sebagai titik temu dua golongan; asesmen formatif (kuis singkat) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang Rengasdengklok setelah mengkaji sumbernya?"',
          '"Guru memberikan kuis singkat: menyusun kronologi 14–16 Agustus 1945."'],
         ['Murid menyimpulkan pembelajaran dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Rumah Maeda dan Pembacaan Teks Proklamasi', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan foto rumah Laksamana Maeda dan mengaitkannya dengan perumusan teks proklamasi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Di rumah inilah teks proklamasi dirumuskan pada malam 16–17 Agustus 1945. Siapa yang hadir di sana?"',
          '"Guru menyampaikan tujuan: merekonstruksi detik-detik proklamasi."'],
         ['Murid mengamati foto dan menyampaikan dugaan tentang suasana perumusan teks.',
          'Murid mengaitkan foto dengan peristiwa Rengasdengklok yang sudah dipelajari.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 4 — Mengumpulkan data: murid mengkaji sumber tentang perumusan teks proklamasi di rumah Maeda.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Bacalah teks proklamasi ini dengan teliti. Kata apa yang paling menentukan, dan mengapa?"',
          '"Guru membimbing murid membandingkan draf tulisan tangan Sukarno dengan teks yang dibacakan."'],
         ['Murid membaca teks proklamasi dan mencatat perbedaan draf awal dengan teks akhir.',
          'Murid mengidentifikasi tokoh yang hadir dalam perumusan teks.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 5 — Menganalisis data: murid menafsirkan isi dan pilihan kata dalam teks proklamasi.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Mengapa teks itu berbunyi \'Kami bangsa Indonesia dengan ini menjatakan kemerdekaan Indonesia\'? Apa makna pilihan kata itu?"',
          '"Guru membimbing murid menafsirkan makna tiap kalimat teks proklamasi."'],
         ['Murid menafsirkan makna kalimat-kalimat kunci teks proklamasi.',
          'Murid mendiskusikan mengapa teks itu singkat dan tegas.'],
         '(penalaran kritis, komunikasi)'),
        (15, 'Sintaks 6 — Mengomunikasikan hasil: murid membacakan teks proklamasi dengan khidmat dan mempresentasikan kajian biografi tokoh.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Sekarang, bacakan teks proklamasi ini seperti pada 17 Agustus 1945. Rasakan maknanya."',
          '"Guru meminta tiap kelompok mempresentasikan biografi singkat satu tokoh proklamasi."'],
         ['Murid membacakan teks proklamasi secara bergiliran dengan khidmat.',
          'Murid mempresentasikan biografi tokoh yang dipilih kelompoknya.'],
         '(komunikasi, kewargaan, kreativitas)'),
    ]),
    ('Kegiatan Penutup', [
        (20, 'Penutup: murid menyimpulkan detik-detik proklamasi; asesmen formatif (refleksi tertulis) 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang paling berkesan dari detik-detik proklamasi bagi kalian?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Makna Proklamasi bagi Bangsa Indonesia', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Orientasi: guru menampilkan foto upacara 17 Agustus di berbagai daerah dan mengaitkannya dengan makna proklamasi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Setiap tahun kita memperingati 17 Agustus. Apa sebenarnya yang kita peringati?"',
          '"Guru menyampaikan tujuan: mengevaluasi makna proklamasi sebagai puncak perjuangan bangsa."'],
         ['Murid mengamati foto dan menyampaikan pendapat tentang makna peringatan kemerdekaan.',
          'Murid mengaitkan peringatan itu dengan peristiwa yang sudah dipelajari.'],
         '(kewargaan, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 5 — Menganalisis data: murid menganalisis nilai-nilai proklamasi (persatuan, keberanian, pengorbanan) dari kisah para tokoh.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Nilai apa yang ditunjukkan Sukarno, Hatta, dan para pemuda dalam peristiwa ini?"',
          '"Guru membimbing murid mengaitkan nilai sejarah dengan kehidupan masa kini."'],
         ['Murid menganalisis nilai-nilai yang terkandung dalam peristiwa proklamasi.',
          'Murid memberikan contoh penerapan nilai itu di sekolah dan masyarakat.'],
         '(penalaran kritis, kewargaan)'),
        (20, 'Sintaks 6 — Mengomunikasikan hasil: kelompok mempresentasikan pameran mini "Detik-Detik Proklamasi" (garis waktu + foto + teks).',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan pameran mini kalian: garis waktu, foto, dan penjelasan tiap peristiwa."',
          '"Guru memandu kelas menilai pameran tiap kelompok."'],
         ['Murid mempresentasikan pameran mini kelompoknya.',
          'Murid lain memberikan masukan dan menilai pameran teman.'],
         '(komunikasi, kolaborasi, kreativitas)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: sebagai generasi penerus, apa komitmen kalian menjaga kemerdekaan?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen menjaga kemerdekaan di jurnal refleksi.'],
         '(kemandirian, kewargaan, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang makna kemerdekaan bagi murid.',
             'Asesmen Formatif: LKPD penelitian sejarah peristiwa Rengasdengklok dan rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus tentang proklamasi.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengetahuan dan pengalaman kalian. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Menurut kalian, apa arti kemerdekaan bagi bangsa Indonesia? Jelaskan dengan kata-kata kalian sendiri.',
          'Pernahkah kalian mendengar tentang peristiwa Rengasdengklok? Apa yang kalian ketahui tentang peristiwa itu?',
          'Mengapa proklamasi kemerdekaan dibacakan pada 17 Agustus 1945, bukan pada tanggal lain? Sampaikan dugaan kalian.']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Menyelidiki Peristiwa Rengasdengklok', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: XI  Tanggal: __________')
doc.add_paragraph('Tujuan: Menyelidiki perbedaan pandangan golongan tua dan golongan muda serta peristiwa Rengasdengklok melalui penelitian sejarah (heuristik, kritik sumber, interpretasi).')
doc.add_paragraph('Sumber yang tersedia: kutipan buku teks tentang Rengasdengklok, foto arsip para pemuda dan Sukarno-Hatta, kesaksian pelaku, dan garis waktu Agustus 1945.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Kumpulkan sumber tentang peristiwa Rengasdengklok dari buku teks dan arsip digital, lalu catat asal tiap sumber pada tabel analisis sumber.',
          'Bandingkan dua versi peristiwa Rengasdengklok dan catat persamaan serta perbedaannya.',
          'Tafsirkan motif golongan muda menculik Sukarno-Hatta ke Rengasdengklok dan hasil perundingan di sana.',
          'Susun kronologi peristiwa 14–17 Agustus 1945 berdasarkan sumber yang sudah dikritik.',
          'Tuliskan kesimpulan kelompok dan siapkan presentasi rekonstruksi peristiwa.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Sumber', 'Isi pokok', 'Dapat dipercaya? (alasan)'])
for i in range(1, 5):
    _cell_text(lkpd.cell(i, 0), str(i))
    _cell_text(lkpd.cell(i, 1), '...')
    _cell_text(lkpd.cell(i, 2), '...')
    _cell_text(lkpd.cell(i, 3), '...')
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan sumber yang kalian kumpulkan, apa motif utama golongan muda mendesak proklamasi segera dibacakan?',
          'Apa yang disepakati dalam perundingan di Rengasdengklok, dan bagaimana kesepakatan itu memengaruhi pelaksanaan proklamasi?',
          'Tuliskan penilaian kalian: apakah peristiwa Rengasdengklok mempercepat atau justru membahayakan proklamasi? Jelaskan dengan bukti dari sumber.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan kritik sumber', 'Membedakan sumber primer dan sekunder serta menguji keabsahannya dengan koroborasi', 'Membedakan sumber primer dan sekunder tetapi koroborasi kurang', 'Sulit membedakan jenis sumber', 'Tidak dapat mengkritik sumber'],
    ['Ketepatan analisis data', 'Analisis data benar, lengkap, dan disertai alasan', 'Analisis data benar tetapi kurang lengkap', 'Analisis data sebagian benar', 'Tidak dapat menganalisis data'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan sejarah.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Golongan muda mendesak agar proklamasi segera dibacakan tanpa menunggu PPKI karena mereka khawatir ....',
     ['Jepang akan membatalkan janji kemerdekaannya dan Sekutu keburu mendarat',
      'golongan tua akan mengubah isi teks proklamasi',
      'para pemuda tidak dilibatkan dalam sidang PPKI',
      'Sukarno dan Hatta akan ditangkap oleh tentara Jepang']),
    ('Perhatikan pernyataan berikut: (1) Sukarno dan Hatta dibawa ke Rengasdengklok; (2) Ahmad Soebardjo menjemput Sukarno-Hatta kembali ke Jakarta; (3) Teks proklamasi dirumuskan di rumah Laksamana Maeda; (4) Teks proklamasi dibacakan di Pegangsaan Timur 56. Urutan kronologis yang benar adalah ....',
     ['(1), (2), (4), (3)', '(1), (2), (3), (4)', '(2), (1), (3), (4)', '(3), (1), (2), (4)']),
    ('Seorang murid menyimpulkan bahwa proklamasi kemerdekaan adalah hasil perjuangan golongan muda saja. Penilaian yang paling tepat terhadap kesimpulan itu adalah ....',
     ['Benar, karena golongan tualah yang menunda-nunda proklamasi',
      'Salah, karena proklamasi merupakan hasil kerja sama golongan tua dan golongan muda dengan peran yang saling melengkapi',
      'Benar, karena hanya golongan muda yang berani menghadapi Jepang',
      'Salah, karena proklamasi sepenuhnya merupakan pemberian Jepang']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: pada Agustus 1945, golongan tua ingin proklamasi dibacakan melalui PPKI sesuai prosedur, sedangkan golongan muda menuntut proklamasi segera dibacakan atas nama bangsa Indonesia sendiri. Analisislah perbedaan pandangan kedua golongan ini: apa dasar pemikiran masing-masing, apa risiko dari tiap pilihan, dan mengapa kesepakatan akhirnya justru memperkuat proklamasi?',
          'Studi kasus: sebuah sekolah akan menggelar pameran "Detik-Detik Proklamasi" untuk memperingati 17 Agustus. Evaluasilah rancangan pameran yang hanya menampilkan foto Sukarno membacakan teks proklamasi tanpa menampilkan peran golongan muda dan Rengasdengklok, lalu susunlah rekomendasi perbaikan agar pameran itu menyajikan sejarah proklamasi secara utuh dan jujur.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['A — Jepang akan membatalkan janji kemerdekaannya dan Sekutu keburu mendarat (golongan muda khawatir kemerdekaan menjadi hadiah Jepang atau didahului Sekutu).',
          'B — (1), (2), (3), (4) (penculikan ke Rengasdengklok, penjemputan oleh Ahmad Soebardjo, perumusan teks di rumah Maeda, lalu pembacaan teks).',
          'B — proklamasi merupakan hasil kerja sama golongan tua dan golongan muda dengan peran yang saling melengkapi.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji pemahaman motif golongan muda berdasarkan konteks Agustus 1945. Soal 2 menguji kemampuan menyusun kronologi peristiwa proklamasi secara tepat. Soal 3 menguji kemampuan mengevaluasi kesimpulan sejarah dan menghargai peran berbagai pihak — murid yang menjawab benar menunjukkan pemahaman relasional, bukan sekadar hafalan peristiwa.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan peristiwa, tokoh, dan makna secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi berbagai sudut pandang, dan merumuskan rekomendasi yang dapat diterapkan.')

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
