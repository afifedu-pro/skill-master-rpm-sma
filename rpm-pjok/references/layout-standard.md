# STANDAR LAYOUT RPM — PJOK SMA Fase E/F (Skill Master RPM SMA v1.0)
Standar layout ini WAJIB diterapkan pada setiap dokumen RPM yang dibuat.
Diadaptasi dari standar layout SMP (Skill Master RPM v1.7): seluruh aturan
layout dipertahankan, yang berubah hanya **1 JP = 45 menit** (bukan 40 menit)
dan **Kelas / Fase memakai Fase E** (Kelas X) **atau Fase F** (Kelas XI/XII) — serta "Murid" tetap dipakai.

## Referensi visual
- Bila guru punya dokumen contoh standar sendiri, lampirkan di folder skill ini dan sebutkan jalurnya di sini; bila tidak ada, ikuti aturan di bawah ini saja.

## Aturan struktur dokumen
1. Judul: "RENCANA PEMBELAJARAN" saja — tanpa topik di belakangnya. (Topik tetap ada di tabel identitas sebagai baris "Topik".)
2. Tabel identitas: TEPAT 2 kolom dan TEPAT 7 baris — TANPA warna tabel:
   - Kolom 1 = label, kolom 2 = nilai. Tanpa baris header.
   - Baris-barisnya BERURUTAN: "Satuan Pendidikan", "Mata Pelajaran", "Kelas / Fase", "Alokasi Waktu", "Topik", "Sub-Materi Esensial", "Rujukan Buku".
   - TANPA shading/fill pada sel mana pun (tidak ada w:shd dengan fill) DAN tanpa garis/border yang terlihat (semua tblBorders = none: top, left, bottom, right, insideH, insideV) — tampil bersih seperti daftar label:nilai yang rapi.
   - Teks label ditebalkan (bold), teks nilai biasa.
   - Isi nilai: Satuan Pendidikan "[nama sekolah]"; Mata Pelajaran "[nama mapel]"; Kelas / Fase "[kelas] / Fase E (Kelas X) atau Fase F (Kelas XI/XII)"; Alokasi Waktu "[n] Pertemuan ( [JP] JP @ 45 Menit )" — bila JP sama untuk semua pertemuan (mode a), [JP] satu angka saja, mis. "4 Pertemuan ( 3 JP @ 45 Menit )"; bila JP berbeda per pertemuan (mode b), [JP] diisi daftar JP dipisah koma sesuai urutan pertemuan, mis. "4 Pertemuan ( 2, 3, 2, 3 JP @ 45 Menit )"; Topik "[topik]"; Sub-Materi Esensial "[sub-materi]"; Rujukan Buku "[Kelas X Bab … — …]" — rujukan khusus kelas dari sub-materi yang dipilih (bila tidak ada bab khusus, tulis "[Kelas X — tidak ada bab khusus]", "[Kelas XI — tidak ada bab khusus]", atau "[Kelas XII — tidak ada bab khusus]" sesuai kelasnya).
   - Tabel ini diletakkan tepat setelah paragraf judul, sebelum "Capaian Pembelajaran".
   - Pola kode python-docx yang WAJIB dipakai (buat tabel, isi label bold + nilai, matikan semua border, lalu pindahkan ke setelah judul — add_table menaruh tabel di akhir dokumen):
     ```python
     from docx.oxml.ns import qn
     from docx.oxml import OxmlElement
     def _tanpa_border(table):
         tblPr = table._tbl.tblPr
         borders = OxmlElement('w:tblBorders')
         for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
             el = OxmlElement(f'w:{edge}')
             el.set(qn('w:val'), 'none'); el.set(qn('w:sz'), '0')
             el.set(qn('w:space'), '0'); el.set(qn('w:color'), 'auto')
             borders.append(el)
         tblPr.append(borders)
     alokasi = f"{n_pertemuan} Pertemuan ( {jp_pertemuan[0]} JP @ 45 Menit )" if len(set(jp_pertemuan)) == 1 else f"{n_pertemuan} Pertemuan ( {', '.join(str(j) for j in jp_pertemuan)} JP @ 45 Menit )"  # jp_pertemuan = daftar JP tiap pertemuan; bila semua sama (mode a) tulis satu angka saja, bila berbeda (mode b) tulis daftar dipisah koma
     ident = doc.add_table(rows=7, cols=2)
     _tanpa_border(ident)
     for i, (label, nilai) in enumerate([
             ('Satuan Pendidikan', sekolah), ('Mata Pelajaran', mapel),
             ('Kelas / Fase', f'{kelas} / {fase}'), ('Alokasi Waktu', alokasi),  # fase = 'Fase E' bila kelas X, 'Fase F' bila kelas XI/XII
             ('Topik', topik), ('Sub-Materi Esensial', sub_materi),
             ('Rujukan Buku', rujukan_buku)]):
         ident.cell(i, 0).paragraphs[0].add_run(label).bold = True
         ident.cell(i, 1).paragraphs[0].add_run(nilai)
     judul_p._p.addnext(ident._tbl)  # pindahkan tabel ke tepat setelah paragraf judul
     ```
3. Tabel identifikasi TEPAT 3 kolom dan TEPAT 8 baris — strukturnya TETAP, jangan diubah:
   - Baris 0 — baris HEADER kolom: kolom 1 "Komponen", kolom 2 "Sub-komponen", kolom 3 "Uraian" (latar biru profesional, teks putih tebal, seperti header tabel lainnya). **Baris header ini WAJIB ada — jangan langsung ke isian baris data.**
   - Baris 1 — kolom 1 "Identifikasi", kolom 2 "Dimensi Profil Lulusan", kolom 3: daftar 8 dimensi (yang dipilih bertanda ✅, yang tidak ☐; TANPA nomor — lihat Aturan penomoran).
   - Baris 2–6 — kolom 1 "Desain Pembelajaran" di-MERGE vertikal menaungi baris 2–6; kolom 2 masing-masing: Tujuan Pembelajaran, Praktik Pedagogis, Kemitraan Pembelajaran, Lingkungan Pembelajaran, Pemanfaatan Digital; kolom 3 isi masing-masing sub-kategori.
   - Baris 7 — kolom 1 "Asesmen Pembelajaran", kolom 2 "Detail Asesmen", kolom 3: Asesmen Awal (pertanyaan pemantik), Asesmen Formatif, Asesmen Sumatif.
   - LARANGAN: jangan menggabungkan seluruh isi Desain Pembelajaran ke dalam satu baris/sel — tiap sub-kategori WAJIB barisnya sendiri. Jangan menambah atau mengurangi baris, dan jangan mengubah urutan sub-kategori.
   - Merge vertikal kolom 1: satu panggilan `table.cell(2, 0).merge(table.cell(6, 0))`. Di XML hasilnya: baris 2 = `w:vMerge` restart, baris 3–6 = `w:vMerge` continue (tanpa val). Verifikasi merge dari RAW word/document.xml (zipfile + lxml), JANGAN dari python-docx `row.cells` — pemetaan grid-nya memetakan sel lanjutan ke `<w:tc>` pertama sehingga semua terbaca "restart" padahal merge sudah benar.
