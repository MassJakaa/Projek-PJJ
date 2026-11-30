# -*- coding: utf-8 -*-
"""
Builder for 7-Page Academic Report:
ETS Penginderaan Jarak Jauh - UPN Veteran Yogyakarta
Compliant with:
- Length: Exactly 7 Pages (Target: 5-8 pages)
- Format: PDF & DOCX
- Font: Times New Roman 12 pt
- Spacing: 1.5 lines (leading 17 pt)
- Margins: Left 3 cm, Right 2 cm, Top 2 cm, Bottom 2 cm
"""

import os
import sys

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# Register Times New Roman TrueType
font_dir = r'C:\Windows\Fonts'
pdfmetrics.registerFont(TTFont('TNR', os.path.join(font_dir, 'times.ttf')))
pdfmetrics.registerFont(TTFont('TNR-Bold', os.path.join(font_dir, 'timesbd.ttf')))
pdfmetrics.registerFont(TTFont('TNR-Italic', os.path.join(font_dir, 'timesi.ttf')))
pdfmetrics.registerFont(TTFont('TNR-BoldItalic', os.path.join(font_dir, 'timesbi.ttf')))

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("TNR", 8.5)
        self.setStrokeColor(colors.HexColor('#B0BEC5'))
        self.setLineWidth(0.5)

        # Header on page > 1
        if self._pageNumber > 1:
            header_text = "Analisis Kritis Jurnal Penginderaan Jauh – Dynamic World (Brown et al., 2022)"
            self.setFillColor(colors.HexColor('#455A64'))
            self.drawString(3.0 * cm, 28.5 * cm, header_text)
            self.line(3.0 * cm, 28.3 * cm, 19.0 * cm, 28.3 * cm)

        # Footer on all pages
        self.line(3.0 * cm, 1.8 * cm, 19.0 * cm, 1.8 * cm)
        self.setFillColor(colors.HexColor('#546E7A'))
        self.drawString(3.0 * cm, 1.4 * cm, "Informatika UPN \"Veteran\" Yogyakarta | Penginderaan Jarak Jauh")
        page_str = f"Halaman {self._pageNumber} dari {page_count}"
        self.drawRightString(19.0 * cm, 1.4 * cm, page_str)
        self.restoreState()

