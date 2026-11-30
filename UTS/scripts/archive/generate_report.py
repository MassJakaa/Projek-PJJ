# -*- coding: utf-8 -*-
"""
Full report generator for ETS Penginderaan Jarak Jauh
Jurusan Informatika, FTI, UPN Veteran Yogyakarta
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
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

# Register Fonts for ReportLab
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
        self.setFont("TNR", 9)
        self.setStrokeColor(colors.HexColor('#B0BEC5'))
        self.setLineWidth(0.5)

        # Header for pages > 1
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

def create_report():
    pdf_filename = "Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.pdf"
    
    # Target margins: Left 3cm, Right 2cm, Top 2.5cm, Bottom 2.5cm (A4 width 21.0cm, height 29.7cm)
    # Printable width = 21.0 - 3.0 - 2.0 = 16.0 cm
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=A4,
        leftMargin=3.0 * cm,
        rightMargin=2.0 * cm,
        topMargin=2.0 * cm,
        bottomMargin=2.2 * cm
    )

    styles = getSampleStyleSheet()

    # Define custom academic typography (Times New Roman 12pt, 1.5 line spacing = 18pt leading)
    body_style = ParagraphStyle(
        'AcademicBody',
        parent=styles['Normal'],
        fontName='TNR',
        fontSize=12,
        leading=17,
        spaceAfter=3,
        alignment=4,  # Justified
        firstLineIndent=20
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
        leftIndent=15,
        spaceAfter=4
    )

    title_main = ParagraphStyle(
        'DocTitleMain',
        fontName='TNR-Bold',
        fontSize=14,
        leading=18,
        alignment=1,  # Center
        spaceAfter=4,
        textColor=colors.HexColor('#0D47A1')
    )

    title_sub = ParagraphStyle(
        'DocTitleSub',
        fontName='TNR-Bold',
        fontSize=12,
        leading=16,
        alignment=1,  # Center
        spaceAfter=12,
        textColor=colors.HexColor('#263238')
    )

    meta_style = ParagraphStyle(
        'MetaStyle',
        fontName='TNR',
        fontSize=10,
        leading=14,
        alignment=1,  # Center
        spaceAfter=12,
        textColor=colors.HexColor('#37474F')
    )

    h1_style = ParagraphStyle(
        'Heading1Style',
        fontName='TNR-Bold',
        fontSize=13,
        leading=17,
        spaceBefore=6,
        spaceAfter=2,
        textColor=colors.HexColor('#0D47A1'),
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2Style',
        fontName='TNR-Bold',
        fontSize=12,
        leading=16,
        spaceBefore=5,
        spaceAfter=2,
        textColor=colors.HexColor('#1565C0'),
        keepWithNext=True
    )

    caption_style = ParagraphStyle(
        'CaptionStyle',
        fontName='TNR-Italic',
        fontSize=10,
        leading=13,
        alignment=1,
        spaceBefore=4,
        spaceAfter=8,
        textColor=colors.HexColor('#455A64')
    )

    table_cell = ParagraphStyle(
        'TableCell',
        fontName='TNR',
        fontSize=9.5,
        leading=12.5,
        alignment=0
    )

    table_cell_center = ParagraphStyle(
        'TableCellCenter',
        fontName='TNR',
        fontSize=9.5,
        leading=12.5,
        alignment=1
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        fontName='TNR-Bold',
        fontSize=9.5,
        leading=12.5,
        alignment=1,
        textColor=colors.whitesmoke
    )

    story = []

    # ==========================
    # HEADER / COVER INFORMAL
    # ==========================
    story.append(Paragraph("<b>EVALUASI CAPAIAN PEMBELAJARAN TENGAH SEMESTER GASAL 2026/2027</b>", title_main))
    story.append(Paragraph("<b>PROGRAM STUDI S1 INFORMATIKA – FAKULTAS TEKNIK INDUSTRI</b><br/><b>UNIVERSITAS PEMBANGUNAN NASIONAL \"VETERAN\" YOGYAKARTA</b>", title_sub))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0D47A1'), spaceBefore=2, spaceAfter=8))
    
    story.append(Paragraph(
        "<b>Mata Kuliah:</b> Penginderaan Jarak Jauh (123210553 / 3 SKS) | <b>Dosen Penguji:</b> Budi Santosa, S.Si., M.T.<br/>"
        "<b>CPL08:</b> Geoinformatika, Kecerdasan Artifisial, dan Rekayasa Perangkat Lunak | <b>Sifat Ujian:</b> Take-Home Project<br/>"
        "<b>Tugas:</b> Analisis Kritis Jurnal Ilmiah Internasional Penginderaan Jarak Jauh (2021–2026)",
        meta_style
    ))
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#90A4AE'), spaceBefore=2, spaceAfter=10))

    story.append(Paragraph("<b>LAPORAN ANALISIS KRITIS JURNAL ILMIAH:</b><br/>\"Dynamic World, Near real-time global 10 m land use land cover mapping\"<br/><i>(Nature Scientific Data, 2022)</i>", title_main))
    story.append(Spacer(1, 4))

    # ==========================
    # BAGIAN A: IDENTITAS JURNAL
    # ==========================
    story.append(Paragraph("A. IDENTITAS JURNAL ILMIAH (Bobot: 10 Poin)", h1_style))
    story.append(Paragraph(
        "Berikut merupakan rincian identitas bibliografis lengkap dari artikel jurnal ilmiah internasional bereputasi tinggi yang dipilih dan dianalisis secara kritis dalam laporan ini:",
        body_no_indent
    ))

    identitas_data = [
        [Paragraph("<b>Parameter</b>", table_cell_bold), Paragraph("<b>Deskripsi Bibliografi Lengkap</b>", table_cell_bold)],
        [Paragraph("<b>1. Judul Jurnal</b>", table_cell), Paragraph("<b>Dynamic World, Near real-time global 10 m land use land cover mapping</b>", table_cell)],
        [Paragraph("<b>2. Penulis</b>", table_cell), Paragraph("Christopher F. Brown, Steven P. Brumby, Brookie Guzder-Williams, Tanya Birch, Samantha B. Hyde, Joseph C. Mazzariello, Wanda Czerwinski, Valerie J. Pasquarella, Robert Haertel, Simon Ilyushchenko, Kurt Schwehr, Mikaela Weisse, Fred Stolle, Craig Hanson, Oliver Guinan, Rebecca Moore, dan Alexander M. Tait.", table_cell)],
        [Paragraph("<b>3. Afiliasi Penulis</b>", table_cell), Paragraph("Google LLC (Google Earth Outreach & Cloud AI Platform), National Geographic Society, dan World Resources Institute (WRI), Amerika Serikat.", table_cell)],
        [Paragraph("<b>4. Tahun Publikasi</b>", table_cell), Paragraph("<b>2022</b> (Dipublikasikan secara resmi daring pada tanggal 08 Juni 2022).", table_cell)],
        [Paragraph("<b>5. Nama Jurnal</b>", table_cell), Paragraph("<b>Scientific Data</b> (Nature Portfolio / Springer Nature), Volume 9, Nomor Artikel: 251. DOI: <font color='#0D47A1'><u>10.1038/s41597-022-01307-4</u></font>.", table_cell)],
        [Paragraph("<b>6. Reputasi / Indeksasi</b>", table_cell), Paragraph("Jurnal Internasional Terindeks Scopus (Kuartil 1 / Q1), Web of Science (Science Citation Index Expanded), dengan Impact Factor 8,501 (kategori multidisiplin penginderaan jauh, data science, dan geoinformatika).", table_cell)],
        [Paragraph("<b>7. Tujuan Utama Penelitian</b>", table_cell), Paragraph("Tujuan utama penelitian ini adalah:<br/>"
                                                                     "a. Membangun sistem klasifikasi tutupan dan penggunaan lahan (<i>Land Use / Land Cover</i> - LULC) global beresolusi tinggi (10 meter) secara otomatis berbasis komputasi awan.<br/>"
                                                                     "b. Menghilangkan jeda waktu publikasi data (<i>latency</i>) produk LULC tahunan konvensional yang kaku menjadi aliran data kontinu mendekati waktu nyata (<i>Near Real-Time</i> / NRT).<br/>"
                                                                     "c. Menghasilkan estimasi probabilitas sub-piksel kontinu untuk 9 kelas tutupan lahan pada setiap citra Sentinel-2 yang diakuisisi, sehingga memberikan fleksibilitas analisis dan ambang batas (<i>thresholding</i>) adaptif bagi para periset geoinformatika dunia.", table_cell)]
    ]

    t_identitas = Table(identitas_data, colWidths=[4.0*cm, 12.0*cm])
    t_identitas.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0D47A1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CFD8DC')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
    ]))
    story.append(t_identitas)
    story.append(Spacer(1, 3))

    # ==========================================
    # BAGIAN B: ANALISIS DATA PENGINDERAAN JAUH
    # ==========================================
    story.append(Paragraph("B. ANALISIS DATA PENGINDERAAN JAUH (Bobot: 20 Poin)", h1_style))
    story.append(Paragraph("<b>1. Data Penginderaan Jauh yang Digunakan</b>", h2_style))
    story.append(Paragraph(
        "Penelitian ini secara mendasar memanfaatkan citra satelit optik dari instrumen <b>MultiSpectral Instrument (MSI)</b> yang terpasang pada konstelasi satelit kembar <b>Sentinel-2</b> (Sentinel-2A dan Sentinel-2B) milik Badan Antariksa Eropa (<i>European Space Agency</i> / ESA) di bawah payung Program Observasi Bumi Copernicus. Data yang diolah terbagi dalam dua tingkatan produk (<i>product level</i>):",
        body_style
    ))
    story.append(Paragraph("• <b>Sentinel-2 Level-1C (L1C):</b> Merupakan data reflektansi pada lapisan atas atmosfer (<i>Top-of-Atmosphere</i> / TOA) yang telah terkoreksi secara geometrik (ortorektifikasi) dan radiometrik. Data L1C dipilih sebagai masukan operasional utama dalam jalur inferensi <i>Near Real-Time</i> (NRT) karena ketersediaannya yang sangat cepat di katalog cloud tanpa terhambat latensi proses koreksi atmosfer kompleks.", bullet_style))
    story.append(Paragraph("• <b>Sentinel-2 Level-2A (L2A):</b> Merupakan data reflektansi permukaan dasar atmosfer (<i>Bottom-of-Atmosphere</i> / BOA / <i>Surface Reflectance</i>) yang diproses menggunakan algoritma koreksi atmosfer Sen2Cor. Data ini digunakan secara eksklusif dalam tahap pembuatan data latih (<i>training data annotation</i>) untuk menjamin annotator manusia mengamati warna dan karakteristik permukaan yang murni tanpa gangguan hamburan aerosol atmosfer.", bullet_style))
    story.append(Paragraph("• <b>Sentinel-2 Cloud Probability (S2C):</b> Produk probabilitas awan beresolusi 10 meter yang diintegrasikan untuk penyaringan awan dan bayangan awan secara otomatis.", bullet_style))

    story.append(Paragraph("<b>2. Alasan Peneliti Memilih Data Sentinel-2 MSI</b>", h2_style))
    story.append(Paragraph(
        "Peneliti memilih Sentinel-2 MSI didasarkan pada empat pertimbangan ilmiah dan teknis krusial dalam domain informatika dan geospasial: "
        "(1) <i>Kombinasi Resolusi Spasial dan Temporal Optimal:</i> Sentinel-2 menawarkan resolusi spasial 10 meter dengan waktu kunjung ulang (<i>revisit time</i>) 5 hari secara global. Karakteristik ini jauh melampaui Landsat-8/9 (resolusi 30 meter, 16 hari) dan MODIS (resolusi 250–500 meter, harian namun spasial sangat kasar), menjadikannya satu-satunya konstelasi terbuka yang memungkinkan pemantauan NRT pada skala bentang lahan mikro; "
        "(2) <i>Kekayaan Spektral VNIR-SWIR:</i> Instrumen MSI menyediakan pita sempit (<i>narrow bands</i>) pada spektrum tampak, <i>red edge</i>, inframerah dekat, dan inframerah gelombang pendek yang sangat sensitif terhadap respon klorofil, struktur seluler daun, dan kadar air; "
        "(3) <i>Kebijakan Akses Terbuka Penuh (Open Access Policy):</i> ESA menyediakan data Sentinel-2 secara bebas biaya, berkelanjutan, dan didukung komitmen jangka panjang konstelasi Copernicus; serta "
        "(4) <i>Integrasi Cloud-Native:</i> Citra Sentinel-2 diunggah dan diindeks secara otomatis ke dalam infrastruktur Google Earth Engine hanya dalam beberapa jam pasca-akuisisi sensor, memangkas proses pemindahan data berukuran petabyte.",
        body_style
    ))

    story.append(Paragraph("<b>3. Karakteristik 4 Dimensi Resolusi Citra yang Digunakan</b>", h2_style))
    story.append(Paragraph(
        "Karakteristik data penginderaan jauh Sentinel-2 MSI diuraikan secara komprehensif berdasarkan 4 pilar resolusi citra satelit:",
        body_no_indent
    ))

    res_data = [
        [Paragraph("<b>Pilar Resolusi</b>", table_cell_bold), Paragraph("<b>Spesifikasi Teknis Sentinel-2 MSI</b>", table_cell_bold), Paragraph("<b>Implementasi & Signifikansi dalam Dynamic World</b>", table_cell_bold)],
        [
            Paragraph("<b>Resolusi Spasial</b>", table_cell),
            Paragraph("• <b>10 meter:</b> Band 2 (Blue), Band 3 (Green), Band 4 (Red), Band 8 (NIR).<br/>"
                      "• <b>20 meter:</b> Band 5, 6, 7 (Red Edge), Band 8A (Narrow NIR), Band 11 (SWIR-1), Band 12 (SWIR-2).<br/>"
                      "• <b>60 meter:</b> Band 1 (Coastal), Band 9 (Water Vapour), Band 10 (Cirrus).", table_cell),
            Paragraph("Semua pita 20 meter di-<i>resample</i> secara <i>bilinear upscaling</i> ke ukuran grid 10 meter agar seragam. Resolusi 10 meter memungkinkan pendeteksian objek lanskap mikro seperti perumahan, badan air sempit, kanopi pohon, petak persawahan, dan pola jalan perkotaan.", table_cell)
        ],
        [
            Paragraph("<b>Resolusi Spektral</b>", table_cell),
            Paragraph("Memiliki <b>13 pita spektral sempit</b> dari spektrum elektromagnetik cahaya tampak (443 nm) hingga gelombang inframerah pendek SWIR (2190 nm).", table_cell),
            Paragraph("Model FCNN memanfaatkan 9 pita spektral paling diskriminatif (B2, B3, B4, B5, B6, B7, B8, B11, B12). Pita Red Edge dan SWIR memberikan daya beda superior antara vegetasi kerapatan tinggi, semak, dan air.", table_cell)
        ],
        [
            Paragraph("<b>Resolusi Temporal</b>", table_cell),
            Paragraph("<b>5 hari pada ekuator</b> melalui operasi konstelasi kembar dua satelit (Sentinel-2A orbit fase 0° dan Sentinel-2B orbit fase 180°). Pada lintang tinggi, waktu kunjung efektif mencapai <b>2–3 hari</b> akibat overlap swath.", table_cell),
            Paragraph("Resolusi temporal 5 hari merupakan fondasi absolut tercapainya paradigma <i>Near Real-Time</i> (NRT), memungkinkan pemantauan cepat terhadap kebakaran hutan, penebangan pohon ilegal, dan genangan banjir.", table_cell)
        ],
        [
            Paragraph("<b>Resolusi Radiometrik</b>", table_cell),
            Paragraph("<b>12-bit</b> (resolusi 4096 tingkat intensitas keabuan / Digital Number), disimpan dalam format data integer 16-bit dengan faktor skala 10.000.", table_cell),
            Paragraph("Memberikan rentang dinamis (<i>dynamic range</i>) yang luas untuk merekam variasi reflektansi yang sangat halus, baik pada permukaan redup (hutan lebat, air keruh) maupun permukaan sangat terang (pasir putih, atap seng, salju).", table_cell)
        ]
    ]

    t_res = Table(res_data, colWidths=[3.2*cm, 6.4*cm, 6.4*cm])
    t_res.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0D47A1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CFD8DC')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
    ]))
    story.append(t_res)
    story.append(Spacer(1, 2))

    story.append(Paragraph("<b>4. Kesesuaian Data terhadap Tujuan Penelitian</b>", h2_style))
    story.append(Paragraph(
        "Data Sentinel-2 terbukti sangat sesuai dan selaras dengan tujuan penelitian. Apabila penelitian ini memaksakan penggunaan citra Landsat-8/9, resolusi temporal 16 hari akan menggagalkan konsep <i>Near Real-Time</i> karena jeda lebih dari dua minggu tidak dapat menangkap fenomena transien (seperti fase panen cepat atau banjir bandang). Sebaliknya, citra beresolusi sangat tinggi komersial (seperti WorldView atau PlanetScope 3m) tidak memiliki cakupan global terbuka dan bebas biaya. Dengan demikian, Sentinel-2 MSI adalah pilihan paling tepat yang menyeimbangkan resolusi spasial tinggi (10m), temporal cepat (5 hari), kekayaan kanal spektral, dan ketersediaan data terbuka global.",
        body_style
    ))
    story.append(Spacer(1, 3))

    # ==========================================
    # BAGIAN C: ANALISIS METODOLOGI
    # ==========================================
    story.append(Paragraph("C. ANALISIS METODOLOGI (Bobot: 25 Poin)", h1_style))
    story.append(Paragraph("<b>1. Tahapan Penelitian yang Dilakukan Penulis</b>", h2_style))
    story.append(Paragraph(
        "Metodologi yang dibangun dalam penelitian Dynamic World dirancang secara terstruktur dan terotomatisasi penuh, mencakup tahapan sebagai berikut:",
        body_no_indent
    ))
    story.append(Paragraph("1. <i>Stratifikasi Geografis Global:</i> Permukaan bumi dibagi ke dalam 3 zona bujur (Western Hemisphere, Eastern Hemisphere-1, Eastern Hemisphere-2) melintasi 14 bioma terrestrial dunia berdasarkan taksonomi WWF/Resolve untuk menjamin representasi ekologis yang seimbang.", bullet_style))
    story.append(Paragraph("2. <i>Pembentukan Dataset Pelatihan Rapat (Dense Markup Annotation):</i> Pengambilan sampel acak terstratifikasi menghasilkan lebih dari <b>24.000 tile</b> citra berukuran 510 × 510 piksel (5,1 km × 5,1 km). Dilakukan pelabelan piksel-ke-piksel (<i>wall-to-wall markup</i>) oleh tim annotator terlatih dan divalidasi silang dengan panel pakar citra satelit.", bullet_style))
    story.append(Paragraph("3. <i>Standardisasi Taksonomi 9 Kelas LULC:</i> Mengelompokkan tutupan lahan dunia ke dalam 9 kelas harmonis: <i>Water, Trees, Grass, Flooded Vegetation, Crops, Shrub & Scrub, Built Area, Bare Ground,</i> dan <i>Snow & Ice</i>.", bullet_style))
    story.append(Paragraph("4. <i>Pra-Pengolahan Citra Digital (Preprocessing Pipeline):</i> Mengintegrasikan algoritma penyaringan awan dan bayangan awan mutakhir (S2C, CDI, DDT), <i>resampling</i> spasial bilinear untuk kanal 20 meter, dan normalisasi nilai reflektansi TOA menggunakan transformasi logaritmik dan pemotongan persentil (<i>percentile clipping</i>).", bullet_style))
    story.append(Paragraph("5. <i>Perancangan dan Pelatihan Model Deep Learning:</i> Membangun arsitektur <i>Fully Convolutional Neural Network</i> (FCNN) ultra-ringan dengan jalur sintesis (<i>dual-pathway training</i>) berbasis <i>weak supervision</i>.", bullet_style))
    story.append(Paragraph("6. <i>Inferensi Skala Cloud Near Real-Time (NRT):</i> Penerapan model ke dalam infrastruktur Google Cloud AI Platform dan Google Earth Engine menggunakan fungsi <code>ee.Model.predictImage</code> yang memproses ribuan citra per hari.", bullet_style))
    story.append(Paragraph("7. <i>Validasi Teknis Independen:</i> Asesmen akurasi pada 409 tile uji acak global independen terhadap 4 skema konsensus panel ahli dan komparasi dengan produk LULC global/regional eksisting.", bullet_style))

    story.append(Paragraph("<b>2. Diagram Alur (Flowchart) Metodologi Penelitian</b>", h2_style))
    story.append(Paragraph(
        "Alur kerja metodologi sistematis Dynamic World digambarkan pada Gambar 1 berikut:",
        body_no_indent
    ))

    # Flowchart image embedding
    if os.path.exists("flowchart_metodologi_dynamic_world_compact.png"):
        img_flow = Image("flowchart_metodologi_dynamic_world_compact.png", width=13.5*cm, height=6.8*cm)
        story.append(KeepTogether([img_flow, Paragraph("Gambar 1. Diagram Alur Metodologi Penelitian Dynamic World (Brown et al., 2022)", caption_style)]))
    story.append(Spacer(1, 2))

    story.append(Paragraph("<b>3. Metode Pengolahan Citra Digital yang Digunakan</b>", h2_style))
    story.append(Paragraph(
        "Penelitian ini menerapkan beberapa teknik pengolahan citra digital tingkat lanjut: "
        "(1) <i>Koreksi Radiometrik dan Atmosferik:</i> Menggunakan data Sentinel-2 Level-1C TOA dan Level-2A BOA hasil proses Sen2Cor; "
        "(2) <i>Masking Awan dan Bayangan Awan Terpadu:</i> Menggabungkan data Sentinel-2 Cloud Probability (S2C), <i>Cloud Displacement Index</i> (CDI) yang memanfaatkan efek paralaks spektral antar-detektor satelit untuk membedakan awan putih dengan permukaan terang (seperti salju atau garam), serta <i>Directional Distance Transform</i> (DDT) yang menghitung vektor proyeksi bayangan awan berdasarkan sudut azimut dan elevasi matahari; "
        "(3) <i>Resampling Spasial:</i> Interpolasi bilinear digunakan untuk menaikkan resolusi spasial band 20 meter menjadi 10 meter tanpa menimbulkan efek tangga (<i>aliasing</i>); serta "
        "(4) <i>Normalisasi Spektral Non-Linear:</i> Nilai reflektansi dinormalisasi ke rentang [0, 1] menggunakan persentil 30% dan 70% dari distribusi logaritmik reflektansi global, menstabilkan konvergensi gradien saat pelatihan jaringan saraf tiruan.",
        body_style
    ))

    story.append(Paragraph("<b>4. Algoritma Khusus yang Digunakan: Deep Learning FCNN</b>", h2_style))
    story.append(Paragraph(
        "Penelitian ini memilih algoritma <b>Fully Convolutional Neural Network (FCNN)</b>. Berbeda dengan pendekatan klasik yang mengklasifikasikan piksel secara independen, FCNN memproses tensor citra multi-kanal secara spasial-kontekstual. Keunikan arsitektur yang dikembangkan Brown et al. meliputi:",
        body_style
    ))
    story.append(Paragraph("• <b>Arsitektur Ultra-Ringan (Lightweight Architecture):</b> Model dirancang khusus dengan parameter bobot yang hampir 100 kali lebih kecil daripada model segmentasi semantik konvensional seperti U-Net standar atau DeepLab v3+. Rasio dimensi jaringan disetel dengan faktor <i>m = 1.5</i> dan <i>b = 2</i>, menghasilkan model yang sangat hemat memori dan super cepat.", bullet_style))
    story.append(Paragraph("• <b>Dual-Pathway Training (Weak Supervision via Synthesis Pathway):</b> Model dilatih dengan dua jalur: "
                           "(a) <i>Labeling Pathway</i> yang memetakan citra reflektansi Sentinel-2 menjadi vektor 9 probabilitas kelas tutupan lahan; dan "
                           "(b) <i>Synthesis Pathway</i> (pengklasifikasi balik / <i>reverse classifier</i>) yang merekonstruksi kembali nilai reflektansi spektral Sentinel-2 dari probabilitas kelas yang diprediksi. "
                           "Fungsi kerugian (<i>loss function</i>) gabungan dirumuskan sebagai:<br/>"
                           "&nbsp;&nbsp;&nbsp;&nbsp;<b>L<sub>total</sub> = L<sub>cross_entropy</sub>(P<sub>pred</sub>, Y<sub>true</sub>) + λ · L<sub>reconstruction</sub>(X<sub>synth</sub>, X<sub>input</sub>)</b><br/>"
                           "Mekanisme rekonstruksi ini memberikan regularisasi kuat dan mengatasi ketidaksempurnaan atau kesalahan minor anotasi manual manusia.", bullet_style))

    story.append(Paragraph("<b>5. Alasan Pemilihan Metode Tersebut</b>", h2_style))
    story.append(Paragraph(
        "Metode FCNN berbasis cloud dipilih dibandingkan algoritma tradisional seperti Random Forest (RF) atau Support Vector Machine (SVM) karena: "
        "(1) Algoritma RF/SVM piksel-tunggal sangat rentan terhadap derau bintik (<i>salt-and-pepper noise</i>) dan tidak mampu mengekstrak konteks bentuk spasial (tekstur kanopi pohon vs tekstur atap genteng); "
        "(2) Arsitektur FCNN ultra-ringan memungkinkan inferensi satu tile citra Sentinel-2 (100 km × 100 km) selesai dalam waktu ~45 menit, mengevaluasi ~12.000 citra per hari, atau menghasilkan satu citra LULC global baru setiap 14,4 detik di Google Cloud AI Platform; dan "
        "(3) Model menghasilkan <i>vektor probabilitas kontinu</i> pada setiap piksel, bukan sekadar label kelas diskrit, sehingga peneliti lain dapat menyesuaikan ambang batas probabilitas sesuai kebutuhan studi spesifik mereka.",
        body_style
    ))
    story.append(Spacer(1, 3))

    # ==========================================
    # BAGIAN D: ANALISIS HASIL PENELITIAN
    # ==========================================
    story.append(Paragraph("D. ANALISIS HASIL PENELITIAN (Bobot: 20 Poin)", h1_style))
    story.append(Paragraph("<b>1. Ringkasan Hasil Utama Penelitian</b>", h2_style))
    story.append(Paragraph(
        "Penelitian ini sukses meluncurkan kumpulan data <b>Dynamic World</b> sebagai produk tutupan lahan global beresolusi 10 meter pertama di dunia yang beroperasi secara <i>Near Real-Time</i> (NRT) dan dapat diakses bebas di Google Earth Engine (koleksi <code>GOOGLE/DYNAMICWORLD/V1</code>). Setiap citra output memuat 9 lapisan probabilitas kontinu untuk masing-masing kelas LULC serta 1 lapisan label diskrit kelas dominan (<i>Top-1 label</i>). Sistem ini memproses seluruh akuisisi Sentinel-2 global secara otomatis dan berkelanjutan sejak tahun 2015 hingga saat ini.",
        body_style
    ))

    story.append(Paragraph("<b>2. Temuan Paling Penting</b>", h2_style))
    story.append(Paragraph("• <b>Kelayakan Model FCNN Kompak Skala Global:</b> Penelitian ini membuktikan secara empiris bahwa jaringan saraf tiruan konvolusional yang sangat ramping (~100x lebih kecil dari U-Net) sanggup menggeneralisasi klasifikasi tutupan lahan di seluruh 14 bioma daratan bumi dengan performa tinggi tanpa mengalami <i>overfitting</i>.", bullet_style))
    story.append(Paragraph("• <b>Keunggulan Representasi Probabilistik Kontinu:</b> Karakteristik sub-piksel probabilitas terbukti merefleksikan kondisi nyata bentang alam bumi yang heterogen dan gradasional (misalnya transisi bertahap antara padang rumput alami dan semak belukar, atau pemukiman peri-urban yang bercampur kebun).", bullet_style))
    story.append(Paragraph("• <b>Deteksi Dinamika Cepat (NRT Capabilities):</b> Dynamic World berhasil menangkap perubahan bentang lahan mendadak—seperti kejadian kebakaran hutan, perkembangan deforestasi mingguan, siklus panen padi, hingga genangan banjir sesaat—yang selama ini terlewatkan oleh produk tahunan seperti ESA WorldCover atau Landsat NLCD.", bullet_style))

    story.append(Paragraph("<b>3. Tingkat Akurasi yang Diperoleh</b>", h2_style))
    story.append(Paragraph(
        "Pengujian akurasi dilakukan secara ketat menggunakan 409 tile uji acak global independen yang dievaluasi terhadap konsensus panel ahli independen (<i>Expert Consensus</i>). Tingkat kesesuaian keseluruhan (<i>Overall Agreement / Overall Accuracy</i>) model Dynamic World mencapai <b>73,8%</b>. Angka ini dinilai sangat impresif karena mendekati batas atas konsistensi antar-annotator manusia sendiri (kesesuaian non-ahli terhadap ahli adalah <b>77,8%</b>). Rincian akurasi per kelas disajikan pada Tabel 3.",
        body_style
    ))

    acc_data = [
        [Paragraph("<b>Kelas Tutupan Lahan (LULC)</b>", table_cell_bold), Paragraph("<b>User's Accuracy (Precision)</b>", table_cell_bold), Paragraph("<b>Producer's Accuracy (Recall)</b>", table_cell_bold), Paragraph("<b>Analisis Kinerja Spektral</b>", table_cell_bold)],
        [Paragraph("Air (<i>Water</i>)", table_cell), Paragraph("98,6%", table_cell_center), Paragraph("96,4%", table_cell_center), Paragraph("Sangat tinggi; kontras serapan inframerah kuat.", table_cell)],
        [Paragraph("Salju & Es (<i>Snow/Ice</i>)", table_cell), Paragraph("98,4%", table_cell_center), Paragraph("98,4%", table_cell_center), Paragraph("Sangat tinggi; respon tinggi pada kanal tampak, rendah di SWIR.", table_cell)],
        [Paragraph("Pepohonan (<i>Trees</i>)", table_cell), Paragraph("87,5%", table_cell_center), Paragraph("94,0%", table_cell_center), Paragraph("Sangat baik; kanopi hutan stabil dan respon NIR kuat.", table_cell)],
        [Paragraph("Area Terbangun (<i>Built Area</i>)", table_cell), Paragraph("86,0%", table_cell_center), Paragraph("93,3%", table_cell_center), Paragraph("Tinggi; tekstur bangunan dan pola jalan terdeteksi baik.", table_cell)],
        [Paragraph("Pertanian (<i>Crops</i>)", table_cell), Paragraph("73,8%", table_cell_center), Paragraph("63,2%", table_cell_center), Paragraph("Sedang; dipengaruhi dinamika fase tanam dan bera.", table_cell)],
        [Paragraph("Lahan Terbuka (<i>Bare Ground</i>)", table_cell), Paragraph("70,8%", table_cell_center), Paragraph("69,3%", table_cell_center), Paragraph("Cukup; tumpang tindih dengan tanah pertanian kering.", table_cell)],
        [Paragraph("Semak Belukar (<i>Shrub & Scrub</i>)", table_cell), Paragraph("54,4%", table_cell_center), Paragraph("48,9%", table_cell_center), Paragraph("Rendah-Sedang; gradasi spektral antara rumput dan pohon.", table_cell)],
        [Paragraph("Vegetasi Rawa (<i>Flooded Veg.</i>)", table_cell), Paragraph("86,0%", table_cell_center), Paragraph("42,1%", table_cell_center), Paragraph("Recall rendah; sinyal campuran spektral vegetasi basah dan air.", table_cell)],
        [Paragraph("Padang Rumput (<i>Grass</i>)", table_cell), Paragraph("28,8%", table_cell_center), Paragraph("49,6%", table_cell_center), Paragraph("Paling menantang; ambiguitas semantik dengan semak dan rumput pakan.", table_cell)],
        [Paragraph("<b>Rata-rata Keseluruhan (Overall Agreement)</b>", table_cell), Paragraph("<b>73,8%</b>", table_cell_center), Paragraph("<b>73,8%</b>", table_cell_center), Paragraph("<b>Mendekati tingkat konsistensi annotator manusia (77,8%).</b>", table_cell)]
    ]

    t_acc = Table(acc_data, colWidths=[4.2*cm, 2.7*cm, 2.7*cm, 6.4*cm])
    t_acc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0D47A1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CFD8DC')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0,1), (-1,-2), [colors.white, colors.HexColor('#F8FAFC')]),
        ('BACKGROUND', (0,-1), (-1,-1), colors.HexColor('#E8EAF6')),
        ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
    ]))
    story.append(t_acc)
    story.append(Spacer(1, 2))

    story.append(Paragraph(
        "Jika dikomparasikan dengan kumpulan data global lain pada 409 tile uji yang sama, Dynamic World (73,8% pada resolusi 10m) mengungguli <b>ESA CCI 300m (61,6%)</b> dan <b>ESA CGLS Proba-V 100m (66,3%)</b> dengan peningkatan akurasi sebesar +7,5%, serta mencatat performa yang setara dengan produk regional beresolusi lebih kasar seperti LCMAP AS 30m (75,0%) dan MapBiomas Brasil 30m (67,4%).",
        body_style
    ))

    story.append(Paragraph("<b>4. Faktor-Faktor yang Mempengaruhi Hasil Penelitian</b>", h2_style))
    story.append(Paragraph(
        "Hasil akurasi klasifikasi dipengaruhi oleh empat faktor fisik dan teknis utama: "
        "(1) <i>Sisa Masking Awan dan Kabut Tipis (Residual Cloud & Haze):</i> Awan cirrus semi-transparan dan bayangan awan di daerah tropis basah terkadang lolos dari algoritma deteksi awan sehingga mendistorsi nilai reflektansi; "
        "(2) <i>Ambiguitas Spektral dan Semantik:</i> Kemiripan respon spektral antara padang rumput alami (<i>Grass</i>), semak kerdil (<i>Shrub</i>), dan lahan pertanian pada fase pertumbuhan awal menyebabkan misklasifikasi antar-kelas vegetasi ini; "
        "(3) <i>Distorsi Topografi dan Bayangan Lereng:</i> Di kawasan pegunungan terjal, bayangan topografi dapat disalahartikan sebagai air terbuka atau vegetasi lebat; serta "
        "(4) <i>Variasi Fenologis Musiman:</i> Pengguguran daun pohon pada musim kemarau atau musim dingin mengubah respon spektral hutan menjadi mirip semak atau lahan terbuka.",
        body_style
    ))
    story.append(Spacer(1, 3))

    # ==========================================
    # BAGIAN E: ANALISIS KRITIS
    # ==========================================
    story.append(Paragraph("E. ANALISIS KRITIS (Bobot: 20 Poin)", h1_style))
    story.append(Paragraph(
        "Berdasarkan telaah mendalam dari sudut pandang keilmuan Informatika dan Penginderaan Jauh, berikut merupakan evaluasi kritis terhadap kelebihan, kekurangan, keterbatasan data, keterbatasan metode, dan arah pengembangan masa depan penelitian Dynamic World:",
        body_no_indent
    ))

    story.append(Paragraph("<b>1. Kelebihan Penelitian</b>", h2_style))
    story.append(Paragraph("• <b>Disrupsi Paradigma Pemetaan Satelit:</b> Berhasil mendobrak tradisi peta statis tahunan (<i>annual static map</i>) yang lambat menjadi sistem pemantauan Near Real-Time (NRT) berkecepatan tinggi yang diperbarui setiap beberapa hari.", bullet_style))
    story.append(Paragraph("• <b>Output Vektor Probabilitas Sub-Piksel:</b> Penyediaan 9 probabilitas kelas memberikan fleksibilitas tak tertandingi. Pengguna dapat membuat komposit temporal bebas awan, mendeteksi piksel campuran (<i>unmixing analysis</i>), dan menentukan ambang keyakinan (<i>confidence threshold</i>) mandiri.", bullet_style))
    story.append(Paragraph("• <b>Efisiensi Arsitektur Jaringan FCNN:</b> Keberhasilan merancang model konvolusi yang ~100x lebih kompak dari U-Net membuktikan keunggulan rekayasa arsitektur deep learning untuk komputasi berskala masif (<i>planetary-scale computing</i>).", bullet_style))
    story.append(Paragraph("• <b>Transparansi Ilmiah dan Akses Terbuka Penuh:</b> Google dan WRI membuka seluruh bobot model (TensorFlow <i>SavedModel</i>), skrip inferensi, dan katalog data di Google Earth Engine, memungkinkan replikasi dan pemanfaatan langsung oleh sivitas akademika dunia.", bullet_style))

    story.append(Paragraph("<b>2. Kekurangan Penelitian</b>", h2_style))
    story.append(Paragraph("• <b>Ketiadaan Informasi Deret Waktu (Single-Image Inference):</b> Model memprediksi tutupan lahan semata-mata dari satu citra tunggal pada suatu waktu. Model tidak mengeksploitasi profil fenologi deret waktu temporal citra sebelumnya dan sesudahnya, sehingga kesulitan membedakan siklus musiman tanaman pangan dari vegetasi permanen.", bullet_style))
    story.append(Paragraph("• <b>Akurasi Rendah pada Kelas Transisi Vegetasi Alami:</b> Nilai presisi untuk padang rumput (<i>Grass</i>) yang hanya 28,8% dan recall vegetasi rawa (<i>Flooded Veg.</i>) 42,1% menunjukkan kerentanan model dalam memisahkan tipe vegetasi dengan tanda tangan spektral yang berdekatan.", bullet_style))
    story.append(Paragraph("• <b>Kelemahan Heuristik Masking Awan:</b> Ambang batas masking awan masih dapat memotong objek daratan yang sangat terang (seperti pemukiman padat atap seng atau pasir pantai putih) serta meloloskan kabut tipis di area tropis.", bullet_style))

    story.append(Paragraph("<b>3. Keterbatasan Data yang Digunakan</b>", h2_style))
    story.append(Paragraph("• <b>Ketergantungan Eksklusif pada Sensor Optik:</b> Gelombang optik tidak dapat menembus awan dan asap tebal. Di negara-negara tropis khatulistiwa seperti Indonesia, tutupan awan persisten sepanjang tahun menciptakan kekosongan data (<i>data gaps</i>) yang mengurangi efektivitas NRT.", bullet_style))
    story.append(Paragraph("• <b>Kompromi Penggunaan Data Level-1C (TOA):</b> Demi kecepatan komputasi NRT, model operasional menggunakan reflektansi TOA yang belum terkoreksi atmosfer penuh, sehingga fluktuasi uap air dan aerosol musiman dapat memengaruhi prediksi nilai probabilitas.", bullet_style))

    story.append(Paragraph("<b>4. Keterbatasan Metode yang Digunakan</b>", h2_style))
    story.append(Paragraph("• <b>Receptive Field Konvolusi Terbatas:</b> Lapisan konvolusi lokal pada FCNN belum mampu menangkap relasi kontekstual lanskap berskala makro (seperti keterkaitan daerah aliran sungai puluhan kilometer) sebagaimana yang dapat dimodelkan oleh arsitektur mutakhir berbasis <i>Vision Transformer</i> (ViT).", bullet_style))
    story.append(Paragraph("• <b>Efek Penghalusan Batas Spasial (Edge Blurring):</b> Penggunaan interpolasi bilinear untuk menaikkan resolusi kanal 20 meter ke 10 meter menimbulkan efek kabur pada batas-batas objek tajam (misalnya tepian badan air dan pematang sawah).", bullet_style))

    story.append(Paragraph("<b>5. Saran Pengembangan Penelitian di Masa Mendatang</b>", h2_style))
    story.append(Paragraph("• <b>Fusi Multimodal Optik-Radar (Sentinel-1 SAR + Sentinel-2 MSI):</b> Mengintegrasikan data Synthetic Aperture Radar (SAR) Sentinel-1 pita C (polarisasi VV dan VH) yang kebal terhadap awan dan cuaca buruk. Fusi gelombang mikro ini sangat krusial untuk memantau wilayah Indonesia secara andal sepanjang musim hujan.", bullet_style))
    story.append(Paragraph("• <b>Penerapan Arsitektur Spatio-Temporal Deep Learning:</b> Mengembangkan model hibrida seperti <i>ConvLSTM</i> atau <i>Spatio-Temporal Transformer</i> yang membaca urutan citra multi-waktu, sehingga fenologi tanaman dapat dimanfaatkan untuk melipatgandakan akurasi kelas <i>Crops</i> dan <i>Grass</i>.", bullet_style))
    story.append(Paragraph("• <b>Fine-Tuning dan Transfer Learning Khusus Ekosistem Indonesia:</b> Melakukan penyesuaian bobot model pada bioma spesifik nusantara, seperti pembedaan hutan primer, perkebunan kelapa sawit, perkebunan karet, hutan mangrove pesisir, dan persawahan terasering.", bullet_style))
    story.append(Paragraph("• <b>Modul End-to-End Deep Learning Cloud-Removal:</b> Mengganti skema masking heuristik dengan jaringan <i>Generative Adversarial Network</i> (GAN) untuk mengoreksi dan menginpaint piksel tertutup awan secara cerdas.", bullet_style))
    story.append(Spacer(1, 3))

    # ==========================================
    # BAGIAN F: KETERKAITAN DENGAN MATERI KULIAH
    # ==========================================
    story.append(Paragraph("F. KETERKAITAN DENGAN MATERI KULIAH PENGINDERAAN JARAK JAUH (Bobot: 5 Poin)", h1_style))
    story.append(Paragraph(
        "Artikel jurnal Dynamic World memiliki relevansi kurikuler yang sangat erat dengan Capaian Pembelajaran Mata Kuliah (CPMK) Penginderaan Jarak Jauh di Program Studi Sarjana Informatika UPN \"Veteran\" Yogyakarta. Keterkaitan tersebut tercermin dalam 6 konsep fundamental perkuliahan:",
        body_no_indent
    ))
    story.append(Paragraph("1. <b>Hukum Radiasi Elektromagnetik & Tanda Tangan Spektral (Spectral Signature):</b> Penelitian ini mengaplikasikan konsep pantulan gelombang elektromagnetik objek bumi. Pemanfaatan pita Red, Red Edge, NIR, dan SWIR pada model FCNN berakar langsung pada pemahaman biopisik bahwa klorofil daun menyerap gelombang merah kuat (absorpsi fotosintesis) dan memantulkan gelombang inframerah dekat secara masif, sedangkan air menyerap hampir seluruh gelombang inframerah.", bullet_style))
    story.append(Paragraph("2. <b>Konsep Empat Resolusi Citra Satelit:</b> Pemilihan Sentinel-2 merupakan implementasi nyata pemahaman resolusi spasial (10m), spektral (13 pita), temporal (5 hari), dan radiometrik (12-bit). Hal ini mengonfirmasi materi kuliah bahwa tidak ada satu sensor pun yang sempurna untuk semua aplikasi, melainkan harus dipilih sesuai skala dan dinamika objek amatan.", bullet_style))
    story.append(Paragraph("3. <b>Pra-Pengolahan Citra Digital (Digital Image Preprocessing):</b> Tahapan kalibrasi radiometrik, konversi digital number ke reflektansi fisik TOA/BOA, interpolasi spasial, serta penyaringan derau awan/bayangan awan (<i>cloud masking</i>) merupakan perwujudan konkret dari materi perbaikan kualitas citra sebelum klasifikasi.", bullet_style))
    story.append(Paragraph("4. <b>Evolusi Klasifikasi Citra Digital dalam Informatika:</b> Makalah ini menggambarkan evolusi metode klasifikasi yang dipelajari di kelas: bermula dari pengklasifikasi statistik parametrik (<i>Maximum Likelihood</i>), berkembang ke algoritma <i>Machine Learning</i> non-parametrik (<i>Random Forest, Support Vector Machine</i>), hingga lompatan ke <i>Deep Learning</i> (<i>Convolutional Neural Networks</i> / FCNN) yang mampu mempelajari fitur tekstur dan spasial secara otomatis.", bullet_style))
    story.append(Paragraph("5. <b>Evaluasi Akurasi dan Validasi Tematik Geospasial:</b> Penggunaan tabel matriks konfusi (<i>confusion matrix</i>), perhitungan akurasi keseluruhan (<i>Overall Accuracy</i>), akurasi pembuat (<i>Producer's Accuracy / Recall</i>), dan akurasi pengguna (<i>User's Accuracy / Precision</i>) mencerminkan standar evaluasi hasil klasifikasi inderaja yang diajarkan dalam perkuliahan.", bullet_style))
    story.append(Paragraph("6. <b>Geoinformatika dan Komputasi Geospasial Awan (Google Earth Engine):</b> Mengintegrasikan keilmuan Informatika (rekayasa perangkat lunak, sistem terdistribusi, dan kecerdasan buatan) dengan platform komputasi awan geospasial Google Earth Engine untuk memproses data berukuran petabyte secara efisien.", bullet_style))
    story.append(Spacer(1, 3))

    # ==========================================
    # DAFTAR PUSTAKA
    # ==========================================
    story.append(Paragraph("DAFTAR PUSTAKA ACUAN", h1_style))
    story.append(Paragraph(
        "[1] C. F. Brown, S. P. Brumby, B. Guzder-Williams, T. Birch, S. B. Hyde, J. C. Mazzariello, W. Czerwinski, V. J. Pasquarella, R. Haertel, S. Ilyushchenko, K. Schwehr, M. Weisse, F. Stolle, C. Hanson, O. Guinan, R. Moore, and A. M. Tait, \"Dynamic World, Near real-time global 10 m land use land cover mapping,\" <i>Scientific Data</i>, vol. 9, no. 1, art. no. 251, pp. 1–17, Jun. 2022. DOI: 10.1038/s41597-022-01307-4.<br/>"
        "[2] N. Gorelick, M. Hancher, M. Dixon, S. Ilyushchenko, D. Thau, and R. Moore, \"Google Earth Engine: Planetary-scale geospatial analysis for everyone,\" <i>Remote Sensing of Environment</i>, vol. 202, pp. 18–27, Dec. 2017. DOI: 10.1016/j.rse.2017.06.031.<br/>"
        "[3] M. Drusch, U. Del Bello, S. Carlier, O. Colin, V. Fernandez, F. Gascon, B. Hoersch, C. Isola, P. Laberinti, P. Martimort, A. Meygret, F. Spoto, O. Sy, F. Marchese, and P. Bargellini, \"Sentinel-2: ESA's Optical High-Resolution Mission for GMES Operational Services,\" <i>Remote Sensing of Environment</i>, vol. 120, pp. 25–36, May 2012. DOI: 10.1016/j.rse.2011.11.026.<br/>"
        "[4] J. Long, E. Shelhamer, and T. Darrell, \"Fully Convolutional Networks for Semantic Segmentation,\" in <i>Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR)</i>, Boston, MA, USA, Jun. 2015, pp. 3431–3440.<br/>"
        "[5] S. V. Stehman and R. L. Czaplewski, \"Design and analysis for thematic map accuracy assessment: Fundamental principles,\" <i>Remote Sensing of Environment</i>, vol. 64, no. 3, pp. 331–344, Jun. 1998.<br/>"
        "[6] T. Lillesand, R. W. Kiefer, and J. Chipman, <i>Remote Sensing and Image Interpretation</i>, 7th ed. Hoboken, NJ, USA: John Wiley & Sons, 2015.",
        ParagraphStyle('BibStyle', parent=styles['Normal'], fontName='TNR', fontSize=9.5, leading=14, spaceAfter=4)
    ))

    # Build PDF
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully built: {pdf_filename}")

    # Build DOCX
    build_docx()

def build_docx():
    docx_filename = "Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.docx"
    doc = Document()

    # Set page margins: Left 3cm, Right 2cm, Top 2.5cm, Bottom 2.5cm
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.98)     # ~2.5 cm
        section.bottom_margin = Inches(0.98)  # ~2.5 cm
        section.left_margin = Inches(1.18)    # ~3.0 cm
        section.right_margin = Inches(0.79)   # ~2.0 cm

    # Base styling
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.space_after = Pt(6)

    def add_p(text, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6, first_line_indent=Inches(0.35)):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        if first_line_indent:
            p.paragraph_format.first_line_indent = first_line_indent
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        return p

    def add_heading(text, level=1):
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        if level == 1:
            run.font.size = Pt(13)
            run.font.color.rgb = RGBColor(13, 71, 161)
        elif level == 2:
            run.font.size = Pt(12)
            run.font.color.rgb = RGBColor(21, 101, 192)
        return p

    # Cover Title
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_top1 = p_top.add_run("EVALUASI CAPAIAN PEMBELAJARAN TENGAH SEMESTER GASAL 2026/2027\n")
    r_top1.bold = True
    r_top1.font.size = Pt(13)
    r_top1.font.color.rgb = RGBColor(13, 71, 161)
    r_top2 = p_top.add_run("PROGRAM STUDI S1 INFORMATIKA – FAKULTAS TEKNIK INDUSTRI\nUNIVERSITAS PEMBANGUNAN NASIONAL \"VETERAN\" YOGYAKARTA\n")
    r_top2.bold = True
    r_top2.font.size = Pt(11)

    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.line_spacing = 1.15
    r_m = p_meta.add_run("Mata Kuliah: Penginderaan Jarak Jauh (123210553 / 3 SKS) | Dosen Penguji: Budi Santosa, S.Si., M.T.\n"
                         "CPL08: Geoinformatika, AI, dan Rekayasa Perangkat Lunak | Sifat: Take-Home Project\n")
    r_m.font.size = Pt(9.5)
    r_m.italic = True

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t = p_title.add_run("LAPORAN ANALISIS KRITIS JURNAL ILMIAH PENGINDERAAN JARAK JAUH\n"
                          "\"Dynamic World, Near real-time global 10 m land use land cover mapping\"\n(Nature Scientific Data, 2022)")
    r_t.bold = True
    r_t.font.size = Pt(13)
    r_t.font.color.rgb = RGBColor(13, 71, 161)

    # Identitas Mahasiswa Box
    p_id = doc.add_paragraph()
    p_id.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_id.paragraph_format.space_after = Pt(14)
    r_id = p_id.add_run("Disusun oleh: [Nama Mahasiswa] | NIM: [NIM Mahasiswa] | Kelas: Informatika B")
    r_id.bold = True
    r_id.font.size = Pt(10.5)

    # Bagian A
    add_heading("A. IDENTITAS JURNAL ILMIAH (Bobot: 10 Poin)", 1)
    add_p("Berikut merupakan rincian identitas bibliografis lengkap dari artikel jurnal ilmiah internasional bereputasi tinggi yang dianalisis:", first_line_indent=0)
    
    t_id = doc.add_table(rows=8, cols=2)
    t_id.alignment = WD_TABLE_ALIGNMENT.CENTER
    rows = t_id.rows
    for row in rows:
        row.cells[0].width = Inches(2.0)
        row.cells[1].width = Inches(4.5)
    
    params = [
        ("1. Judul Jurnal", "Dynamic World, Near real-time global 10 m land use land cover mapping"),
        ("2. Nama Penulis", "Christopher F. Brown, Steven P. Brumby, Brookie Guzder-Williams, Tanya Birch, Samantha B. Hyde, Joseph C. Mazzariello, Wanda Czerwinski, Valerie J. Pasquarella, Robert Haertel, Simon Ilyushchenko, Kurt Schwehr, Mikaela Weisse, Fred Stolle, Craig Hanson, Oliver Guinan, Rebecca Moore, dan Alexander M. Tait."),
        ("3. Afiliasi Penulis", "Google LLC (Google Earth Outreach & Cloud AI Platform), National Geographic Society, dan World Resources Institute (WRI), Amerika Serikat."),
        ("4. Tahun Publikasi", "2022 (Dipublikasikan secara resmi daring pada 08 Juni 2022)."),
        ("5. Nama Jurnal & DOI", "Scientific Data (Nature Portfolio / Springer Nature), Vol. 9, Art. 251 (2022). DOI: 10.1038/s41597-022-01307-4."),
        ("6. Reputasi / Indeksasi", "Terindeks Scopus (Kuartil 1 / Q1), Web of Science (SCIE), Impact Factor 8,501."),
        ("7. Kategori Topik", "Deep Learning pada Citra Satelit, Google Earth Engine, Pemantauan Tutupan Lahan (LULC), dan Analisis Vegetasi NRT."),
        ("8. Tujuan Utama Penelitian", "a. Mengembangkan arsitektur klasifikasi tutupan lahan (LULC) global beresolusi 10 meter berbasis deep learning secara otomatis.\nb. Menghilangkan keterlambatan (latency) peta tutupan lahan tahunan konvensional menjadi aliran data kontinu mendekati waktu nyata (Near Real-Time / NRT).\nc. Menghasilkan estimasi probabilitas sub-piksel kontinu untuk 9 kelas tutupan lahan pada setiap citra Sentinel-2 baru yang masuk.")
    ]
    for idx, (p_title, p_desc) in enumerate(params):
        c0 = rows[idx].cells[0].paragraphs[0]
        c0.paragraph_format.line_spacing = 1.15
        r0 = c0.add_run(p_title)
        r0.bold = True
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(10)

        c1 = rows[idx].cells[1].paragraphs[0]
        c1.paragraph_format.line_spacing = 1.15
        r1 = c1.add_run(p_desc)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(10)

    # Bagian B
    add_heading("B. ANALISIS DATA PENGINDERAAN JAUH (Bobot: 20 Poin)", 1)
    add_heading("1. Data Penginderaan Jauh yang Digunakan", 2)
    add_p("Penelitian ini secara mendasar memanfaatkan citra satelit optik dari instrumen MultiSpectral Instrument (MSI) yang terpasang pada konstelasi satelit kembar Sentinel-2 (Sentinel-2A dan Sentinel-2B) milik Badan Antariksa Eropa (European Space Agency / ESA) di bawah program observasi bumi Copernicus. Dua tingkatan produk digunakan:", first_line_indent=0)
    add_p("• Sentinel-2 Level-1C (L1C): Merupakan data reflektansi pada lapisan atas atmosfer (Top-of-Atmosphere / TOA) yang telah terkoreksi secara geometrik dan radiometrik. Data L1C dipilih sebagai masukan operasional utama dalam jalur inferensi Near Real-Time (NRT) karena ketersediaannya yang sangat cepat di katalog cloud tanpa terhambat latensi proses koreksi atmosfer kompleks.")
    add_p("• Sentinel-2 Level-2A (L2A): Merupakan data reflektansi permukaan dasar atmosfer (Bottom-of-Atmosphere / BOA / Surface Reflectance) yang diproses menggunakan algoritma koreksi atmosfer Sen2Cor. Data ini digunakan secara khusus pada tahap pembuatan data latih (training data markup) untuk memastikan interpretasi visual annotator bebas dari bias gangguan atmosfer.")
    add_p("• Lapisan Pendukung (S2C & QA60): Sentinel-2 Cloud Probability (S2C 10m) dan QA60 cloud mask untuk deteksi awan dan bayangan awan.")

    add_heading("2. Alasan Peneliti Memilih Data Sentinel-2 MSI", 2)
    add_p("Peneliti memilih Sentinel-2 MSI didasarkan pada empat pertimbangan ilmiah dan teknis: (1) Kombinasi Resolusi Spasial dan Temporal Optimal: Sentinel-2 menawarkan resolusi spasial 10 meter dengan waktu kunjung ulang 5 hari secara global. Karakteristik ini jauh melampaui Landsat-8/9 (resolusi 30m, 16 hari) dan MODIS (resolusi 250–500m, harian namun spasial sangat kasar), menjadikannya satu-satunya konstelasi terbuka yang memungkinkan pemantauan NRT pada skala bentang lahan mikro; (2) Kekayaan Spektral VNIR-SWIR: Instrumen MSI menyediakan pita sempit (narrow bands) pada spektrum tampak, red edge, inframerah dekat, dan inframerah gelombang pendek yang sangat sensitif terhadap respon klorofil, struktur daun, dan kelembapan vegetasi; (3) Kebijakan Akses Terbuka Penuh (Open Access Policy): Bebas biaya dan berkelanjutan; serta (4) Integrasi Cloud-Native: Citra Sentinel-2 diunggah dan diindeks secara otomatis ke dalam infrastruktur Google Earth Engine hanya dalam beberapa jam pasca-akuisisi sensor.")

    add_heading("3. Karakteristik 4 Dimensi Resolusi Citra yang Digunakan", 2)
    add_p("Karakteristik data citra satelit dianalisis melalui empat pilar resolusi penginderaan jauh:", first_line_indent=0)
    add_p("• Resolusi Spasial: Memiliki tiga tingkatan resolusi: 10 meter pada 4 kanal utama (Band 2-Blue, Band 3-Green, Band 4-Red, Band 8-NIR); 20 meter pada 6 kanal (Band 5, 6, 7-Red Edge, Band 8A-Narrow NIR, Band 11-SWIR-1, Band 12-SWIR-2); serta 60 meter pada 3 kanal atmosferik (Band 1, 9, 10). Seluruh pita 20 meter di-resample secara bilinear ke ukuran grid 10 meter sehingga model memproses tensor spasial seragam 10 meter.")
    add_p("• Resolusi Spektral: Terdiri atas 13 pita spektral sempit dari spektrum tampak hingga gelombang pendek inframerah SWIR. Model FCNN mengeksploitasi 9 kanal spektral utama yang paling informatif: B2, B3, B4, B5, B6, B7, B8, B11, dan B12.")
    add_p("• Resolusi Temporal: Periode orbit ulang 5 hari di ekuator menggunakan konstelasi kembar dua satelit (Sentinel-2A dan Sentinel-2B) dengan beda fase orbit 180°. Pada lintang menengah hingga tinggi, overlap lintasan orbit menghasilkan resolusi temporal efektif 2–3 hari.")
    add_p("• Resolusi Radiometrik: Memiliki tingkat kuantisasi 12-bit (resolusi 4096 tingkat nilai keabuan / Digital Number), disimpan dalam format 16-bit integer dengan faktor skala reflektansi 10.000. Ini memungkinkan deteksi sensitif terhadap perbedaan pantulan spektral yang sangat halus pada objek redup (perairan, bayangan) maupun sangat terang (salju, atap seng).")

    add_heading("4. Kesesuaian Data terhadap Tujuan Penelitian", 2)
    add_p("Data Sentinel-2 MSI terbukti sangat sesuai dan selaras dengan tujuan penelitian. Apabila penelitian ini memaksakan penggunaan citra Landsat-8/9, resolusi temporal 16 hari akan menggagalkan konsep Near Real-Time karena jeda lebih dari dua minggu tidak dapat menangkap fenomena transien (seperti banjir bandang atau siklus panen cepat). Sebaliknya, citra resolusi sangat tinggi komersial tidak memiliki cakupan global terbuka dan bebas biaya. Dengan demikian, Sentinel-2 MSI adalah pilihan paling tepat yang menyeimbangkan resolusi spasial tinggi (10m), temporal cepat (5 hari), kekayaan kanal spektral, dan ketersediaan data terbuka global.")

    # Bagian C
    add_heading("C. ANALISIS METODOLOGI (Bobot: 25 Poin)", 1)
    add_heading("1. Tahapan Penelitian yang Dilakukan Penulis", 2)
    add_p("Metodologi yang dibangun dalam penelitian Dynamic World mencakup 7 tahapan komprehensif:", first_line_indent=0)
    add_p("1. Stratifikasi Geografis Global: Permukaan bumi dibagi ke dalam 3 zona bujur (Western Hemisphere, Eastern Hemisphere-1, Eastern Hemisphere-2) melintasi 14 bioma daratan WWF/Resolve untuk menjamin representasi ekologis yang merata.")
    add_p("2. Pembentukan Dataset Pelatihan Rapat (Dense Markup Annotation): Pengambilan sampel terstratifikasi menghasilkan lebih dari 24.000 tile citra berukuran 510 × 510 piksel (5,1 km × 5,1 km). Dilakukan pelabelan piksel-ke-piksel (wall-to-wall markup) oleh annotator terlatih dan divalidasi silang oleh panel pakar GIS/remote sensing.")
    add_p("3. Standardisasi Taksonomi 9 Kelas LULC: Mengelompokkan tutupan lahan ke dalam 9 kelas harmonis: Water, Trees, Grass, Flooded Vegetation, Crops, Shrub & Scrub, Built Area, Bare Ground, dan Snow & Ice.")
    add_p("4. Pra-Pengolahan Citra Digital (Preprocessing Pipeline): Mengintegrasikan algoritma masking awan dan bayangan awan mutakhir (S2C, CDI, DDT), resampling spasial bilinear untuk kanal 20 meter, dan normalisasi nilai reflektansi TOA menggunakan transformasi logaritmik dan pemotongan persentil (percentile clipping).")
    add_p("5. Perancangan dan Pelatihan Model Deep Learning: Membangun arsitektur Fully Convolutional Neural Network (FCNN) ultra-ringan dengan jalur sintesis (dual-pathway training) berbasis weak supervision.")
    add_p("6. Inferensi Skala Cloud Near Real-Time (NRT): Penerapan model ke dalam infrastruktur Google Cloud AI Platform dan Google Earth Engine menggunakan fungsi ee.Model.predictImage yang memproses ribuan citra per hari.")
    add_p("7. Validasi Teknis Independen: Asesmen akurasi pada 409 tile uji acak global independen terhadap 4 skema konsensus panel ahli dan komparasi kuantitatif dengan produk LULC global/regional eksisting.")

    add_heading("2. Diagram Alur (Flowchart) Metodologi Penelitian", 2)
    add_p("Diagram alur penelitian yang sistematis telah dibuat dan disematkan pada Gambar 1 di bawah ini:", first_line_indent=0)
    if os.path.exists("flowchart_metodologi_dynamic_world_compact.png"):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(2)
        doc.add_picture("flowchart_metodologi_dynamic_world_compact.png", width=Inches(5.5))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(8)
        r_cap = p_cap.add_run("Gambar 1. Diagram Alur Metodologi Penelitian Dynamic World (Brown et al., 2022)")
        r_cap.italic = True
        r_cap.font.size = Pt(9.5)

    add_heading("3. Metode Pengolahan Citra Digital yang Digunakan", 2)
    add_p("Penelitian ini menerapkan beberapa teknik pengolahan citra digital tingkat lanjut: (1) Koreksi Radiometrik dan Atmosferik: Menggunakan data Sentinel-2 Level-1C TOA dan Level-2A BOA hasil proses Sen2Cor; (2) Masking Awan dan Bayangan Awan Terpadu: Menggabungkan data Sentinel-2 Cloud Probability (S2C), Cloud Displacement Index (CDI) yang memanfaatkan efek paralaks spektral antar-detektor satelit untuk membedakan awan putih dengan permukaan terang (seperti salju atau garam), serta Directional Distance Transform (DDT) yang menghitung vektor proyeksi bayangan awan berdasarkan sudut azimut dan elevasi matahari; (3) Resampling Spasial: Interpolasi bilinear digunakan untuk menaikkan resolusi spasial band 20 meter menjadi 10 meter tanpa menimbulkan efek tangga (aliasing); serta (4) Normalisasi Spektral Non-Linear: Nilai reflektansi dinormalisasi ke rentang [0, 1] menggunakan persentil 30% dan 70% dari distribusi logaritmik reflektansi global, menstabilkan konvergensi gradien saat pelatihan jaringan saraf tiruan.")

    add_heading("4. Algoritma Khusus: Deep Learning FCNN dengan Synthesis Pathway", 2)
    add_p("Penelitian ini memilih algoritma Fully Convolutional Neural Network (FCNN). Berbeda dengan pendekatan klasik yang mengklasifikasikan piksel secara independen, FCNN memproses tensor citra multi-kanal secara spasial-kontekstual. Keunikan arsitektur yang dikembangkan meliputi: (1) Arsitektur Ultra-Ringan: Model dirancang khusus dengan parameter bobot hampir 100 kali lebih kecil daripada model segmentasi semantik konvensional (seperti U-Net standar atau DeepLab v3+), dengan faktor skala m = 1.5 dan b = 2; dan (2) Dual-Pathway Training (Weak Supervision): Model dilatih dengan dua jalur: (a) Labeling Pathway yang memetakan citra reflektansi Sentinel-2 menjadi vektor 9 probabilitas kelas tutupan lahan; dan (b) Synthesis Pathway (pengklasifikasi balik / reverse classifier) yang merekonstruksi kembali nilai reflektansi spektral Sentinel-2 dari probabilitas kelas yang diprediksi. Fungsi kerugian total dirumuskan sebagai: L_total = L_cross_entropy(P_pred, Y_true) + λ · L_reconstruction(X_synth, X_input). Mekanisme rekonstruksi ini memberikan regularisasi kuat dan mengatasi ketidaksempurnaan atau kesalahan minor anotasi manual manusia.")

    add_heading("5. Alasan Pemilihan Metode Tersebut", 2)
    add_p("Metode FCNN berbasis cloud dipilih dibandingkan algoritma tradisional seperti Random Forest (RF) atau Support Vector Machine (SVM) karena: (1) Algoritma RF/SVM piksel-tunggal sangat rentan terhadap derau bintik (salt-and-pepper noise) dan tidak mampu mengekstrak konteks bentuk spasial (tekstur kanopi pohon vs tekstur atap genteng); (2) Arsitektur FCNN ultra-ringan memungkinkan inferensi satu tile citra Sentinel-2 (100 km × 100 km) selesai dalam waktu ~45 menit, mengevaluasi ~12.000 citra per hari, atau menghasilkan satu citra LULC global baru setiap 14,4 detik di Google Cloud AI Platform; dan (3) Model menghasilkan vektor probabilitas kontinu pada setiap piksel, bukan sekadar label kelas diskrit, sehingga peneliti lain dapat menyesuaikan ambang batas probabilitas sesuai kebutuhan studi spesifik mereka.")

    # Bagian D
    add_heading("D. ANALISIS HASIL PENELITIAN (Bobot: 20 Poin)", 1)
    add_heading("1. Ringkasan Hasil Utama Penelitian", 2)
    add_p("Penelitian ini sukses meluncurkan kumpulan data Dynamic World sebagai produk tutupan lahan global beresolusi 10 meter pertama di dunia yang beroperasi secara Near Real-Time (NRT) dan dapat diakses bebas di Google Earth Engine (koleksi GOOGLE/DYNAMICWORLD/V1). Setiap citra output memuat 9 lapisan probabilitas kontinu untuk masing-masing kelas LULC serta 1 lapisan label diskrit kelas dominan (Top-1 label). Sistem ini memproses seluruh akuisisi Sentinel-2 global secara otomatis dan berkelanjutan sejak tahun 2015 hingga saat ini.")

    add_heading("2. Temuan Paling Penting", 2)
    add_p("• Kelayakan Model FCNN Kompak Skala Global: Penelitian ini membuktikan secara empiris bahwa jaringan saraf tiruan konvolusional yang sangat ramping (~100x lebih kecil dari U-Net) sanggup menggeneralisasi klasifikasi tutupan lahan di seluruh 14 bioma daratan bumi dengan performa tinggi tanpa mengalami overfitting.")
    add_p("• Keunggulan Representasi Probabilistik Kontinu: Karakteristik sub-piksel probabilitas terbukti merefleksikan kondisi nyata bentang alam bumi yang heterogen dan gradasional (misalnya transisi bertahap antara padang rumput alami dan semak belukar, atau pemukiman peri-urban yang bercampur kebun).")
    add_p("• Deteksi Dinamika Cepat (NRT Capabilities): Dynamic World berhasil menangkap perubahan bentang lahan mendadak—seperti kejadian kebakaran hutan, perkembangan deforestasi mingguan, siklus panen padi, hingga genangan banjir sesaat—yang selama ini terlewatkan oleh produk tahunan seperti ESA WorldCover atau Landsat NLCD.")

    add_heading("3. Tingkat Akurasi yang Diperoleh", 2)
    add_p("Pengujian akurasi dilakukan secara ketat menggunakan 409 tile uji acak global independen yang dievaluasi terhadap konsensus panel ahli independen (Expert Consensus). Tingkat kesesuaian keseluruhan (Overall Agreement / Overall Accuracy) model Dynamic World mencapai 73,8%. Angka ini dinilai sangat impresif karena mendekati batas atas konsistensi antar-annotator manusia sendiri (kesesuaian non-ahli terhadap ahli adalah 77,8%). Rincian kinerja per kelas disajikan pada Tabel 2.")

    t_perf = doc.add_table(rows=11, cols=4)
    t_perf.alignment = WD_TABLE_ALIGNMENT.CENTER
    p_rows = t_perf.rows
    perf_data = [
        ("Kelas Tutupan Lahan (LULC)", "User's Acc. (Precision)", "Producer's Acc. (Recall)", "Karakteristik & Analisis Kinerja"),
        ("Air (Water)", "98,6%", "96,4%", "Sangat tinggi; kontras serapan inframerah kuat."),
        ("Salju & Es (Snow/Ice)", "98,4%", "98,4%", "Sangat tinggi; respon tinggi pada kanal tampak, rendah di SWIR."),
        ("Pepohonan (Trees)", "87,5%", "94,0%", "Sangat baik; kanopi hutan stabil dan respon NIR kuat."),
        ("Area Terbangun (Built Area)", "86,0%", "93,3%", "Tinggi; tekstur bangunan dan pola jalan terdeteksi baik."),
        ("Pertanian (Crops)", "73,8%", "63,2%", "Sedang; dipengaruhi dinamika fase tanam dan bera."),
        ("Lahan Terbuka (Bare Ground)", "70,8%", "69,3%", "Cukup; tumpang tindih dengan tanah pertanian kering."),
        ("Semak Belukar (Shrub & Scrub)", "54,4%", "48,9%", "Rendah-Sedang; gradasi spektral antara rumput dan pohon."),
        ("Vegetasi Rawa (Flooded Veg.)", "86,0%", "42,1%", "Recall rendah; sinyal campuran spektral vegetasi basah dan air."),
        ("Padang Rumput (Grass)", "28,8%", "49,6%", "Paling menantang; ambiguitas semantik dengan semak dan rumput pakan."),
        ("Rata-rata Keseluruhan (Overall)", "73,8%", "73,8%", "Mendekati tingkat konsistensi annotator manusia (77,8%).")
    ]
    for idx, (c0_t, c1_t, c2_t, c3_t) in enumerate(perf_data):
        for col_idx, text_val in enumerate([c0_t, c1_t, c2_t, c3_t]):
            cell = p_rows[idx].cells[col_idx]
            cp = cell.paragraphs[0]
            cp.paragraph_format.line_spacing = 1.15
            run_c = cp.add_run(text_val)
            run_c.font.name = 'Times New Roman'
            run_c.font.size = Pt(9.5)
            if idx == 0 or idx == 10:
                run_c.bold = True

    add_p("Jika dikomparasikan dengan kumpulan data global lain pada 409 tile uji yang sama, Dynamic World (73,8% pada resolusi 10m) mengungguli ESA CCI 300m (61,6%) dan ESA CGLS Proba-V 100m (66,3%) dengan peningkatan akurasi sebesar +7,5%, serta mencatat performa yang setara dengan produk regional beresolusi lebih kasar seperti LCMAP AS 30m (75,0%) dan MapBiomas Brasil 30m (67,4%).", space_before=6)

    add_heading("4. Faktor-Faktor yang Mempengaruhi Hasil Penelitian", 2)
    add_p("Hasil akurasi klasifikasi dipengaruhi oleh empat faktor fisik dan teknis utama: (1) Sisa Masking Awan dan Kabut Tipis (Residual Cloud & Haze): Awan cirrus semi-transparan dan bayangan awan di daerah tropis basah terkadang lolos dari algoritma deteksi awan sehingga mendistorsi nilai reflektansi; (2) Ambiguitas Spektral dan Semantik: Kemiripan respon spektral antara padang rumput alami (Grass), semak kerdil (Shrub), dan lahan pertanian pada fase pertumbuhan awal menyebabkan misklasifikasi antar-kelas vegetasi ini; (3) Distorsi Topografi dan Bayangan Lereng: Di kawasan pegunungan terjal, bayangan topografi dapat disalahartikan sebagai air terbuka atau vegetasi lebat; serta (4) Variasi Fenologis Musiman: Pengguguran daun pohon pada musim kemarau atau musim dingin mengubah respon spektral hutan menjadi mirip semak atau lahan terbuka.")

    # Bagian E
    add_heading("E. ANALISIS KRITIS (Bobot: 20 Poin)", 1)
    add_p("Berdasarkan telaah mendalam dari sudut pandang keilmuan Informatika dan Penginderaan Jauh, berikut merupakan evaluasi kritis terhadap kelebihan, kekurangan, keterbatasan data, keterbatasan metode, dan arah pengembangan masa depan penelitian Dynamic World:", first_line_indent=0)

    add_heading("1. Kelebihan Penelitian", 2)
    add_p("• Disrupsi Paradigma Pemetaan Satelit: Berhasil mendobrak tradisi peta statis tahunan (annual static map) yang lambat menjadi sistem pemantauan Near Real-Time (NRT) berkecepatan tinggi yang diperbarui setiap beberapa hari.")
    add_p("• Output Vektor Probabilitas Sub-Piksel: Penyediaan 9 probabilitas kelas memberikan fleksibilitas tak tertandingi. Pengguna dapat membuat komposit temporal bebas awan, mendeteksi piksel campuran (unmixing analysis), dan menentukan ambang keyakinan (confidence threshold) mandiri.")
    add_p("• Efisiensi Arsitektur Jaringan FCNN: Keberhasilan merancang model konvolusi yang ~100x lebih kompak dari U-Net membuktikan keunggulan rekayasa arsitektur deep learning untuk komputasi berskala masif (planetary-scale computing).")
    add_p("• Transparansi Ilmiah dan Akses Terbuka Penuh: Google dan WRI membuka seluruh bobot model (TensorFlow SavedModel), skrip inferensi, dan katalog data di Google Earth Engine, memungkinkan replikasi dan pemanfaatan langsung oleh sivitas akademika dunia.")

    add_heading("2. Kekurangan Penelitian", 2)
    add_p("• Ketiadaan Informasi Deret Waktu (Single-Image Inference): Model memprediksi tutupan lahan semata-mata dari satu citra tunggal pada suatu waktu. Model tidak mengeksploitasi profil fenologi deret waktu temporal citra sebelumnya dan sesudahnya, sehingga kesulitan membedakan siklus musiman tanaman pangan dari vegetasi permanen.")
    add_p("• Akurasi Rendah pada Kelas Transisi Vegetasi Alami: Nilai presisi untuk padang rumput (Grass) yang hanya 28,8% dan recall vegetasi rawa (Flooded Veg.) 42,1% menunjukkan kerentanan model dalam memisahkan tipe vegetasi dengan tanda tangan spektral yang berdekatan.")
    add_p("• Kelemahan Heuristik Masking Awan: Ambang batas masking awan masih dapat memotong objek daratan yang sangat terang (seperti pemukiman padat atap seng atau pasir pantai putih) serta meloloskan kabut tipis di area tropis.")

    add_heading("3. Keterbatasan Data yang Digunakan", 2)
    add_p("• Ketergantungan Eksklusif pada Sensor Optik: Gelombang optik tidak dapat menembus awan dan asap tebal. Di negara-negara tropis khatulistiwa seperti Indonesia, tutupan awan persisten sepanjang tahun menciptakan kekosongan data (data gaps) yang mengurangi efektivitas NRT.")
    add_p("• Kompromi Penggunaan Data Level-1C (TOA): Demi kecepatan komputasi NRT, model operasional menggunakan reflektansi TOA yang belum terkoreksi atmosfer penuh, sehingga fluktuasi uap air dan aerosol musiman dapat memengaruhi prediksi nilai probabilitas.")

    add_heading("4. Keterbatasan Metode yang Digunakan", 2)
    add_p("• Receptive Field Konvolusi Terbatas: Lapisan konvolusi lokal pada FCNN belum mampu menangkap relasi kontekstual lanskap berskala makro (seperti keterkaitan daerah aliran sungai puluhan kilometer) sebagaimana yang dapat dimodelkan oleh arsitektur mutakhir berbasis Vision Transformer (ViT).")
    add_p("• Efek Penghalusan Batas Spasial (Edge Blurring): Penggunaan interpolasi bilinear untuk menaikkan resolusi kanal 20 meter ke 10 meter menimbulkan efek kabur pada batas-batas objek tajam (misalnya tepian badan air dan pematang sawah).")

    add_heading("5. Saran Pengembangan Penelitian di Masa Mendatang", 2)
    add_p("• Fusi Multimodal Optik-Radar (Sentinel-1 SAR + Sentinel-2 MSI): Mengintegrasikan data Synthetic Aperture Radar (SAR) Sentinel-1 pita C (polarisasi VV dan VH) yang kebal terhadap awan dan cuaca buruk. Fusi gelombang mikro ini sangat krusial untuk memantau wilayah Indonesia secara andal sepanjang musim hujan.")
    add_p("• Penerapan Arsitektur Spatio-Temporal Deep Learning: Mengembangkan model hibrida seperti ConvLSTM atau Spatio-Temporal Transformer yang membaca urutan citra multi-waktu, sehingga fenologi tanaman dapat dimanfaatkan untuk melipatgandakan akurasi kelas Crops dan Grass.")
    add_p("• Fine-Tuning dan Transfer Learning Khusus Ekosistem Indonesia: Melakukan penyesuaian bobot model pada bioma spesifik nusantara, seperti pembedaan hutan primer, perkebunan kelapa sawit, perkebunan karet, hutan mangrove pesisir, dan persawahan terasering.")
    add_p("• Modul End-to-End Deep Learning Cloud-Removal: Mengganti skema masking heuristik dengan jaringan Generative Adversarial Network (GAN) untuk mengoreksi dan menginpaint piksel tertutup awan secara cerdas.")

    # Bagian F
    add_heading("F. KETERKAITAN DENGAN MATERI KULIAH PENGINDERAAN JARAK JAUH (Bobot: 5 Poin)", 1)
    add_p("Artikel jurnal Dynamic World memiliki relevansi kurikuler yang sangat erat dengan Capaian Pembelajaran Mata Kuliah (CPMK) Penginderaan Jarak Jauh di Program Studi Sarjana Informatika UPN \"Veteran\" Yogyakarta. Keterkaitan tersebut tercermin dalam 6 konsep fundamental perkuliahan:", first_line_indent=0)
    add_p("1. Hukum Radiasi Elektromagnetik & Tanda Tangan Spektral (Spectral Signature): Penelitian ini mengaplikasikan konsep pantulan gelombang elektromagnetik objek bumi. Pemanfaatan pita Red, Red Edge, NIR, dan SWIR pada model FCNN berakar langsung pada pemahaman biopisik bahwa klorofil daun menyerap gelombang merah kuat (absorpsi fotosintesis) dan memantulkan gelombang inframerah dekat secara masif, sedangkan air menyerap hampir seluruh gelombang inframerah.")
    add_p("2. Konsep Empat Resolusi Citra Satelit: Pemilihan Sentinel-2 merupakan implementasi nyata pemahaman resolusi spasial (10m), spektral (13 pita), temporal (5 hari), dan radiometrik (12-bit). Hal ini mengonfirmasi materi kuliah bahwa tidak ada satu sensor pun yang sempurna untuk semua aplikasi, melainkan harus dipilih sesuai skala dan dinamika objek amatan.")
    add_p("3. Pra-Pengolahan Citra Digital (Digital Image Preprocessing): Tahapan kalibrasi radiometrik, konversi digital number ke reflektansi fisik TOA/BOA, interpolasi spasial, serta penyaringan derau awan/bayangan awan (cloud masking) merupakan perwujudan konkret dari materi perbaikan kualitas citra sebelum klasifikasi.")
    add_p("4. Evolusi Klasifikasi Citra Digital dalam Informatika: Makalah ini menggambarkan evolusi metode klasifikasi yang dipelajari di kelas: bermula dari pengklasifikasi statistik parametrik (Maximum Likelihood), berkembang ke algoritma Machine Learning non-parametrik (Random Forest, Support Vector Machine), hingga lompatan ke Deep Learning (Convolutional Neural Networks / FCNN) yang mampu mempelajari fitur tekstur dan spasial secara otomatis.")
    add_p("5. Evaluasi Akurasi dan Validasi Tematik Geospasial: Penggunaan tabel matriks konfusi (confusion matrix), perhitungan akurasi keseluruhan (Overall Accuracy), akurasi pembuat (Producer's Accuracy / Recall), dan akurasi pengguna (User's Accuracy / Precision) mencerminkan standar evaluasi hasil klasifikasi inderaja yang diajarkan dalam perkuliahan.")
    add_p("6. Geoinformatika dan Komputasi Geospasial Awan (Google Earth Engine): Mengintegrasikan keilmuan Informatika (rekayasa perangkat lunak, sistem terdistribusi, dan kecerdasan buatan) dengan platform komputasi awan geospasial Google Earth Engine untuk memproses data berukuran petabyte secara efisien.")

    # Daftar Pustaka
    add_heading("DAFTAR PUSTAKA ACUAN", 1)
    p_b1 = doc.add_paragraph()
    p_b1.paragraph_format.line_spacing = 1.15
    p_b1.paragraph_format.space_after = Pt(4)
    p_b1.add_run("[1] C. F. Brown, S. P. Brumby, B. Guzder-Williams, T. Birch, S. B. Hyde, J. C. Mazzariello, W. Czerwinski, V. J. Pasquarella, R. Haertel, S. Ilyushchenko, K. Schwehr, M. Weisse, F. Stolle, C. Hanson, O. Guinan, R. Moore, and A. M. Tait, \"Dynamic World, Near real-time global 10 m land use land cover mapping,\" Scientific Data, vol. 9, no. 1, art. no. 251, pp. 1–17, Jun. 2022. DOI: 10.1038/s41597-022-01307-4.")

    p_b2 = doc.add_paragraph()
    p_b2.paragraph_format.line_spacing = 1.15
    p_b2.paragraph_format.space_after = Pt(4)
    p_b2.add_run("[2] N. Gorelick, M. Hancher, M. Dixon, S. Ilyushchenko, D. Thau, and R. Moore, \"Google Earth Engine: Planetary-scale geospatial analysis for everyone,\" Remote Sensing of Environment, vol. 202, pp. 18–27, Dec. 2017. DOI: 10.1016/j.rse.2017.06.031.")

    p_b3 = doc.add_paragraph()
    p_b3.paragraph_format.line_spacing = 1.15
    p_b3.paragraph_format.space_after = Pt(4)
    p_b3.add_run("[3] M. Drusch, U. Del Bello, S. Carlier, O. Colin, V. Fernandez, F. Gascon, B. Hoersch, C. Isola, P. Laberinti, P. Martimort, A. Meygret, F. Spoto, O. Sy, F. Marchese, and P. Bargellini, \"Sentinel-2: ESA's Optical High-Resolution Mission for GMES Operational Services,\" Remote Sensing of Environment, vol. 120, pp. 25–36, May 2012. DOI: 10.1016/j.rse.2011.11.026.")

    p_b4 = doc.add_paragraph()
    p_b4.paragraph_format.line_spacing = 1.15
    p_b4.paragraph_format.space_after = Pt(4)
    p_b4.add_run("[4] J. Long, E. Shelhamer, and T. Darrell, \"Fully Convolutional Networks for Semantic Segmentation,\" in Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR), Boston, MA, USA, Jun. 2015, pp. 3431–3440.")

    p_b5 = doc.add_paragraph()
    p_b5.paragraph_format.line_spacing = 1.15
    p_b5.paragraph_format.space_after = Pt(4)
    p_b5.add_run("[5] S. V. Stehman and R. L. Czaplewski, \"Design and analysis for thematic map accuracy assessment: Fundamental principles,\" Remote Sensing of Environment, vol. 64, no. 3, pp. 331–344, Jun. 1998.")

    p_b6 = doc.add_paragraph()
    p_b6.paragraph_format.line_spacing = 1.15
    p_b6.paragraph_format.space_after = Pt(4)
    p_b6.add_run("[6] T. Lillesand, R. W. Kiefer, and J. Chipman, Remote Sensing and Image Interpretation, 7th ed. Hoboken, NJ, USA: John Wiley & Sons, 2015.")

    doc.save(docx_filename)
    print(f"DOCX successfully built: {docx_filename}")

if __name__ == '__main__':
    create_report()
