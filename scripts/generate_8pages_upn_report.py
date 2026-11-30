# -*- coding: utf-8 -*-
"""
Generator for EXACTLY 8-PAGE UPN Academic Report (Including Cover):
Total pages: 8 (Cover = Page 1, Content = Pages 2-8)
"""

import os
import sys

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak
)
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(SCRIPT_DIR).lower() in ["scripts", "archive"]:
    ROOT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
else:
    ROOT_DIR = SCRIPT_DIR

def find_asset(filename):
    candidates = [
        os.path.join(ROOT_DIR, "assets", filename),
        os.path.join(ROOT_DIR, filename),
        os.path.join(SCRIPT_DIR, "assets", filename),
        os.path.join(SCRIPT_DIR, filename),
        filename
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return filename


# Register Times New Roman
font_dir = r'C:\Windows\Fonts'
pdfmetrics.registerFont(TTFont('TNR', os.path.join(font_dir, 'times.ttf')))
pdfmetrics.registerFont(TTFont('TNR-Bold', os.path.join(font_dir, 'timesbd.ttf')))
pdfmetrics.registerFont(TTFont('TNR-Italic', os.path.join(font_dir, 'timesi.ttf')))
pdfmetrics.registerFont(TTFont('TNR-BoldItalic', os.path.join(font_dir, 'timesbi.ttf')))
pdfmetrics.registerFontFamily('TNR', normal='TNR', bold='TNR-Bold', italic='TNR-Italic', boldItalic='TNR-BoldItalic')

class UPNNumberedCanvas8(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(UPNNumberedCanvas8, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_decorations(num_pages)
            super(UPNNumberedCanvas8, self).showPage()
        super(UPNNumberedCanvas8, self).save()

    def draw_decorations(self, page_count):
        self.saveState()
        # Page 1 is Cover (no header or footer)
        if self._pageNumber > 1:
            self.setFont("TNR", 8.5)
            self.setStrokeColor(colors.HexColor('#B0BEC5'))
            self.setLineWidth(0.5)

            # Header
            header_text = "Laporan Analisis Kritis Jurnal Penginderaan Jauh – Informatika UPN \"Veteran\" Yogyakarta"
            self.setFillColor(colors.HexColor('#37474F'))
            self.drawString(3.0 * cm, 28.5 * cm, header_text)
            self.line(3.0 * cm, 28.3 * cm, 19.0 * cm, 28.3 * cm)

            # Footer
            self.line(3.0 * cm, 1.8 * cm, 19.0 * cm, 1.8 * cm)
            self.setFillColor(colors.HexColor('#546E7A'))
            self.drawString(3.0 * cm, 1.4 * cm, "Rafi Dzaka Pratama Putra / 123240104 / IF-B")
            page_str = f"Halaman {self._pageNumber} dari {page_count}"
            self.drawRightString(19.0 * cm, 1.4 * cm, page_str)
        self.restoreState()

def build_8pages_pdf():
    pdf_filename = os.path.join(ROOT_DIR, "Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.pdf")
    
    # Target: Exactly 8 pages total (Cover = 1, Content = 2-8)
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=A4,
        leftMargin=3.0 * cm,
        rightMargin=2.0 * cm,
        topMargin=1.6 * cm,
        bottomMargin=1.6 * cm
    )

    styles = getSampleStyleSheet()

    body_style = ParagraphStyle(
        'UPNBody',
        parent=styles['Normal'],
        fontName='TNR',
        fontSize=11.5,
        leading=16.5,
        spaceAfter=3,
        alignment=4,  # Justified
        firstLineIndent=16
    )

    body_no_indent = ParagraphStyle(
        'UPNBodyNoIndent',
        parent=body_style,
        firstLineIndent=0
    )

    bullet_style = ParagraphStyle(
        'UPNBullet',
        parent=body_style,
        firstLineIndent=0,
        leftIndent=14,
        spaceAfter=1.8
    )

    cover_title = ParagraphStyle(
        'CoverTitle',
        fontName='TNR-Bold',
        fontSize=13,
        leading=16.5,
        alignment=1,  # Center
        spaceAfter=4,
        textColor=colors.black
    )

    cover_sub = ParagraphStyle(
        'CoverSub',
        fontName='TNR-Bold',
        fontSize=11,
        leading=14.5,
        alignment=1,  # Center
        spaceAfter=15,
        textColor=colors.HexColor('#263238')
    )

    cover_desc = ParagraphStyle(
        'CoverDesc',
        fontName='TNR',
        fontSize=10,
        leading=14,
        alignment=1,  # Center
        spaceAfter=15,
        textColor=colors.black
    )

    cover_inst = ParagraphStyle(
        'CoverInst',
        fontName='TNR-Bold',
        fontSize=11,
        leading=14.5,
        alignment=1,  # Center
        spaceAfter=2,
        textColor=colors.black
    )

    bab_title = ParagraphStyle(
        'BabTitle',
        fontName='TNR-Bold',
        fontSize=12,
        leading=15,
        spaceBefore=7,
        spaceAfter=3,
        alignment=1,  # Center
        textColor=colors.black,
        keepWithNext=True
    )

    sub_title = ParagraphStyle(
        'SubTitle',
        fontName='TNR-Bold',
        fontSize=11.5,
        leading=14.5,
        spaceBefore=5,
        spaceAfter=2,
        textColor=colors.black,
        keepWithNext=True
    )

    caption_style = ParagraphStyle(
        'CaptionStyle',
        fontName='TNR-Italic',
        fontSize=9,
        leading=12,
        alignment=1,
        spaceBefore=2,
        spaceAfter=4,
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
        textColor=colors.black
    )

    story = []

    # ==========================
    # HALAMAN 1: COVER RESMI UPN
    # ==========================
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>LAPORAN ANALISIS KRITIS JURNAL ILMIAH</b>", cover_title))
    story.append(Paragraph("<b>MATA KULIAH PENGINDERAAN JARAK JAUH</b>", cover_title))
    story.append(Paragraph("<b>EVALUASI CAPAIAN PEMBELAJARAN TENGAH SEMESTER GASAL 2026/2027</b>", cover_sub))
    story.append(Spacer(1, 10))

    story.append(Paragraph(
        "<i>\"Dynamic World, Near real-time global 10 m land use land cover mapping\"</i><br/>"
        "<b>(Kajian Penerapan Deep Learning FCNN dan Google Earth Engine untuk Pemetaan Tutupan Lahan Sentinel-2)</b>",
        cover_desc
    ))
    story.append(Spacer(1, 15))

    # Logo UPN
    logo_path = find_asset("logo_upn.png")
    if os.path.exists(logo_path):
        logo_img = Image(logo_path, width=4.5*cm, height=4.5*cm)
        story.append(logo_img)
    story.append(Spacer(1, 20))

    story.append(Paragraph("<b>Disusun oleh:</b>", cover_desc))
    story.append(Paragraph(
        "<b>Nama : Rafi Dzaka Pratama Putra</b><br/>"
        "<b>NIM  : 123240104</b><br/>"
        "<b>Kelas / Plug : Informatika B (IF-B)</b>",
        cover_sub
    ))
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>Dosen Penguji:</b><br/>Budi Santosa, S.Si., M.T.", cover_desc))
    story.append(Spacer(1, 25))

    story.append(Paragraph("<b>PROGRAM STUDI INFORMATIKA</b>", cover_inst))
    story.append(Paragraph("<b>JURUSAN INFORMATIKA</b>", cover_inst))
    story.append(Paragraph("<b>FAKULTAS TEKNIK INDUSTRI</b>", cover_inst))
    story.append(Paragraph("<b>UNIVERSITAS PEMBANGUNAN NASIONAL \"VETERAN\" YOGYAKARTA</b>", cover_inst))
    story.append(Paragraph("<b>2026</b>", cover_inst))

    story.append(PageBreak())

    # ==========================
    # HALAMAN 2: BAB I PENDAHULUAN
    # ==========================
    story.append(Paragraph("<b>BAB I<br/>PENDAHULUAN</b>", bab_title))
    story.append(Paragraph("<b>1.1. Latar Belakang dan Identitas Jurnal Acuan (Soal A - 10 Poin)</b>", sub_title))
    story.append(Paragraph(
        "Pemantauan dinamika permukaan bumi menuntut transisi dari peta tutupan lahan (<i>Land Use / Land Cover</i> - LULC) tahunan statis ke sistem pemantauan kontinu mendekati waktu nyata (<i>Near Real-Time</i> / NRT). Artikel ilmiah yang dianalisis merupakan publikasi Q1 bergengsi pada portofolio Nature tahun 2022. Rincian metadata disajikan pada Tabel 1.1.",
        body_style
    ))

    id_table_data = [
        [Paragraph("<b>Parameter</b>", table_cell_bold), Paragraph("<b>Deskripsi Bibliografi Lengkap</b>", table_cell_bold)],
        [Paragraph("<b>1. Judul Artikel</b>", table_cell), Paragraph("<b>Dynamic World, Near real-time global 10 m land use land cover mapping</b>", table_cell)],
        [Paragraph("<b>2. Penulis Lengkap</b>", table_cell), Paragraph("Christopher F. Brown, Steven P. Brumby, Brookie Guzder-Williams, Tanya Birch, Samantha B. Hyde, Joseph C. Mazzariello, Wanda Czerwinski, Valerie J. Pasquarella, et al. (17 penulis).", table_cell)],
        [Paragraph("<b>3. Afiliasi Lembaga</b>", table_cell), Paragraph("Google LLC, National Geographic Society, dan World Resources Institute (WRI), Amerika Serikat.", table_cell)],
        [Paragraph("<b>4. Tahun Publikasi</b>", table_cell), Paragraph("<b>2022</b> (Dipublikasikan daring resmi pada 08 Juni 2022).", table_cell)],
        [Paragraph("<b>5. Jurnal, DOI & Berkas</b>", table_cell), Paragraph("<b>Scientific Data</b> (Nature Portfolio), Vol. 9, Art. 251 (2022). DOI: <code>10.1038/s41597-022-01307-4</code>.<br/><b>Berkas Jurnal Terlampir:</b> <code>s41597-022-01307-4.pdf</code> (Nature PDF, 17 halaman).", table_cell)],
        [Paragraph("<b>6. Indeksasi / Reputasi</b>", table_cell), Paragraph("Terindeks Scopus Kuartil 1 (Q1), Web of Science (SCIE), Impact Factor: 8,501.", table_cell)],
        [Paragraph("<b>7. Topik Jurnal</b>", table_cell), Paragraph("Deep Learning pada Citra Satelit, Google Earth Engine, Pemantauan Tutupan Lahan (LULC), dan Analisis Vegetasi NRT.", table_cell)],
        [Paragraph("<b>8. Tujuan Penelitian</b>", table_cell), Paragraph("1. Membangun sistem klasifikasi LULC global 10m otomatis berbasis cloud.<br/>2. Mengeliminasi latensi peta tahunan konvensional menjadi feed data kontinu NRT.<br/>3. Menghasilkan estimasi probabilitas sub-piksel kontinu untuk 9 kelas tutupan lahan.", table_cell)]
    ]
    t_id = Table(id_table_data, colWidths=[3.8*cm, 12.2*cm])
    t_id.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#ECEFF1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#B0BEC5')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#FAFAFA')]),
        ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
    ]))
    story.append(t_id)

    story.append(Paragraph("<b>1.2. Keterkaitan dengan Materi Perkuliahan Penginderaan Jauh (Soal F - 5 Poin)</b>", sub_title))
    story.append(Paragraph(
        "Penelitian Dynamic World selaras dengan 6 konsep fundamental perkuliahan Penginderaan Jauh di Jurusan Informatika UPN \"Veteran\" Yogyakarta: "
        "(1) <i>Interaksi Spektral:</i> Pemanfaatan pantulan tinggi NIR pada vegetasi dan absorpsi kuat pada air di SWIR; "
        "(2) <i>Empat Resolusi Citra:</i> Penyelarasan resolusi spasial (10m), spektral (13 pita), temporal (5 hari), dan radiometrik (12-bit); "
        "(3) <i>Pra-Pengolahan Citra:</i> Kalibrasi radiometrik TOA/BOA dan cloud/shadow masking terpadu; "
        "(4) <i>Evolusi Klasifikasi Informatika:</i> Transisi dari statistik parametrik ke Machine Learning (RF/SVM) hingga Deep Learning (FCNN); "
        "(5) <i>Asesmen Akurasi:</i> Penerapan matriks konfusi, Overall Accuracy, serta Producer's/User's Accuracy; dan "
        "(6) <i>Geoinformatika Skala Cloud:</i> Komputasi data geospasial skala petabyte di Google Earth Engine.",
        body_style
    ))

    story.append(PageBreak())

    # ==========================
    # HALAMAN 3: BAB II DATA PENGINDERAAN JAUH
    # ==========================
    story.append(Paragraph("<b>BAB II<br/>DATA PENGINDERAAN JAUH</b>", bab_title))
    story.append(Paragraph("<b>2.1. Sumber Data dan Sensor yang Digunakan (Soal B.1)</b>", sub_title))
    story.append(Paragraph(
        "Data primer bersumber dari sensor <b>MultiSpectral Instrument (MSI)</b> pada konstelasi satelit kembar <b>Sentinel-2A dan Sentinel-2B</b> (ESA Copernicus). Tiga produk yang digunakan: "
        "(a) <b>Sentinel-2 Level-1C (L1C):</b> Reflektansi Top-of-Atmosphere (TOA) terortorektifikasi, digunakan pada pipeline operasional NRT di cloud karena distribusinya instan tanpa latensi koreksi atmosfer; "
        "(b) <b>Sentinel-2 Level-2A (L2A):</b> Reflektansi Bottom-of-Atmosphere (BOA) hasil Sen2Cor, digunakan khusus pada anotasi data latih (*training markup*) agar bebas dari distorsi hamburan atmosfer; serta "
        "(c) <b>Sentinel-2 Cloud Probability (S2C 10m):</b> Lapisan estimasi probabilitas awan s2cloudless untuk masking otomatis.",
        body_style
    ))

    story.append(Paragraph("<b>2.2. Alasan Ilmiah Pemilihan Data Sentinel-2 MSI (Soal B.2)</b>", sub_title))
    story.append(Paragraph(
        "Peneliti memilih Sentinel-2 MSI karena empat keunggulan komparatif: "
        "(1) <i>Kombinasi Spasial-Temporal Optimal:</i> Resolusi 10m dan revisit 5 hari di ekuator melampaui Landsat (30m, 16 hari) dan MODIS (250m, harian); "
        "(2) <i>Kekayaan Spektral:</i> 13 pita sempit VNIR-SWIR (termasuk 3 kanal Red Edge) sangat peka membedakan vegetasi, kelembapan tajuk, dan area terbangun; "
        "(3) <i>Open Access:</i> Kebijakan bebas biaya dan komitmen berkelanjutan dari Program Copernicus ESA; serta "
        "(4) <i>Cloud-Native:</i> Terintegrasi langsung di katalog Google Earth Engine hanya dalam beberapa jam pasca-akuisisi.",
        body_style
    ))

    story.append(Paragraph("<b>2.3. Karakteristik Empat Dimensi Resolusi Citra (Soal B.3)</b>", sub_title))
    story.append(Paragraph("Spesifikasi empat dimensi resolusi Sentinel-2 MSI disajikan pada Tabel 2.1:", body_no_indent))

    res_table_data = [
        [Paragraph("<b>Pilar Resolusi</b>", table_cell_bold), Paragraph("<b>Spesifikasi Teknis Sentinel-2 MSI</b>", table_cell_bold), Paragraph("<b>Signifikansi dalam Dynamic World</b>", table_cell_bold)],
        [
            Paragraph("<b>Resolusi Spasial</b>", table_cell),
            Paragraph("&bull;&nbsp;10m: B2 (Blue), B3 (Green), B4 (Red), B8 (NIR).<br/>&bull;&nbsp;20m: B5, 6, 7 (Red Edge), B8A, B11, B12.<br/>&bull;&nbsp;60m: B1 (Coastal), B9 (Vapour), B10 (Cirrus).", table_cell),
            Paragraph("Kanal 20m di-<i>resample</i> secara bilinear ke grid 10m. Resolusi 10m mendeteksi objek mikro: pemukiman, petak sawah, kanopi pohon, dan badan air sempit.", table_cell)
        ],
        [
            Paragraph("<b>Resolusi Spektral</b>", table_cell),
            Paragraph("13 pita spektral sempit dari gelombang tampak (443 nm) hingga inframerah pendek SWIR (2190 nm).", table_cell),
            Paragraph("Model FCNN mengeksploitasi 9 pita kunci (B2, B3, B4, B5, B6, B7, B8, B11, B12). Kanal Red Edge dan SWIR krusial memisahkan vegetasi lebat, semak, dan air.", table_cell)
        ],
        [
            Paragraph("<b>Resolusi Temporal</b>", table_cell),
            Paragraph("5 hari di ekuator (konstelasi 2A & 2B berfase 180°). Pada lintang tinggi mencapai 2–3 hari (overlap swath).", table_cell),
            Paragraph("Waktu kunjung 5 hari adalah fondasi Near Real-Time (NRT), memungkinkan deteksi dini deforestasi, kebakaran, dan banjir.", table_cell)
        ],
        [
            Paragraph("<b>Resolusi Radiometrik</b>", table_cell),
            Paragraph("12-bit (4096 Digital Numbers), format unsigned 16-bit integer dengan skala reflektansi 10.000.", table_cell),
            Paragraph("Rentang dinamis luas merekam variasi pantulan spektral yang sangat halus pada objek redup (air gelap) maupun sangat cerah (salju, atap seng).", table_cell)
        ]
    ]
    t_res = Table(res_table_data, colWidths=[3.2*cm, 6.4*cm, 6.4*cm])
    t_res.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#ECEFF1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#B0BEC5')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#FAFAFA')]),
        ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
    ]))
    story.append(t_res)

    story.append(Paragraph("<b>2.4. Kesesuaian Data terhadap Tujuan Pemetaan NRT (Soal B.4)</b>", sub_title))
    story.append(Paragraph(
        "Data Sentinel-2 terbukti sangat sesuai. Resolusi spasial 10m membedakan tutupan heterogen yang tidak terdeteksi oleh Landsat (30m) maupun MODIS (250m), sementara temporal 5 hari mutlak diperlukan untuk pemantauan dinamika cepat (seperti banjir, deforestasi, dan panen). Sentinel-2 memberikan keseimbangan optimal antara resolusi spasial, temporal, spektral, radiometrik, dan keterbukaan akses data publik.",
        body_style
    ))

    story.append(PageBreak())

    # ==========================
    # HALAMAN 4: BAB III METODOLOGI PENELITIAN (Bagian 1 + Flowchart)
    # ==========================
    story.append(Paragraph("<b>BAB III<br/>METODOLOGI PENELITIAN</b>", bab_title))
    story.append(Paragraph("<b>3.1. Tahapan Pelaksanaan Penelitian (Soal C.1)</b>", sub_title))
    story.append(Paragraph(
        "Metodologi Dynamic World mencakup 7 tahapan sistematis: "
        "(1) <i>Stratifikasi Global:</i> Pembagian 3 zona bujur melintasi 14 bioma terrestrial dunia (WWF/Resolve); "
        "(2) <i>Data Latih Rapat:</i> Anotasi manual piksel-ke-piksel pada 24.000+ tile citra (510 × 510 piksel / 5,1 km × 5,1 km) yang diverifikasi pakar geospasial; "
        "(3) <i>Taksonomi 9 Kelas:</i> Water, Trees, Grass, Flooded Vegetation, Crops, Shrub & Scrub, Built Area, Bare Ground, dan Snow & Ice; "
        "(4) <i>Pra-Pengolahan Citra:</i> Masking awan S2C+CDI+DDT, bilinear upscaling kanal 20m, dan normalisasi spektral log-persentil; "
        "(5) <i>Pelatihan FCNN Dual-Pathway:</i> Pelatihan semi-supervised dengan synthesis pathway; "
        "(6) <i>Inferensi Cloud NRT:</i> Eksekusi terdistribusi di Google Cloud AI Platform dan GEE; serta "
        "(7) <i>Validasi Teknis:</i> Evaluasi pada 409 tile uji acak global independen.",
        body_style
    ))

    story.append(Paragraph("<b>3.2. Diagram Alur (Flowchart) Metodologi (Soal C.2)</b>", sub_title))
    flow_path = find_asset("flowchart_metodologi_dynamic_world_compact.png")
    if os.path.exists(flow_path):
        img_flow = Image(flow_path, width=14.0*cm, height=6.4*cm)
        story.append(KeepTogether([
            img_flow,
            Paragraph("Gambar 3.1. Diagram Alur Metodologi Dynamic World (Brown et al., Nature Scientific Data, 2022)", caption_style)
        ]))

    story.append(Paragraph("<b>3.3. Metode Pengolahan Citra Digital yang Digunakan (Soal C.3)</b>", sub_title))
    story.append(Paragraph(
        "Teknik pengolahan citra digital meliputi: "
        "(1) <i>Kalibrasi Radiometrik & Koreksi Atmosfer:</i> Level-1C TOA untuk inferensi cepat NRT dan Level-2A BOA (Sen2Cor) untuk data latih; "
        "(2) <i>Cloud & Shadow Masking Terpadu:</i> Memadukan S2C, Cloud Displacement Index (CDI berbasis paralaks detektor) untuk membedakan awan dari salju/garam, dan Directional Distance Transform (DDT proyeksi bayangan matahari); "
        "(3) <i>Bilinear Spatial Resampling:</i> Menyelaraskan kanal 20m ke grid 10m; serta "
        "(4) <i>Normalisasi Spektral Non-Linear:</i> Pemotongan persentil 30% dan 70% dari distribusi logaritmik reflektansi global untuk menstabilkan gradien pelatihan.",
        body_style
    ))

    story.append(PageBreak())

    # ==========================
    # HALAMAN 5: BAB III (Bagian 2) & BAB IV HASIL DAN PEMBAHASAN
    # ==========================
    story.append(Paragraph("<b>3.4. Algoritma Khusus: Deep Learning FCNN dengan Synthesis Pathway (Soal C.4)</b>", sub_title))
    story.append(Paragraph(
        "Penelitian merancang <b>Fully Convolutional Neural Network (FCNN)</b> spasial-kontekstual dengan dua inovasi besar: "
        "(a) <i>Arsitektur Ultra-Ringan:</i> Jumlah parameter bobot hampir 100 kali lebih kompak dari U-Net standar (faktor dimensi <i>m</i> = 1,5, <i>b</i> = 2); dan "
        "(b) <i>Dual-Pathway Training:</i> Forward Labeling memprediksi probabilitas 9 kelas, sementara Synthesis Pathway merekonstruksi kembali reflektansi fisik citra asli melalui fungsi kerugian gabungan: "
        "<b>L_total = L_cross_entropy(P_pred, Y_true) + λ · L_reconstruction(X_synth, X_input)</b>. "
        "Jalur sintesis ini memberikan regularisasi kuat terhadap label noise annotator manusia.",
        body_style
    ))

    story.append(Paragraph("<b>3.5. Alasan Pemilihan Metode FCNN & Google Earth Engine (Soal C.5)</b>", sub_title))
    story.append(Paragraph(
        "FCNN dipilih karena: (1) Mampu mengekstraksi tekstur dan bentuk spasial lokal (pola tajuk hutan vs atap genteng), menghindari derau salt-and-pepper pada RF/SVM piksel-tunggal; (2) Komputasi ultra-efisien di Google Cloud AI, memproses 1 tile Sentinel-2 (100x100 km) dalam ~45 menit atau 1 citra global per 14,4 detik (~12.000 citra/hari); dan (3) Menghasilkan estimasi probabilitas sub-piksel kontinu yang adaptif.",
        body_style
    ))

    story.append(Paragraph("<b>BAB IV<br/>HASIL DAN PEMBAHASAN</b>", bab_title))
    story.append(Paragraph("<b>4.1. Hasil Utama Penelitian dan Produk Dynamic World di GEE (Soal D.1)</b>", sub_title))
    story.append(Paragraph(
        "Penelitian sukses merilis kumpulan data Dynamic World sebagai produk LULC global 10m pertama yang beroperasi secara NRT pada katalog Google Earth Engine (<code>GOOGLE/DYNAMICWORLD/V1</code>). Setiap citra memuat 9 pita probabilitas kontinu dan 1 pita label diskrit dominan (Top-1 label), memproses seluruh akuisisi Sentinel-2 secara otomatis sejak 2015 hingga saat ini.",
        body_style
    ))

    story.append(Paragraph("<b>4.2. Temuan Paling Penting (Soal D.2)</b>", sub_title))
    story.append(Paragraph("&bull;&nbsp;<i>Generalisasi Global Model Ringan:</i> Arsitektur FCNN kompak (~100x lebih kecil dari U-Net) sanggup menggeneralisasi tutupan lahan di seluruh 14 bioma dunia tanpa gejala overfitting.", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Keunggulan Probabilitas Kontinu:</i> Nilai probabilitas per kelas merefleksikan kondisi heterogenitas sub-piksel dan transisi lanskap alami jauh lebih akurat daripada peta diskrit kaku.", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Deteksi Dinamika Cepat (NRT):</i> Berhasil menangkap laju deforestasi mingguan, siklus panen pangan, dan bencana genangan banjir dalam hitungan hari.", bullet_style))

    story.append(PageBreak())

    # ==========================
    # HALAMAN 6: BAB IV AKURASI & BAB V ANALISIS KRITIS AWAL
    # ==========================
    story.append(Paragraph("<b>4.3. Evaluasi Tingkat Akurasi (Soal D.3)</b>", sub_title))
    story.append(Paragraph(
        "Pengujian pada 409 tile uji acak global independen terhadap konsensus panel ahli (<i>Expert Consensus</i>) menghasilkan tingkat kesesuaian keseluruhan (<b>Overall Agreement / Overall Accuracy</b>) sebesar <b>73,8%</b>. Angka ini mendekati tingkat konsistensi antar-annotator manusia sendiri (kesesuaian non-ahli terhadap ahli adalah <b>77,8%</b>). Rincian akurasi per kelas disajikan pada Tabel 4.1:",
        body_style
    ))

    acc_table_data = [
        [Paragraph("<b>Kelas Tutupan Lahan (LULC)</b>", table_cell_bold), Paragraph("<b>User's Acc. (Precision)</b>", table_cell_bold), Paragraph("<b>Producer's Acc. (Recall)</b>", table_cell_bold), Paragraph("<b>Analisis Kinerja Spektral-Spasial</b>", table_cell_bold)],
        [Paragraph("Air (<i>Water</i>)", table_cell), Paragraph("98,6%", table_cell_center), Paragraph("96,4%", table_cell_center), Paragraph("Sangat tinggi; kontras serapan inframerah kuat.", table_cell)],
        [Paragraph("Salju & Es (<i>Snow/Ice</i>)", table_cell), Paragraph("98,4%", table_cell_center), Paragraph("98,4%", table_cell_center), Paragraph("Sangat tinggi; pantulan tinggi pada sinar tampak, rendah di SWIR.", table_cell)],
        [Paragraph("Pepohonan (<i>Trees</i>)", table_cell), Paragraph("87,5%", table_cell_center), Paragraph("94,0%", table_cell_center), Paragraph("Sangat baik; kanopi hutan stabil dan respon NIR kuat.", table_cell)],
        [Paragraph("Area Terbangun (<i>Built Area</i>)", table_cell), Paragraph("86,0%", table_cell_center), Paragraph("93,3%", table_cell_center), Paragraph("Tinggi; tekstur bangunan dan pola jalan diekstraksi sangat baik.", table_cell)],
        [Paragraph("Pertanian (<i>Crops</i>)", table_cell), Paragraph("73,8%", table_cell_center), Paragraph("63,2%", table_cell_center), Paragraph("Sedang; dipengaruhi dinamika fase tanam, vegetatif, dan bera.", table_cell)],
        [Paragraph("Lahan Terbuka (<i>Bare Ground</i>)", table_cell), Paragraph("70,8%", table_cell_center), Paragraph("69,3%", table_cell_center), Paragraph("Cukup; tumpang tindih spektral dengan tanah pertanian kering.", table_cell)],
        [Paragraph("Semak Belukar (<i>Shrub & Scrub</i>)", table_cell), Paragraph("54,4%", table_cell_center), Paragraph("48,9%", table_cell_center), Paragraph("Rendah-Sedang; gradasi spektral antara rumput dan kanopi pohon.", table_cell)],
        [Paragraph("Vegetasi Rawa (<i>Flooded Veg.</i>*)", table_cell), Paragraph("86,0%", table_cell_center), Paragraph("42,1%", table_cell_center), Paragraph("Recall rendah; sinyal campuran spektral vegetasi basah dan air.", table_cell)],
        [Paragraph("Padang Rumput (<i>Grass</i>)", table_cell), Paragraph("28,8%", table_cell_center), Paragraph("49,6%", table_cell_center), Paragraph("Paling menantang; ambiguitas semantik dengan semak dan rumput pakan.", table_cell)],
        [Paragraph("<b>Rata-rata Keseluruhan (Overall)</b>", table_cell), Paragraph("<b>73,8%</b>", table_cell_center), Paragraph("<b>73,8%</b>", table_cell_center), Paragraph("<b>Mendekati tingkat konsistensi annotator manusia (77,8%).</b>", table_cell)]
    ]
    t_acc = Table(acc_table_data, colWidths=[4.0*cm, 2.7*cm, 2.7*cm, 6.6*cm])
    t_acc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#ECEFF1')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#B0BEC5')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0,1), (-1,-2), [colors.white, colors.HexColor('#FAFAFA')]),
        ('BACKGROUND', (0,-1), (-1,-1), colors.HexColor('#E0F2F1')),
        ('TOPPADDING', (0,0), (-1,-1), 1.0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.0),
    ]))
    story.append(t_acc)

    story.append(Paragraph(
        "Dynamic World terbukti mengungguli produk global eksisting: mengungguli <b>ESA CCI 300m (61,6%)</b> dan <b>ESA CGLS Proba-V 100m (66,3%)</b> dengan margin keunggulan +7,5%, serta sebanding dengan produk regional 30m seperti LCMAP AS (75,0%) dan MapBiomas Brasil (67,4%).",
        body_style
    ))

    story.append(Paragraph("<b>4.4. Faktor-Faktor yang Mempengaruhi Hasil Penelitian (Soal D.4)</b>", sub_title))
    story.append(Paragraph(
        "Akurasi klasifikasi dipengaruhi oleh: (1) Sisa awan cirrus tipis dan bayangan awan tropis; (2) Ambiguitas spektral antara padang rumput alami, semak kerdil, dan tanaman pangan muda; (3) Distorsi bayangan topografi pada lereng terjal; serta (4) Fenologi musiman saat gugur daun.",
        body_style
    ))

    story.append(Paragraph("<b>BAB V<br/>ANALISIS KRITIS DAN KESIMPULAN</b>", bab_title))
    story.append(Paragraph("<b>5.1. Kelebihan Penelitian (Soal E.1)</b>", sub_title))
    story.append(Paragraph("&bull;&nbsp;<i>Disrupsi Paradigma NRT:</i> Beralih dari peta statis tahunan ke pemantauan Near Real-Time berkecepatan tinggi yang diperbarui setiap beberapa hari.", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Probabilitas Sub-Piksel:</i> Vektor 9 kelas membuka fleksibilitas filtering keyakinan dan analisis sub-piksel.", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Efisiensi FCNN:</i> Model ~100x lebih ramping dari U-Net berhasil mengeksekusi inferensi global tanpa degradasi akurasi.", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Open Science:</i> Seluruh bobot model TensorFlow dan katalog GEE dibuka gratis untuk publik.", bullet_style))

    story.append(PageBreak())

    # ==========================
    # HALAMAN 7: BAB V (Lanjutan: 5.2 - 5.4)
    # ==========================
    story.append(Paragraph("<b>5.2. Kekurangan Penelitian (Soal E.2)</b>", sub_title))
    story.append(Paragraph("&bull;&nbsp;<i>Single-Image Inference:</i> Tidak memanfaatkan deret waktu temporal citra sebelum/sesudahnya, kehilangan konteks fenologi tanaman musiman.", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Akurasi Rendah pada Vegetasi Alami:</i> Presisi padang rumput (Grass) hanya 28,8% dan recall vegetasi rawa 42,1% menunjukkan kerentanan membedakan kelas vegetasi bergradasi halus.", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Masking Heuristik:</i> Terkadang memotong objek daratan sangat terang (atap seng, pasir pantai) dan meloloskan kabut tipis di area tropis.", bullet_style))

    story.append(Paragraph("<b>5.3. Keterbatasan Data yang Digunakan (Soal E.3)</b>", sub_title))
    story.append(Paragraph("&bull;&nbsp;<i>Ketergantungan Sensor Optik:</i> Di wilayah tropis khatulistiwa berkabut tebal (seperti Indonesia), terjadi kesenjangan data (*data gaps*) berkepanjangan.", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Kompromi Reflektansi Level-1C (TOA):</i> Demi kecepatan NRT, data TOA belum terkoreksi atmosfer sempurna, sehingga rentan fluktuasi aerosol musiman.", bullet_style))

    story.append(Paragraph("<b>5.4. Keterbatasan Metode yang Digunakan (Soal E.4)</b>", sub_title))
    story.append(Paragraph("&bull;&nbsp;<i>Receptive Field Konvolusi Terbatas:</i> FCNN lokal belum memodelkan konteks lanskap makro jarak jauh seperti Vision Transformer (ViT).", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Edge Blurring:</i> Interpolasi bilinear pita 20m ke grid 10m mengaburkan batas-batas objek tajam pada tepian air dan persawahan.", bullet_style))

    story.append(Paragraph("<b>5.5. Saran dan Prospek Pengembangan Penelitian Masa Depan (Soal E.5)</b>", sub_title))
    story.append(Paragraph("&bull;&nbsp;<i>Fusi Multimodal Radar (Sentinel-1 SAR + Sentinel-2 Optik):</i> Mengintegrasikan data radar SAR pita C (VV/VH) yang kebal awan, krusial untuk wilayah Indonesia.", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Spatio-Temporal Deep Learning:</i> Menerapkan ConvLSTM atau Spatio-Temporal Transformer berbasis time-series untuk mendongkrak akurasi kelas Crops dan Grass.", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Fine-Tuning Bioma Indonesia:</i> Penyesuaian transfer learning pada hutan hujan, perkebunan kelapa sawit, karet, mangrove pesisir, dan sawah bertingkat.", bullet_style))
    story.append(Paragraph("&bull;&nbsp;<i>Cloud-Removal End-to-End:</i> Jaringan generatif (GAN) untuk rekonstruksi piksel tertutup awan secara otomatis.", bullet_style))

    story.append(PageBreak())

    # ==========================
    # HALAMAN 8: KESIMPULAN & DAFTAR PUSTAKA
    # ==========================
    story.append(Paragraph("<b>5.6. Kesimpulan Ringkas Evaluasi Kritis</b>", sub_title))
    story.append(Paragraph(
        "Penelitian <i>Dynamic World</i> sukses mendisrupsi pemetaan tutupan lahan satelit melalui penerapan arsitektur FCNN ultra-ringan (~100x lebih kompak dari U-Net) pada platform Google Earth Engine. Menghasilkan produk LULC 10m kontinu Near Real-Time pertama di dunia dengan Overall Accuracy 73,8% yang menyamai tingkat konsistensi annotator manusia (77,8%). Studi ini menjadi model integrasi ideal antara kecerdasan artifisial, komputasi awan terdistribusi, dan sains penginderaan jauh bagi mahasiswa Informatika.",
        body_style
    ))
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>DAFTAR PUSTAKA</b>", bab_title))
    bib_text = (
        "[1] C. F. Brown, S. P. Brumby, B. Guzder-Williams, T. Birch, S. B. Hyde, J. C. Mazzariello, W. Czerwinski, V. J. Pasquarella, R. Haertel, S. Ilyushchenko, K. Schwehr, M. Weisse, F. Stolle, C. Hanson, O. Guinan, R. Moore, and A. M. Tait, \"Dynamic World, Near real-time global 10 m land use land cover mapping,\" <i>Scientific Data</i>, vol. 9, no. 1, art. no. 251, pp. 1–17, Jun. 2022. DOI: 10.1038/s41597-022-01307-4. [Berkas terlampir: s41597-022-01307-4.pdf]<br/>"
        "[2] N. Gorelick, M. Hancher, M. Dixon, S. Ilyushchenko, D. Thau, and R. Moore, \"Google Earth Engine: Planetary-scale geospatial analysis for everyone,\" <i>Remote Sensing of Environment</i>, vol. 202, pp. 18–27, Dec. 2017. DOI: 10.1016/j.rse.2017.06.031.<br/>"
        "[3] M. Drusch, U. Del Bello, S. Carlier, O. Colin, V. Fernandez, F. Gascon, B. Hoersch, C. Isola, P. Laberinti, P. Martimort, A. Meygret, F. Spoto, O. Sy, F. Marchese, and P. Bargellini, \"Sentinel-2: ESA's Optical High-Resolution Mission for GMES Operational Services,\" <i>Remote Sensing of Environment</i>, vol. 120, pp. 25–36, May 2012. DOI: 10.1016/j.rse.2011.11.026.<br/>"
        "[4] J. Long, E. Shelhamer, and T. Darrell, \"Fully Convolutional Networks for Semantic Segmentation,\" in <i>Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR)</i>, Boston, MA, USA, Jun. 2015, pp. 3431–3440.<br/>"
        "[5] S. V. Stehman and R. L. Czaplewski, \"Design and analysis for thematic map accuracy assessment: Fundamental principles,\" <i>Remote Sensing of Environment</i>, vol. 64, no. 3, pp. 331–344, Jun. 1998.<br/>"
        "[6] T. Lillesand, R. W. Kiefer, and J. Chipman, <i>Remote Sensing and Image Interpretation</i>, 7th ed. Hoboken, NJ, USA: John Wiley & Sons, 2015."
    )
    story.append(Paragraph(bib_text, ParagraphStyle('BibStyle', parent=styles['Normal'], fontName='TNR', fontSize=9, leading=13, spaceAfter=4)))

    doc.build(story, canvasmaker=UPNNumberedCanvas8)
    print("PDF build finished.")

def build_8pages_docx():
    docx_filename = os.path.join(ROOT_DIR, "Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.docx")
    doc = Document()

    # Margin 3-2-2-2 cm
    for section in doc.sections:
        section.top_margin = Inches(0.79)
        section.bottom_margin = Inches(0.79)
        section.left_margin = Inches(1.18)
        section.right_margin = Inches(0.79)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.space_after = Pt(3)

    def add_p(text, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=3, first_line_indent=Inches(0.3)):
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
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        if level == 1:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run.font.size = Pt(12.5)
            run.font.color.rgb = RGBColor(0, 0, 0)
        elif level == 2:
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run.font.size = Pt(12)
            run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    # Cover
    p_t = doc.add_paragraph()
    p_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t.paragraph_format.line_spacing = 1.15
    p_t.paragraph_format.space_before = Pt(10)
    p_t.paragraph_format.space_after = Pt(4)
    r_t1 = p_t.add_run("LAPORAN ANALISIS KRITIS JURNAL ILMIAH\nMATA KULIAH PENGINDERAAN JARAK JAUH\nEVALUASI CAPAIAN PEMBELAJARAN TENGAH SEMESTER GASAL 2026/2027\n\n")
    r_t1.bold = True
    r_t1.font.size = Pt(13)

    r_sub = p_t.add_run("\"Dynamic World, Near real-time global 10 m land use land cover mapping\"\n(Kajian Penerapan Deep Learning FCNN dan Google Earth Engine untuk Pemetaan Tutupan Lahan Sentinel-2)\n")
    r_sub.italic = True
    r_sub.font.size = Pt(11)

    logo_path = find_asset("logo_upn.png")
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(10)
        p_logo.paragraph_format.space_after = Pt(15)
        p_logo.add_run().add_picture(logo_path, width=Inches(1.8))

    p_by = doc.add_paragraph()
    p_by.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_by.paragraph_format.line_spacing = 1.15
    p_by.paragraph_format.space_before = Pt(5)
    p_by.paragraph_format.space_after = Pt(5)
    r_by = p_by.add_run("Disusun oleh:\n")
    r_by.font.size = Pt(11)
    r_name = p_by.add_run("Nama : Rafi Dzaka Pratama Putra\nNIM  : 123240104\nKelas / Plug : Informatika B (IF-B)\n\n")
    r_name.bold = True
    r_name.font.size = Pt(11.5)
    r_dos = p_by.add_run("Dosen Penguji:\nBudi Santosa, S.Si., M.T.\n")
    r_dos.font.size = Pt(10.5)

    p_bot = doc.add_paragraph()
    p_bot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bot.paragraph_format.line_spacing = 1.15
    p_bot.paragraph_format.space_before = Pt(20)
    r_bot = p_bot.add_run("PROGRAM STUDI INFORMATIKA\nJURUSAN INFORMATIKA\nFAKULTAS TEKNIK INDUSTRI\nUNIVERSITAS PEMBANGUNAN NASIONAL \"VETERAN\" YOGYAKARTA\n2026")
    r_bot.bold = True
    r_bot.font.size = Pt(11.5)

    doc.add_page_break()

    # BAB I
    add_heading("BAB I\nPENDAHULUAN", 1)
    add_heading("1.1. Latar Belakang dan Identitas Jurnal Acuan (Soal A)", 2)
    add_p("Pemantauan dinamika permukaan bumi menuntut transisi dari peta tutupan lahan (Land Use / Land Cover - LULC) tahunan statis ke sistem pemantauan kontinu mendekati waktu nyata (Near Real-Time / NRT). Artikel ilmiah yang dianalisis merupakan publikasi Q1 bergengsi pada portofolio Nature tahun 2022. Rincian metadata disajikan pada Tabel 1.1.", first_line_indent=0)

    t_id = doc.add_table(rows=8, cols=2)
    t_id.alignment = WD_TABLE_ALIGNMENT.CENTER
    rows = t_id.rows
    for row in rows:
        row.cells[0].width = Inches(2.0)
        row.cells[1].width = Inches(4.5)
    
    params = [
        ("1. Judul Artikel", "Dynamic World, Near real-time global 10 m land use land cover mapping"),
        ("2. Penulis Lengkap", "Christopher F. Brown, Steven P. Brumby, Brookie Guzder-Williams, Tanya Birch, Samantha B. Hyde, Joseph C. Mazzariello, Wanda Czerwinski, Valerie J. Pasquarella, et al. (17 penulis)."),
        ("3. Afiliasi Lembaga", "Google LLC, National Geographic Society, dan World Resources Institute (WRI), Amerika Serikat."),
        ("4. Tahun Publikasi", "2022 (Dipublikasikan daring resmi pada 08 Juni 2022)."),
        ("5. Jurnal, DOI & Berkas", "Scientific Data (Nature Portfolio), Vol. 9, Art. 251 (2022). DOI: 10.1038/s41597-022-01307-4. [Berkas terlampir: s41597-022-01307-4.pdf]"),
        ("6. Indeksasi / Reputasi", "Terindeks Scopus Kuartil 1 (Q1), Web of Science (SCIE), Impact Factor: 8,501."),
        ("7. Topik Jurnal", "Deep Learning pada Citra Satelit, Google Earth Engine, Pemantauan Tutupan Lahan (LULC), dan Analisis Vegetasi NRT."),
        ("8. Tujuan Utama Penelitian", "1. Membangun sistem klasifikasi LULC global 10m otomatis berbasis cloud.\n2. Mengeliminasi latensi peta tahunan konvensional menjadi feed data kontinu NRT.\n3. Menghasilkan estimasi probabilitas sub-piksel kontinu untuk 9 kelas tutupan lahan.")
    ]
    for idx, (p_t, p_d) in enumerate(params):
        c0 = rows[idx].cells[0].paragraphs[0]
        c0.paragraph_format.line_spacing = 1.15
        r0 = c0.add_run(p_t)
        r0.bold = True
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(9.5)

        c1 = rows[idx].cells[1].paragraphs[0]
        c1.paragraph_format.line_spacing = 1.15
        r1 = c1.add_run(p_d)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(9.5)

    add_heading("1.2. Keterkaitan dengan Materi Perkuliahan Penginderaan Jauh (Soal F)", 2)
    add_p("Penelitian Dynamic World selaras dengan 6 konsep fundamental perkuliahan Penginderaan Jauh di Jurusan Informatika UPN \"Veteran\" Yogyakarta: (1) Interaksi Spektral: Pemanfaatan pantulan tinggi NIR pada vegetasi dan absorpsi kuat pada air di SWIR; (2) Empat Resolusi Citra: Penyelarasan resolusi spasial (10m), spektral (13 pita), temporal (5 hari), dan radiometrik (12-bit); (3) Pra-Pengolahan Citra: Kalibrasi radiometrik TOA/BOA dan cloud/shadow masking; (4) Evolusi Klasifikasi Informatika: Transisi dari statistik parametrik ke Machine Learning (RF/SVM) hingga Deep Learning (FCNN); (5) Asesmen Akurasi: Penerapan matriks konfusi, Overall Accuracy, serta Producer's/User's Accuracy; dan (6) Geoinformatika Skala Cloud: Komputasi data geospasial petabyte di Google Earth Engine.")

    # BAB II
    add_heading("BAB II\nDATA PENGINDERAAN JAUH", 1)
    add_heading("2.1. Sumber Data dan Sensor yang Digunakan (Soal B.1)", 2)
    add_p("Data primer bersumber dari sensor MultiSpectral Instrument (MSI) pada konstelasi satelit kembar Sentinel-2A dan Sentinel-2B (ESA Copernicus). Tiga produk yang digunakan: (a) Sentinel-2 Level-1C (L1C): Reflektansi Top-of-Atmosphere (TOA) terortorektifikasi, digunakan pada pipeline operasional NRT di cloud karena distribusinya instan tanpa latensi koreksi atmosfer; (b) Sentinel-2 Level-2A (L2A): Reflektansi Bottom-of-Atmosphere (BOA) hasil Sen2Cor, digunakan khusus pada anotasi data latih (training markup) agar bebas dari distorsi hamburan atmosfer; serta (c) Sentinel-2 Cloud Probability (S2C 10m): Lapisan estimasi probabilitas awan s2cloudless untuk masking otomatis.", first_line_indent=0)

    add_heading("2.2. Alasan Ilmiah Pemilihan Data Sentinel-2 MSI (Soal B.2)", 2)
    add_p("Peneliti memilih Sentinel-2 MSI karena: (1) Kombinasi Spasial-Temporal Optimal: Resolusi 10m dan revisit 5 hari di ekuator melampaui Landsat (30m, 16 hari) dan MODIS (250m, harian); (2) Kekayaan Spektral: 13 pita sempit VNIR-SWIR (termasuk 3 kanal Red Edge) sangat peka membedakan vegetasi, kelembapan, dan area terbangun; (3) Open Access: Bebas biaya dan berkelanjutan; serta (4) Cloud-Native: Terintegrasi langsung di Google Earth Engine beberapa jam pasca-akuisisi.")

    add_heading("2.3. Karakteristik Empat Dimensi Resolusi Citra (Soal B.3)", 2)
    add_p("Spesifikasi empat dimensi resolusi Sentinel-2 MSI disajikan pada Tabel 2.1:", first_line_indent=0)

    t_res = doc.add_table(rows=5, cols=3)
    t_res.alignment = WD_TABLE_ALIGNMENT.CENTER
    r_res = t_res.rows
    for row in r_res:
        row.cells[0].width = Inches(1.5)
        row.cells[1].width = Inches(2.5)
        row.cells[2].width = Inches(2.5)

    res_data = [
        ("Pilar Resolusi", "Spesifikasi Teknis Sentinel-2 MSI", "Signifikansi dalam Dynamic World"),
        ("Resolusi Spasial", "&bull;&nbsp;10m: B2 (Blue), B3 (Green), B4 (Red), B8 (NIR).\n&bull;&nbsp;20m: B5, 6, 7 (Red Edge), B8A, B11, B12.\n&bull;&nbsp;60m: B1, 9, 10 (Atmosferik).", "Kanal 20m di-resample secara bilinear ke grid 10m. Resolusi 10m mendeteksi objek mikro: pemukiman, petak sawah, kanopi pohon, dan badan air sempit."),
        ("Resolusi Spektral", "13 pita spektral sempit dari gelombang tampak (443 nm) hingga inframerah pendek SWIR (2190 nm).", "Model FCNN mengeksploitasi 9 pita kunci (B2, B3, B4, B5, B6, B7, B8, B11, B12). Kanal Red Edge dan SWIR krusial memisahkan vegetasi lebat, semak, dan air."),
        ("Resolusi Temporal", "5 hari di ekuator (konstelasi 2A & 2B berfase 180°). Pada lintang tinggi mencapai 2–3 hari (overlap swath).", "Waktu kunjung 5 hari adalah fondasi Near Real-Time (NRT), memungkinkan deteksi dini deforestasi, kebakaran, dan banjir."),
        ("Resolusi Radiometrik", "12-bit (4096 Digital Numbers), format unsigned 16-bit integer dengan skala reflektansi 10.000.", "Rentang dinamis luas merekam variasi pantulan spektral yang sangat halus pada objek redup (air gelap) maupun sangat cerah (salju, atap seng).")
    ]
    for idx, (c0_t, c1_t, c2_t) in enumerate(res_data):
        for col_idx, text_val in enumerate([c0_t, c1_t, c2_t]):
            cell = r_res[idx].cells[col_idx]
            cp = cell.paragraphs[0]
            cp.paragraph_format.line_spacing = 1.15
            run_c = cp.add_run(text_val)
            run_c.font.name = 'Times New Roman'
            run_c.font.size = Pt(9.5)
            if idx == 0:
                run_c.bold = True

    add_heading("2.4. Kesesuaian Data terhadap Tujuan Pemetaan NRT (Soal B.4)", 2)
    add_p("Data Sentinel-2 terbukti sangat sesuai. Resolusi spasial 10m membedakan tutupan heterogen yang tidak terdeteksi oleh Landsat (30m) maupun MODIS (250m), sementara temporal 5 hari mutlak diperlukan untuk pemantauan dinamika cepat (seperti banjir, deforestasi, dan panen). Sentinel-2 memberikan keseimbangan optimal antara resolusi spasial, temporal, spektral, radiometrik, dan keterbukaan akses data publik.")

    # BAB III
    add_heading("BAB III\nMETODOLOGI PENELITIAN", 1)
    add_heading("3.1. Tahapan Pelaksanaan Penelitian (Soal C.1)", 2)
    add_p("Metodologi Dynamic World mencakup 7 tahapan sistematis: (1) Stratifikasi Global: Pembagian 3 zona bujur melintasi 14 bioma terrestrial dunia (WWF/Resolve); (2) Data Latih Rapat: Anotasi manual piksel-ke-piksel pada 24.000+ tile citra (510 × 510 piksel / 5,1 km × 5,1 km) yang diverifikasi pakar geospasial; (3) Taksonomi 9 Kelas: Water, Trees, Grass, Flooded Vegetation, Crops, Shrub & Scrub, Built Area, Bare Ground, dan Snow & Ice; (4) Pra-Pengolahan Citra: Masking awan S2C+CDI+DDT, bilinear upscaling kanal 20m, dan normalisasi spektral log-persentil; (5) Pelatihan FCNN Dual-Pathway: Pelatihan semi-supervised dengan synthesis pathway; (6) Inferensi Cloud NRT: Eksekusi terdistribusi di Google Cloud AI Platform dan GEE; serta (7) Validasi Teknis: Evaluasi pada 409 tile uji acak global independen.", first_line_indent=0)

    add_heading("3.2. Diagram Alur (Flowchart) Metodologi (Soal C.2)", 2)
    flow_path = find_asset("flowchart_metodologi_dynamic_world_compact.png")
    if os.path.exists(flow_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(flow_path, width=Inches(5.6))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Gambar 3.1. Diagram Alur Metodologi Dynamic World (Brown et al., Nature Scientific Data, 2022)")
        r_cap.italic = True
        r_cap.font.size = Pt(9.5)

    add_heading("3.3. Metode Pengolahan Citra Digital yang Digunakan (Soal C.3)", 2)
    add_p("Teknik pengolahan citra digital meliputi: (1) Kalibrasi Radiometrik & Koreksi Atmosfer: Level-1C TOA untuk inferensi cepat NRT dan Level-2A BOA (Sen2Cor) untuk data latih; (2) Cloud & Shadow Masking Terpadu: Memadukan S2C, Cloud Displacement Index (CDI berbasis paralaks detektor) untuk membedakan awan dari salju/garam, dan Directional Distance Transform (DDT proyeksi bayangan matahari); (3) Bilinear Spatial Resampling: Menyelaraskan kanal 20m ke grid 10m; serta (4) Normalisasi Spektral Non-Linear: Pemotongan persentil 30% dan 70% dari distribusi logaritmik reflektansi global untuk menstabilkan gradien pelatihan.")

    add_heading("3.4. Algoritma Khusus: Deep Learning FCNN dengan Synthesis Pathway (Soal C.4)", 2)
    add_p("Penelitian merancang Fully Convolutional Neural Network (FCNN) spasial-kontekstual dengan dua inovasi besar: (a) Arsitektur Ultra-Ringan: Jumlah parameter bobot hampir 100 kali lebih kompak dari U-Net standar (faktor dimensi m = 1.5, b = 2); dan (b) Dual-Pathway Training: Forward Labeling memprediksi probabilitas 9 kelas, sementara Synthesis Pathway merekonstruksi kembali reflektansi fisik citra asli melalui fungsi kerugian gabungan: L_total = L_cross_entropy(P_pred, Y_true) + λ · L_reconstruction(X_synth, X_input). Jalur sintesis ini memberikan regularisasi kuat terhadap label noise annotator manusia.")

    add_heading("3.5. Alasan Pemilihan Metode FCNN & Google Earth Engine (Soal C.5)", 2)
    add_p("FCNN dipilih karena: (1) Mampu mengekstraksi tekstur dan bentuk spasial lokal (pola tajuk hutan vs atap genteng), menghindari derau salt-and-pepper pada RF/SVM piksel-tunggal; (2) Komputasi ultra-efisien di Google Cloud AI, memproses 1 tile Sentinel-2 (100x100 km) dalam ~45 menit atau 1 citra global per 14,4 detik (~12.000 citra/hari); dan (3) Menghasilkan estimasi probabilitas sub-piksel kontinu yang adaptif.")

    # BAB IV
    add_heading("BAB IV\nHASIL DAN PEMBAHASAN", 1)
    add_heading("4.1. Hasil Utama Penelitian dan Produk Dynamic World di GEE (Soal D.1)", 2)
    add_p("Penelitian sukses merilis kumpulan data Dynamic World sebagai produk LULC global 10m pertama yang beroperasi secara NRT pada katalog Google Earth Engine (GOOGLE/DYNAMICWORLD/V1). Setiap citra memuat 9 pita probabilitas kontinu dan 1 pita label diskrit dominan (Top-1 label), memproses seluruh akuisisi Sentinel-2 secara otomatis sejak 2015 hingga saat ini.", first_line_indent=0)

    add_heading("4.2. Temuan Paling Penting (Soal D.2)", 2)
    add_p("&bull;&nbsp;Generalisasi Global Model Ringan: Arsitektur FCNN kompak (~100x lebih kecil dari U-Net) sanggup menggeneralisasi tutupan lahan di seluruh 14 bioma dunia tanpa gejala overfitting.")
    add_p("&bull;&nbsp;Keunggulan Probabilitas Kontinu: Nilai probabilitas per kelas merefleksikan kondisi heterogenitas sub-piksel dan transisi lanskap alami jauh lebih akurat daripada peta diskrit kaku.")
    add_p("&bull;&nbsp;Deteksi Dinamika Cepat (NRT): Berhasil menangkap laju deforestasi mingguan, siklus panen pangan, dan bencana genangan banjir dalam hitungan hari.")

    add_heading("4.3. Evaluasi Tingkat Akurasi (Soal D.3)", 2)
    add_p("Pengujian pada 409 tile uji acak global independen terhadap konsensus panel ahli (Expert Consensus) menghasilkan tingkat kesesuaian keseluruhan (Overall Agreement / Overall Accuracy) sebesar 73,8%. Angka ini mendekati tingkat konsistensi antar-annotator manusia sendiri (kesesuaian non-ahli terhadap ahli adalah 77,8%). Rincian akurasi per kelas disajikan pada Tabel 4.1:", first_line_indent=0)

    t_acc = doc.add_table(rows=11, cols=4)
    t_acc.alignment = WD_TABLE_ALIGNMENT.CENTER
    r_acc = t_acc.rows
    for row in r_acc:
        row.cells[0].width = Inches(1.8)
        row.cells[1].width = Inches(1.2)
        row.cells[2].width = Inches(1.2)
        row.cells[3].width = Inches(2.3)

    acc_data = [
        ("Kelas Tutupan Lahan (LULC)", "User's Acc. (Precision)", "Producer's Acc. (Recall)", "Karakteristik & Analisis Kinerja"),
        ("Air (Water)", "98,6%", "96,4%", "Sangat tinggi; kontras serapan inframerah kuat."),
        ("Salju & Es (Snow/Ice)", "98,4%", "98,4%", "Sangat tinggi; pantulan tinggi pada sinar tampak, rendah di SWIR."),
        ("Pepohonan (Trees)", "87,5%", "94,0%", "Sangat baik; kanopi hutan stabil dan respon NIR kuat."),
        ("Area Terbangun (Built Area)", "86,0%", "93,3%", "Tinggi; tekstur bangunan dan pola jalan diekstraksi sangat baik."),
        ("Pertanian (Crops)", "73,8%", "63,2%", "Sedang; dipengaruhi dinamika fase tanam, vegetatif, dan bera."),
        ("Lahan Terbuka (Bare Ground)", "70,8%", "69,3%", "Cukup; tumpang tindih spektral dengan tanah pertanian kering."),
        ("Semak Belukar (Shrub & Scrub)", "54,4%", "48,9%", "Rendah-Sedang; gradasi spektral antara rumput dan kanopi pohon."),
        ("Vegetasi Rawa (Flooded Veg.)", "86,0%", "42,1%", "Recall rendah; sinyal campuran spektral vegetasi basah dan air."),
        ("Padang Rumput (Grass)", "28,8%", "49,6%", "Paling menantang; ambiguitas semantik dengan semak dan rumput pakan."),
        ("Rata-rata Keseluruhan (Overall)", "73,8%", "73,8%", "Mendekati tingkat konsistensi annotator manusia (77,8%).")
    ]
    for idx, (c0_t, c1_t, c2_t, c3_t) in enumerate(acc_data):
        for col_idx, text_val in enumerate([c0_t, c1_t, c2_t, c3_t]):
            cell = r_acc[idx].cells[col_idx]
            cp = cell.paragraphs[0]
            cp.paragraph_format.line_spacing = 1.15
            run_c = cp.add_run(text_val)
            run_c.font.name = 'Times New Roman'
            run_c.font.size = Pt(9.5)
            if idx == 0 or idx == 10:
                run_c.bold = True

    add_p("Dynamic World terbukti mengungguli produk global eksisting: mengungguli ESA CCI 300m (61,6%) dan ESA CGLS Proba-V 100m (66,3%) dengan margin keunggulan +7,5%, serta sebanding dengan produk regional 30m seperti LCMAP AS (75,0%) dan MapBiomas Brasil (67,4%).", space_before=4)

    add_heading("4.4. Faktor-Faktor yang Mempengaruhi Hasil Penelitian (Soal D.4)", 2)
    add_p("Akurasi klasifikasi dipengaruhi oleh: (1) Sisa awan cirrus tipis dan bayangan awan tropis; (2) Ambiguitas spektral antara padang rumput alami, semak kerdil, dan tanaman pangan muda; (3) Distorsi bayangan topografi pada lereng terjal; serta (4) Fenologi musiman saat gugur daun.")

    # BAB V
    add_heading("BAB V\nANALISIS KRITIS DAN KESIMPULAN", 1)
    add_heading("5.1. Kelebihan Penelitian (Soal E.1)", 2)
    add_p("&bull;&nbsp;Disrupsi Paradigma NRT: Beralih dari peta statis tahunan ke pemantauan Near Real-Time berkecepatan tinggi yang diperbarui setiap beberapa hari.")
    add_p("&bull;&nbsp;Probabilitas Sub-Piksel: Vektor 9 kelas membuka fleksibilitas filtering keyakinan dan analisis sub-piksel.")
    add_p("&bull;&nbsp;Efisiensi FCNN: Model ~100x lebih ramping dari U-Net berhasil mengeksekusi inferensi global tanpa degradasi akurasi.")
    add_p("&bull;&nbsp;Open Science: Seluruh bobot model TensorFlow dan katalog GEE dibuka gratis untuk publik.")

    add_heading("5.2. Kekurangan Penelitian (Soal E.2)", 2)
    add_p("&bull;&nbsp;Single-Image Inference: Tidak memanfaatkan deret waktu temporal citra sebelum/sesudahnya, kehilangan konteks fenologi.")
    add_p("&bull;&nbsp;Akurasi Rendah pada Vegetasi Alami: Presisi padang rumput (Grass) hanya 28,8% dan recall vegetasi rawa 42,1%.")
    add_p("&bull;&nbsp;Masking Heuristik: Terkadang memotong objek daratan sangat terang (atap seng, pasir) dan meloloskan kabut tipis.")

    add_heading("5.3. Keterbatasan Data yang Digunakan (Soal E.3)", 2)
    add_p("&bull;&nbsp;Ketergantungan Sensor Optik: Di wilayah tropis khatulistiwa berkabut tebal (seperti Indonesia), terjadi kesenjangan data (data gaps).")
    add_p("&bull;&nbsp;Kompromi Reflektansi Level-1C (TOA): Demi kecepatan NRT, data TOA belum terkoreksi atmosfer sempurna.")

    add_heading("5.4. Keterbatasan Metode yang Digunakan (Soal E.4)", 2)
    add_p("&bull;&nbsp;Receptive Field Konvolusi Terbatas: FCNN lokal belum memodelkan konteks lanskap makro jarak jauh seperti Vision Transformer (ViT).")
    add_p("&bull;&nbsp;Edge Blurring: Interpolasi bilinear pita 20m ke grid 10m mengaburkan batas-batas objek tajam.")

    add_heading("5.5. Saran dan Prospek Pengembangan Penelitian Masa Depan (Soal E.5)", 2)
    add_p("&bull;&nbsp;Fusi Multimodal Radar (Sentinel-1 SAR + Sentinel-2 Optik): Mengintegrasikan data radar SAR pita C (VV/VH) yang kebal awan, krusial untuk wilayah Indonesia.")
    add_p("&bull;&nbsp;Spatio-Temporal Deep Learning: Menerapkan ConvLSTM atau Spatio-Temporal Transformer berbasis time-series untuk mendongkrak akurasi kelas Crops dan Grass.")
    add_p("&bull;&nbsp;Fine-Tuning Bioma Indonesia: Penyesuaian transfer learning pada hutan hujan, perkebunan kelapa sawit, karet, mangrove pesisir, dan sawah bertingkat.")
    add_p("&bull;&nbsp;Cloud-Removal End-to-End: Jaringan generatif (GAN) untuk rekonstruksi piksel tertutup awan secara otomatis.")

    add_heading("5.6. Kesimpulan Ringkas Evaluasi Kritis", 2)
    add_p("Penelitian Dynamic World sukses mendisrupsi pemetaan tutupan lahan satelit melalui penerapan arsitektur FCNN ultra-ringan (~100x lebih kompak dari U-Net) pada platform Google Earth Engine. Menghasilkan produk LULC 10m kontinu Near Real-Time pertama di dunia dengan Overall Accuracy 73,8% yang menyamai tingkat konsistensi annotator manusia (77,8%). Studi ini menjadi model integrasi ideal antara kecerdasan artifisial, komputasi awan terdistribusi, dan sains penginderaan jauh bagi mahasiswa Informatika.")

    # DAFTAR PUSTAKA
    add_heading("DAFTAR PUSTAKA", 1)
    p_b1 = doc.add_paragraph()
    p_b1.paragraph_format.line_spacing = 1.15
    p_b1.paragraph_format.space_after = Pt(3)
    p_b1.add_run("[1] C. F. Brown, S. P. Brumby, B. Guzder-Williams, T. Birch, S. B. Hyde, J. C. Mazzariello, W. Czerwinski, V. J. Pasquarella, R. Haertel, S. Ilyushchenko, K. Schwehr, M. Weisse, F. Stolle, C. Hanson, O. Guinan, R. Moore, and A. M. Tait, \"Dynamic World, Near real-time global 10 m land use land cover mapping,\" Scientific Data, vol. 9, no. 1, art. no. 251, pp. 1–17, Jun. 2022. DOI: 10.1038/s41597-022-01307-4. [Berkas terlampir: s41597-022-01307-4.pdf]")

    p_b2 = doc.add_paragraph()
    p_b2.paragraph_format.line_spacing = 1.15
    p_b2.paragraph_format.space_after = Pt(3)
    p_b2.add_run("[2] N. Gorelick, M. Hancher, M. Dixon, S. Ilyushchenko, D. Thau, and R. Moore, \"Google Earth Engine: Planetary-scale geospatial analysis for everyone,\" Remote Sensing of Environment, vol. 202, pp. 18–27, Dec. 2017. DOI: 10.1016/j.rse.2017.06.031.")

    p_b3 = doc.add_paragraph()
    p_b3.paragraph_format.line_spacing = 1.15
    p_b3.paragraph_format.space_after = Pt(3)
    p_b3.add_run("[3] M. Drusch, U. Del Bello, S. Carlier, O. Colin, V. Fernandez, F. Gascon, B. Hoersch, C. Isola, P. Laberinti, P. Martimort, A. Meygret, F. Spoto, O. Sy, F. Marchese, and P. Bargellini, \"Sentinel-2: ESA's Optical High-Resolution Mission for GMES Operational Services,\" Remote Sensing of Environment, vol. 120, pp. 25–36, May 2012. DOI: 10.1016/j.rse.2011.11.026.")

    p_b4 = doc.add_paragraph()
    p_b4.paragraph_format.line_spacing = 1.15
    p_b4.paragraph_format.space_after = Pt(3)
    p_b4.add_run("[4] J. Long, E. Shelhamer, and T. Darrell, \"Fully Convolutional Networks for Semantic Segmentation,\" in Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR), Boston, MA, USA, Jun. 2015, pp. 3431–3440.")

    p_b5 = doc.add_paragraph()
    p_b5.paragraph_format.line_spacing = 1.15
    p_b5.paragraph_format.space_after = Pt(3)
    p_b5.add_run("[5] S. V. Stehman and R. L. Czaplewski, \"Design and analysis for thematic map accuracy assessment: Fundamental principles,\" Remote Sensing of Environment, vol. 64, no. 3, pp. 331–344, Jun. 1998.")

    p_b6 = doc.add_paragraph()
    p_b6.paragraph_format.line_spacing = 1.15
    p_b6.paragraph_format.space_after = Pt(3)
    p_b6.add_run("[6] T. Lillesand, R. W. Kiefer, and J. Chipman, Remote Sensing and Image Interpretation, 7th ed. Hoboken, NJ, USA: John Wiley & Sons, 2015.")

    doc.save(docx_filename)
    print(f"DOCX successfully generated: {docx_filename}")

if __name__ == '__main__':
    build_8pages_pdf()
    build_8pages_docx()