4. Tabel aktivitas per pertemuan dengan TEPAT 3 kolom: "Tahap" | "Durasi" | "Detail Kegiatan". TIDAK ada kolom "Pengalaman Belajar". Pada kolom "Tahap", gabungkan (merge) sel-sel vertikal yang berurutan dengan nilai tahap sama menjadi satu sel (misalnya satu sel "Kegiatan Inti" menaungi semua baris sintaks kegiatan inti); teks sel gabungan rata tengah vertikal dan horizontal. Kolom "Durasi" dan "Detail Kegiatan" tetap per baris sintaks.
   - **Nama tahap ditulis SEKALI, hanya di sel PERTAMA kelompok tahap — JANGAN PERNAH menulis nama tahap di setiap baris kelompok.** Bila ditulis di setiap baris, nama tahap tampil berulang ("Kegiatan Inti" 3–4 kali) — entah sebagai sel-sel terpisah tanpa merge, atau menumpuk di dalam satu sel gabungan.
   - Pola kode yang WAJIB dipakai (isi dulu Durasi + Detail per baris sintaks, tulis nama tahap sekali, BARU merge):
     ```python
     table.cell(r_awal, 0).paragraphs[0].add_run('Kegiatan Inti')  # SEKALI, di baris pertama kelompok
     table.cell(r_awal, 0).merge(table.cell(r_akhir, 0))            # lalu merge vertikal
     ```
   - **JEBAKAN python-docx (terbukti 1 Des 2026 pada dokumen IPS + Bahasa Indonesia):** `table.cell(r, 0)` dan `row.cells[0]` untuk baris lanjutan kelompok MERUJUK KEMBALI ke sel pertama (restart) — jadi menulis nama tahap "per baris" sesudah merge akan MENAMBAH paragraf baru ke sel restart yang sama, dan nama tahap tampil 3x di dalam satu sel gabungan. Jangan pernah menulis ke kolom 0 baris lanjutan, sebelum maupun sesudah merge. Sel lanjutan merge HARUS kosong.
5. Label pengalaman belajar (MEMAHAMI / MENGAPLIKASI / MEREFLEKSI) + prinsip (BERKESADARAN / BERMAKNA / MENGGEMBIRAKAN) ditulis bold-italic inline di awal tiap blok kegiatan, tepat di bawah baris "Sintak ...".
6. Setiap blok kegiatan: bullet Guru dan Murid yang detail, sertakan contoh dialog instruksi guru, akhiri dengan tag dimensi italic seperti (berpikir kritis, komunikasi, kesehatan). **Butir Guru dan Murid di tabel aktivitas WAJIB memakai bullet list Word asli — JANGAN PERNAH memakai number list di tabel aktivitas.** Penomoran di tabel aktivitas akan menyambung antar kelompok (Guru lalu Murid) dan antar pertemuan (mis. 4, 5, 6, 7, 8, 9); bullet tidak punya nomor sehingga tidak bisa menyambung. Lihat Aturan penomoran.
7. Lampiran asesmen bernomor: (1) Asesmen Awal, (2) Asesmen Formatif (LKPD tabel, rubrik matriks skala 4-1), (3) Asesmen Sumatif (soal HOTS + kunci + pembahasan; atau esai + rubrik SOLO bila dipilih). Penomoran memakai list Word asli dengan hanging indent — lihat Aturan penomoran.
   - **Daftar isi Lampiran (tiga butir di atas) HARUS mulai dari 1, dan soal di Lampiran 1 HARUS mulai dari 1.** Bila daftar isi tampil 4, 5, 6 berarti numId-nya menyambung dari daftar TP; bila soal Lampiran 1 tampil 7, 8, 9, 10 berarti menyambung dari daftar isi. Tiap kelompok memakai numId BARU sendiri — lihat DAFTAR GRUP PENOMORAN.
   - **Soal PG di Lampiran 3: nomor soal HARUS mulai dari 1 (grup sendiri, list Word bernomor dengan restart); opsi memakai HURUF a, b, c, d yang DIKETIK LANGSUNG sebagai teks biasa — BUKAN list Word (tanpa w:numPr), supaya tampil sama di semua aplikasi.** Bila soal tampil 19, 20, 21 berarti numId-nya menyambung dari grup sebelumnya. Kunci jawaban memakai numId sendiri (bukan numId soal).
8. Blok tanda tangan (pakai jawaban Langkah 0): "[Kota], [tanggal]", "Guru Mata Pelajaran", "[Nama Guru, Gelar]", "NIP. [nomor — bila ada]" atau "NIPPPK. [nomor — bila ada]" — label mengikuti yang diberikan guru di Langkah 0; baris nomor induk dihapus bila keduanya tidak ada.

## Aturan penomoran — SATU grup daftar = SATU numId baru
Aturan ini sumber kegagalan layout yang paling umum. Bila dilanggar, penomoran menyambung antar kelompok daftar (mis. dimensi 1–8 lalu TP menjadi 9, 10, 11) dan dokumen jadi tidak rapi.

- **DI TABEL AKTIVITAS: HANYA BULLET, TANPA NOMOR.** Butir Guru dan Murid di dalam tabel aktivitas (tabel pertemuan) SELALU memakai bullet list Word asli — JANGAN PERNAH memakai number list di tabel aktivitas. Satu-satunya daftar bernomor yang diizinkan adalah di LUAR tabel aktivitas: daftar TP, langkah kerja LKPD, pertanyaan analisis, nomor soal, esai, dan penomoran lampiran. (Opsi jawaban PG BUKAN daftar — hurufnya diketik langsung sebagai teks biasa, lihat Aturan 7.)
- **DAFTAR GRUP PENOMORAN — tiap grup di bawah ini memakai SATU numId BARU sendiri (fresh_num_id), tidak boleh berbagi dengan grup lain:**
  1. Daftar TP (di sel Tujuan Pembelajaran) — nomor 1..n.
  2. Bullet Guru — TIAP blok kegiatan = grup sendiri.
  3. Bullet Murid — TIAP blok kegiatan = grup sendiri.
  4. Daftar isi Lampiran (Asesmen Awal, Asesmen Formatif, Asesmen Sumatif) — nomor 1..3, SATU grup.
  5. Daftar pertanyaan/soal di Lampiran 1 (Asesmen Awal) — nomor 1..n, grup SENDIRI (bukan lanjutan nomor daftar isi Lampiran).
  6. Langkah kerja LKPD di Lampiran 2 — nomor 1..n, grup sendiri. (Kolom "No" pada TABEL LKPD memakai angka yang diketik biasa di sel, bukan list Word — itu bukan grup penomoran.)
  7. Pertanyaan analisis di Lampiran 2 — nomor 1..n, grup sendiri.
  8. Nomor soal PG di Lampiran 3 (Asesmen Sumatif) — nomor 1..n, grup sendiri.
  9. Opsi a–d TIAP soal PG — BUKAN daftar bernomor: huruf a., b., c., d. diketik langsung sebagai teks biasa di awal paragraf biasa (tanpa w:numPr).
  10. Esai di Lampiran 3 — nomor 1..n, grup sendiri.
  Kegagalan yang paling sering terjadi: daftar isi Lampiran dan daftar soal di bawahnya memakai numId yang sama dengan daftar TP, sehingga nomor menyambung (isi Lampiran 5, 6, 7 lalu soal 8, 9, 10, 11, 12). Varian yang sama: daftar isi tampil 4, 5, 6 (menyambung dari 3 TP) lalu soal Lampiran 1 tampil 7, 8, 9, 10 — satu numId dipakai tiga grup sekaligus. Varian di Lampiran 3: soal tampil 19, 20, 21 (menyambung dari semua grup sebelumnya) dan opsi tampil ANGKA 1, 2, 3, 4 lalu 5, 6, 7, 8 — opsi memakai format angka dan satu numId dipakai semua soal; yang benar soal 1, 2, 3 dan opsi a, b, c, d per soal. Sejak 1 Des 2026 opsi TIDAK lagi memakai list Word sama sekali (lihat Aturan 7) — opsi list huruf pun sudah tidak dipakai. Bila satu numId dipakai dua grup, nomor grup kedua MELANJUTKAN nomor grup pertama — bukan mulai dari 1.

