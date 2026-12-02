# -*- coding: utf-8 -*-
"""
Generator Proposal Projek UAS Penginderaan Jarak Jauh (2 Halaman Resmi UPN)
Output: UAS/Proposal_Projek_PJJ_IKN.pdf & UAS/Proposal_Projek_PJJ_IKN.docx
"""

import os
import pymupdf
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
)
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
UAS_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..'))
ROOT_DIR = os.path.abspath(os.path.join(UAS_DIR, '..'))

LOGO_PATH = os.path.join(ROOT_DIR, 'UTS', 'assets', 'logo_upn.png')
AOI_FIG = os.path.join(UAS_DIR, 'assets', 'fig_aoi_diagram.png')

# Register Times New Roman
font_dir = r'C:\Windows\Fonts'
pdfmetrics.registerFont(TTFont('TNR', os.path.join(font_dir, 'times.ttf')))
pdfmetrics.registerFont(TTFont('TNR-Bold', os.path.join(font_dir, 'timesbd.ttf')))
pdfmetrics.registerFont(TTFont('TNR-Italic', os.path.join(font_dir, 'timesi.ttf')))
pdfmetrics.registerFont(TTFont('TNR-BoldItalic', os.path.join(font_dir, 'timesbi.ttf')))
pdfmetrics.registerFontFamily('TNR', normal='TNR', bold='TNR-Bold', italic='TNR-Italic', boldItalic='TNR-BoldItalic')

MEMBERS = [
    ('1', 'Rafi Dzaka Pratama Putra (Jaka)', '123240104'),
    ('2', 'Affan', '(Lengkapi NIM)'),
    ('3', 'Atallah', '(Lengkapi NIM)'),
    ('4', 'Fiernaz', '(Lengkapi NIM)'),
    ('5', 'Hisyam', '(Lengkapi NIM)'),
    ('6', 'Nabil', '(Lengkapi NIM)'),
]


class ProposalCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_decorations(self, page_count):
        self.saveState()
        self.setFont('TNR', 8.0)
        self.setStrokeColor(colors.HexColor('#B0BEC5'))
        self.setLineWidth(0.5)
        self.setFillColor(colors.HexColor('#455A64'))
        self.drawString(2.2 * cm, 28.5 * cm,
                        'Proposal Projek Akhir (UAS) Penginderaan Jarak Jauh – Informatika UPN "Veteran" Yogyakarta')
        self.line(2.2 * cm, 28.3 * cm, 19.0 * cm, 28.3 * cm)
        self.line(2.2 * cm, 1.45 * cm, 19.0 * cm, 1.45 * cm)
        self.drawString(2.2 * cm, 1.05 * cm, 'Kelompok: Jaka, Affan, Atallah, Fiernaz, Hisyam, Nabil | IF-B')
        self.drawRightString(19.0 * cm, 1.05 * cm, f'Halaman {self._pageNumber} dari {page_count}')
        self.restoreState()