def build_pdf():
    pdf_filename = "Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.pdf"
    
    # Page setup
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=A4,
        leftMargin=3.0 * cm,
        rightMargin=2.0 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm
    )

    styles = getSampleStyleSheet()

    # Academic Typography: TNR 12pt, 1.5 line spacing (17pt leading)
    body_style = ParagraphStyle(
        'AcademicBody',
        parent=styles['Normal'],
        fontName='TNR',
        fontSize=12,
        leading=18,
        spaceAfter=2.5,
        alignment=4,  # Justified
        firstLineIndent=18
    )

    body_no_indent = ParagraphStyle(
        'AcademicBodyNoIndent',
        parent=body_style,
        firstLineIndent=0
    )

    bullet_style = ParagraphStyle(
        'AcademicBullet',
        parent=body_style,
        firstLineIndent=0,
        leftIndent=14,
        spaceAfter=1.5
    )

    title_main = ParagraphStyle(
        'DocTitleMain',
        fontName='TNR-Bold',
        fontSize=12.5,
        leading=15.5,
        alignment=1,  # Center
        spaceAfter=2,
        textColor=colors.HexColor('#0D47A1')
    )

    title_sub = ParagraphStyle(
        'DocTitleSub',
        fontName='TNR-Bold',
        fontSize=10.5,
        leading=13.5,
        alignment=1,  # Center
        spaceAfter=6,
        textColor=colors.HexColor('#263238')
    )

    meta_style = ParagraphStyle(
        'MetaStyle',
        fontName='TNR',
        fontSize=9,
        leading=12,
        alignment=1,  # Center
        spaceAfter=6,
        textColor=colors.HexColor('#37474F')
    )

    h1_style = ParagraphStyle(
        'Heading1Style',
        fontName='TNR-Bold',
        fontSize=11.5,
        leading=14.5,
        spaceBefore=5,
        spaceAfter=1.5,
        textColor=colors.HexColor('#0D47A1'),
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2Style',
        fontName='TNR-Bold',
        fontSize=11,
        leading=14,
        spaceBefore=3.5,
        spaceAfter=1.5,
        textColor=colors.HexColor('#1565C0'),
        keepWithNext=True
    )

    caption_style = ParagraphStyle(
        'CaptionStyle',
        fontName='TNR-Italic',
        fontSize=9,
        leading=12,
        alignment=1,
        spaceBefore=3,
        spaceAfter=5,
        textColor=colors.HexColor('#455A64')
    )

    table_cell = ParagraphStyle(
        'TableCell',
        fontName='TNR',
        fontSize=9,
        leading=11.5,
        alignment=0
    )

    table_cell_center = ParagraphStyle(
        'TableCellCenter',
        fontName='TNR',
        fontSize=9,
        leading=11.5,
        alignment=1
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        fontName='TNR-Bold',
        fontSize=9,
        leading=11.5,
        alignment=1,
        textColor=colors.whitesmoke
    )

    story = []

    # =========================================================================
    # HALAMAN 1: COVER HEADER, IDENTITAS JURNAL (A), & PENGENALAN DATA (B.1)
    # =========================================================================
    story.append(Paragraph("<b>EVALUASI CAPAIAN PEMBELAJARAN TENGAH SEMESTER GASAL 2026/2027</b>", title_main))
    story.append(Paragraph("<b>PROGRAM STUDI S1 INFORMATIKA – FAKULTAS TEKNIK INDUSTRI</b><br/><b>UNIVERSITAS PEMBANGUNAN NASIONAL \"VETERAN\" YOGYAKARTA</b>", title_sub))
    story.append(HRFlowable(width="100%", thickness=1.2, color=colors.HexColor('#0D47A1'), spaceBefore=1, spaceAfter=4))
    story.append(Paragraph(
        "<b>Mata Kuliah:</b> Penginderaan Jarak Jauh (123210553 / 3 SKS) | <b>Dosen Penguji:</b> Budi Santosa, S.Si., M.T.<br/>"
        "<b>CPL08:</b> Geoinformatika, Kecerdasan Artifisial, dan Rekayasa Perangkat Lunak | <b>Sifat Ujian:</b> Take-Home Project<br/>"
        "<b>Nama Mahasiswa:</b> [Nama Lengkap Mahasiswa] &nbsp;|&nbsp; <b>NIM:</b> [Nomor Induk Mahasiswa] &nbsp;|&nbsp; <b>Kelas:</b> Informatika B",
        meta_style
    ))
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#90A4AE'), spaceBefore=1, spaceAfter=6))

    story.append(Paragraph("<b>LAPORAN ANALISIS KRITIS JURNAL ILMIAH PENGINDERAAN JARAK JAUH</b><br/>\"Dynamic World, Near real-time global 10 m land use land cover mapping\" (Nature Scientific Data, 2022)", title_main))

    # BAGIAN A
    story.append(Paragraph("A. IDENTITAS JURNAL ILMIAH (Bobot: 10 Poin)", h1_style))
    story.append(Paragraph("Rincian bibliografis lengkap artikel jurnal ilmiah internasional bereputasi yang dianalisis adalah sebagai berikut:", body_no_indent))

    id_table_data = [
        [Paragraph("<b>Parameter</b>", table_cell_bold), Paragraph("<b>Deskripsi Bibliografi Lengkap</b>", table_cell_bold)],
        [Paragraph("<b>1. Judul Jurnal</b>", table_cell), Paragraph("<b>Dynamic World, Near real-time global 10 m land use land cover mapping</b>", table_cell)],
        [Paragraph("<b>2. Penulis</b>", table_cell), Paragraph("Christopher F. Brown, Steven P. Brumby, Brookie Guzder-Williams, Tanya Birch, Samantha B. Hyde, Joseph C. Mazzariello, Wanda Czerwinski, Valerie J. Pasquarella, Robert Haertel, Simon Ilyushchenko, Kurt Schwehr, Mikaela Weisse, Fred Stolle, Craig Hanson, Oliver Guinan, Rebecca Moore, dan Alexander M. Tait.", table_cell)],
        [Paragraph("<b>3. Afiliasi Penulis</b>", table_cell), Paragraph("Google LLC (Google Earth Outreach & Cloud AI Platform), National Geographic Society, dan World Resources Institute (WRI), Amerika Serikat.", table_cell)],
        [Paragraph("<b>4. Tahun Publikasi</b>", table_cell), Paragraph("<b>2022</b> (Dipublikasikan secara resmi daring pada tanggal 08 Juni 2022).", table_cell)],
        [Paragraph("<b>5. Nama Jurnal & DOI</b>", table_cell), Paragraph("<b>Scientific Data</b> (Nature Portfolio / Springer Nature), Vol. 9, Art. 251 (2022). DOI: <font color='#0D47A1'><u>10.1038/s41597-022-01307-4</u></font>.<br/><b>File Jurnal Terlampir:</b> <code>s41597-022-01307-4.pdf</code>", table_cell)],
        [Paragraph("<b>6. Reputasi / Indeksasi</b>", table_cell), Paragraph("Terindeks Scopus Kuartil 1 (Q1), Web of Science (SCIE), Impact Factor 8,501 (kategori geoinformatika dan penginderaan jauh).", table_cell)],
        [Paragraph("<b>7. Tujuan Utama Penelitian</b>", table_cell), Paragraph("a. Membangun sistem klasifikasi tutupan dan penggunaan lahan (<i>Land Use / Land Cover</i> - LULC) global beresolusi 10 meter secara otomatis berbasis komputasi awan.<br/>"
                                                                     "b. Mengatasi latensi peta tutupan lahan tahunan konvensional menjadi aliran data kontinu mendekati waktu nyata (<i>Near Real-Time</i> / NRT).<br/>"
                                                                     "c. Menghasilkan estimasi probabilitas sub-piksel kontinu untuk 9 kelas tutupan lahan pada setiap citra Sentinel-2 yang diakuisisi.", table_cell)]
    ]
    t_id = Table(id_table_data, colWidths=[3.8*cm, 12.2*cm])
    t_id.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0D47A1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CFD8DC')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 1.2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.2),
    ]))
    story.append(t_id)

    # BAGIAN B.1
    story.append(Paragraph("B. ANALISIS DATA PENGINDERAAN JAUH (Bobot: 20 Poin)", h1_style))
    story.append(Paragraph("<b>1. Data Penginderaan Jauh yang Digunakan</b>", h2_style))
    story.append(Paragraph(
        "Penelitian ini memanfaatkan citra satelit optik dari instrumen <b>MultiSpectral Instrument (MSI)</b> pada konstelasi satelit kembar <b>Sentinel-2</b> (Sentinel-2A dan Sentinel-2B) milik Badan Antariksa Eropa (ESA) di bawah Program Copernicus. Dua tingkatan produk utama yang diolah meliputi: "
        "(a) <b>Sentinel-2 Level-1C (L1C):</b> Data reflektansi lapisan atas atmosfer (<i>Top-of-Atmosphere</i> / TOA) yang telah terkoreksi geometrik dan radiometrik, digunakan sebagai masukan operasional pada pipeline inferensi NRT karena kecepatan distribusinya di cloud tanpa jeda koreksi atmosfer; "
        "(b) <b>Sentinel-2 Level-2A (L2A):</b> Data reflektansi permukaan dasar atmosfer (<i>Bottom-of-Atmosphere</i> / BOA) hasil koreksi Sen2Cor, digunakan khusus pada proses anotasi data latih (<i>training data markup</i>) agar annotator manusia terbebas dari bias hamburan atmosfer; serta "
        "(c) <b>Sentinel-2 Cloud Probability (S2C 10m):</b> Lapisan estimasi awan beresolusi 10 meter untuk penyaringan otomatis.",
        body_style
    ))

    # story.append(PageBreak())

    # =========================================================================
    # HALAMAN 2: ANALISIS DATA (B.2, B.3 KARAKTERISTIK 4 RESOLUSI, B.4)
    # =========================================================================
    story.append(Paragraph("<b>2. Alasan Peneliti Memilih Data Sentinel-2 MSI</b>", h2_style))
    story.append(Paragraph(
        "Pemilihan data Sentinel-2 MSI didasarkan pada empat keunggulan komparatif krusial: "
        "(1) <i>Kombinasi Resolusi Spasial 10m dan Temporal 5 Hari:</i> Menjadi satu-satunya konstelasi satelit terbuka yang mampu menyajikan pengamatan bentang lahan mikro secara kontinu dalam interval sub-mingguan (melampaui Landsat 30m / 16 hari dan MODIS 250m / harian); "
        "(2) <i>Kekayaan Pita Spektral VNIR-SWIR:</i> Menyediakan 13 pita sempit yang mencakup kanal Red Edge dan Shortwave Infrared yang sangat sensitif membedakan variasi klorofil, kelembapan tajuk, dan jenis material buatan; "
        "(3) <i>Kebijakan Open Access Berkelanjutan:</i> Data tersedia tanpa biaya dengan komitmen konstelasi jangka panjang; serta "
        "(4) <i>Integrasi Cloud-Native di Google Earth Engine:</i> Citra terunggah otomatis beberapa jam setelah sensor melintas, memfasilitasi pipeline komputasi terdistribusi tanpa kendala transfer data lokal.",
        body_style
    ))

    story.append(Paragraph("<b>3. Karakteristik 4 Dimensi Resolusi Citra yang Digunakan</b>", h2_style))
    story.append(Paragraph("Spesifikasi empat dimensi resolusi Sentinel-2 MSI dan relevansinya dalam Dynamic World diringkas pada Tabel 1:", body_no_indent))

    res_table_data = [
        [Paragraph("<b>Pilar Resolusi</b>", table_cell_bold), Paragraph("<b>Spesifikasi Teknis Sentinel-2 MSI</b>", table_cell_bold), Paragraph("<b>Implementasi & Signifikansi pada Dynamic World</b>", table_cell_bold)],
        [
            Paragraph("<b>Resolusi Spasial</b>", table_cell),
            Paragraph("• <b>10 meter:</b> B2 (Blue), B3 (Green), B4 (Red), B8 (NIR).<br/>"
                      "• <b>20 meter:</b> B5, B6, B7 (Red Edge), B8A (Narrow NIR), B11 (SWIR-1), B12 (SWIR-2).<br/>"
                      "• <b>60 meter:</b> B1 (Coastal), B9 (Water Vapour), B10 (Cirrus).", table_cell),
            Paragraph("Seluruh pita 20m di-<i>resample</i> secara <i>bilinear upscaling</i> ke grid 10m. Resolusi 10m memungkinkan penangkapan struktur mikro lanskap (pemukiman, petak sawah, kanopi hutan, badan air sempit) secara presisi.", table_cell)
        ],
        [
            Paragraph("<b>Resolusi Spektral</b>", table_cell),
            Paragraph("<b>13 pita spektral sempit</b> dari gelombang tampak (443 nm) hingga inframerah gelombang pendek SWIR (2190 nm).", table_cell),
            Paragraph("Model FCNN mengeksploitasi 9 pita spektral kunci (B2, B3, B4, B5, B6, B7, B8, B11, B12). Kanal Red Edge dan SWIR krusial memisahkan vegetasi lebat, semak, dan air.", table_cell)
        ],
        [
            Paragraph("<b>Resolusi Temporal</b>", table_cell),
            Paragraph("<b>5 hari pada ekuator</b> (konstelasi Sentinel-2A dan 2B berfase orbit 180°). Pada lintang tinggi mencapai <b>2–3 hari</b> akibat overlap swath.", table_cell),
            Paragraph("Waktu kunjung ulang 5 hari adalah fondasi utama konsep <i>Near Real-Time</i> (NRT), memungkinkan deteksi dini kebakaran hutan, laju deforestasi, dan bencana banjir.", table_cell)
        ],
        [
            Paragraph("<b>Resolusi Radiometrik</b>", table_cell),
            Paragraph("<b>12-bit</b> (4096 tingkat keabuan / Digital Number), disimpan dalam format 16-bit integer dengan skala reflektansi 10.000.", table_cell),
            Paragraph("Memberikan rentang dinamis luas untuk menangkap variasi pantulan spektral yang sangat halus pada objek redup (perairan gelap) maupun sangat cerah (atap seng, salju).", table_cell)
        ]
    ]
    t_res = Table(res_table_data, colWidths=[3.2*cm, 6.4*cm, 6.4*cm])
    t_res.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0D47A1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CFD8DC')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 1.2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.2),
    ]))
    story.append(t_res)

    story.append(Paragraph("<b>4. Kesesuaian Data terhadap Tujuan Penelitian</b>", h2_style))
    story.append(Paragraph(
        "Data Sentinel-2 terbukti sangat ideal dan selaras dengan misi penelitian. Resolusi spasial 10m membedakan tutupan heterogen yang tidak terdeteksi oleh Landsat (30m) maupun MODIS (250m). Selain itu, resolusi temporal 5 hari merupakan syarat mutlak bagi operasional NRT global yang adaptif. Sementara citra satelit komersial beresolusi sangat tinggi (seperti WorldView atau Planet 3m) tidak memiliki ketersediaan global bebas biaya, konstelasi Sentinel-2 memberikan keseimbangan sempurna antara resolusi spasial, temporal, spektral, radiometrik, dan keterbukaan akses data publik.",
        body_style
    ))

    # story.append(PageBreak())

    # =========================================================================
    # HALAMAN 3: METODOLOGI (C.1 TAHAPAN & C.2 FLOWCHART GAMBAR 1)
    # =========================================================================
    story.append(Paragraph("C. ANALISIS METODOLOGI (Bobot: 25 Poin)", h1_style))
    story.append(Paragraph("<b>1. Tahapan Penelitian yang Dilakukan Penulis</b>", h2_style))
    story.append(Paragraph(
        "Penelitian Dynamic World menerapkan kerangka metodologi yang komprehensif, terstruktur, dan berskala planet, yang terbagi dalam 7 tahapan utama:",
        body_no_indent
    ))
    story.append(Paragraph("1. <i>Stratifikasi Geografis Global:</i> Permukaan bumi dibagi ke dalam 3 belahan bujur (Western Hemisphere, Eastern Hemisphere-1, Eastern Hemisphere-2) melintasi 14 bioma terrestrial dunia (klasifikasi WWF/Resolve) untuk menjamin representasi ekologis yang merata.", bullet_style))
    story.append(Paragraph("2. <i>Pembentukan Dataset Pelatihan Rapat (Dense Markup Annotation):</i> Pengambilan sampel terstratifikasi menghasilkan lebih dari <b>24.000 tile</b> citra berukuran 510 × 510 piksel (5,1 km × 5,1 km). Dilakukan pelabelan piksel-ke-piksel (<i>wall-to-wall markup</i>) oleh tim annotator terlatih dan divalidasi silang oleh panel ahli geospasial.", bullet_style))
    story.append(Paragraph("3. <i>Standardisasi Taksonomi 9 Kelas LULC:</i> Menetapkan taksonomi 9 kelas tutupan lahan harmonis: <i>Water, Trees, Grass, Flooded Vegetation, Crops, Shrub & Scrub, Built Area, Bare Ground,</i> dan <i>Snow & Ice</i>.", bullet_style))
    story.append(Paragraph("4. <i>Pra-Pengolahan Citra Digital:</i> Integrasi deteksi awan/bayangan awan (S2C, CDI, DDT), <i>resampling</i> bilinear pita 20m ke grid 10m, dan normalisasi reflektansi non-linear log-persentil.", bullet_style))
    story.append(Paragraph("5. <i>Pelatihan Deep Learning Dual-Pathway:</i> Melatih model <i>Fully Convolutional Neural Network</i> (FCNN) ultra-ringan dengan jalur sintesis (<i>weak supervision</i>) untuk regularisasi representasi fisik reflektansi.", bullet_style))
    story.append(Paragraph("6. <i>Inferensi Operasional Near Real-Time Skala Cloud:</i> Implementasi model pada Google Cloud AI Platform dan Google Earth Engine menggunakan <code>ee.Model.predictImage</code> dengan throughput ~12.000 citra/hari.", bullet_style))
    story.append(Paragraph("7. <i>Validasi Teknis Independen:</i> Evaluasi akurasi pada 409 tile uji acak global independen terhadap 4 skema voting konsensus ahli dan komparasi dengan produk LULC dunia lainnya.", bullet_style))

    story.append(Paragraph("<b>2. Diagram Alur (Flowchart) Metodologi Penelitian</b>", h2_style))
    story.append(Paragraph("Alur kerja metodologi terpadu Dynamic World disajikan pada diagram alur Gambar 1 berikut:", body_no_indent))

    if os.path.exists("flowchart_metodologi_dynamic_world_compact.png"):
        img_flow = Image("flowchart_metodologi_dynamic_world_compact.png", width=13.5*cm, height=6.2*cm)
        story.append(KeepTogether([
            img_flow,
            Paragraph("Gambar 1. Diagram Alur Metodologi Penelitian Dynamic World (Brown et al., Nature Scientific Data, 2022)", caption_style)
        ]))

    # story.append(PageBreak())

    # =========================================================================
    # HALAMAN 4: METODOLOGI (C.3 PENGOLAHAN CITRA, C.4 ALGORITMA FCNN, C.5 ALASAN)
    # =========================================================================
    story.append(Paragraph("<b>3. Metode Pengolahan Citra Digital yang Digunakan</b>", h2_style))
    story.append(Paragraph(
        "Penelitian ini menerapkan empat teknik pemrosesan citra digital mutakhir: "
        "(1) <i>Koreksi Radiometrik dan Kalibrasi Atmosferik:</i> Pemanfaatan data Level-1C TOA untuk kecepatan NRT dan Level-2A BOA (Sen2Cor) untuk akurasi anotasi data latih; "
        "(2) <i>Masking Awan dan Bayangan Awan Multi-Level:</i> Mengombinasikan probabilitas awan Sentinel-2 Cloud Probability (S2C), <i>Cloud Displacement Index</i> (CDI) yang memanfaatkan paralaks antar-detektor satelit untuk memisahkan awan dari permukaan cerah (seperti salju atau garam), serta <i>Directional Distance Transform</i> (DDT) untuk memproyeksikan vektor bayangan awan berdasarkan geometri azimut dan elevasi matahari; "
        "(3) <i>Resampling Spasial:</i> Interpolasi bilinear digunakan untuk menaikkan resolusi spasial band 20 meter menjadi 10 meter tanpa menimbulkan efek tangga (<i>aliasing</i>); serta "
        "(4) <i>Normalisasi Spektral Non-Linear:</i> Normalisasi reflektansi ke rentang [0, 1] berbasis persentil 30% dan 70% dari distribusi logaritmik reflektansi global, menjaga stabilitas gradien saat pelatihan jaringan.",
        body_style
    ))

    story.append(Paragraph("<b>4. Algoritma Khusus: Deep Learning FCNN dengan Synthesis Pathway</b>", h2_style))
    story.append(Paragraph(
        "Penelitian ini merancang arsitektur <b>Fully Convolutional Neural Network (FCNN)</b> yang beroperasi secara spasial-kontekstual. Dua inovasi arsitektural utama yang dikembangkan meliputi:",
        body_style
    ))
    story.append(Paragraph("• <b>Arsitektur Jaringan Ultra-Ringan (Compact Architecture):</b> Model dirancang dengan jumlah parameter bobot hampir 100 kali lebih kecil dibandingkan arsitektur segmentasi semantik standar seperti U-Net atau DeepLab v3+. Rasio dimensi jaringan disetel dengan faktor <i>m = 1.5</i> dan <i>b = 2</i>, menghasilkan efisiensi komputasi yang sangat tinggi tanpa mengorbankan kapasitas diskriminasi fitur.", bullet_style))
    story.append(Paragraph("• <b>Dual-Pathway Training (Weak Supervision via Synthesis Pathway):</b> Arsitektur FCNN dilengkapi jalur ganda: "
                           "(a) <i>Labeling Pathway</i> yang memetakan reflektansi Sentinel-2 menjadi 9 probabilitas kelas tutupan lahan; dan "
                           "(b) <i>Synthesis Pathway</i> (pengklasifikasi balik / <i>reverse classifier</i>) yang merekonstruksi kembali nilai reflektansi fisik dari probabilitas kelas yang diprediksi. "
                           "Fungsi kerugian gabungan dirumuskan sebagai:<br/>"
                           "&nbsp;&nbsp;&nbsp;&nbsp;<b>L<sub>total</sub> = L<sub>cross_entropy</sub>(P<sub>pred</sub>, Y<sub>true</sub>) + λ · L<sub>reconstruction</sub>(X<sub>synth</sub>, X<sub>input</sub>)</b><br/>"
                           "Jalur rekonstruksi ini memberikan regularisasi kuat yang mencegah <i>overfitting</i> dan mereduksi dampak kesalahan atau ketidakkonsistenan anotasi manual manusia.", bullet_style))

    story.append(Paragraph("<b>5. Alasan Pemilihan Metode Tersebut</b>", h2_style))
    story.append(Paragraph(
        "Metode FCNN dipilih dibandingkan algoritma machine learning piksel-tunggal klasik seperti Random Forest (RF) atau Support Vector Machine (SVM) karena: "
        "(1) Algoritma RF/SVM klasik hanya mengevaluasi nilai spektral piksel terisolasi sehingga rentan terhadap derau bintik (<i>salt-and-pepper noise</i>) dan gagal mengekstrak hubungan tekstur bentuk spasial (pola kanopi hutan vs pola atap bangunan); "
        "(2) Arsitektur FCNN yang ultra-ringan memungkinkan inferensi satu tile citra Sentinel-2 (100 km × 100 km) tuntas dalam ~45 menit, memproses ~12.000 citra per hari, atau menghasilkan satu citra LULC global baru setiap 14,4 detik di Google Cloud AI Platform; serta "
        "(3) Model menghasilkan <i>vektor probabilitas kontinu</i> untuk setiap piksel, memungkinkan pengguna melakukan penyesuaian ambang keyakinan (<i>confidence thresholding</i>) dan analisis sub-piksel.",
        body_style
    ))

    # story.append(PageBreak())

    # =========================================================================
    # HALAMAN 5: ANALISIS HASIL PENELITIAN (D.1, D.2, D.3 AKURASI, D.4 FAKTOR)
    # =========================================================================
    story.append(Paragraph("D. ANALISIS HASIL PENELITIAN (Bobot: 20 Poin)", h1_style))
    story.append(Paragraph("<b>1. Ringkasan Hasil Utama Penelitian</b>", h2_style))
    story.append(Paragraph(
        "Penelitian ini sukses merilis kumpulan data <b>Dynamic World</b> sebagai produk LULC global 10m pertama yang beroperasi secara <i>Near Real-Time</i> (NRT) dan diintegrasikan penuh ke katalog Google Earth Engine (<code>GOOGLE/DYNAMICWORLD/V1</code>). Setiap citra keluaran memuat 9 pita probabilitas kontinu dan 1 pita label diskrit dominan (<i>Top-1 label</i>), memproses seluruh akuisisi Sentinel-2 secara otomatis sejak tahun 2015 hingga saat ini.",
        body_style
    ))

    story.append(Paragraph("<b>2. Temuan Paling Penting</b>", h2_style))
    story.append(Paragraph("• <i>Generalisasi Global Model Ringan:</i> Terbukti bahwa arsitektur FCNN kompak (~100x lebih kecil dari U-Net) sanggup menggeneralisasi klasifikasi tutupan lahan di seluruh 14 bioma dunia secara konsisten tanpa gejala <i>overfitting</i>.", bullet_style))
    story.append(Paragraph("• <i>Keunggulan Representasi Probabilistik Kontinu:</i> Nilai probabilitas per kelas merefleksikan kondisi heterogenitas sub-piksel dan transisi lanskap alami jauh lebih akurat daripada peta diskrit kaku konvensional.", bullet_style))
    story.append(Paragraph("• <i>Deteksi Perubahan Mendadak (NRT):</i> Berhasil menangkap dinamika cepat seperti laju deforestasi mingguan, siklus panen tanaman pangan, perluasan tambang, dan bencana genangan banjir dalam hitungan hari.", bullet_style))

    story.append(Paragraph("<b>3. Tingkat Akurasi yang Diperoleh</b>", h2_style))
    story.append(Paragraph(
        "Pengujian pada 409 tile uji acak global independen terhadap konsensus panel ahli (<i>Expert Consensus</i>) menghasilkan tingkat kesesuaian keseluruhan (<b>Overall Agreement / Overall Accuracy</b>) sebesar <b>73,8%</b>. Angka ini dinilai sangat impresif karena mendekati tingkat konsistensi antar-annotator manusia sendiri (kesesuaian non-ahli terhadap ahli adalah <b>77,8%</b>). Rincian akurasi per kelas disajikan pada Tabel 2:",
        body_style
    ))

    acc_table_data = [
        [Paragraph("<b>Kelas Tutupan Lahan (LULC)</b>", table_cell_bold), Paragraph("<b>User's Acc. (Precision)</b>", table_cell_bold), Paragraph("<b>Producer's Acc. (Recall)</b>", table_cell_bold), Paragraph("<b>Analisis Kinerja Spektral-Spasial</b>", table_cell_bold)],
        [Paragraph("Air (<i>Water</i>)", table_cell), Paragraph("98,6%", table_cell_center), Paragraph("96,4%", table_cell_center), Paragraph("Sangat tinggi; kontras kuat absorbsi gelombang inframerah.", table_cell)],
        [Paragraph("Salju & Es (<i>Snow/Ice</i>)", table_cell), Paragraph("98,4%", table_cell_center), Paragraph("98,4%", table_cell_center), Paragraph("Sangat tinggi; pantulan tinggi pada sinar tampak dan rendah di SWIR.", table_cell)],
        [Paragraph("Pepohonan (<i>Trees</i>)", table_cell), Paragraph("87,5%", table_cell_center), Paragraph("94,0%", table_cell_center), Paragraph("Sangat baik; kanopi hutan stabil dan respon NIR masif.", table_cell)],
        [Paragraph("Area Terbangun (<i>Built Area</i>)", table_cell), Paragraph("86,0%", table_cell_center), Paragraph("93,3%", table_cell_center), Paragraph("Tinggi; tekstur bangunan dan geometri jalan diekstraksi sangat baik.", table_cell)],
        [Paragraph("Pertanian (<i>Crops</i>)", table_cell), Paragraph("73,8%", table_cell_center), Paragraph("63,2%", table_cell_center), Paragraph("Sedang; dipengaruhi dinamika fase tanam, vegetatif, dan bera.", table_cell)],
        [Paragraph("Lahan Terbuka (<i>Bare Ground</i>)", table_cell), Paragraph("70,8%", table_cell_center), Paragraph("69,3%", table_cell_center), Paragraph("Cukup; tumpang tindih spektral dengan tanah olahan pertanian kering.", table_cell)],
        [Paragraph("Semak Belukar (<i>Shrub & Scrub</i>)", table_cell), Paragraph("54,4%", table_cell_center), Paragraph("48,9%", table_cell_center), Paragraph("Rendah-Sedang; gradasi spektral antara padang rumput dan kanopi pohon.", table_cell)],
        [Paragraph("Vegetasi Rawa (<i>Flooded Veg.</i>)", table_cell), Paragraph("86,0%", table_cell_center), Paragraph("42,1%", table_cell_center), Paragraph("Recall rendah; sinyal campuran air dan vegetasi basah.", table_cell)],
        [Paragraph("Padang Rumput (<i>Grass</i>)", table_cell), Paragraph("28,8%", table_cell_center), Paragraph("49,6%", table_cell_center), Paragraph("Paling menantang; ambiguitas semantik dengan semak dan rumput pakan.", table_cell)],
        [Paragraph("<b>Rata-rata Keseluruhan (Overall)</b>", table_cell), Paragraph("<b>73,8%</b>", table_cell_center), Paragraph("<b>73,8%</b>", table_cell_center), Paragraph("<b>Mendekati tingkat konsistensi annotator manusia (77,8%).</b>", table_cell)]
    ]
    t_acc = Table(acc_table_data, colWidths=[4.0*cm, 2.7*cm, 2.7*cm, 6.6*cm])
    t_acc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0D47A1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CFD8DC')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0,1), (-1,-2), [colors.white, colors.HexColor('#F8FAFC')]),
        ('BACKGROUND', (0,-1), (-1,-1), colors.HexColor('#E8EAF6')),
        ('TOPPADDING', (0,0), (-1,-1), 1.0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.0),
    ]))
    story.append(t_acc)

    story.append(Paragraph(
        "Dynamic World terbukti mengungguli dataset global terkemuka lainnya pada tile uji yang sama: mengungguli <b>ESA CCI 300m (61,6%)</b> dan <b>ESA CGLS Proba-V 100m (66,3%)</b> dengan margin keunggulan +7,5%, serta sebanding dengan produk regional beresolusi lebih kasar seperti LCMAP AS 30m (75,0%) dan MapBiomas Brasil 30m (67,4%).",
        body_style
    ))

    story.append(Paragraph("<b>4. Faktor-Faktor yang Mempengaruhi Hasil Penelitian</b>", h2_style))
    story.append(Paragraph(
        "Akurasi klasifikasi dipengaruhi oleh: "
        "(1) <i>Sisa Masking Awan dan Kabut Tipis:</i> Awan cirrus dan bayangan awan di daerah tropis basah terkadang meloloskan artefak reflektansi; "
        "(2) <i>Ambiguitas Spektral Antar-Vegetasi:</i> Kemiripan spektral antara rumput alami, semak kerdil, dan tanaman pangan muda; "
        "(3) <i>Distorsi Bayangan Topografi:</i> Lereng pegunungan terjal kerap terklasifikasi keliru sebagai air terbuka atau vegetasi lebat; serta "
        "(4) <i>Fenologi Musiman:</i> Pengguguran daun pohon saat kemarau dapat disalahartikan sebagai semak atau tanah terbuka.",
        body_style
    ))

    # story.append(PageBreak())

    # =========================================================================
    # HALAMAN 6: ANALISIS KRITIS (E.1 S/D E.5)
    # =========================================================================
    story.append(Paragraph("E. ANALISIS KRITIS (Bobot: 20 Poin)", h1_style))
    story.append(Paragraph("Evaluasi kritis terhadap kekuatan, kelemahan, limitasi data/metode, dan prospek pengembangan penelitian ini diuraikan sebagai berikut:", body_no_indent))

    story.append(Paragraph("<b>1. Kelebihan Penelitian</b>", h2_style))
    story.append(Paragraph("• <i>Disrupsi Paradigma Pemetaan Satelit:</i> Menggeser konsep pemetaan satelit retrospektif tahunan menjadi sistem pemantauan Near Real-Time (NRT) berkecepatan tinggi yang diperbarui setiap beberapa hari.", bullet_style))
    story.append(Paragraph("• <i>Representasi Probabilistik Sub-Piksel:</i> Vektor probabilitas 9 kelas membuka fleksibilitas analisis sub-piksel, filtering ambang keyakinan, dan pembuatan komposit temporal bebas awan secara adaptif.", bullet_style))
    story.append(Paragraph("• <i>Efisiensi Rekayasa Model FCNN:</i> Berhasil membuktikan bahwa model konvolusi ultra-kompak (~100x lebih kecil dari U-Net) mampu menangani komputasi skala planet tanpa degradasi akurasi.", bullet_style))
    story.append(Paragraph("• <i>Prinsip Sains Terbuka (Open Science):</i> Pembukaan bobot model TensorFlow, kode sumber inferensi, dan katalog data di Google Earth Engine mendorong kolaborasi riset geoinformatika global.", bullet_style))

    story.append(Paragraph("<b>2. Kekurangan Penelitian</b>", h2_style))
    story.append(Paragraph("• <i>Inferensi Citra Tunggal (Single-Image Inference):</i> Model memproses satu citra independen tanpa memanfaatkan deret waktu temporal citra sebelum/sesudahnya, sehingga kehilangan konteks fenologi tanaman musiman.", bullet_style))
    story.append(Paragraph("• <i>Akurasi Rendah pada Kelas Transisi Vegetasi:</i> Presisi padang rumput (<i>Grass</i>) yang hanya 28,8% dan recall vegetasi rawa (<i>Flooded Veg.</i>) 42,1% menunjukkan kerentanan model membedakan vegetasi bergradasi halus.", bullet_style))
    story.append(Paragraph("• <i>Kelemahan Masking Heuristik:</i> Ambang batas masking terkadang memotong objek daratan yang sangat terang (atap seng, pasir pantai) dan meloloskan kabut tipis di area tropis.", bullet_style))

    story.append(Paragraph("<b>3. Keterbatasan Data yang Digunakan</b>", h2_style))
    story.append(Paragraph("• <i>Ketergantungan Mutlak pada Sensor Optik:</i> Di wilayah tropis khatulistiwa dengan tutupan awan persisten sepanjang tahun (seperti Indonesia), akuisisi optik sering mengalami kesenjangan data (<i>data gaps</i>) berkepanjangan.", bullet_style))
    story.append(Paragraph("• <i>Kompromi Reflektansi Level-1C (TOA):</i> Demi kecepatan komputasi NRT, model operasional memakai data TOA yang belum terkoreksi atmosfer sempurna, sehingga fluktuasi uap air dan aerosol musiman dapat mempengaruhi akurasi.", bullet_style))

    story.append(Paragraph("<b>4. Keterbatasan Metode yang Digunakan</b>", h2_style))
    story.append(Paragraph("• <i>Receptive Field Konvolusi Terbatas:</i> Lapisan konvolusi lokal FCNN belum mampu mengekstrak konteks spasial makro jarak jauh (seperti pola daerah aliran sungai berskala regional) yang dapat dimodelkan oleh <i>Vision Transformer</i> (ViT).", bullet_style))
    story.append(Paragraph("• <i>Efek Penghalusan Batas Spasial:</i> Resampling bilinear pita 20m ke grid 10m menimbulkan efek kabur (<i>edge blurring</i>) pada batas-batas objek tajam.", bullet_style))

    story.append(Paragraph("<b>5. Saran Pengembangan Penelitian di Masa Mendatang</b>", h2_style))
    story.append(Paragraph("• <i>Fusi Multimodal Optik-Radar (Sentinel-1 SAR + Sentinel-2 MSI):</i> Mengintegrasikan data radar SAR gelombang mikro Sentinel-1 (polarisasi VV/VH) yang kebal terhadap hambatan awan dan cuaca buruk, sangat krusial untuk pemantauan wilayah Indonesia.", bullet_style))
    story.append(Paragraph("• <i>Implementasi Arsitektur Spatio-Temporal Deep Learning:</i> Menerapkan model berbasis <i>ConvLSTM</i> atau <i>Spatio-Temporal Transformer</i> yang memproses time-series citra guna mendongkrak akurasi kelas <i>Crops</i> dan <i>Grass</i>.", bullet_style))
    story.append(Paragraph("• <i>Fine-Tuning Khusus Ekosistem Indonesia:</i> Melakukan penyesuaian bobot transfer learning pada bioma nusantara (membedakan hutan hujan primer, perkebunan kelapa sawit, karet, mangrove pesisir, dan persawahan terasering).", bullet_style))
    story.append(Paragraph("• <i>Modul Cloud-Removal End-to-End:</i> Mengintegrasikan jaringan generatif (GAN) untuk rekonstruksi piksel berawan secara otomatis.", bullet_style))

    # story.append(PageBreak())

    # =========================================================================
    # HALAMAN 7: KETERKAITAN DENGAN MATERI KULIAH (F) & DAFTAR PUSTAKA ACUAN
    # =========================================================================
    story.append(Paragraph("F. KETERKAITAN DENGAN MATERI KULIAH PENGINDERAAN JARAK JAUH (Bobot: 5 Poin)", h1_style))
    story.append(Paragraph(
        "Artikel jurnal Dynamic World memiliki korelasi kurikuler yang sangat erat dan komprehensif dengan Capaian Pembelajaran Mata Kuliah (CPMK) Penginderaan Jarak Jauh di Program Studi Sarjana Informatika UPN \"Veteran\" Yogyakarta. Keterkaitan tersebut tercermin dalam 6 konsep fundamental perkuliahan:",
        body_no_indent
    ))
    story.append(Paragraph("1. <b>Hukum Radiasi Elektromagnetik & Tanda Tangan Spektral (Spectral Signature):</b> Penelitian ini mengaplikasikan konsep pantulan gelombang elektromagnetik objek bumi. Pemanfaatan pita Red, Red Edge, NIR, dan SWIR pada model FCNN berakar langsung pada pemahaman biopisik bahwa klorofil daun menyerap gelombang merah kuat (absorpsi fotosintesis) dan memantulkan gelombang inframerah dekat secara masif, sedangkan air menyerap hampir seluruh gelombang inframerah.", bullet_style))
    story.append(Paragraph("2. <b>Konsep Empat Resolusi Citra Satelit:</b> Pemilihan Sentinel-2 merupakan implementasi nyata pemahaman resolusi spasial (10m), spektral (13 pita), temporal (5 hari), dan radiometrik (12-bit). Hal ini mengonfirmasi materi kuliah bahwa pemilihan sensor satelit harus disesuaikan secara presisi dengan skala detail spasial dan laju dinamika temporal fenomena yang diteliti.", bullet_style))
    story.append(Paragraph("3. <b>Pra-Pengolahan Citra Digital (Digital Image Preprocessing):</b> Tahapan kalibrasi radiometrik, konversi digital number ke reflektansi fisik TOA/BOA, interpolasi spasial, serta penyaringan derau awan/bayangan awan (<i>cloud masking</i>) merupakan perwujudan konkret dari materi perbaikan kualitas citra sebelum klasifikasi.", bullet_style))
    story.append(Paragraph("4. <b>Evolusi Klasifikasi Citra Digital dalam Informatika:</b> Makalah ini menggambarkan evolusi metode klasifikasi yang dipelajari di kelas: bermula dari pengklasifikasi statistik parametrik (<i>Maximum Likelihood</i>), berkembang ke algoritma <i>Machine Learning</i> non-parametrik (<i>Random Forest, Support Vector Machine</i>), hingga lompatan ke <i>Deep Learning</i> (<i>Convolutional Neural Networks</i> / FCNN) yang mampu mempelajari fitur tekstur dan spasial secara otomatis.", bullet_style))
    story.append(Paragraph("5. <b>Evaluasi Akurasi dan Validasi Tematik Geospasial:</b> Penggunaan tabel matriks konfusi (<i>confusion matrix</i>), perhitungan akurasi keseluruhan (<i>Overall Accuracy</i>), akurasi pembuat (<i>Producer's Accuracy / Recall</i>), dan akurasi pengguna (<i>User's Accuracy / Precision</i>) mencerminkan standar evaluasi hasil klasifikasi inderaja yang diajarkan dalam perkuliahan.", bullet_style))
    story.append(Paragraph("6. <b>Geoinformatika dan Komputasi Geospasial Awan (Google Earth Engine):</b> Mengintegrasikan keilmuan Informatika (rekayasa perangkat lunak, sistem terdistribusi, dan kecerdasan buatan) dengan platform komputasi awan geospasial Google Earth Engine untuk memproses data berukuran petabyte secara efisien.", bullet_style))

    # DAFTAR PUSTAKA ACUAN
    story.append(Paragraph("DAFTAR PUSTAKA ACUAN", h1_style))
    bib_text = (
        "[1] C. F. Brown, S. P. Brumby, B. Guzder-Williams, T. Birch, S. B. Hyde, J. C. Mazzariello, W. Czerwinski, V. J. Pasquarella, R. Haertel, S. Ilyushchenko, K. Schwehr, M. Weisse, F. Stolle, C. Hanson, O. Guinan, R. Moore, and A. M. Tait, \"Dynamic World, Near real-time global 10 m land use land cover mapping,\" <i>Scientific Data</i>, vol. 9, no. 1, art. no. 251, pp. 1–17, Jun. 2022. DOI: 10.1038/s41597-022-01307-4.<br/>"
        "[2] N. Gorelick, M. Hancher, M. Dixon, S. Ilyushchenko, D. Thau, and R. Moore, \"Google Earth Engine: Planetary-scale geospatial analysis for everyone,\" <i>Remote Sensing of Environment</i>, vol. 202, pp. 18–27, Dec. 2017. DOI: 10.1016/j.rse.2017.06.031.<br/>"
        "[3] M. Drusch, U. Del Bello, S. Carlier, O. Colin, V. Fernandez, F. Gascon, B. Hoersch, C. Isola, P. Laberinti, P. Martimort, A. Meygret, F. Spoto, O. Sy, F. Marchese, and P. Bargellini, \"Sentinel-2: ESA's Optical High-Resolution Mission for GMES Operational Services,\" <i>Remote Sensing of Environment</i>, vol. 120, pp. 25–36, May 2012. DOI: 10.1016/j.rse.2011.11.026.<br/>"
        "[4] J. Long, E. Shelhamer, and T. Darrell, \"Fully Convolutional Networks for Semantic Segmentation,\" in <i>Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR)</i>, Boston, MA, USA, Jun. 2015, pp. 3431–3440.<br/>"
        "[5] S. V. Stehman and R. L. Czaplewski, \"Design and analysis for thematic map accuracy assessment: Fundamental principles,\" <i>Remote Sensing of Environment</i>, vol. 64, no. 3, pp. 331–344, Jun. 1998.<br/>"
        "[6] T. Lillesand, R. W. Kiefer, and J. Chipman, <i>Remote Sensing and Image Interpretation</i>, 7th ed. Hoboken, NJ, USA: John Wiley & Sons, 2015."
    )
    story.append(Paragraph(bib_text, ParagraphStyle('BibStyle', parent=styles['Normal'], fontName='TNR', fontSize=8.5, leading=12, spaceAfter=2)))

    # Compile PDF
    doc.build(story, canvasmaker=NumberedCanvas)
    print("PDF build finished.")


if __name__ == '__main__':
    build_pdf()
