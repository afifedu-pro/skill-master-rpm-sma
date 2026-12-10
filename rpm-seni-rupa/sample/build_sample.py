#!/usr/bin/env python3
"""Build contoh RPM Seni Rupa SMA Fase E (Skill Master RPM SMA v1.0).
Sub-materi: Unsur rupa (RUP-01) — 4 TP,
4 pertemuan @ 2 JP (45 menit), model Discovery Learning, konteks pengamatan
unsur rupa (garis, bentuk, warna, tekstur, ruang, gelap-terang) pada
benda-benda di sekitar dan karya seni rupa.
TP dibaca dari references/tp-cache.json (sumber tunggal).
Jalankan: python3 build_sample.py  ->  RPM-Seni-Rupa-X-Unsur-Rupa.docx
Lalu verifikasi: python3 ../references/cek_layout.py RPM-Seni-Rupa-X-Unsur-Rupa.docx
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
OUT = os.path.join(BASE, 'RPM-Seni-Rupa-X-Unsur-Rupa.docx')

SUB = 'Unsur rupa'
MAT = 'RUP-01'
TOPIK = 'Unsur Rupa, Prinsip Desain, dan Gaya Seni Rupa'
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
MODEL = 'Discovery Learning'
DIMENSI = ['Keimanan dan Ketakwaan kepada Tuhan Yang Maha Esa', 'Kewargaan',
           'Penalaran Kritis', 'Kreativitas', 'Kolaborasi', 'Kemandirian',
           'Kesehatan', 'Komunikasi']
DIM_PILIH = {'Penalaran Kritis', 'Kolaborasi', 'Komunikasi'}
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
        ('Satuan Pendidikan', SEKOLAH), ('Mata Pelajaran', 'Seni Rupa'),
        ('Kelas / Fase', f'{KELAS} / {FASE}'), ('Alokasi Waktu', alokasi),
        ('Topik', TOPIK), ('Sub-Materi Esensial', SUB),
        ('Rujukan Buku', 'Buku X Bab I — Mendalami Unsur, Prinsip, dan Gaya Seni Rupa dan Desain')]):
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
_cell_text(t.cell(3, 2), 'Pembelajaran memakai model Discovery Learning: murid distimulasi dengan foto benda dan karya di sekitar, merumuskan masalah tentang unsur rupa yang tampak, mengumpulkan data lewat pengamatan dan dokumentasi foto, mengolah data dengan mengelompokkan unsur rupa, membuktikan dugaan lewat analisis karya, lalu menyimpulkan konsep unsur rupa dan menerapkannya dalam sketsa sederhana. Guru memfasilitasi dengan pertanyaan pemantik, contoh karya, dan umpan balik, serta membedakan dukungan berdasarkan kesiapan murid.')
_cell_text(t.cell(4, 1), 'Kemitraan Pembelajaran')
_cell_text(t.cell(4, 2), 'Kerja sama dengan seniman atau perajin setempat untuk penguatan pengamatan unsur rupa pada karya nyata; orang tua dilibatkan lewat tugas foto unsur rupa pada benda di lingkungan rumah; narasumber seniman setempat bila memungkinkan.')
_cell_text(t.cell(5, 1), 'Lingkungan Pembelajaran')
_cell_text(t.cell(5, 2), 'Ruang kelas yang ditata sebagai studio pengamatan (area pajang karya dan area kerja kelompok); sudut alat berisi contoh karya, kertas gambar, pensil, dan pewarna; suasana aman untuk mengamati, mencoba, dan memperbaiki; kegiatan pengamatan lapangan dilakukan di lingkungan sekolah yang aman dan terawasi.')
_cell_text(t.cell(6, 1), 'Pemanfaatan Digital')
_cell_text(t.cell(6, 2), 'Dokumentasi foto benda dan karya dengan gawai untuk analisis unsur rupa, pengolahan data pengamatan dengan spreadsheet, serta presentasi hasil pengamatan lewat slide dan poster digital.')
_cell_text(t.cell(7, 0), 'Asesmen Pembelajaran')
_cell_text(t.cell(7, 1), 'Detail Asesmen')
_cell_text(t.cell(7, 2), 'Asesmen Awal: pertanyaan pemantik tentang benda di sekitar yang paling menarik secara visual (Lampiran 1). Asesmen Formatif: LKPD identifikasi unsur rupa serta rubrik observasi kinerja kelompok di setiap pertemuan (Lampiran 2). Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus unsur rupa di pertemuan terakhir (Lampiran 3).')
t.cell(2, 0).merge(t.cell(6, 0))
for row in t.rows:
    for c in row.cells:
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_paragraph('Target Profil Lulusan yang dibangun: Penalaran Kritis (mengidentifikasi dan menganalisis unsur rupa pada benda dan karya), Kolaborasi (bekerja dalam kelompok pengamatan dan pembuatan sketsa), dan Komunikasi (menyampaikan hasil analisis unsur rupa secara runtut dengan kosakata seni rupa yang tepat).')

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

activity_table('Pertemuan 1 (P1 2 JP) — Mengamati Unsur Rupa di Sekitar Kita', [
    ('Kegiatan Pendahuluan', [
        (15, 'Sintaks 1 — Stimulasi: guru menampilkan foto benda-benda di sekitar sekolah (daun, batu, kain batik, pagar besi) dan karya Affandi, menyampaikan tujuan pembelajaran, dan memimpin apersepsi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Anak-anak, perhatikan foto-foto ini. Apa yang membuat daun ini menarik dilihat? Apa yang membuat lukisan Affandi ini terasa hidup?"',
          '"Guru mengaitkan jawaban murid dengan unsur rupa: garis, bentuk, warna, tekstur, ruang, dan gelap-terang."'],
         ['Murid mengamati foto dan menyampaikan dugaan awal tentang hal yang membuat benda dan karya itu menarik.',
          'Murid berdiskusi tentang pengalaman melihat benda atau karya yang berkesan secara visual.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 2 — Identifikasi masalah: murid merumuskan pertanyaan tentang unsur rupa yang tampak pada benda di sekitar.',
         'MEMAHAMI — BERKESADARAN',
         ['"Tuliskan pertanyaan kalian: unsur rupa apa saja yang ada pada benda-benda di sekitar kita, dan bagaimana cara mengenalinya?"',
          '"Guru membimbing murid menyusun rumusan masalah yang dapat diselidiki lewat pengamatan."'],
         ['Murid merumuskan pertanyaan penyelidikan secara berkelompok.',
          'Murid memilih satu rumusan masalah untuk diselidiki lebih lanjut.'],
         '(penalaran kritis, kolaborasi)'),
        (40, 'Sintaks 3 — Pengumpulan data: murid mengamati benda-benda di lingkungan sekolah, memotret, dan mencatat unsur rupa yang ditemukan pada LKPD.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Amati benda-benda di sekitar sekolah ini. Foto dan catat unsur rupa apa saja yang kalian temukan pada tiap benda."',
          '"Guru berkeliling, mengamati pengamatan murid, dan memberi umpan balik tentang cara mencatat unsur rupa."'],
         ['Murid mengamati benda di lingkungan sekolah dan mendokumentasikan dengan foto.',
          'Murid mencatat unsur rupa (garis, bentuk, warna, tekstur, ruang, gelap-terang) pada LKPD.'],
         '(kolaborasi, kemandirian)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan unsur rupa yang paling sering ditemukan; asesmen formatif (exit ticket) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Unsur rupa apa yang paling sering kalian temukan hari ini? Beri satu contoh bendanya."',
          '"Guru memberikan exit ticket: sebutkan tiga unsur rupa beserta contoh bendanya."'],
         ['Murid menyampaikan kesimpulan dan mengerjakan exit ticket.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 2 (P2 2 JP) — Fungsi Unsur Rupa dalam Karya', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Stimulasi: guru menampilkan dua foto karya (lukisan Affandi dan foto kain batik) dan mengulas kesimpulan pertemuan 1.',
         'MEMAHAMI — BERKESADARAN',
         ['"Masih ingat unsur rupa yang kita temukan kemarin? Perhatikan dua karya ini. Apa bedanya kesan yang ditimbulkan garis pada keduanya?"',
          '"Guru mengaitkan jawaban murid dengan fungsi tiap unsur rupa."'],
         ['Murid mengamati karya dan menjelaskan unsur rupa yang tampak pada tiap karya.',
          'Murid menyampaikan dugaan tentang fungsi garis, warna, dan tekstur pada karya.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (25, 'Sintaks 3 (lanjutan) — Pengumpulan data: murid mengumpulkan contoh fungsi tiap unsur rupa dari karya yang diamati.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Carilah contoh: garis apa yang membuat karya ini terasa dinamis? Warna apa yang membuat karya ini terasa tenang?"',
          '"Guru memeriksa catatan tiap kelompok dan meluruskan penamaan unsur yang keliru."'],
         ['Murid mengumpulkan contoh fungsi tiap unsur rupa dari karya yang diamati.',
          'Murid mencatat contoh fungsi unsur pada tabel pengamatan LKPD.'],
         '(penalaran kritis, kolaborasi)'),
        (25, 'Sintaks 4 — Pengolahan data: murid mengelompokkan unsur rupa berdasarkan fungsinya dalam membentuk kesan visual.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Kelompokkan temuan kalian: unsur mana yang membentuk kesan gerak, mana yang membentuk kesan tenang, mana yang membentuk kesan kasar?"',
          '"Guru membimbing murid menyusun peta pengelompokan unsur rupa."'],
         ['Murid mengelompokkan unsur rupa berdasarkan fungsinya dalam membentuk kesan visual.',
          'Murid menyusun peta pengelompokan unsur rupa pada LKPD.'],
         '(penalaran kritis, kolaborasi)'),
        (20, 'Sintaks 5 — Pembuktian: murid membuktikan dugaan fungsi unsur rupa dengan membandingkan dua karya yang berbeda.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Buktikan dugaan kalian: bandingkan garis pada lukisan Affandi dan garis pada kain batik. Apakah fungsinya sama?"',
          '"Guru meminta tiap kelompok mempresentasikan bukti perbandingannya."'],
         ['Murid membandingkan penggunaan unsur rupa pada dua karya yang berbeda.',
          'Murid mempresentasikan bukti perbandingan di depan kelas.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan fungsi tiap unsur rupa; asesmen formatif (kuis singkat) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Sebutkan fungsi garis dan warna pada karya yang kalian analisis hari ini."',
          '"Guru memberikan kuis singkat: mencocokkan unsur rupa dengan fungsinya."'],
         ['Murid menyampaikan kesimpulan dan mengerjakan kuis singkat.',
          'Murid menuliskan satu hal yang masih membingungkan di jurnal refleksi.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 3 (P3 2 JP) — Membandingkan Unsur Rupa dan Membuat Sketsa', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Stimulasi: guru menampilkan rendisi karya seniman ternama dan mengulas peta pengelompokan unsur rupa pertemuan 2.',
         'MEMAHAMI — BERKESADARAN',
         ['"Perhatikan rendisi karya ini. Unsur rupa apa yang paling menonjol, dan mengapa senimannya memilih unsur itu?"',
          '"Guru menyampaikan tujuan: menerapkan unsur rupa yang dipilih dalam sketsa sederhana."'],
         ['Murid mengamati rendisi karya dan menyampaikan dugaan tentang unsur rupa yang menonjol.',
          'Murid mengulas peta pengelompokan unsur rupa yang dibuat pertemuan lalu.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 4 (lanjutan) — Pengolahan data: murid menyusun peta klasifikasi unsur rupa berdasarkan hasil pengamatan dua pertemuan.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Lengkapi peta klasifikasi kalian dengan contoh benda dan karya untuk tiap unsur rupa."',
          '"Guru memeriksa peta klasifikasi tiap kelompok dan memberi masukan."'],
         ['Murid menyusun peta klasifikasi unsur rupa dengan contoh benda dan karya.',
          'Murid mempresentasikan peta klasifikasi kelompoknya secara singkat.'],
         '(penalaran kritis, komunikasi)'),
        (25, 'Sintaks 5 (lanjutan) — Pembuktian: murid menganalisis fungsi unsur rupa pada karya pilihan kelompok dan membuktikan kesimpulannya.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Pilih satu karya. Analisis fungsi unsur rupanya dan buktikan dengan menunjuk bagian karyanya."',
          '"Guru membimbing murid menghubungkan fungsi unsur dengan kesan visual karya."'],
         ['Murid menganalisis fungsi unsur rupa pada karya pilihan kelompok.',
          'Murid membuktikan analisisnya dengan menunjuk bagian karya yang relevan.'],
         '(penalaran kritis, kolaborasi)'),
        (25, 'Sintaks 6 — Generalisasi: murid membuat sketsa sederhana dengan menerapkan unsur rupa yang dipilih.',
         'MENGAPLIKASI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Buatlah sketsa sederhana dari benda di sekitar kalian dengan menonjolkan satu unsur rupa yang kalian pilih. Mengapa unsur itu kalian pilih?"',
          '"Guru memastikan tiap kelompok menerapkan unsur rupa yang dipilih dan bekerja dengan bahan yang tersedia."'],
         ['Murid membuat sketsa sederhana dengan menerapkan unsur rupa yang dipilih.',
          'Murid mencatat alasan pemilihan unsur rupa pada sketsanya.'],
         '(kreativitas, kolaborasi, kemandirian)'),
    ]),
    ('Kegiatan Penutup', [
        (10, 'Penutup: murid menyimpulkan cara menerapkan unsur rupa dalam sketsa; asesmen formatif (refleksi tertulis) 5 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Apa yang berubah dari pemahaman kalian tentang unsur rupa setelah membuat sketsa tadi?"',
          '"Guru meminta murid menuliskan refleksi dan satu pertanyaan lanjutan."'],
         ['Murid menyampaikan kesimpulan dan menuliskan refleksi di jurnal.',
          'Murid mengajukan pertanyaan lanjutan untuk pertemuan berikutnya.'],
         '(penalaran kritis, kemandirian)'),
    ]),
])

activity_table('Pertemuan 4 (P4 2 JP) — Presentasi Sketsa dan Asesmen Sumatif', [
    ('Kegiatan Pendahuluan', [
        (10, 'Sintaks 1 — Stimulasi: guru menampilkan sketsa murid dari pertemuan lalu dan mengaitkannya dengan unsur rupa; menyampaikan tujuan evaluasi.',
         'MEMAHAMI — BERKESADARAN',
         ['"Hari ini kita mempresentasikan sketsa. Unsur rupa apa yang akan kalian tonjolkan saat menjelaskan sketsa kalian?"',
          '"Guru menyampaikan tujuan: mengevaluasi pemahaman unsur rupa lewat sketsa dan asesmen sumatif."'],
         ['Murid mengamati sketsa dan menyampaikan rencana presentasi kelompoknya.',
          'Murid memeriksa kondisi sketsa dan alat presentasi.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Inti', [
        (20, 'Sintaks 6 (lanjutan) — Generalisasi: kelompok mempresentasikan sketsa dan menjelaskan penerapan unsur rupa yang dipilih.',
         'MEREFLEKSI — BERMAKNA, MENGGEMBIRAKAN',
         ['"Presentasikan sketsa kalian: unsur rupa apa yang kalian tonjolkan dan mengapa? Kelompok lain silakan menanggapi."',
          '"Guru memandu kelas menilai presentasi tiap kelompok."'],
         ['Murid mempresentasikan sketsa dan menjelaskan penerapan unsur rupa yang dipilih.',
          'Murid lain memberikan tanggapan dan saran perbaikan.'],
         '(komunikasi, kolaborasi)'),
        (20, 'Sintaks 5 — Pembuktian: murid mengevaluasi sketsa teman berdasarkan penerapan unsur rupa dan memberi umpan balik.',
         'MENGAPLIKASI — BERMAKNA',
         ['"Nilai sketsa teman kalian: apakah unsur rupa yang dipilih sudah tampak jelas? Apa buktinya?"',
          '"Guru menegaskan kriteria penilaian sketsa berdasarkan unsur rupa."'],
         ['Murid mengevaluasi sketsa teman berdasarkan penerapan unsur rupa.',
          'Murid memberikan umpan balik yang spesifik dan membangun.'],
         '(penalaran kritis, komunikasi)'),
    ]),
    ('Kegiatan Penutup', [
        (40, 'Penutup: asesmen sumatif 30 menit (soal pilihan ganda HOTS dan esai studi kasus, Lampiran 3), lalu refleksi dan tindak lanjut 10 menit.',
         'MEREFLEKSI — BERKESADARAN',
         ['"Kerjakan asesmen sumatif dengan jujur dan teliti. Waktu 30 menit."',
          '"Guru menutup dengan refleksi: apa komitmen kalian untuk terus mengamati unsur rupa di sekitar?"'],
         ['Murid mengerjakan asesmen sumatif secara mandiri.',
          'Murid menuliskan komitmen pengamatan di jurnal refleksi.'],
         '(kemandirian, penalaran kritis)'),
    ]),
])

# ---------------- lampiran ----------------
doc.add_heading('C. Lampiran Asesmen', level=1)
app_num = fresh_num_id(doc, ABS_DEC)
for item in ['Asesmen Awal: pertanyaan pemantik tentang benda di sekitar yang paling menarik secara visual.',
             'Asesmen Formatif: LKPD identifikasi unsur rupa serta rubrik observasi kinerja kelompok.',
             'Asesmen Sumatif: soal pilihan ganda HOTS dan esai studi kasus unsur rupa.']:
    list_para(doc, item, app_num)

doc.add_heading('Lampiran 1: Asesmen Awal', level=2)
doc.add_paragraph('Jawablah pertanyaan berikut secara jujur berdasarkan pengalaman kalian sehari-hari. Jawaban ini membantu guru mengetahui pemahaman awal kalian.')
q1_num = fresh_num_id(doc, ABS_DEC)
for q in ['Benda apa di sekitar rumah atau sekolah kalian yang paling menarik dilihat? Apa yang membuat benda itu menarik menurut kalian?',
          'Pernahkah kalian melihat lukisan atau karya seni rupa? Unsur apa yang paling kalian ingat dari karya itu, dan mengapa?',
          'Menurut kalian, mengapa dua benda yang sama-sama berwarna merah dapat menimbulkan kesan yang berbeda? Jelaskan dugaan kalian.']:
    list_para(doc, q, q1_num)

doc.add_heading('Lampiran 2: Asesmen Formatif', level=2)
doc.add_heading('LKPD — Mengidentifikasi Unsur Rupa pada Benda di Sekitar', level=3)
doc.add_paragraph('Kelompok: ______  Anggota: ________________________________________  Kelas: X  Tanggal: __________')
doc.add_paragraph('Tujuan: Mengidentifikasi unsur rupa (garis, bentuk, warna, tekstur, ruang, dan gelap-terang) pada benda-benda di lingkungan sekolah melalui pengamatan dan dokumentasi foto.')
doc.add_paragraph('Alat dan bahan: gawai untuk memotret, kertas gambar, pensil, dan pewarna.')
doc.add_paragraph('Langkah kerja:')
lk_num = fresh_num_id(doc, ABS_DEC)
for s in ['Kelompok memilih tiga benda di lingkungan sekolah yang menarik secara visual, lalu memotret tiap benda dari sudut yang paling menunjukkan unsur rupanya.',
          'Pengamat mencatat unsur rupa yang tampak pada tiap benda (garis, bentuk, warna, tekstur, ruang, gelap-terang) pada tabel pengamatan.',
          'Kelompok mendiskusikan fungsi tiap unsur rupa dalam membentuk kesan visual benda yang diamati.',
          'Kelompok membandingkan unsur rupa pada dua benda yang berbeda dan mencatat perbedaannya.',
          'Tuliskan kesimpulan tentang unsur rupa yang paling menonjol pada tiap benda dan alasan pemilihannya.']:
    list_para(doc, s, lk_num)
lkpd = doc.add_table(rows=5, cols=4)
lkpd.style = 'Table Grid'
_header_row(lkpd, ['No', 'Benda yang diamati', 'Unsur rupa yang tampak', 'Fungsi unsur dalam kesan visual'])
for i in range(1, 5):
    _cell_text(lkpd.cell(i, 0), str(i))
    _cell_text(lkpd.cell(i, 1), '...')
    _cell_text(lkpd.cell(i, 2), '...')
    _cell_text(lkpd.cell(i, 3), '...')
doc.add_paragraph('Pertanyaan analisis:')
an_num = fresh_num_id(doc, ABS_DEC)
for q in ['Berdasarkan tabel pengamatan, bagaimana pengaruh garis terhadap kesan visual benda yang kalian amati? Jelaskan dengan data kalian.',
          'Warna seperti apa yang menghasilkan kesan paling tenang menurut pengamatan kelompok kalian? Beri contoh bendanya.',
          'Tuliskan dua hal yang perlu kalian perbaiki dalam cara mengidentifikasi unsur rupa, dan latihan apa yang akan kalian lakukan untuk memperbaikinya.']:
    list_para(doc, q, an_num)

doc.add_heading('Rubrik Observasi Kinerja Kelompok (skala 1–4)', level=3)
rub = doc.add_table(rows=5, cols=5)
rub.style = 'Table Grid'
_header_row(rub, ['Indikator', '4 (Sangat Baik)', '3 (Baik)', '2 (Cukup)', '1 (Kurang)'])
for i, row in enumerate([
    ['Kerja sama', 'Semua anggota berperan aktif dan saling membantu', 'Sebagian besar anggota berperan aktif', 'Hanya beberapa anggota yang bekerja', 'Kelompok tidak bekerja sama'],
    ['Komunikasi', 'Menyampaikan gagasan dengan jelas dan mendengarkan teman', 'Menyampaikan gagasan dengan cukup jelas', 'Jarang menyampaikan gagasan', 'Tidak berkomunikasi dalam kelompok'],
    ['Ketepatan identifikasi unsur rupa', 'Unsur rupa diidentifikasi dengan benar dan lengkap', 'Unsur rupa diidentifikasi dengan benar, kadang perlu diingatkan', 'Unsur rupa sering salah diidentifikasi', 'Unsur rupa tidak diidentifikasi dengan benar'],
    ['Ketelitian dokumentasi', 'Foto dan catatan pengamatan lengkap, runtut, dan jelas', 'Foto dan catatan pengamatan cukup lengkap', 'Foto dan catatan pengamatan tidak lengkap', 'Tidak mendokumentasikan pengamatan'],
], start=1):
    for j, t in enumerate(row):
        _cell_text(rub.cell(i, j), t)

# ---------------- Lampiran 3: sumatif ----------------
doc.add_heading('Lampiran 3: Asesmen Sumatif', level=2)
doc.add_paragraph('Petunjuk: pilihlah satu jawaban yang paling tepat untuk soal pilihan ganda, dan jawablah soal esai dengan uraian yang jelas dan disertai alasan.')
pg_num = fresh_num_id(doc, ABS_DEC)
PG = [
    ('Dua lukisan ditampilkan di kelas. Lukisan A didominasi garis-garis diagonal yang tajam dan warna merah menyala, sedangkan lukisan B didominasi garis-garis horizontal yang lembut dan warna biru pucat. Kesimpulan yang paling tepat tentang kesan visual kedua lukisan itu adalah ....',
     ['Lukisan A menimbulkan kesan tenang dan lukisan B menimbulkan kesan dinamis',
      'Lukisan A menimbulkan kesan dinamis dan tegang, sedangkan lukisan B menimbulkan kesan tenang dan damai',
      'Kedua lukisan menimbulkan kesan yang sama karena sama-sama memakai garis dan warna',
      'Lukisan A dan B tidak dapat dibandingkan karena memakai warna yang berbeda']),
    ('Sebuah kelompok membuat poster kampanye kebersihan lingkungan. Mereka memakai huruf besar berwarna kuning di atas latar biru gelap dan gambar tempat sampah yang kontras. Unsur rupa yang paling menentukan keterbacaan pesan poster itu dan alasannya adalah ....',
     ['Tekstur, karena permukaan poster yang kasar menarik perhatian pembaca',
      'Warna dan gelap-terang, karena kontras yang kuat antara huruf kuning dan latar biru gelap membuat pesan mudah dibaca',
      'Ruang, karena poster yang besar selalu mudah dibaca',
      'Bentuk, karena bentuk tempat sampah lebih penting daripada warna hurufnya']),
    ('Data pengamatan tiga kelompok terhadap sebuah patung di taman sekolah dicatat sebagai berikut. Kelompok 1 mencatat bentuk patung yang besar dan tekstur kasar; kelompok 2 mencatat ruang di sekitar patung yang lapang; kelompok 3 mencatat bayangan patung yang berubah sepanjang hari. Kesimpulan yang paling tepat dari data gabungan ini adalah ....',
     ['Hanya kelompok 1 yang benar karena bentuk dan tekstur adalah unsur yang paling penting',
      'Ketiga kelompok saling melengkapi karena bentuk, tekstur, ruang, dan gelap-terang sama-sama membentuk kesan visual patung',
      'Hanya kelompok 3 yang benar karena bayangan adalah satu-satunya unsur yang berubah',
      'Data ketiga kelompok bertentangan sehingga tidak dapat disimpulkan']),
]
for soal, opsi in PG:
    list_para(doc, soal, pg_num)
    for j, o in enumerate(opsi):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-18)
        p.add_run('abcd'[j] + '. ' + o)
es_num = fresh_num_id(doc, ABS_DEC)
for q in ['Studi kasus: sekolah kalian akan membuat mural di dinding kantin dengan tema "Sekolahku Bersih dan Hijau". Kelompok kalian diminta merancang mural itu. Analisislah situasi ini: unsur rupa apa saja yang sebaiknya ditonjolkan dalam mural tersebut agar pesannya sampai pada murid, dan bagaimana kalian menerapkannya dalam rancangan sketsa mural?',
          'Studi kasus: sebuah pameran karya murid menampilkan dua sketsa pemandangan. Sketsa pertama memakai garis-garis halus dan warna-warna pucat, sedangkan sketsa kedua memakai garis-garis tebal dan warna-warna kontras. Evaluasilah kedua sketsa itu dari sudut pandang fungsi unsur rupa, lalu susunlah rekomendasi perbaikan agar masing-masing sketsa lebih kuat menyampaikan kesan yang dimaksud pembuatnya.']:
    list_para(doc, q, es_num)

doc.add_heading('Kunci Jawaban', level=3)
key_num = fresh_num_id(doc, ABS_DEC)
for k in ['B — Lukisan A menimbulkan kesan dinamis dan tegang, sedangkan lukisan B menimbulkan kesan tenang dan damai.',
          'B — Warna dan gelap-terang, karena kontras yang kuat antara huruf kuning dan latar biru gelap membuat pesan mudah dibaca.',
          'B — Ketiga kelompok saling melengkapi karena bentuk, tekstur, ruang, dan gelap-terang sama-sama membentuk kesan visual patung.']:
    list_para(doc, k, key_num)
doc.add_paragraph('Pembahasan: Soal 1 menguji analisis fungsi garis dan warna dalam membentuk kesan visual karya. Soal 2 menguji penerapan unsur rupa (warna dan gelap-terang) pada situasi nyata pembuatan poster. Soal 3 menguji penalaran berbasis data: murid yang menjawab benar menunjukkan pemahaman bahwa beberapa unsur rupa bekerja bersama membentuk kesan visual suatu karya — sikap ilmiah yang penting dalam analisis karya seni rupa.')
doc.add_paragraph('Rubrik esai (SOLO Taxonomy): Prestructural (0) — jawaban tidak relevan atau kosong; Unistructural (1) — menyebut satu konsep yang relevan; Multistructural (2) — menyebut beberapa konsep tetapi belum terhubung; Relational (3) — menghubungkan unsur rupa, fungsi, dan kesan visual secara koheren; Extended Abstract (4) — menganalisis kasus, mengevaluasi solusi, dan merumuskan rekomendasi yang dapat diterapkan.')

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