**RESTART WAJIB: numId BARU saja TIDAK CUKUP.** Tiap numId baru WAJIB diberi restart dari 1 (`<w:lvlOverride ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride>` — sudah ada di `fresh_num_id` di atas; JANGAN hapus). Tanpa restart, nomor tampil menyambung di render walau numId sudah berbeda: soal tampil 19, 20, 21 dan opsi tampil e, f, g, h lalu i, j, k, l. Cek `cek_layout.py` §1d memeriksa ini.
- Daftar dimensi profil lulusan TIDAK diberi nomor — hanya penanda ✅/☐ di awal tiap baris (✅ = dipilih, ☐ = tidak dipilih), tiap dimensi satu paragraf dengan hanging indent yang sama seperti daftar lain.
- Setiap grup daftar adalah grup TERSENDIRI dengan penomoran yang mulai dari 1 (atau dari a untuk opsi jawaban): daftar TP, bullet Guru, bullet Murid, langkah kerja LKPD, pertanyaan analisis, nomor soal PG, kunci jawaban, esai, penomoran lampiran. (Opsi jawaban PG BUKAN grup daftar — hurufnya diketik langsung sebagai teks biasa; lihat Aturan 7.)
- ATURAN EMAS: setiap grup daftar memakai instance penomoran Word YANG BARU (`w:numId` baru). TIDAK BOLEH ada dua grup daftar yang berbagi satu `numId` yang sama, dan TIDAK BOLEH memakai satu style `List Number`/`List Bullet` yang sama untuk dua grup tanpa `numId` baru — dua grup yang berbagi penomoran akan menyambung nomornya.
- Pola kode python-docx yang WAJIB dipakai (sudah diuji — tiap grup mendapat `numId` baru sehingga penomorannya mulai dari 1 lagi):

```python
from copy import deepcopy
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt

def _numbering(doc):
    return doc.part.numbering_part.numbering_definitions._numbering

def _abstract_of_num(doc, num_id):
    num = next(n for n in _numbering(doc).findall(qn('w:num'))
               if int(n.get(qn('w:numId'))) == num_id)
    return int(num.find(qn('w:abstractNumId')).get(qn('w:val')))

def fresh_num_id(doc, abstract_num_id):
    """Buat instance penomoran BARU (numId baru) dari satu abstractNumId.
    SATU numId baru untuk SATU grup daftar — jangan pakai ulang.
    WAJIB restart dari 1: numId baru SAJA tidak cukup — tanpa startOverride,
    nomor tampil MENYAMBUNG di render (soal 19, 20, 21; opsi e-h, i-l) walau
    numId sudah berbeda. Karena itu tiap numId baru selalu diberi
    <w:lvlOverride><w:startOverride w:val="1"/>."""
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

def make_abstract(doc, abstract_id, num_fmt, lvl_text):
    """Buat definisi penomoran baru bila belum ada (mis. lowerLetter 'a.' untuk opsi)."""
    numbering = _numbering(doc)
    if any(int(a.get(qn('w:abstractNumId'))) == abstract_id
           for a in numbering.findall(qn('w:abstractNum'))):
        return abstract_id
    new_abs = deepcopy(numbering.find(qn('w:abstractNum')))
    new_abs.set(qn('w:abstractNumId'), str(abstract_id))
    lvl = new_abs.find(qn('w:lvl'))
    lvl.find(qn('w:numFmt')).set(qn('w:val'), num_fmt)
    lvl.find(qn('w:lvlText')).set(qn('w:val'), lvl_text)
    numbering.append(new_abs)
    return abstract_id

def list_para(doc, text, num_id, indent_pt=18):
    """Satu paragraf daftar: penanda di margin, teks masuk 360 twips (18 pt),
    baris lanjutan sejajar dengan awal teks. CATATAN: opsi jawaban PG JANGAN memakai
    list_para — huruf a., b., c., d. diketik langsung sebagai teks biasa dengan
    indent yang sama (huruf di 360 twips, teks di 720 twips), lihat contoh pemakaian."""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Pt(indent_pt)
    p.paragraph_format.first_line_indent = Pt(-indent_pt)
    numPr = p._p.get_or_add_pPr().get_or_add_numPr()
    numPr.get_or_add_numId().set(qn('w:val'), str(num_id))
    p.add_run(text)
    return p

# Pemakaian:
ABS_DEC = _abstract_of_num(doc, int(doc.styles['List Number']._element.pPr.numPr.numId.val))
ABS_BUL = _abstract_of_num(doc, int(doc.styles['List Bullet']._element.pPr.numPr.numId.val))
tp_num = fresh_num_id(doc, ABS_DEC)      # daftar TP: nomor 1..n
for tp in tps: list_para(cell_tp, tp, tp_num)
app_num = fresh_num_id(doc, ABS_DEC)     # daftar isi Lampiran: nomor 1..3, grup SENDIRI
for item in ['Asesmen Awal: ...', 'Asesmen Formatif: ...', 'Asesmen Sumatif: ...']:
    list_para(doc, item, app_num)
q_num = fresh_num_id(doc, ABS_DEC)       # nomor soal PG: 1..n
for soal in soals: list_para(doc, soal, q_num)
for soal in soals:                        # opsi TIAP soal = grup sendiri
    for j, opsi in enumerate(soal['opsi']):   # opsi = TEKS BIASA, bukan list Word
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(36)        # teks opsi di 720 twips
        p.paragraph_format.first_line_indent = Pt(-18)  # huruf opsi di 360 twips
        p.add_run('abcd'[j] + '. ' + opsi)              # huruf DIKETIK LANGSUNG
guru_num = fresh_num_id(doc, ABS_BUL)    # bullet Guru
```

- Daftar (bullet dan numbering) WAJIB memakai list Word asli (`w:numPr`) dengan hanging indent seperti di atas — BUKAN karakter "•", "1.", "a.", atau "A." yang diketik di awal paragraf biasa. Penanda (bullet/nomor/huruf) di margin, teks masuk 360 twips, dan baris lanjutan sejajar dengan awal teks (bukan dengan penanda). Berlaku di semua tempat: daftar TP di tabel identifikasi, bullet Guru/Murid di tabel aktivitas, langkah kerja LKPD, pertanyaan analisis, nomor soal, esai, dan penomoran lampiran. **PENGECUALIAN: opsi jawaban PG TIDAK memakai list Word — huruf (a., b., c., d.) diketik langsung sebagai teks biasa di awal paragraf biasa (tanpa w:numPr), dengan hanging indent yang sama (huruf di 360 twips, teks di 720 twips). Alasannya: penanda list huruf pernah tampil sebagai angka di sebagian aplikasi (1 Des 2026).**

## Aturan tampilan
- **Ukuran kertas: F4 (210 × 330 mm).** Atur di tiap section: `section.page_width = Mm(210)` dan `section.page_height = Mm(330)` (11906 × 18709 twips). BUKAN Legal.
- **Font: Cambria untuk SELURUH dokumen (judul, sub-judul, body, tabel, lampiran) — body 11pt; judul tebal, sub-judul lebih kecil. Atur lewat style Normal (Cambria 11pt) dan Heading 1/2/3 (Cambria, tebal) — JANGAN biarkan font default Calibri.**
  - Pola kode python-docx yang WAJIB dipakai (atur di AWAL build, sebelum menambah isi):
    ```python
    from docx.shared import Pt
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    def _set_font(style, name='Cambria', size_pt=None, bold=None):
        # font.name hanya mengisi w:ascii/w:hAnsi; isi keempat rFonts
        # (ascii, hAnsi, eastAsia, cs) lewat XML agar Cambria tampil di semua aplikasi.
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
    _set_font(doc.styles['Normal'], 'Cambria', 11)
    for _h in ('Heading 1', 'Heading 2', 'Heading 3'):
        _set_font(doc.styles[_h], 'Cambria', bold=True)
    ```
  - Hierarki ukuran tetap: judul besar tebal, sub-judul lebih kecil, body 11pt, spasi antar paragraf konsisten.