def build_pdf():
    out_pdf = os.path.join(UAS_DIR, 'Proposal_Projek_PJJ_IKN.pdf')
    doc = SimpleDocTemplate(
        out_pdf,
        pagesize=A4,
        leftMargin=2.2 * cm,
        rightMargin=2.0 * cm,
        topMargin=1.55 * cm,
        bottomMargin=1.65 * cm,
    )
    styles = getSampleStyleSheet()
    title_st = ParagraphStyle('PTitle', fontName='TNR-Bold', fontSize=12, leading=14.5, alignment=1, spaceAfter=2)
    sub_st = ParagraphStyle('PSub', fontName='TNR-Bold', fontSize=10, leading=13, alignment=1, spaceAfter=6,
                            textColor=colors.HexColor('#1E3A8A'))
    h2_st = ParagraphStyle('PH2', fontName='TNR-Bold', fontSize=11, leading=14, spaceBefore=8, spaceAfter=3,
                           textColor=colors.HexColor('#0F172A'), keepWithNext=True)
    body_st = ParagraphStyle('PBody', fontName='TNR', fontSize=10.2, leading=14.2, alignment=4, spaceAfter=4)
    cell_st = ParagraphStyle('PCell', fontName='TNR', fontSize=8.8, leading=11.5, alignment=0)
    cell_b = ParagraphStyle('PCellB', fontName='TNR-Bold', fontSize=8.8, leading=11.5, alignment=0)
    cell_c = ParagraphStyle('PCellC', fontName='TNR-Bold', fontSize=8.8, leading=11.5, alignment=1)

    story = []

    # Header bar with UPN Logo
    logo = Image(LOGO_PATH, width=1.6 * cm, height=1.6 * cm) if os.path.exists(LOGO_PATH) else Paragraph('', cell_st)
    header_txt = Paragraph(
        '<b>PROPOSAL PROJEK AKHIR (UAS) PENGINDERAAN JARAK JAUH</b><br/>'
        '<font size="9.5" color="#1E3A8A"><b>Replikasi dan Pengembangan Alur Kerja Analisis Spasial Berbasis Citra Satelit</b></font><br/>'
        '<font size="8.5" color="#475569">Prodi Informatika, FTI – UPN "Veteran" Yogyakarta | Dosen: Budi Santosa, S.Si., M.T.</font>',
        ParagraphStyle('HTop', fontName='TNR', fontSize=10.5, leading=13.5, alignment=1)
    )
    ht = Table([[logo, header_txt]], colWidths=[2.0 * cm, 14.8 * cm])
    ht.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOX', (0, 0), (-1, -1), 0.7, colors.HexColor('#94A3B8')),
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F8FAFC')),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(ht)
    story.append(Spacer(1, 5))

    story.append(Paragraph(
        'JUDUL PROJEK: ANALISIS PERUBAHAN TUTUPAN LAHAN (LULC) KAWASAN IKN &amp; SEPAKU, '
        'KABUPATEN PENAJAM PASER UTARA (2019–2024) BERBASIS SENTINEL-2, LANDSAT 8/9, DYNAMIC WORLD V1, DAN RANDOM FOREST',
        ParagraphStyle('Jdl', fontName='TNR-Bold', fontSize=9.6, leading=12.5, alignment=1, spaceAfter=5)
    ))

    # Identitas Kelompok (2-kolom ringkas)
    m_rows = [
        [Paragraph('<b>No</b>', cell_c), Paragraph('<b>Nama Anggota Kelompok</b>', cell_b), Paragraph('<b>NIM</b>', cell_c),
         Paragraph('<b>No</b>', cell_c), Paragraph('<b>Nama Anggota Kelompok</b>', cell_b), Paragraph('<b>NIM</b>', cell_c)]
    ]
    for i in range(3):
        l = MEMBERS[i]
        r = MEMBERS[i + 3]
        m_rows.append([
            Paragraph(l[0], cell_c), Paragraph(l[1], cell_st), Paragraph(l[2], cell_c),
            Paragraph(r[0], cell_c), Paragraph(r[1], cell_st), Paragraph(r[2], cell_c),
        ])
    mt = Table(m_rows, colWidths=[0.95 * cm, 4.65 * cm, 2.8 * cm, 0.95 * cm, 4.65 * cm, 2.8 * cm])
    mt.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E2E8F0')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#94A3B8')),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(mt)

    # 1. Jurnal Referensi
    story.append(Paragraph('1. Jurnal Referensi Utama (Acuan UTS)', h2_st))
    j_rows = [
        [Paragraph('<b>Judul Artikel</b>', cell_b), Paragraph('Dynamic World, Near real-time global 10 m land use land cover mapping', cell_st)],
        [Paragraph('<b>Penulis &amp; Jurnal</b>', cell_b), Paragraph('Christopher F. Brown et al. (17 penulis) — <i>Scientific Data</i> (Nature Portfolio), Vol. 9, Art. 251 (2022)', cell_st)],
        [Paragraph('<b>Tautan / DOI</b>', cell_b), Paragraph('https://doi.org/10.1038/s41597-022-01307-4', cell_st)],
        [Paragraph('<b>Metodologi Asli</b>', cell_b), Paragraph('Klasifikasi LULC global resolusi 10 m secara <i>Near Real-Time</i> (NRT) berbasis citra Sentinel-2 L1C, <i>deep learning</i> FCNN di Google Earth Engine, menghasilkan probabilitas kontinu untuk 9 kelas tutupan lahan.', cell_st)],
    ]
    jt = Table(j_rows, colWidths=[3.3 * cm, 13.5 * cm])
    jt.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(jt)

    # 2. Rencana Wilayah Kajian Baru (AOI)
    story.append(Paragraph('2. Rencana Wilayah Kajian Baru (Area of Interest / AOI)', h2_st))
    aoi_txt = Paragraph(
        'Wilayah kajian berfokus pada <b>Kawasan Inti Ibu Kota Nusantara (IKN) &amp; Kecamatan Sepaku, Kabupaten Penajam Paser Utara hingga pesisir utara Teluk Balikpapan, Kalimantan Timur</b> '
        'pada batas koordinat <b>116,55° BT – 116,90° BT</b> dan <b>0,82° LS – 1,18° LS</b> dengan luas <b>1.557,67 km² (155.767,18 ha)</b>. '
        'Kawasan ini mencakup Titik Nol IKN (116,709°E, 0,973°S), Bendungan Sepaku Semoi (116,840°E, 0,909°S), serta koridor mangrove dan muara Sungai Mentawir (116,771°E, 1,022°S).',
        body_st
    )
    if os.path.exists(AOI_FIG):
        aoi_img = Image(AOI_FIG, width=7.2 * cm, height=5.35 * cm)
        aoi_tbl = Table([[aoi_txt, aoi_img]], colWidths=[9.3 * cm, 7.5 * cm])
        aoi_tbl.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('LEFTPADDING', (0, 0), (-1, -1), 0),
            ('RIGHTPADDING', (0, 0), (-1, -1), 2),
        ]))
        story.append(aoi_tbl)
    else:
        story.append(aoi_txt)

    # 3. Alasan Pemilihan & Pengembangan
    story.append(Paragraph('3. Alasan Pemilihan Wilayah Kajian', h2_st))
    story.append(Paragraph(
        'Kawasan IKN &amp; Sepaku dipilih berdasarkan tiga pertimbangan utama: (1) Merupakan lokasi proyek strategis nasional yang mengalami konversi lahan tercepat di Indonesia pasca-penetapan ibu kota pada 2019 dan UU No. 3 Tahun 2022; '
        '(2) Rentang waktu 2019–2024 merepresentasikan fase sebelum pembangunan (2019), persiapan awal (2021), hingga konstruksi masif (2024); dan '
        '(3) Wilayah ini memadukan ketujuh kelas LULC target (badan air, hutan tropis, semak belukar, vegetasi basah/mangrove, lahan pertanian, lahan terbangun, serta tanah terbuka) sehingga ideal untuk menguji kemampuan klasifikasi.',
        body_st
    ))

    story.append(PageBreak())

    story.append(Paragraph('4. Modifikasi dan Pengembangan dari Jurnal Asli', h2_st))
    dev_rows = [
        [Paragraph('<b>Aspek</b>', cell_b), Paragraph('<b>Jurnal Asli (Dynamic World, 2022)</b>', cell_b), Paragraph('<b>Modifikasi &amp; Pengembangan Projek UAS</b>', cell_b)],
        [Paragraph('<b>Wilayah &amp; Waktu</b>', cell_b), Paragraph('Global, snapshot NRT per akuisisi', cell_st), Paragraph('Lokal terfokus IKN &amp; Sepaku (1.557,67 km²), 3 epoch kemarau (Apr–Okt): <b>2019, 2021, 2024</b>', cell_st)],
        [Paragraph('<b>Data Multi-Sensor</b>', cell_b), Paragraph('Sentinel-2 L1C tunggal', cell_st), Paragraph('Kombinasi <b>Sentinel-2 L2A</b> (Cloud Score+ &amp; SCL) + <b>Landsat 8/9 C2 L2</b> (QA_PIXEL)', cell_st)],
        [Paragraph('<b>Fitur &amp; Indeks</b>', cell_b), Paragraph('Band optik S2 ternormalisasi', cell_st), Paragraph('Penambahan <b>5 indeks spektral</b>: NDVI, NDWI (McFeeters), NDBI, NBR, SAVI', cell_st)],
        [Paragraph('<b>Algoritma &amp; Uji</b>', cell_b), Paragraph('FCNN global (9 kelas)', cell_st), Paragraph('Perbandingan <b>Dynamic World V1</b> (mask label=8 -&gt; 7 kelas) vs <b>Random Forest S2 (10m)</b> vs <b>RF L8/9 (30m)</b>', cell_st)],
        [Paragraph('<b>Analisis &amp; Peta</b>', cell_b), Paragraph('Probabilitas &amp; label kelas NRT', cell_st), Paragraph('<i>Post-classification change detection</i> (matriks transisi 7×7, deforestasi, urbanisasi) + <b>layout QGIS</b>', cell_st)],
    ]
    dt = Table(dev_rows, colWidths=[3.0 * cm, 5.2 * cm, 8.6 * cm])
    dt.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E2E8F0')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#94A3B8')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(dt)

    # 5. Tujuan & Luaran
    story.append(Paragraph('5. Tujuan, Rencana Alur Kerja, dan Target Luaran', h2_st))
    story.append(Paragraph(
        'Projek ini bertujuan: (1) Memetakan dan mengkuantifikasi perubahan 7 kelas LULC serta tren indeks spektral kawasan IKN pada 2019, 2021, dan 2024; '
        '(2) Membandingkan akurasi klasifikasi <i>Dynamic World V1</i> terhadap <i>Random Forest</i> multi-sensor berbasis sampel lokal; serta '
        '(3) Mengidentifikasi laju deforestasi dan urbanisasi pada periode 2019–2024.',
        body_st
    ))

    flow_fig = os.path.join(UAS_DIR, 'assets', 'fig_flowchart_uas.png')
    if os.path.exists(flow_fig):
        story.append(Spacer(1, 3))
        f_img = Image(flow_fig, width=15.0 * cm, height=9.0 * cm)
        f_img.hAlign = 'CENTER'
        story.append(f_img)
        story.append(Spacer(1, 4))

    story.append(Paragraph(
        '<b>Target Luaran Projek:</b> (1) Proposal singkat (Tahap 1); (2) Citra komposit bebas awan &amp; dokumentasi parameter citra (Tahap 2); '
        '(3) Script Google Earth Engine yang terdokumentasi dan <i>reproducible</i> beserta hasil indeks spektral, klasifikasi, uji akurasi, dan <i>change detection</i> (Tahap 3); '
        'serta (4) Peta tematik layout <b>QGIS</b>, laporan akhir ilmiah lengkap, slide presentasi, dan video presentasi kelompok (Tahap 4).',
        body_st
    ))

    doc.build(story, canvasmaker=ProposalCanvas)
    pdf_doc = pymupdf.open(out_pdf)
    print(f'Proposal PDF created: {out_pdf} ({pdf_doc.page_count} pages)')