- Header semua tabel: latar biru profesional, teks putih. Warna konsisten di seluruh dokumen. **PENGECUALIAN: tabel identitas (Aturan 2) — TANPA warna dan TANPA border.**
- Kolom "Detail Kegiatan" paling lebar; border rapi.
- Bahasa Indonesia baku; gunakan "Murid" (bukan siswa).
- Catatan asumsi yang selalu dicantumkan: ketuntasan 75 dan komposisi nilai 40% produk + 60% tes, ditandai dapat disesuaikan dengan kebijakan sekolah.

## Verifikasi layout sebelum penyerahan (WAJIB)
- Bangun dokumen dengan python-docx (BUKAN alat artifact — alat itu tidak bisa membuat list Word asli dan merge vertikal).
- Setelah build, jalankan skrip verifikasi pada docx hasil build: `python3 references/cek_layout.py <file.docx>` (skrip tersedia sebagai file `references/cek_layout.py` di folder skill ini; isi lengkapnya tercetak di bawah sebagai cadangan).
- Serahkan dokumen HANYA bila skrip keluar 0 ("SEMUA CEK LOLOS"). Bila ada cek GAGAL: perbaiki skrip build, bangun ulang, jalankan lagi — JANGAN menyerahkan dokumen yang gagal cek, JANGAN memperbaiki docx hasil secara manual, dan JANGAN mengklaim dokumen sudah benar sebelum skrip lolos.
- Skrip ini memeriksa: **judul persis "RENCANA PEMBELAJARAN" (tanpa topik); tabel identitas TEPAT 2 kolom x 7 baris dengan 7 label berurutan (Satuan Pendidikan, Mata Pelajaran, Kelas / Fase, Alokasi Waktu, Topik, Sub-Materi Esensial, Rujukan Buku), label ditebalkan, tanpa shading dan tanpa border terlihat**; tabel identifikasi 8 baris x 3 kolom (termasuk baris header Komponen | Sub-komponen | Uraian) dengan 5 sub-kategori dan merge vertikal yang benar; daftar dimensi 8 paragraf berpenanda ✅ (dipilih) atau ☐ (tidak dipilih), tanpa penanda • dan tanpa nomor; daftar TP memakai satu numId sendiri yang tidak dipakai grup lain; **daftar isi Lampiran memakai numId sendiri yang berbeda dari numId TP dan dari numId soal di Lampiran 1, dan tidak dipakai grup lain mana pun**; **soal PG Lampiran 3 memakai satu numId sendiri; opsinya berupa teks biasa a., b., c., d. (BUKAN list Word); semua numId bernomor restart dari 1 (startOverride=1)**; tiap tabel aktivitas tepat 3 kolom; **kolom Tahap tiap tabel aktivitas: nama tahap ditulis sekali per kelompok dan di-merge vertikal (satu paragraf teks per sel Tahap, tidak berulang di baris berurutan, sel lanjutan merge kosong)**; total menit tiap pertemuan = JP x 45; **tabel aktivitas hanya bullet, tanpa nomor**; **ukuran kertas F4 di semua section**; "siswa" 0 kemunculan; **font Cambria untuk seluruh dokumen — style Normal Cambria 11pt, style Heading 1/2/3 yang dipakai di dokumen Cambria, dan setiap run dengan nama font eksplisit harus Cambria**.
- Skrip ini TIDAK menggantikan scan kata terlarang di SKILL.md — lakukan keduanya sebelum penyerahan.

```python
#!/usr/bin/env python3
"""Verifikasi layout RPM SEBELUM penyerahan. Jalankan: python3 cek_layout.py <file.docx>
Keluar 0 = semua cek lolos. Keluar 1 = ada yang gagal (perbaiki skrip build, bangun ulang,
JANGAN serahkan dokumennya). Cek ini TIDAK menggantikan scan kata terlarang di SKILL.md.
Cek kertas F4 dan bullet-only tabel aktivitas ditambahkan 30 Nov 2026.
Baris header tabel identifikasi (8 baris) dan cek numId lampiran ditambahkan 30 Nov 2026.
Cek merge kolom Tahap tabel aktivitas ditambahkan 1 Des 2026.
Cek numId lampiran diperkuat 1 Des 2026 (numId daftar isi tidak boleh dipakai grup lain).
Cek soal PG dan opsi (huruf a-d, numId per soal) serta restart penomoran (startOverride=1)
ditambahkan 1 Des 2026 — numId baru saja tidak cukup, tanpa restart nomor tampil menyambung.
Aturan opsi diubah 1 Des 2026: opsi PG TIDAK lagi memakai list Word — huruf a., b., c., d.
diketik langsung sebagai teks biasa; §1c memeriksa itu.
Judul persis "RENCANA PEMBELAJARAN" (tanpa topik) dan tabel identitas 2 kolom x 7 baris
tanpa warna/border ditambahkan 2 Des 2026; §0a/§0b memeriksa itu, dan §1 kini
mencari tabel identifikasi lewat baris header (bukan tables[0]) karena tabel
identitas kini menjadi tabel pertama dokumen.
Font Cambria untuk seluruh dokumen ditambahkan 2 Des 2026; §7 memeriksa itu
(hanya style yang dipakai di dokumen + run ber-font eksplisit).
Penanda dimensi Profil Lulusan ✅ (dipilih) / ☐ (tidak dipilih) ditambahkan
4 Des 2026; §1 memeriksa itu (penanda • tidak lagi dipakai).
Adaptasi SMA 10 Des 2026 (skill PJOK Fase E/F): 1 JP = 45 menit (§3 memakai
JP x 45); §0b memeriksa Kelas / Fase memakai Fase E atau Fase F dan Alokasi Waktu
memakai "@ 45 Menit". Selebihnya identik dengan checker SMP."""
import re, sys, zipfile
from docx import Document
from docx.oxml.ns import qn
from lxml import etree

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
SUB_DESAIN = ['Tujuan Pembelajaran', 'Praktik Pedagogis', 'Kemitraan Pembelajaran',
              'Lingkungan Pembelajaran', 'Pemanfaatan Digital']
IDENT_LABELS = ['Satuan Pendidikan', 'Mata Pelajaran', 'Kelas / Fase', 'Alokasi Waktu',
                'Topik', 'Sub-Materi Esensial', 'Rujukan Buku']
fails = []
def cek(ok, pesan):
    print(('  OK  ' if ok else '  GAGAL') + ' ' + pesan)
    if not ok: fails.append(pesan)

path = sys.argv[1]
doc = Document(path)
root = etree.fromstring(zipfile.ZipFile(path).read('word/document.xml'))
num_root = etree.fromstring(zipfile.ZipFile(path).read('word/numbering.xml'))
fmt_by_abs = {}
for _a in num_root.findall(f'{W}abstractNum'):
    _lvl = _a.find(f'{W}lvl')
    _f = _lvl.find(f'{W}numFmt') if _lvl is not None else None
    fmt_by_abs[_a.get(qn('w:abstractNumId'))] = _f.get(qn('w:val')) if _f is not None else '?'
num2abs = {n.get(qn('w:numId')): n.find(f'{W}abstractNumId').get(qn('w:val'))
           for n in num_root.findall(f'{W}num')}
def para_fmt(p):
    el = p._p.find(f'{W}pPr/{W}numPr/{W}numId')
    if el is None: return None
    return fmt_by_abs.get(num2abs.get(el.get(qn('w:val'))), '?')

# --- 0. Ukuran kertas F4 (210 x 330 mm) ---
sec = doc.sections[0]
cek(abs(sec.page_width.twips - 11906) <= 72 and abs(sec.page_height.twips - 18709) <= 72,
    f'ukuran kertas F4 210x330 mm (ditemukan {sec.page_width.mm:.1f} x {sec.page_height.mm:.1f} mm)')

# --- 0a. Judul: persis "RENCANA PEMBELAJARAN", tanpa topik ---
# (aturan baru 2 Des 2026: topik pindah ke tabel identitas sebagai baris "Topik")
_nonempty = [p for p in doc.paragraphs if p.text.strip()]
_title = _nonempty[0].text.strip() if _nonempty else ''
cek(_title == 'RENCANA PEMBELAJARAN',
    f'judul persis "RENCANA PEMBELAJARAN" tanpa topik (ditemukan {_title[:60]!r})')

# --- 0b. Tabel identitas: TEPAT 2 kolom x 7 baris, TANPA warna tabel ---
# (aturan baru 2 Des 2026: kolom 1 = label (bold), kolom 2 = nilai; tanpa baris header;
#  tanpa shading/fill di sel mana pun dan tanpa border terlihat — tampil bersih
#  seperti daftar label:nilai. Bedakan dari tabel identifikasi 8x3 dan tabel aktivitas 3 kolom.)
_ident = [tb for tb in doc.tables if len(tb.rows) == 7 and len(tb.columns) == 2]
cek(len(_ident) == 1,
    f'tabel identitas 2 kolom x 7 baris tepat SATU (ditemukan {len(_ident)})')
if _ident:
    _it = _ident[0]
    _labels = [_it.cell(r, 0).text.strip() for r in range(7)]
    cek(_labels == IDENT_LABELS,
        f'kolom 1 tabel identitas = 7 label berurutan (ditemukan {_labels})')
    _not_bold = []
    for _r in range(7):
        _cell = _it.cell(_r, 0)
        _runs = _cell.paragraphs[0].runs if _cell.paragraphs else []
        if not _runs or not all(r.bold for r in _runs):
            _not_bold.append(_labels[_r] if _r < len(_labels) else _r)
    cek(len(_not_bold) == 0,
        f'label tabel identitas ditebalkan (tidak bold: {_not_bold})')
    # (SMA, 10 Des 2026: 1 JP = 45 menit; Fase E untuk Kelas X, Fase F untuk Kelas XI-XII)
    _kelas_fase = _it.cell(2, 1).text.strip()
    cek(_kelas_fase.endswith('Fase E') or _kelas_fase.endswith('Fase F'),
        f'Kelas / Fase memakai Fase E (Kelas X) atau Fase F (Kelas XI-XII) (ditemukan {_kelas_fase!r})')
    _alokasi = _it.cell(3, 1).text.strip()
    cek('@ 45 Menit' in _alokasi and '@ 40 Menit' not in _alokasi,
        f'Alokasi Waktu memakai 45 menit per JP (ditemukan {_alokasi!r})')
    _k = next(i for i, tb in enumerate(doc.tables) if tb._tbl is _it._tbl)
    _tbl_el = root.findall(f'.//{W}tbl')[_k]
    _shd = [_e for _e in _tbl_el.iter(f'{W}shd') if _e.get(qn('w:fill')) is not None]
    cek(len(_shd) == 0,
        f'tabel identitas tanpa shading (ditemukan {len(_shd)} w:shd dengan fill)')
    _borders = _tbl_el.find(f'{W}tblPr/{W}tblBorders')
    _bvals = {}
    if _borders is not None:
        for _edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            _el = _borders.find(f'{W}{_edge}')
            _bvals[_edge] = _el.get(qn('w:val')) if _el is not None else None
    cek(_borders is not None and len(_bvals) == 6 and all(v in ('none', 'nil') for v in _bvals.values()),
        f'tabel identitas tanpa border terlihat (tblBorders: {_bvals})')
    _vis_tc = []
    for _tc in _tbl_el.iter(f'{W}tc'):
        _tcb = _tc.find(f'{W}tcPr/{W}tcBorders')
        if _tcb is not None:
            for _e in _tcb:
                if _e.get(qn('w:val')) not in ('none', 'nil'):
                    _vis_tc.append(_e.tag.split('}')[1])
    cek(len(_vis_tc) == 0,
        f'tabel identitas tanpa border sel terlihat (ditemukan {sorted(set(_vis_tc))})')

# --- 1. Tabel identifikasi: TEPAT 8 baris x 3 kolom (baris 0 = header kolom) ---
# (dicari lewat baris header, bukan tables[0] — tabel identitas 2x7 kini tabel pertama)
_ident_cands = [tb for tb in doc.tables
                if len(tb.rows) == 8 and len(tb.columns) == 3
                and [tb.cell(0, c).text.strip() for c in range(3)] == ['Komponen', 'Sub-komponen', 'Uraian']]
cek(len(_ident_cands) == 1,
    f'tabel identifikasi 8 baris x 3 kolom dengan header Komponen | Sub-komponen | Uraian tepat SATU (ditemukan {len(_ident_cands)})')
t = _ident_cands[0] if _ident_cands else None
if t is not None:
    hdr = [t.cell(0, c).text.strip() for c in range(3)]
    cek(hdr == ['Komponen', 'Sub-komponen', 'Uraian'],
        f'baris 0 = header kolom Komponen | Sub-komponen | Uraian (ditemukan {hdr})')
    cek(t.cell(1, 1).text.strip() == 'Dimensi Profil Lulusan', 'baris 1 = Dimensi Profil Lulusan')
    got = [t.cell(r, 1).text.strip() for r in range(2, 7)]
    cek(got == SUB_DESAIN, f'baris 2-6 = 5 sub-kategori Desain Pembelajaran (ditemukan {got})')
    cek(t.cell(7, 1).text.strip() == 'Detail Asesmen', 'baris 7 = Detail Asesmen')
    # merge vertikal kolom 1 baris 2-6 dibaca dari RAW XML (jangan pakai row.cells)
    _tk = next(i for i, tb in enumerate(doc.tables) if tb._tbl is t._tbl)
    tcs = root.findall(f'.//{W}tbl')[_tk].findall(f'{W}tr')
    def vmerge(tr_idx, tc_idx):
        tr = tcs[tr_idx]
        tc = tr.findall(f'{W}tc')[tc_idx]
        vm = tc.find(f'{W}tcPr/{W}vMerge')
        return None if vm is None else vm.get(qn('w:val'), 'continue')
    cek(vmerge(2, 0) == 'restart' and all(vmerge(r, 0) == 'continue' for r in range(3, 7)),
        'kolom kategori Desain Pembelajaran ter-merge vertikal baris 2-6')
# dimensi TIDAK bernomor + TP satu numId sendiri (dicek terpisah dari jumlah baris,
# supaya kegagalan penomoran tetap ketahuan walau struktur barisnya sudah benar)
if t is not None:
    dim_num = [p for p in t.cell(1, 2).paragraphs
               if p._p.find(f'{W}pPr/{W}numPr') is not None]
    cek(len(dim_num) == 0, f'daftar dimensi tanpa nomor (ditemukan {len(dim_num)} paragraf bernomor)')
    # penanda dimensi: dipilih ✅, tidak dipilih ☐ — penanda • TIDAK lagi dipakai
    # (aturan 4 Des 2026; tiap dimensi satu paragraf, penanda literal di awal paragraf)
    dim_paras = [p for p in t.cell(1, 2).paragraphs if p.text.strip()]
    cek(len(dim_paras) == 8, f'daftar dimensi TEPAT 8 paragraf (ditemukan {len(dim_paras)})')
    cek(all(p.text.strip().startswith(('✅', '☐')) for p in dim_paras),
        'tiap paragraf dimensi diawali ✅ (dipilih) atau ☐ (tidak dipilih)')
    cek(not any(p.text.strip().startswith('•') for p in dim_paras),
        'tidak ada paragraf dimensi berpenanda • (dipakai ✅)')
    cek(any(p.text.strip().startswith('✅') for p in dim_paras),
        'minimal 1 dimensi dipilih (berpenanda ✅)')
    tp_paras = [p for p in t.cell(2, 2).paragraphs
                if p.text.strip().startswith('Murid')]
    tp_ids = {p._p.find(f'{W}pPr/{W}numPr/{W}numId').get(qn('w:val'))
              for p in tp_paras if p._p.find(f'{W}pPr/{W}numPr') is not None}
    cek(len(tp_ids) == 1, f'daftar TP memakai SATU numId sendiri (ditemukan {tp_ids})')
    if len(tp_ids) == 1:
        nid = next(iter(tp_ids))
        # numId TP tidak boleh dipakai paragraf mana pun di luar sel TP
        # (termasuk dimensi di baris 0 dan sel lain) — bila dipakai, nomor menyambung
        all_paras = list(doc.paragraphs)
        for tb in doc.tables:
            for row in tb.rows:
                for c in row.cells:
                    all_paras += list(c.paragraphs)
        tp_cell_ids = {id(p._p) for p in t.cell(2, 2).paragraphs}  # bandingkan elemen XML, bukan wrapper python-docx
        others = [p for p in all_paras
                  if id(p._p) not in tp_cell_ids
                  and p._p.find(f'{W}pPr/{W}numPr/{W}numId') is not None
                  and p._p.find(f'{W}pPr/{W}numPr/{W}numId').get(qn('w:val')) == nid]
        cek(len(others) == 0, f'numId TP tidak dipakai grup lain (dipakai {len(others)} paragraf di luar sel TP)')

# --- 1b. Penomoran lampiran: daftar isi Lampiran dan daftar soal memakai numId SENDIRI ---
# (kegagalan khas: isi Lampiran 5, 6, 7 lalu soal 8-12 karena satu numId dipakai tiga grup)
tp_ids_all = set()
try:
    tp_ids_all = tp_ids
except NameError:
    tp_ids_all = set()
app_paras = [p for p in doc.paragraphs
             if p.text.strip().startswith(('Asesmen Awal', 'Asesmen Formatif', 'Asesmen Sumatif'))
             and p._p.find(f'{W}pPr/{W}numPr/{W}numId') is not None]
app_ids = {p._p.find(f'{W}pPr/{W}numPr/{W}numId').get(qn('w:val')) for p in app_paras}
cek(len(app_paras) >= 3 and len(app_ids) == 1,
    f'daftar isi Lampiran (Awal/Formatif/Sumatif) SATU numId sendiri (ditemukan {len(app_paras)} butir, numId {app_ids})')
if app_ids and tp_ids_all:
    cek(not (app_ids & tp_ids_all),
        f'numId daftar isi Lampiran berbeda dari numId TP (daftar isi {app_ids} vs TP {tp_ids_all})')
if app_ids:
    # numId daftar isi tidak boleh dipakai paragraf bernomor mana pun di luar daftar isi
    # (menangkap pola 4,5,6 lalu 7-10 walau deteksi TP gagal atau soal ada di dalam tabel)
    _aid = next(iter(app_ids))
    _all = list(doc.paragraphs)
    for _tb in doc.tables:
        for _row in _tb.rows:
            for _c in _row.cells:
                _all += list(_c.paragraphs)
    _app_ids = {id(p._p) for p in app_paras}
    _others = [p for p in _all
               if id(p._p) not in _app_ids
               and p._p.find(f'{W}pPr/{W}numPr/{W}numId') is not None
               and p._p.find(f'{W}pPr/{W}numPr/{W}numId').get(qn('w:val')) == _aid]
    cek(len(_others) == 0,
        f'numId daftar isi Lampiran tidak dipakai grup lain (dipakai {_others.__len__()} paragraf di luar daftar isi)')
if app_paras:
    body_paras = list(doc.paragraphs)
    first_app_idx = next(i for i, p in enumerate(body_paras)
                         if id(p._p) == id(app_paras[0]._p))  # bandingkan elemen XML, bukan wrapper
    q_id = None
    for p in body_paras[first_app_idx + 1:]:
        el = p._p.find(f'{W}pPr/{W}numPr/{W}numId')
        if el is not None and not p.text.strip().startswith(('Asesmen Awal', 'Asesmen Formatif', 'Asesmen Sumatif')):
            q_id = el.get(qn('w:val'))
            break
    if q_id is not None:
        cek(q_id not in app_ids and q_id not in tp_ids_all,
            f'numId daftar soal Lampiran 1 berbeda dari numId daftar isi dan TP (soal {q_id})')

# --- 1c. Opsi PG di Lampiran 3: HURUF DIKETIK LANGSUNG, BUKAN list Word ---
# (aturan baru 1 Des 2026: opsi TIDAK memakai list Word — huruf a., b., c., d.
#  diketik langsung sebagai teks biasa di awal paragraf biasa, tanpa w:numPr.
#  Alasan: penanda list huruf pernah tampil sebagai angka di sebagian aplikasi.
#  Nomor SOAL tetap memakai list Word bernomor, satu numId, restart dari 1.)
k_idx = next((i for i, p in enumerate(doc.paragraphs)
              if p.text.strip().startswith('Kunci Jawaban')), len(doc.paragraphs))
s_candidates = [i for i, p in enumerate(doc.paragraphs[:k_idx])
                if 'Asesmen Sumatif' in p.text]
if s_candidates:
    s_idx = s_candidates[-1]
    region = list(doc.paragraphs[s_idx + 1:k_idx])
    def _is_num(p):
        return p._p.find(f'{W}pPr/{W}numPr/{W}numId') is not None
    def _opt_marker(p):
        m = re.match(r'^([a-d])\.\s', p.text.strip())
        return m.group(1) if m else None
    # soal PG = paragraf bernomor yang LANGSUNG diikuti paragraf "a. ..."
    pg_q = []
    for i, p in enumerate(region):
        if _is_num(p) and i + 1 < len(region) and _opt_marker(region[i + 1]) == 'a':
            pg_q.append((i, p))
    if pg_q:
        # (a) tiap soal PG diikuti TEPAT 4 opsi teks biasa a, b, c, d berurutan, tanpa numPr
        for qi, (i, qp) in enumerate(pg_q):
            opts = []
            j = i + 1
            while j < len(region) and _opt_marker(region[j]) is not None:
                opts.append(region[j])
                j += 1
            cek([_opt_marker(o) for o in opts] == ['a', 'b', 'c', 'd'],
                f'soal PG ke-{qi + 1}: diikuti opsi teks biasa a, b, c, d berurutan (ditemukan {[_opt_marker(o) for o in opts]})')
            bad_list = [o.text[:30] for o in opts if _is_num(o)]
            cek(len(bad_list) == 0,
                f'soal PG ke-{qi + 1}: opsi TIDAK memakai list Word (ditemukan {len(bad_list)} opsi bernomor: {bad_list[:2]})')
        # (c) nomor soal PG satu numId sendiri
        q_ids = {p._p.find(f'{W}pPr/{W}numPr/{W}numId').get(qn('w:val')) for _, p in pg_q}
        cek(len(q_ids) == 1,
            f'nomor soal PG Lampiran 3 memakai SATU numId sendiri (ditemukan {sorted(q_ids, key=int)})')
        # (d) numId soal PG tidak dipakai grup lain
        _all = list(doc.paragraphs)
        for _tb in doc.tables:
            for _row in _tb.rows:
                for _c in _row.cells:
                    _all += list(_c.paragraphs)
        for nid in q_ids:
            allowed = {id(p._p) for _, p in pg_q}
            outs = [p for p in _all
                    if id(p._p) not in allowed
                    and p._p.find(f'{W}pPr/{W}numPr/{W}numId') is not None
                    and p._p.find(f'{W}pPr/{W}numPr/{W}numId').get(qn('w:val')) == nid]
            cek(len(outs) == 0,
                f'numId soal Lampiran 3 tidak dipakai grup lain (numId {nid} dipakai {len(outs)} paragraf di luar Lampiran 3)')
    # (e) penjaga gaya lama: opsi masih memakai list Word (huruf list atau angka) — GAGAL
    _low = [p.text[:30] for p in region if _is_num(p) and para_fmt(p) == 'lowerLetter']
    cek(len(_low) == 0,
        f'opsi PG tidak memakai list Word berformat huruf (ditemukan {len(_low)} opsi list huruf: {_low[:2]})')
    _short_runs = []
    _run = []
    for p in region:
        if _is_num(p) and len(p.text.strip()) < 80:
            _run.append(p)
        else:
            if len(_run) >= 2:
                _short_runs.append(_run)
            _run = []
    if len(_run) >= 2:
        _short_runs.append(_run)
    cek(len(_short_runs) == 0,
        f'opsi PG tidak memakai list bernomor (ditemukan {len(_short_runs)} run paragraf bernomor pendek: {[_r[0].text[:30] for _r in _short_runs[:1]]})')
    # (f) ada huruf opsi teks biasa tetapi TIDAK ada soal yang diikuti opsi "a."
    # (mis. urutan huruf salah di awal, atau soal tidak bernomor) — GAGAL
    _any_mark = [p.text[:30] for p in region if _opt_marker(p) is not None]
    cek(not _any_mark or pg_q,
        f'opsi PG teks biasa ada tetapi tidak ada soal yang diikuti opsi "a." (ditemukan {len(_any_mark)} paragraf opsi: {_any_mark[:2]})')

# --- 1d. Restart penomoran: tiap numId bernomor WAJIB startOverride=1 ---
# (numId baru saja TIDAK cukup — tanpa startOverride, nomor tampil menyambung di render:
#  soal 19, 20, 21 dan opsi e-h, i-l walau numId sudah berbeda; terbukti 1 Des 2026)
_used = {}
for _p in list(doc.paragraphs) + [p for tb in doc.tables for row in tb.rows for c in row.cells for p in c.paragraphs]:
    _el = _p._p.find(f'{W}pPr/{W}numPr/{W}numId')
    if _el is not None:
        _used.setdefault(_el.get(qn('w:val')), fmt_by_abs.get(num2abs.get(_el.get(qn('w:val'))), '?'))
_no_restart = []
for _nid, _fmt in _used.items():
    if _fmt not in ('decimal', 'lowerLetter'):
        continue
    _num = next((n for n in num_root.findall(f'{W}num') if n.get(qn('w:numId')) == _nid), None)
    _ok = False
    if _num is not None:
        for _ov in _num.findall(f'{W}lvlOverride'):
            if _ov.get(qn('w:ilvl'), '0') == '0':
                _so = _ov.find(f'{W}startOverride')
                if _so is not None and _so.get(qn('w:val')) == '1':
                    _ok = True
    if not _ok:
        _no_restart.append(_nid)
cek(len(_no_restart) == 0,
    f'semua numId bernomor restart dari 1 (startOverride=1) — tanpa restart: {sorted(_no_restart, key=int)}')

# --- 2. Tiap tabel aktivitas: TEPAT 3 kolom ---
for i, tb in enumerate(doc.tables[1:], start=1):
    if tb.rows[0].cells[0].text.strip() != 'Tahap': continue
    cek(len(tb.columns) == 3, f'tabel aktivitas {i}: tepat 3 kolom (ditemukan {len(tb.columns)})')
    bad = []
    for row in tb.rows[1:]:
        for c in row.cells:
            for p in c.paragraphs:
                f = para_fmt(p)
                if f is not None and f != 'bullet':
                    bad.append(p.text[:40])
    cek(len(bad) == 0,
        f'tabel aktivitas {i}: semua daftar memakai BULLET, bukan number list (ditemukan {len(bad)} paragraf bernomor: {bad[:2]})')

# --- 2b. Kolom Tahap tabel aktivitas: nama tahap ditulis SEKALI per kelompok dan di-merge ---
# (kegagalan khas: "Kegiatan Inti" tertulis 3-4x — entah di setiap baris tanpa merge,
#  atau berulang di dalam satu sel gabungan karena penulisan lewat row.cells/table.cell
#  yang memetakan sel lanjutan kembali ke sel restart)
tbl_els = root.findall(f'.//{W}tbl')
akt_idx = [k for k, tb in enumerate(doc.tables)
           if tb.rows and tb.rows[0].cells[0].text.strip() == 'Tahap']
for n, k in enumerate(akt_idx, start=1):
    trs = tbl_els[k].findall(f'{W}tr')[1:]  # baris data (lewati header)
    def col0(tr):
        tcs = tr.findall(f'{W}tc')
        if not tcs: return ([], None)
        tc = tcs[0]
        texts = [''.join(t.text or '' for t in p.findall(f'.//{W}t')).strip()
                 for p in tc.findall(f'{W}p')]
        texts = [x for x in texts if x]
        vm = tc.find(f'{W}tcPr/{W}vMerge')
        return (texts, None if vm is None else vm.get(qn('w:val'), 'continue'))
    rows = [col0(tr) for tr in trs]
    # (a) satu sel Tahap berisi SATU paragraf teks saja
    multi = [t for t, _ in rows if len(t) > 1]
    cek(len(multi) == 0,
        f'tabel aktivitas {n}: sel Tahap berisi SATU paragraf teks (ditemukan {len(multi)} sel berisi >1: {multi[:1]})')
    # (b) sel lanjutan merge (continue) harus kosong — teks di dalamnya tersembunyi tapi tetap salah
    hidden = [t for t, vm in rows if vm == 'continue' and t]
    cek(len(hidden) == 0,
        f'tabel aktivitas {n}: sel lanjutan merge Tahap kosong (ditemukan {len(hidden)} sel berisi teks: {hidden[:1]})')
    # (c) dua baris berurutan tidak boleh berisi nama tahap yang SAMA (tanda tidak di-merge)
    dup = [(rows[j-1][0][0], rows[j][0][0]) for j in range(1, len(rows))
           if rows[j-1][0] and rows[j][0] and rows[j-1][0][0] == rows[j][0][0]]
    cek(len(dup) == 0,
        f'tabel aktivitas {n}: nama tahap tidak berulang di baris berurutan (ditemukan {dup[:1]})')
    # (d) kelompok tahap >1 baris HARUS di-merge vertikal (restart + continue)
    bad_merge = []
    j = 0
    while j < len(rows):
        if not rows[j][0]:
            j += 1; continue
        k2 = j + 1
        while k2 < len(rows) and not rows[k2][0]:
            k2 += 1
        if k2 - j > 1:
            if rows[j][1] != 'restart' or any(rows[m][1] != 'continue' for m in range(j+1, k2)):
                bad_merge.append(rows[j][0][0])
        j = k2
    cek(len(bad_merge) == 0,
        f'tabel aktivitas {n}: kelompok tahap di-merge vertikal (tidak ter-merge: {bad_merge[:2]})')

# --- 3. Total menit tiap pertemuan = JP x 45 (SMA: 1 JP = 45 menit) ---
full = '\n'.join(p.text for p in doc.paragraphs) + '\n' + \
        '\n'.join(c.text for tb in doc.tables for row in tb.rows for c in row.cells)
per_jp = [int(b) for _, b in re.findall(r'P(\d+)\s+(\d+)\s*JP', full)]
if not per_jp:
    m = re.search(r'(\d+)\s*JP', full)
    n_pert = len([tb for tb in doc.tables[1:] if tb.rows[0].cells[0].text.strip() == 'Tahap'])
    per_jp = [int(m.group(1))] * n_pert if m else []
akt = [tb for tb in doc.tables[1:] if tb.rows[0].cells[0].text.strip() == 'Tahap']
for i, tb in enumerate(akt):
    total = sum(int(re.search(r'(\d+)', row.cells[1].text).group(1))
                for row in tb.rows[1:] if re.search(r'\d+', row.cells[1].text))
    exp = per_jp[i] * 45 if i < len(per_jp) else None
    cek(exp is not None and total == exp, f'pertemuan {i+1}: total {total} mnt (harus {exp})')

# --- 4. Tabel aktivitas: butir Guru/Murid HANYA bullet, TANPA nomor ---
# (penomoran di tabel aktivitas menyambung antar kelompok dan antar pertemuan)
if 'word/numbering.xml' in zipfile.ZipFile(path).namelist():
    num_root = etree.fromstring(zipfile.ZipFile(path).read('word/numbering.xml'))
    num2abs = {n.get(qn('w:numId')): n.find(f'{W}abstractNumId').get(qn('w:val'))
               for n in num_root.findall(f'{W}num')}
    abs2fmt = {a.get(qn('w:abstractNumId')): a.find(f'{W}lvl/{W}numFmt').get(qn('w:val'))
               for a in num_root.findall(f'{W}abstractNum')}
    bad = []
    for tb in doc.tables[1:]:
        if tb.rows[0].cells[0].text.strip() != 'Tahap': continue
        for row in tb.rows[1:]:
            for c in row.cells:
                for p in c.paragraphs:
                    el = p._p.find(f'{W}pPr/{W}numPr/{W}numId')
                    if el is not None and abs2fmt.get(num2abs.get(el.get(qn('w:val')))) != 'bullet':
                        bad.append(p.text[:40])
    cek(len(bad) == 0, f'tabel aktivitas hanya bullet, tanpa nomor (ditemukan {len(bad)} paragraf bernomor: {bad[:3]})')

# --- 5. Ukuran kertas F4 (210 x 330 mm = 11906 x 18709 twips) ---
sizes = [(s.find(f'{W}pgSz').get(qn('w:w')), s.find(f'{W}pgSz').get(qn('w:h')))
         for s in root.findall(f'.//{W}sectPr') if s.find(f'{W}pgSz') is not None]
cek(len(sizes) > 0 and all(w == '11906' and h == '18709' for w, h in sizes),
    f'ukuran kertas F4 (11906 x 18709 twips) di semua section (ditemukan {sizes})')

# --- 6. "siswa" 0 ---
teks = '\n'.join(p.text for p in doc.paragraphs)
cek(len(re.findall(r'(?i)\bsiswa\b', teks)) == 0, '"siswa" 0 kemunculan')

# --- 7. Font: Cambria untuk SELURUH dokumen ---
# (aturan baru 2 Des 2026: Cambria untuk judul, sub-judul, body, tabel, lampiran;
#  body 11pt. Hanya style yang BENAR-BENAR DIPAKAI dokumen + run ber-font eksplisit
#  yang diperiksa — style bawaan template yang tidak dipakai (mis. 'macro' Courier)
#  diabaikan, supaya dokumen benar tidak gagal palsu.)
def _style_rfonts(style_name):
    try:
        el = doc.styles[style_name]._element
    except KeyError:
        return None
    rPr = el.find(f'{W}rPr')
    if rPr is None:
        return None
    rf = rPr.find(f'{W}rFonts')
    if rf is None:
        return None
    return {a: rf.get(qn(f'w:{a}')) for a in ('ascii', 'hAnsi', 'eastAsia', 'cs')}
def _is_cambria(rf):
    if rf is None:
        return False
    a = rf.get('ascii')
    h = rf.get('hAnsi') if rf.get('hAnsi') is not None else a
    if a != 'Cambria' or h != 'Cambria':
        return False
    for x in ('eastAsia', 'cs'):
        if rf.get(x) is not None and rf.get(x) != 'Cambria':
            return False
    return True
# (a) style Normal: Cambria 11pt
_nrf = _style_rfonts('Normal')
cek(_nrf is not None and _is_cambria(_nrf),
    f'style Normal memakai font Cambria (ditemukan {_nrf})')
_nsz = None
try:
    _sz_el = doc.styles['Normal']._element.find(f'{W}rPr/{W}sz')
    _nsz = int(_sz_el.get(qn('w:val'))) if _sz_el is not None else None
except KeyError:
    _nsz = None
cek(_nsz == 22, f'style Normal berukuran 11pt (ditemukan {_nsz} half-point)')
# (b) style Heading 1/2/3 YANG DIPAKAI di dokumen: Cambria
_used = {p.style.name for p in doc.paragraphs}
for _tb in doc.tables:
    for _row in _tb.rows:
        for _c in _row.cells:
            for _p in _c.paragraphs:
                _used.add(_p.style.name)
for _h in ('Heading 1', 'Heading 2', 'Heading 3'):
    if _h in _used:
        _hrf = _style_rfonts(_h)
        cek(_hrf is not None and _is_cambria(_hrf),
            f'style {_h} (dipakai dokumen) memakai font Cambria (ditemukan {_hrf})')
# (c) setiap run dengan nama font eksplisit: harus Cambria
_bad = []
for _r in root.iter(f'{W}r'):
    _rf = _r.find(f'{W}rPr/{W}rFonts')
    if _rf is None:
        continue
    _a = _rf.get(qn('w:ascii'))
    _h = _rf.get(qn('w:hAnsi'))
    _bad_v = None
    if _a is not None and _a != 'Cambria':
        _bad_v = _a
    elif _h is not None and _h != 'Cambria':
        _bad_v = _h
    else:
        for _x in ('eastAsia', 'cs'):
            _v = _rf.get(qn(f'w:{_x}'))
            if _v is not None and _v != 'Cambria':
                _bad_v = _v
                break
    if _bad_v is not None:
        _bad.append(_bad_v)
cek(len(_bad) == 0,
    f'semua run ber-font eksplisit memakai Cambria (ditemukan {sorted(set(_bad))[:3]})')

print(f'\n{"SEMUA CEK LOLOS" if not fails else f"{len(fails)} CEK GAGAL — JANGAN SERAHKAN"}')
sys.exit(0 if not fails else 1)
```