def build_docx():
    out_docx = os.path.join(UAS_DIR, 'Proposal_Projek_PJJ_IKN.docx')
    doc = Document()
    for section in doc.sections:
        section.top_margin = Cm(1.6)
        section.bottom_margin = Cm(1.6)
        section.left_margin = Cm(2.2)
        section.right_margin = Cm(2.0)

    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(10.5)

    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists(LOGO_PATH):
        p_top.add_run().add_picture(LOGO_PATH, width=Inches(0.65))
        p_top.add_run('\n')
    r = p_top.add_run('PROPOSAL PROJEK AKHIR (UAS) PENGINDERAAN JARAK JAUH\n')
    r.bold = True
    r.font.size = Pt(12)
    r2 = p_top.add_run('Replikasi dan Pengembangan Alur Kerja Analisis Spasial Berbasis Citra Satelit\n')
    r2.bold = True
    r2.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    r3 = p_top.add_run('Program Studi Informatika, Fakultas Teknik Industri, UPN "Veteran" Yogyakarta | Dosen: Budi Santosa, S.Si., M.T.')
    r3.font.size = Pt(9.5)

    p_jdl = doc.add_paragraph()
    p_jdl.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rj = p_jdl.add_run(
        'Analisis Perubahan Tutupan Lahan (LULC) Kawasan IKN & Sepaku, Kabupaten Penajam Paser Utara (2019–2024) '
        'Berbasis Sentinel-2, Landsat 8/9, Dynamic World V1, dan Random Forest'
    )
    rj.bold = True
    rj.font.size = Pt(10.5)

    doc.add_heading('Identitas Kelompok', level=2)
    tbl_m = doc.add_table(rows=1, cols=3)
    tbl_m.style = 'Table Grid'
    hdr = tbl_m.rows[0].cells
    hdr[0].text, hdr[1].text, hdr[2].text = 'No', 'Nama Anggota', 'NIM'
    for no, nm, nim in MEMBERS:
        row = tbl_m.add_row().cells
        row[0].text, row[1].text, row[2].text = no, nm, nim

    doc.add_heading('1. Jurnal Referensi Utama', level=2)
    doc.add_paragraph(
        'Judul: Dynamic World, Near real-time global 10 m land use land cover mapping\n'
        'Penulis: Christopher F. Brown et al. (Scientific Data, Nature Portfolio, Vol. 9, Art. 251, 2022)\n'
        'DOI: https://doi.org/10.1038/s41597-022-01307-4\n'
        'Ringkasan: Klasifikasi LULC global 10 m secara Near Real-Time (NRT) berbasis Sentinel-2 L1C dan deep learning FCNN pada Google Earth Engine (9 kelas).'
    )

    doc.add_heading('2. Rencana Wilayah Kajian Baru (Area of Interest / AOI)', level=2)
    doc.add_paragraph(
        'Lokasi: Kawasan Inti Ibu Kota Nusantara (IKN) & Kecamatan Sepaku, Kab. Penajam Paser Utara hingga pesisir utara Teluk Balikpapan, Kalimantan Timur.\n'
        'Koordinat AOI: 116,55° BT – 116,90° BT dan 0,82° LS – 1,18° LS (Luas: 1.557,67 km² / 155.767,18 ha).\n'
        'Titik referensi: Titik Nol IKN (116,709°E, 0,973°S), Bendungan Sepaku Semoi (116,840°E, 0,909°S), Sungai/Desa Mentawir (116,771°E, 1,022°S).'
    )
    if os.path.exists(AOI_FIG):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(AOI_FIG, width=Inches(4.3))

    doc.add_heading('3. Alasan Pemilihan Wilayah & Modifikasi Metodologi', level=2)
    doc.add_paragraph(
        'Wilayah IKN & Sepaku dipilih karena mengalami transformasi tutupan lahan tercepat akibat proyek strategis nasional (2019–2024 mencakup kondisi sebelum pembangunan, persiapan awal, dan konstruksi masif) serta memuat 7 kelas tutupan lahan yang lengkap.\n'
        'Pengembangan dari jurnal asli meliputi: (1) Fokus lokal IKN–Sepaku; (2) Multi-epoch 2019, 2021, 2024 (komposit Apr–Okt); '
        '(3) Multi-sensor Sentinel-2 L2A (Cloud Score+ & SCL) + Landsat 8/9 C2 L2 (QA_PIXEL); '
        '(4) Penambahan 5 indeks spektral (NDVI, NDWI McFeeters, NDBI, NBR, SAVI); '
        '(5) Perbandingan Dynamic World V1 (mask label=8 -> 7 kelas) vs Random Forest S2 (10m) vs RF L8/9 (30m); '
        '(6) Post-classification change detection (matriks transisi 7x7, deforestasi, urbanisasi) dan layout peta tematik QGIS.'
    )

    doc.add_heading('4. Tujuan & Target Luaran', level=2)
    doc.add_paragraph(
        'Tujuan: (1) Menganalisis dinamika LULC & indeks spektral IKN 2019–2024; (2) Membandingkan performa Dynamic World V1 dan Random Forest multi-sensor; '
        '(3) Mengkuantifikasi deforestasi dan urbanisasi. Luaran: Script GEE reproducible, peta tematik QGIS, laporan akhir ilmiah, serta slide dan video presentasi kelompok.'
    )

    doc.save(out_docx)
    print(f'Proposal DOCX created: {out_docx}')


if __name__ == '__main__':
    build_pdf()
    build_docx()
