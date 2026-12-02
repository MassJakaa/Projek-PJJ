# -*- coding: utf-8 -*-
"""
Generator Laporan Akhir Projek UAS Penginderaan Jarak Jauh (PDF & DOCX Resmi UPN)
Otomatis menyematkan grafik analisis GEE (UAS/assets/) dan peta layout QGIS
jika tersedia di UAS/maps/ (atau menampilkan slot kotak rapi jika belum diekspor).
"""

import os
import pymupdf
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
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
UAS_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..'))
ROOT_DIR = os.path.abspath(os.path.join(UAS_DIR, '..'))

LOGO_PATH = os.path.join(ROOT_DIR, 'UTS', 'assets', 'logo_upn.png')
ASSETS_DIR = os.path.join(UAS_DIR, 'assets')
MAPS_DIR = os.path.join(UAS_DIR, 'maps')
os.makedirs(MAPS_DIR, exist_ok=True)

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

QGIS_MAP_SLOTS = [
    ('peta_1_komposit_rgb.png', 'Gambar 4.6. Peta Komposit Citra RGB Sentinel-2 Tahun 2019 vs 2024 (Layout QGIS)'),
    ('peta_2_indeks_ndvi_ndbi.png', 'Gambar 4.7. Peta Indeks Spektral NDVI (2019 vs 2024) & NDBI (2024) (Layout QGIS)'),
    ('peta_3_lulc_rf_s2.png', 'Gambar 4.8. Peta Klasifikasi Tutupan Lahan Random Forest Sentinel-2 (2019, 2021, 2024) (Layout QGIS)'),
    ('peta_4_perbandingan_dw_rf.png', 'Gambar 4.9. Peta Perbandingan Dynamic World V1 vs Random Forest (2024) (Layout QGIS)'),
    ('peta_5_change_detection.png', 'Gambar 4.10. Peta Change Detection: Deforestasi & Urbanisasi Kawasan IKN 2019–2024 (Layout QGIS)'),
]


class ReportCanvas(canvas.Canvas):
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
        if self._pageNumber > 1:
            self.setFont('TNR', 8.5)
            self.setStrokeColor(colors.HexColor('#B0BEC5'))
            self.setLineWidth(0.5)
            self.setFillColor(colors.HexColor('#37474F'))
            self.drawString(3.0 * cm, 28.5 * cm,
                            'Laporan Akhir Projek (UAS) Penginderaan Jarak Jauh – Informatika UPN "Veteran" Yogyakarta')
            self.line(3.0 * cm, 28.3 * cm, 19.0 * cm, 28.3 * cm)
            self.line(3.0 * cm, 1.8 * cm, 19.0 * cm, 1.8 * cm)
            self.setFillColor(colors.HexColor('#546E7A'))
            self.drawString(3.0 * cm, 1.4 * cm, 'Kelompok IF-B: Jaka, Affan, Atallah, Fiernaz, Hisyam, Nabil')
            self.drawRightString(19.0 * cm, 1.4 * cm, f'Halaman {self._pageNumber} dari {page_count}')
        self.restoreState()


def make_table(data, col_widths, header_bg='#E2E8F0'):
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(header_bg)),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#94A3B8')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
    ]))
    return t


def build_pdf():
    out_pdf = os.path.join(UAS_DIR, 'Laporan_Akhir_Projek_PJJ_IKN.pdf')
    doc = SimpleDocTemplate(
        out_pdf,
        pagesize=A4,
        leftMargin=3.0 * cm,
        rightMargin=2.0 * cm,
        topMargin=1.8 * cm,
        bottomMargin=2.1 * cm,
    )
    styles = getSampleStyleSheet()
    cover_title = ParagraphStyle('CTitle', fontName='TNR-Bold', fontSize=13, leading=16.5, alignment=1, spaceAfter=4)
    cover_sub = ParagraphStyle('CSub', fontName='TNR-Bold', fontSize=10.5, leading=14, alignment=1, spaceAfter=10,
                               textColor=colors.HexColor('#1E3A8A'))
    cover_desc = ParagraphStyle('CDesc', fontName='TNR', fontSize=10, leading=13.5, alignment=1, spaceAfter=8)
    cover_inst = ParagraphStyle('CInst', fontName='TNR-Bold', fontSize=11, leading=14.5, alignment=1, spaceAfter=2)

    bab_title = ParagraphStyle('BabTitle', fontName='TNR-Bold', fontSize=12, leading=15, spaceBefore=6, spaceAfter=6,
                               alignment=1, keepWithNext=True)
    sub_title = ParagraphStyle('SubTitle', fontName='TNR-Bold', fontSize=11, leading=14, spaceBefore=8, spaceAfter=3,
                               keepWithNext=True)
    body = ParagraphStyle('Body', fontName='TNR', fontSize=10.8, leading=15.0, alignment=4, spaceAfter=4, firstLineIndent=14)
    body_ni = ParagraphStyle('BodyNI', parent=body, firstLineIndent=0)
    bullet = ParagraphStyle('Bullet', parent=body, firstLineIndent=0, leftIndent=14, spaceAfter=2.5)
    caption = ParagraphStyle('Cap', fontName='TNR-Italic', fontSize=8.8, leading=11.5, alignment=1, spaceBefore=2, spaceAfter=6,
                             textColor=colors.HexColor('#475569'))
    c_l = ParagraphStyle('CL', fontName='TNR', fontSize=8.4, leading=10.8, alignment=0)
    c_lb = ParagraphStyle('CLB', fontName='TNR-Bold', fontSize=8.4, leading=10.8, alignment=0)
    c_c = ParagraphStyle('CC', fontName='TNR', fontSize=8.4, leading=10.8, alignment=1)
    c_cb = ParagraphStyle('CCB', fontName='TNR-Bold', fontSize=8.4, leading=10.8, alignment=1)

    story = []

    # ================== COVER ==================
    story.append(Spacer(1, 8))
    story.append(Paragraph('<b>LAPORAN AKHIR PROJEK UJIAN AKHIR SEMESTER (UAS)</b>', cover_title))
    story.append(Paragraph('<b>MATA KULIAH PENGINDERAAN JARAK JAUH</b>', cover_title))
    story.append(Paragraph('<b>TEMA: REPLIKASI DAN PENGEMBANGAN ALUR KERJA ANALISIS SPASIAL BERBASIS CITRA SATELIT</b>', cover_sub))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        '<b>ANALISIS PERUBAHAN TUTUPAN LAHAN (LULC) DI KAWASAN IBU KOTA NUSANTARA (IKN) DAN SEPAKU, '
        'KABUPATEN PENAJAM PASER UTARA TAHUN 2019–2024 BERBASIS SENTINEL-2, LANDSAT 8/9, DYNAMIC WORLD V1, DAN RANDOM FOREST</b>',
        ParagraphStyle('CTop', fontName='TNR-Bold', fontSize=10.8, leading=14, alignment=1, spaceAfter=8)
    ))
    story.append(Paragraph(
        '<i>Acuan Metodologi Utama: Brown et al. (2022), "Dynamic World, Near real-time global 10 m land use land cover mapping", '
        'Scientific Data (Nature), Vol. 9, Art. 251 (DOI: 10.1038/s41597-022-01307-4)</i>',
        cover_desc
    ))
    if os.path.exists(LOGO_PATH):
        logo_img = Image(LOGO_PATH, width=3.8 * cm, height=3.8 * cm)
        logo_img.hAlign = 'CENTER'
        story.append(logo_img)
    story.append(Spacer(1, 10))
    story.append(Paragraph('<b>Disusun oleh Kelompok (Kelas Informatika B):</b>', cover_desc))

    m_rows = [[Paragraph('<b>No</b>', c_cb), Paragraph('<b>Nama Anggota</b>', c_lb), Paragraph('<b>NIM</b>', c_cb)]]
    for no, nm, nim in MEMBERS:
        m_rows.append([Paragraph(no, c_c), Paragraph(nm, c_l), Paragraph(nim, c_c)])
    mt = make_table(m_rows, [1.2 * cm, 7.6 * cm, 3.6 * cm])
    mt.hAlign = 'CENTER'
    story.append(mt)
    story.append(Spacer(1, 10))
    story.append(Paragraph('<b>Dosen Pengampu:</b><br/>Budi Santosa, S.Si., M.T.', cover_desc))
    story.append(Spacer(1, 12))
    story.append(Paragraph('<b>PROGRAM STUDI INFORMATIKA</b>', cover_inst))
    story.append(Paragraph('<b>FAKULTAS TEKNIK INDUSTRI</b>', cover_inst))
    story.append(Paragraph('<b>UNIVERSITAS PEMBANGUNAN NASIONAL "VETERAN" YOGYAKARTA</b>', cover_inst))
    story.append(Paragraph('<b>2026</b>', cover_inst))
    story.append(PageBreak())

    # ================== ABSTRAK ==================
    story.append(Paragraph('<b>ABSTRAK</b>', bab_title))
    story.append(Paragraph(
        'Pembangunan Ibu Kota Nusantara (IKN) di Kecamatan Sepaku, Kabupaten Penajam Paser Utara, Kalimantan Timur sejak tahun 2019 telah memicu transformasi tutupan lahan (<i>Land Use and Land Cover</i> / LULC) yang sangat cepat. Penelitian ini mereplikasi sekaligus mengembangkan alur kerja klasifikasi LULC dari jurnal <i>Dynamic World</i> (Brown et al., 2022) pada area kajian seluas <b>1.557,67 km²</b> (<b>155.767,18 ha</b>) yang mencakup Kawasan Inti Pusat Pemerintahan (KIPP) IKN, Kecamatan Sepaku, Bendungan Sepaku Semoi, dan pesisir utara Teluk Balikpapan untuk tiga epoch musim kemarau (<b>2019, 2021, dan 2024</b>). Citra multi-sensor <b>Sentinel-2 L2A</b> (10 m) dengan penyaringan awan <i>Cloud Score+</i> (cs >= 0,50) + SCL serta <b>Landsat 8/9 C2 L2</b> (30 m) dengan QA_PIXEL diolah di Google Earth Engine (GEE) dan diperkaya lima indeks spektral (<b>NDVI, NDWI McFeeters, NDBI, NBR, SAVI</b>). Produk global <i>Dynamic World V1</i> (direklasifikasi menjadi 7 kelas) dibandingkan secara langsung terhadap algoritma lokal <b>Random Forest</b> (60 pohon) pada 247 piksel validasi terstratifikasi. Hasil uji menunjukkan <b>RF Landsat 8/9</b> mencapai <i>Overall Accuracy</i> (OA) sebesar <b>71,26%</b> (κ = 0,650), diikuti <b>RF Sentinel-2</b> dengan OA = <b>66,40%</b> (κ = 0,594; OOB Accuracy latih = 89,22%), sedangkan <b>Dynamic World V1</b> meraih OA = <b>46,96%</b> (κ = 0,341). Analisis perubahan 2019–2024 pada RF Sentinel-2 menunjukkan peningkatan rata-rata <b>NDBI</b> (-0,277 ke -0,239), penyusutan <b>Hutan/Pohon</b> sebesar <b>-12.832,07 ha (-29,0%)</b>, lonjakan <b>Tanah Terbuka</b> sebesar <b>+21.738,52 ha (+141,1%)</b>, peningkatan <b>Lahan Terbangun</b> sebesar <b>+1.926,86 ha (+37,5%)</b>, serta deforestasi bruto <b>23.700,61 ha</b> dan urbanisasi bruto <b>5.490,20 ha</b>.',
        body
    ))
    story.append(Paragraph('<b>Kata kunci:</b> LULC, Change Detection, IKN, Dynamic World, Random Forest, Sentinel-2, Landsat 8/9, Google Earth Engine, QGIS.', body_ni))

    # ================== BAB I ==================
    story.append(Paragraph('<b>BAB I — PENDAHULUAN</b>', bab_title))
    story.append(Paragraph('<b>1.1. Latar Belakang</b>', sub_title))
    story.append(Paragraph(
        'Pemantauan tutupan lahan secara berkala dibutuhkan untuk memahami tekanan antropogenik terhadap ekosistem hutan, cadangan karbon, dan perencanaan tata ruang (Anderson et al., 1976; Brown et al., 2022). Di Indonesia, dinamika konversi lahan paling masif dalam lima tahun terakhir berlangsung di <b>Kecamatan Sepaku, Kabupaten Penajam Paser Utara, Kalimantan Timur</b> sejak ditetapkannya sebagai lokasi Ibu Kota Nusantara (IKN) pada 2019 dan disahkannya UU No. 3 Tahun 2022. Projek UAS ini mereplikasi kerangka pemetaan 10 m dari artikel <i>Dynamic World</i> (Brown et al., 2022) serta mengembangkannya melalui integrasi multi-sensor (Sentinel-2 + Landsat 8/9), penambahan lima indeks spektral, pemodelan lokal <i>Random Forest</i>, analisis <i>change detection</i> 2019–2024, dan penyusunan peta tematik menggunakan perangkat lunak <b>QGIS</b>.',
        body
    ))
    story.append(Paragraph('<b>1.2. Rumusan Masalah dan Tujuan Penelitian</b>', sub_title))
    story.append(Paragraph('• Menganalisis tren 5 indeks spektral dan perubahan luasan 7 kelas LULC kawasan IKN &amp; Sepaku pada tahun 2019, 2021, dan 2024.', bullet))
    story.append(Paragraph('• Membandingkan akurasi (OA, Kappa, Confusion Matrix) produk global <i>Dynamic World V1</i> terhadap <i>Random Forest</i> berbasis Sentinel-2 (10 m) dan Landsat 8/9 (30 m).', bullet))
    story.append(Paragraph('• Mengkuantifikasi laju deforestasi, urbanisasi, serta jalur konversi lahan dominan (2019–2024) dan menyusun peta tematik standar kartografi di QGIS.', bullet))

    # ================== BAB II ==================
    story.append(Paragraph('<b>BAB II — TINJAUAN PUSTAKA</b>', bab_title))
    story.append(Paragraph('<b>2.1. Jurnal Acuan: Dynamic World V1 (Brown et al., 2022)</b>', sub_title))
    story.append(Paragraph(
        'Brown et al. (2022) dalam <i>Scientific Data</i> (Vol. 9, Art. 251, DOI: 10.1038/s41597-022-01307-4) memperkenalkan produk LULC global 10 m pertama secara <i>Near Real-Time</i> (NRT) menggunakan model <i>Fully Convolutional Neural Network</i> (FCNN) pada citra Sentinel-2 L1C. Pada bagian <i>Uncertainties</i>, penulis menyoroti dua isu utama: awan residual yang kerap salah terklasifikasi sebagai <i>Snow &amp; Ice</i> (kelas 8) serta tingginya kerancuan pada kelas semak dan pertanian. Kedua temuan tersebut menjadi landasan langsung modifikasi yang diterapkan pada studi kasus IKN ini.',
        body
    ))
    story.append(Paragraph('<b>2.2. Sensor Multi-Spektral, Indeks Spektral, dan Random Forest</b>', sub_title))
    idx_rows = [
        [Paragraph('<b>Indeks</b>', c_lb), Paragraph('<b>Rumus (Band Sentinel-2)</b>', c_lb), Paragraph('<b>Fungsi Biofisik</b>', c_lb)],
        [Paragraph('<b>NDVI</b>', c_lb), Paragraph('(B8 − B4) / (B8 + B4)', c_l), Paragraph('Kerapatan dan kehijauan kanopi vegetasi', c_l)],
        [Paragraph('<b>NDWI</b>', c_lb), Paragraph('(B3 − B8) / (B3 + B8)', c_l), Paragraph('Deteksi badan air terbuka (McFeeters, 1996)', c_l)],
        [Paragraph('<b>NDBI</b>', c_lb), Paragraph('(B11 − B8) / (B11 + B8)', c_l), Paragraph('Kerapatan lahan terbangun &amp; permukaan terbuka kering', c_l)],
        [Paragraph('<b>NBR</b>', c_lb), Paragraph('(B8 − B12) / (B8 + B12)', c_l), Paragraph('Kelembapan vegetasi vs lahan terbuka/terbakar', c_l)],
        [Paragraph('<b>SAVI</b>', c_lb), Paragraph('1,5 × (B8 − B4) / (B8 + B4 + 0,5)', c_l), Paragraph('Koreksi pantulan latar tanah pada vegetasi jarang', c_l)],
    ]
    story.append(make_table(idx_rows, [2.0 * cm, 5.2 * cm, 8.8 * cm]))

    # ================== BAB III ==================
    story.append(Paragraph('<b>BAB III — METODOLOGI PENELITIAN</b>', bab_title))
    story.append(Paragraph('<b>3.1. Wilayah Kajian dan Dokumentasi Parameter Citra (Tahap 2)</b>', sub_title))
    story.append(Paragraph(
        'Area kajian (AOI) mencakup koordinat <b>116,55° BT – 116,90° BT</b> dan <b>0,82° LS – 1,18° LS</b> seluas <b>1.557,67 km² (155.767,18 ha)</b>, berpusat di sekitar Titik Nol IKN, Kecamatan Sepaku, Bendungan Sepaku Semoi, Sungai Mentawir, dan pesisir utara Teluk Balikpapan. Seluruh komposit dibangun pada musim kemarau (<b>1 April – 31 Oktober</b>) untuk tahun 2019, 2021, dan 2024.',
        body
    ))

    aoi_path = os.path.join(ASSETS_DIR, 'fig_aoi_diagram.png')
    if os.path.exists(aoi_path):
        im = Image(aoi_path, width=10.5 * cm, height=7.8 * cm)
        im.hAlign = 'CENTER'
        story.append(im)
        story.append(Paragraph('Gambar 3.1. Peta Skematis Area of Interest (AOI) Kawasan IKN &amp; Sepaku.', caption))

    param_rows = [
        [Paragraph('<b>Parameter</b>', c_lb), Paragraph('<b>Sentinel-2 L2A</b>', c_cb), Paragraph('<b>Landsat 8/9 C2 L2</b>', c_cb), Paragraph('<b>Dynamic World V1</b>', c_cb)],
        [Paragraph('<b>Resolusi Spasial</b>', c_lb), Paragraph('10 m &amp; 20 m (B2–B12)', c_c), Paragraph('30 m (SR_B2–SR_B7)', c_c), Paragraph('10 m (NRT)', c_c)],
        [Paragraph('<b>Cloud Masking</b>', c_lb), Paragraph('Cloud &lt;35%, CS+ (&gt;=0,50) &amp; SCL', c_c), Paragraph('Cloud &lt;60%, QA_PIXEL bit 1–4', c_c), Paragraph('Mask label != 8 (Snow/Ice)', c_c)],
        [Paragraph('<b>Scene (2019|21|24)</b>', c_lb), Paragraph('56 | 32 | 16 scene', c_c), Paragraph('23 | 9 | 33 scene', c_c), Paragraph('73 | 36 | 30 scene', c_c)],
        [Paragraph('<b>Fitur / Kelas</b>', c_lb), Paragraph('15 fitur (10 band + 5 indeks)', c_c), Paragraph('11 fitur (6 band + 5 indeks)', c_c), Paragraph('9 kelas -&gt; 7 kelas lokal', c_c)],
    ]
    story.append(make_table(param_rows, [3.2 * cm, 4.4 * cm, 4.2 * cm, 4.2 * cm]))
    story.append(Spacer(1, 5))

    story.append(Paragraph('<b>3.2. Alur Kerja, Sampel Referensi, dan Pelatihan Random Forest</b>', sub_title))
    flow_path = os.path.join(ASSETS_DIR, 'fig_flowchart_uas.png')
    if os.path.exists(flow_path):
        im_f = Image(flow_path, width=15.0 * cm, height=9.0 * cm)
        im_f.hAlign = 'CENTER'
        story.append(im_f)
        story.append(Paragraph('Gambar 3.2. Alur Kerja Komparatif Replikasi Dynamic World &amp; Random Forest Multi-Sensor.', caption))

    story.append(Paragraph(
        'Sampel referensi dibangun melalui 7 layer <i>Geometry Imports</i> pada komposit S2 2024 dan dipecah 70% latih / 30% validasi di tingkat fitur (stratified per kelas, maks. 80 latih + 50 validasi/kelas) sehingga menghasilkan <b>399 piksel latih</b> dan <b>247 piksel validasi</b> (Tabel 3.1). Algoritma <i>Random Forest</i> dilatih dengan 60 pohon (<i>minLeafPopulation</i> = 2, <i>seed</i> = 42).',
        body
    ))

    samp_rows = [
        [Paragraph('<b>ID</b>', c_cb), Paragraph('<b>Kelas LULC (7 Kelas)</b>', c_lb), Paragraph('<b>Input Fitur</b>', c_cb),
         Paragraph('<b>Dalam AOI</b>', c_cb), Paragraph('<b>Piksel Latih</b>', c_cb), Paragraph('<b>Piksel Validasi</b>', c_cb)],
        [Paragraph('0', c_c), Paragraph('Badan Air', c_l), Paragraph('11', c_c), Paragraph('11', c_c), Paragraph('8', c_c), Paragraph('3', c_c)],
        [Paragraph('1', c_c), Paragraph('Hutan / Pohon', c_l), Paragraph('13', c_c), Paragraph('13', c_c), Paragraph('80', c_c), Paragraph('50', c_c)],
        [Paragraph('2', c_c), Paragraph('Semak Belukar', c_l), Paragraph('7', c_c), Paragraph('7', c_c), Paragraph('80', c_c), Paragraph('50', c_c)],
        [Paragraph('3', c_c), Paragraph('Vegetasi Basah / Mangrove', c_l), Paragraph('16', c_c), Paragraph('16', c_c), Paragraph('11', c_c), Paragraph('34', c_c)],
        [Paragraph('4', c_c), Paragraph('Lahan Pertanian', c_l), Paragraph('5', c_c), Paragraph('5', c_c), Paragraph('80', c_c), Paragraph('30', c_c)],
        [Paragraph('5', c_c), Paragraph('Lahan Terbangun', c_l), Paragraph('9', c_c), Paragraph('9', c_c), Paragraph('80', c_c), Paragraph('50', c_c)],
        [Paragraph('6', c_c), Paragraph('Tanah Terbuka', c_l), Paragraph('5', c_c), Paragraph('3', c_c), Paragraph('60', c_c), Paragraph('30', c_c)],
        [Paragraph('<b>-</b>', c_cb), Paragraph('<b>TOTAL</b>', c_lb), Paragraph('<b>66</b>', c_cb), Paragraph('<b>64</b>', c_cb), Paragraph('<b>399</b>', c_cb), Paragraph('<b>247</b>', c_cb)],
    ]
    story.append(make_table(samp_rows, [1.0 * cm, 5.2 * cm, 2.3 * cm, 2.3 * cm, 2.5 * cm, 2.7 * cm]))

    # ================== BAB IV ==================
    story.append(PageBreak())
    story.append(Paragraph('<b>BAB IV — HASIL DAN PEMBAHASAN</b>', bab_title))

    story.append(Paragraph('<b>4.1. Tren Rata-rata Indeks Spektral (2019–2024)</b>', sub_title))
    t41_rows = [
        [Paragraph('<b>Epoch</b>', c_cb), Paragraph('<b>NDVI</b>', c_cb), Paragraph('<b>SAVI</b>', c_cb),
         Paragraph('<b>NBR</b>', c_cb), Paragraph('<b>NDBI</b>', c_cb), Paragraph('<b>NDWI</b>', c_cb)],
        [Paragraph('2019 (Pra-IKN)', c_c), Paragraph('0,7317', c_c), Paragraph('0,4926', c_c), Paragraph('0,5722', c_c), Paragraph('-0,2766', c_c), Paragraph('-0,6247', c_c)],
        [Paragraph('2021 (Persiapan)', c_c), Paragraph('0,7556', c_c), Paragraph('0,5071', c_c), Paragraph('0,5996', c_c), Paragraph('-0,2967', c_c), Paragraph('-0,6467', c_c)],
        [Paragraph('<b>2024 (Konstruksi)</b>', c_cb), Paragraph('<b>0,7278</b>', c_cb), Paragraph('<b>0,4973</b>', c_cb), Paragraph('<b>0,5366</b>', c_cb), Paragraph('<b>-0,2392</b>', c_cb), Paragraph('<b>-0,6312</b>', c_cb)],
    ]
    story.append(make_table(t41_rows, [3.6 * cm, 2.4 * cm, 2.4 * cm, 2.4 * cm, 2.6 * cm, 2.6 * cm]))
    idx_fig = os.path.join(ASSETS_DIR, 'fig_indeks_spektral.png')
    if os.path.exists(idx_fig):
        story.append(Spacer(1, 4))
        im_idx = Image(idx_fig, width=13.5 * cm, height=7.2 * cm)
        im_idx.hAlign = 'CENTER'
        story.append(im_idx)
        story.append(Paragraph('Gambar 4.1. Tren Rata-rata Lima Indeks Spektral Kawasan IKN &amp; Sepaku (2019–2024).', caption))
    story.append(Paragraph(
        'Pada 2021–2024, rata-rata <b>NDVI</b> menurun dari 0,7556 ke 0,7278 dan <b>NBR</b> turun dari 0,5996 ke 0,5366, sementara <b>NDBI</b> meningkat dari -0,2967 menjadi -0,2392 seiring masifnya pembukaan lahan dan pembangunan infrastruktur IKN.',
        body
    ))

    story.append(Paragraph('<b>4.2. Feature Importance &amp; Perbandingan Akurasi Antar Metode</b>', sub_title))
    fi_fig = os.path.join(ASSETS_DIR, 'fig_feature_importance.png')
    if os.path.exists(fi_fig):
        im_fi = Image(fi_fig, width=11.0 * cm, height=6.95 * cm)
        im_fi.hAlign = 'CENTER'
        story.append(im_fi)
        story.append(Paragraph('Gambar 4.2. Skor Feature Importance Random Forest Sentinel-2 (OOB Error = 10,78%; OOB Accuracy = 89,22%).', caption))

    acc_rows = [
        [Paragraph('<b>Metode Klasifikasi</b>', c_lb), Paragraph('<b>Resolusi</b>', c_cb),
         Paragraph('<b>Overall Accuracy</b>', c_cb), Paragraph('<b>Kappa (κ)</b>', c_cb), Paragraph('<b>Keterangan Utama</b>', c_lb)],
        [Paragraph('<b>RF Landsat 8/9</b>', c_lb), Paragraph('30 m', c_c), Paragraph('<b>71,26%</b>', c_cb), Paragraph('<b>0,6504</b>', c_cb), Paragraph('Tertinggi pada validasi; PA Semak 96%, Pertanian 96,7%', c_l)],
        [Paragraph('<b>RF Sentinel-2</b>', c_lb), Paragraph('10 m', c_c), Paragraph('<b>66,40%</b>', c_cb), Paragraph('<b>0,5938</b>', c_cb), Paragraph('OOB Accuracy latih 89,22%; PA Terbangun 92%', c_l)],
        [Paragraph('<b>Dynamic World V1</b>', c_lb), Paragraph('10 m', c_c), Paragraph('<b>46,96%</b>', c_cb), Paragraph('<b>0,3410</b>', c_cb), Paragraph('Overestimasi kelas Hutan pada Semak &amp; Pertanian', c_l)],
    ]
    story.append(make_table(acc_rows, [3.4 * cm, 1.8 * cm, 2.7 * cm, 2.3 * cm, 5.8 * cm]))
    story.append(Spacer(1, 5))

    cm_rows = [
        [Paragraph('<b>Ref \\ Pred</b>', c_cb), Paragraph('<b>Air</b>', c_cb), Paragraph('<b>Hutan</b>', c_cb),
         Paragraph('<b>Semak</b>', c_cb), Paragraph('<b>Basah</b>', c_cb), Paragraph('<b>Tani</b>', c_cb),
         Paragraph('<b>Bangun</b>', c_cb), Paragraph('<b>Terbuka</b>', c_cb), Paragraph('<b>PA / UA (%)</b>', c_cb)],
        [Paragraph('<b>0. Air</b>', c_lb), Paragraph('<b>3</b>', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('100 / 100', c_c)],
        [Paragraph('<b>1. Hutan</b>', c_lb), Paragraph('0', c_c), Paragraph('<b>29</b>', c_c), Paragraph('3', c_c), Paragraph('0', c_c), Paragraph('15', c_c), Paragraph('0', c_c), Paragraph('3', c_c), Paragraph('58,0 / 69,0', c_c)],
        [Paragraph('<b>2. Semak</b>', c_lb), Paragraph('0', c_c), Paragraph('7', c_c), Paragraph('<b>27</b>', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('3', c_c), Paragraph('13', c_c), Paragraph('54,0 / 71,1', c_c)],
        [Paragraph('<b>3. Veg. Basah</b>', c_lb), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('<b>34</b>', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('100 / 100', c_c)],
        [Paragraph('<b>4. Pertanian</b>', c_lb), Paragraph('0', c_c), Paragraph('1', c_c), Paragraph('4', c_c), Paragraph('0', c_c), Paragraph('<b>25</b>', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('83,3 / 62,5', c_c)],
        [Paragraph('<b>5. Terbangun</b>', c_lb), Paragraph('0', c_c), Paragraph('1', c_c), Paragraph('3', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('<b>46</b>', c_c), Paragraph('0', c_c), Paragraph('92,0 / 62,2', c_c)],
        [Paragraph('<b>6. Terbuka</b>', c_lb), Paragraph('0', c_c), Paragraph('4', c_c), Paragraph('1', c_c), Paragraph('0', c_c), Paragraph('0', c_c), Paragraph('25', c_c), Paragraph('<b>0</b>', c_c), Paragraph('0,0 / 0,0', c_c)],
    ]
    story.append(make_table(cm_rows, [2.4 * cm, 1.4 * cm, 1.5 * cm, 1.5 * cm, 1.5 * cm, 1.4 * cm, 1.7 * cm, 1.7 * cm, 2.9 * cm]))
    story.append(Paragraph('Tabel 4.3. Confusion Matrix Random Forest Sentinel-2 (2024) pada 247 Titik Validasi.', caption))

    acc_fig = os.path.join(ASSETS_DIR, 'fig_perbandingan_akurasi.png')
    if os.path.exists(acc_fig):
        im_acc = Image(acc_fig, width=15.5 * cm, height=6.2 * cm)
        im_acc.hAlign = 'CENTER'
        story.append(im_acc)
        story.append(Paragraph('Gambar 4.3. Perbandingan OA/Kappa Ketiga Model dan Heatmap Confusion Matrix RF Sentinel-2.', caption))

    story.append(Paragraph(
        'Model lokal <i>Random Forest</i> mengungguli <i>Dynamic World V1</i> (46,96%) karena produk global DW mengklasifikasikan 50/50 titik semak belukar dan 30/30 titik pertanian sebagai pohon (UA Hutan DW = 30,49%). Pada RF S2, kesalahan terbesar terjadi pada kelas Tanah Terbuka yang hanya terwakili 1 poligon validasi di dalam AOI dan memiliki pantulan tinggi mirip beton Lahan Terbangun (25/30 piksel).',
        body
    ))

    story.append(Paragraph('<b>4.3. Dinamika Luas Tutupan Lahan &amp; Change Detection (2019–2024)</b>', sub_title))
    area_rows = [
        [Paragraph('<b>Kelas LULC</b>', c_lb), Paragraph('<b>RF S2 2019</b>', c_cb), Paragraph('<b>RF S2 2021</b>', c_cb),
         Paragraph('<b>RF S2 2024</b>', c_cb), Paragraph('<b>Δ (19→24)</b>', c_cb), Paragraph('<b>DW 2024</b>', c_cb), Paragraph('<b>L8/9 2024</b>', c_cb)],
        [Paragraph('0. Badan Air', c_l), Paragraph('5.568,32', c_c), Paragraph('5.489,32', c_c), Paragraph('6.086,06', c_c), Paragraph('+517,74', c_c), Paragraph('6.770,48', c_c), Paragraph('5.765,14', c_c)],
        [Paragraph('1. Hutan/Pohon', c_l), Paragraph('44.221,43', c_c), Paragraph('50.292,77', c_c), Paragraph('31.389,36', c_c), Paragraph('-12.832,07', c_c), Paragraph('115.484,94', c_c), Paragraph('36.493,33', c_c)],
        [Paragraph('2. Semak Belukar', c_l), Paragraph('36.228,87', c_c), Paragraph('24.488,70', c_c), Paragraph('29.285,64', c_c), Paragraph('-6.943,23', c_c), Paragraph('4.340,78', c_c), Paragraph('31.260,11', c_c)],
        [Paragraph('3. Vegetasi Basah', c_l), Paragraph('1.618,18', c_c), Paragraph('1.295,13', c_c), Paragraph('1.636,10', c_c), Paragraph('+17,92', c_c), Paragraph('301,61', c_c), Paragraph('1.768,12', c_c)],
        [Paragraph('4. Pertanian', c_l), Paragraph('46.705,39', c_c), Paragraph('47.460,16', c_c), Paragraph('42.086,55', c_c), Paragraph('-4.618,84', c_c), Paragraph('213,00', c_c), Paragraph('41.993,14', c_c)],
        [Paragraph('<b>5. Terbangun</b>', c_lb), Paragraph('5.132,84', c_c), Paragraph('2.726,53', c_c), Paragraph('<b>7.059,70</b>', c_cb), Paragraph('<b>+1.926,86</b>', c_cb), Paragraph('3.563,16', c_c), Paragraph('6.831,35', c_c)],
        [Paragraph('<b>6. Tnh. Terbuka</b>', c_lb), Paragraph('15.404,42', c_c), Paragraph('22.550,23', c_c), Paragraph('<b>37.142,94</b>', c_cb), Paragraph('<b>+21.738,52</b>', c_cb), Paragraph('2.837,93', c_c), Paragraph('30.346,40', c_c)],
    ]
    story.append(make_table(area_rows, [3.0 * cm, 2.1 * cm, 2.1 * cm, 2.1 * cm, 2.3 * cm, 2.2 * cm, 2.2 * cm]))
    story.append(Paragraph('Tabel 4.4. Perbandingan Luas Tutupan Lahan (Hektar) 2019–2024.', caption))

    lulc_fig = os.path.join(ASSETS_DIR, 'fig_luas_lulc_2019_2024.png')
    if os.path.exists(lulc_fig):
        im_lu = Image(lulc_fig, width=15.6 * cm, height=6.2 * cm)
        im_lu.hAlign = 'CENTER'
        story.append(im_lu)
        story.append(Paragraph('Gambar 4.4. Dinamika Luas LULC RF Sentinel-2 (2019–2024) &amp; Perbandingan Tahun 2024 Antar Metode.', caption))

    tr_rows = [
        [Paragraph('<b>Dari (2019) \\ Ke (2024)</b>', c_lb), Paragraph('<b>Air</b>', c_cb), Paragraph('<b>Hutan</b>', c_cb),
         Paragraph('<b>Semak</b>', c_cb), Paragraph('<b>Basah</b>', c_cb), Paragraph('<b>Tani</b>', c_cb),
         Paragraph('<b>Bangun</b>', c_cb), Paragraph('<b>Terbuka</b>', c_cb)],
        [Paragraph('0. Air', c_l), Paragraph('<b>5.427,87</b>', c_c), Paragraph('29,40', c_c), Paragraph('4,84', c_c), Paragraph('71,51', c_c), Paragraph('0,04', c_c), Paragraph('23,58', c_c), Paragraph('0,68', c_c)],
        [Paragraph('1. Hutan', c_l), Paragraph('56,31', c_c), Paragraph('<b>20.444,28</b>', c_c), Paragraph('6.542,53', c_c), Paragraph('489,51', c_c), Paragraph('9.166,24', c_c), Paragraph('2.050,14', c_c), Paragraph('5.395,88', c_c)],
        [Paragraph('2. Semak', c_l), Paragraph('41,33', c_c), Paragraph('3.370,15', c_c), Paragraph('<b>12.582,22</b>', c_c), Paragraph('47,01', c_c), Paragraph('7.140,66', c_c), Paragraph('2.043,81', c_c), Paragraph('10.904,27', c_c)],
        [Paragraph('3. Basah', c_l), Paragraph('287,24', c_c), Paragraph('229,88', c_c), Paragraph('57,18', c_c), Paragraph('<b>987,54</b>', c_c), Paragraph('4,15', c_c), Paragraph('28,64', c_c), Paragraph('5,72', c_c)],
        [Paragraph('4. Pertanian', c_l), Paragraph('60,70', c_c), Paragraph('5.863,63', c_c), Paragraph('4.862,19', c_c), Paragraph('24,99', c_c), Paragraph('<b>22.086,90</b>', c_c), Paragraph('906,48', c_c), Paragraph('12.783,19', c_c)],
        [Paragraph('5. Terbangun', c_l), Paragraph('15,22', c_c), Paragraph('791,97', c_c), Paragraph('1.295,52', c_c), Paragraph('6,45', c_c), Paragraph('944,12', c_c), Paragraph('<b>1.565,46</b>', c_c), Paragraph('507,89', c_c)],
        [Paragraph('6. Terbuka', c_l), Paragraph('36,51', c_c), Paragraph('656,39', c_c), Paragraph('3.931,47', c_c), Paragraph('8,62', c_c), Paragraph('2.738,32', c_c), Paragraph('437,55', c_c), Paragraph('<b>7.539,08</b>', c_c)],
    ]
    story.append(make_table(tr_rows, [2.7 * cm, 1.8 * cm, 1.9 * cm, 1.9 * cm, 1.7 * cm, 1.9 * cm, 1.9 * cm, 2.2 * cm]))
    story.append(Paragraph('Tabel 4.5. Matriks Transisi Tutupan Lahan RF Sentinel-2 2019 → 2024 (Hektar).', caption))

    cd_fig = os.path.join(ASSETS_DIR, 'fig_transisi_perubahan.png')
    if os.path.exists(cd_fig):
        im_cd = Image(cd_fig, width=14.6 * cm, height=5.55 * cm)
        im_cd.hAlign = 'CENTER'
        story.append(im_cd)
        story.append(Paragraph('Gambar 4.5. Ringkasan Perubahan Kritis (Deforestasi = 23.700,61 ha; Urbanisasi = 5.490,20 ha) dan Jalur Konversi Lahan Terbesar.', caption))

    # ================== PETA TEMATIK QGIS ==================
    story.append(Paragraph('<b>4.4. Peta Tematik Layout QGIS</b>', sub_title))
    story.append(Paragraph(
        'Peta tematik disusun menggunakan perangkat lunak <b>QGIS</b> (Print Layout 300 DPI) dari raster GeoTIFF hasil ekspor GEE sesuai panduan pada <i>PANDUAN_LAYOUT_QGIS.md</i>.',
        body
    ))
    for fname, cap in QGIS_MAP_SLOTS:
        fpath = os.path.join(MAPS_DIR, fname)
        if os.path.exists(fpath):
            m_im = Image(fpath, width=14.8 * cm, height=9.5 * cm)
            m_im.hAlign = 'CENTER'
            story.append(KeepTogether([m_im, Paragraph(cap, caption)]))
        else:
            box_tbl = Table(
                [[Paragraph(f'<b>[SLOT PETA LAYOUT QGIS: {fname}]</b><br/>'
                            f'<font size="8.2" color="#64748B">Simpan ekspor Print Layout QGIS (PNG 300 DPI) ke UAS/maps/{fname}, '
                            f'lalu jalankan ulang generate_laporan_docs.py untuk menyematkan gambar otomatis.</font>', c_c)]],
                colWidths=[15.4 * cm], rowHeights=[1.6 * cm]
            )
            box_tbl.setStyle(TableStyle([
                ('BOX', (0, 0), (-1, -1), 0.9, colors.HexColor('#94A3B8')),
                ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F8FAFC')),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ]))
            story.append(KeepTogether([box_tbl, Paragraph(cap, caption)]))

    # ================== BAB V ==================
    story.append(Paragraph('<b>BAB V — KESIMPULAN DAN SARAN</b>', bab_title))
    story.append(Paragraph(
        '1. Replikasi dan pengembangan metodologi <i>Dynamic World</i> di Google Earth Engine untuk kawasan <b>IKN &amp; Sepaku (1.557,67 km²)</b> periode <b>2019–2024</b> berhasil dijalankan secara <i>reproducible</i> menggunakan Sentinel-2 L2A (<i>Cloud Score+</i> + SCL), Landsat 8/9 C2 L2, dan 5 indeks spektral.',
        bullet
    ))
    story.append(Paragraph(
        '2. Transformasi lanskap 2019–2024 ditunjukkan oleh penyusutan <b>Hutan/Pohon (-12.832,07 ha / -29,0%)</b>, lonjakan <b>Tanah Terbuka (+21.738,52 ha / +141,1%)</b>, pertambahan <b>Lahan Terbangun (+1.926,86 ha / +37,5%)</b>, deforestasi bruto <b>23.700,61 ha</b>, urbanisasi bruto <b>5.490,20 ha</b>, serta kenaikan rata-rata NDBI (-0,277 ke -0,239).',
        bullet
    ))
    story.append(Paragraph(
        '3. Model lokal <b>RF Landsat 8/9 (OA 71,26%; κ = 0,650)</b> dan <b>RF Sentinel-2 (OA 66,40%; κ = 0,594; OOB 89,22%)</b> mengungguli <b>Dynamic World V1 (OA 46,96%; κ = 0,341)</b> karena DW menggeneralisasi semak belukar dan lahan pertanian ke kelas pohon serta mengalami kekosongan data awan hingga 55,9% AOI pada 2021.',
        bullet
    ))
    story.append(Paragraph(
        '4. <b>Saran:</b> Menambah poligon sampel terverifikasi di dalam AOI khususnya untuk kelas Tanah Terbuka, Pertanian, dan Badan Air, serta memadukan citra radar Sentinel-1 SAR dan fitur tekstur untuk memisahkan kupasan tanah konstruksi dari bangunan terbangun.',
        bullet
    ))

    # ================== DAFTAR PUSTAKA ==================
    story.append(Paragraph('<b>DAFTAR PUSTAKA</b>', bab_title))
    refs = [
        '[1] Anderson, J. R., Hardy, E. E., Roach, J. T., & Witmer, R. E. (1976). A Land Use and Land Cover Classification System for Use with Remote Sensor Data. USGS Prof. Paper 964.',
        '[2] Belgiu, M., & Drăguț, L. (2016). Random forest in remote sensing: A review of applications and future directions. ISPRS J. Photogramm. Remote Sens., 114, 24–31.',
        '[3] Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5–32.',
        '[4] Brown, C. F., Brumby, S. P., Guzder-Williams, B., Birch, T., et al. (2022). Dynamic World, Near real-time global 10 m land use land cover mapping. Scientific Data, 9(1), 251. DOI: 10.1038/s41597-022-01307-4.',
        '[5] Gorelick, N., Hancher, M., Dixon, M., Ilyushchenko, S., Thau, D., & Moore, R. (2017). Google Earth Engine: Planetary-scale geospatial analysis for everyone. Remote Sens. Environ., 202, 18–27.',
        '[6] Landis, J. R., & Koch, G. G. (1977). The measurement of observer agreement for categorical data. Biometrics, 33(1), 159–174.',
        '[7] McFeeters, S. K. (1996). The use of the Normalized Difference Water Index (NDWI) in the delineation of open water features. Int. J. Remote Sens., 17(7), 1425–1432.',
        '[8] Olofsson, P., Foody, G. M., Herold, M., Stehman, S. V., Woodcock, C. E., & Wulder, M. A. (2014). Good practices for estimating area and assessing accuracy of land change. Remote Sens. Environ., 148, 42–57.',
        '[9] Pasquarella, V. J., Brown, C. F., Czerwinski, W., & Rucklidge, W. J. (2023). Cloud Score+: Comprehensive quality assessment of optical satellite imagery in GEE. IEEE/CVF CVPR Workshops.',
        '[10] Undang-Undang Nomor 3 Tahun 2022 tentang Ibu Kota Negara. Lembaran Negara Republik Indonesia.',
    ]
    for r in refs:
        story.append(Paragraph(r, ParagraphStyle('Ref', parent=body_ni, fontSize=9.2, leading=12.5, leftIndent=14, firstLineIndent=-14, spaceAfter=2)))

    doc.build(story, canvasmaker=ReportCanvas)
    pdf_doc = pymupdf.open(out_pdf)
    print(f'Laporan PDF created: {out_pdf} ({pdf_doc.page_count} pages)')


def add_docx_table(doc, headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    for idx, h in enumerate(headers):
        cell = t.rows[0].cells[idx]
        cell.text = h
        for r in cell.paragraphs[0].runs:
            r.bold = True
            r.font.size = Pt(9.5)
    for row_vals in rows:
        cells = t.add_row().cells
        for idx, val in enumerate(row_vals):
            cells[idx].text = str(val)
            for r in cells[idx].paragraphs[0].runs:
                r.font.size = Pt(9.0)
    doc.add_paragraph()


def build_docx():
    out_docx = os.path.join(UAS_DIR, 'Laporan_Akhir_Projek_PJJ_IKN.docx')
    doc = Document()
    for section in doc.sections:
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(2.0)

    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(11)

    # Cover
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('LAPORAN AKHIR PROJEK UJIAN AKHIR SEMESTER (UAS)\nMATA KULIAH PENGINDERAAN JARAK JAUH\n')
    r.bold = True
    r.font.size = Pt(13)
    r2 = p.add_run(
        'ANALISIS PERUBAHAN TUTUPAN LAHAN (LULC) KAWASAN IKN & SEPAKU, '
        'KABUPATEN PENAJAM PASER UTARA TAHUN 2019–2024\n'
    )
    r2.bold = True
    r2.font.size = Pt(11.5)
    r2.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    if os.path.exists(LOGO_PATH):
        p.add_run('\n').add_picture(LOGO_PATH, width=Inches(1.4))
    p.add_run('\nDisusun oleh Kelompok Kelas Informatika B (Dosen: Budi Santosa, S.Si., M.T.):\n').bold = True

    add_docx_table(doc, ['No', 'Nama Anggota', 'NIM'], MEMBERS)

    p_inst = doc.add_paragraph('PROGRAM STUDI INFORMATIKA — FAKULTAS TEKNIK INDUSTRI\nUPN "VETERAN" YOGYAKARTA — 2026')
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.runs[0].bold = True
    doc.add_page_break()

    doc.add_heading('ABSTRAK', level=1)
    doc.add_paragraph(
        'Penelitian ini mereplikasi sekaligus mengembangkan alur kerja pemetaan LULC dari jurnal Dynamic World (Brown et al., 2022) pada kawasan IKN & Sepaku (1.557,67 km² / 155.767,18 ha) untuk periode 2019, 2021, dan 2024 menggunakan Sentinel-2 L2A (Cloud Score+ >= 0,50 & SCL), Landsat 8/9 C2 L2 (QA_PIXEL), dan 5 indeks spektral (NDVI, NDWI McFeeters, NDBI, NBR, SAVI) di Google Earth Engine. Pada 247 piksel validasi terstratifikasi, Random Forest Landsat 8/9 meraih OA 71,26% (κ = 0,650), Random Forest Sentinel-2 meraih OA 66,40% (κ = 0,594; OOB Accuracy = 89,22%), dan Dynamic World V1 meraih OA 46,96% (κ = 0,341). Analisis perubahan 2019–2024 mencatat penyusutan Hutan/Pohon -12.832,07 ha (-29,0%), lonjakan Tanah Terbuka +21.738,52 ha (+141,1%), peningkatan Lahan Terbangun +1.926,86 ha (+37,5%), deforestasi bruto 23.700,61 ha, dan urbanisasi bruto 5.490,20 ha.'
    )

    doc.add_heading('BAB I. PENDAHULUAN', level=1)
    doc.add_paragraph(
        'Kawasan Sepaku, Kabupaten Penajam Paser Utara mengalami transformasi tutupan lahan intensif sejak penetapan Ibu Kota Nusantara (IKN) pada 2019 dan UU No. 3 Tahun 2022. Proyek ini menguji pemetaan multi-temporal (2019, 2021, 2024) berbasis Dynamic World V1 dan Random Forest multi-sensor serta menyusun peta tematiknya melalui QGIS.'
    )

    doc.add_heading('BAB II. TINJAUAN PUSTAKA', level=1)
    doc.add_paragraph(
        'Acuan utama adalah Brown et al. (2022) pada Scientific Data (Vol. 9, Art. 251, DOI: 10.1038/s41597-022-01307-4) yang melatih model FCNN pada Sentinel-2 L1C untuk menghasilkan 9 kelas LULC global 10 m secara Near Real-Time. Pengembangan dilakukan dengan menambahkan Landsat 8/9, 5 indeks spektral, masking label=8 pada Dynamic World di Kalimantan Timur, klasifikasi Random Forest lokal, dan analisis change detection.'
    )
    add_docx_table(doc, ['Indeks', 'Rumus (Sentinel-2)', 'Fungsi Biofisik'], [
        ['NDVI', '(B8 - B4) / (B8 + B4)', 'Kerapatan dan kehijauan kanopi vegetasi'],
        ['NDWI', '(B3 - B8) / (B3 + B8)', 'Deteksi badan air terbuka (McFeeters, 1996)'],
        ['NDBI', '(B11 - B8) / (B11 + B8)', 'Kerapatan lahan terbangun & tanah terbuka kering'],
        ['NBR', '(B8 - B12) / (B8 + B12)', 'Kelembapan vegetasi vs lahan terbuka/terbakar'],
        ['SAVI', '1,5 * (B8 - B4) / (B8 + B4 + 0,5)', 'Koreksi pantulan latar tanah pada vegetasi jarang'],
    ])

    doc.add_heading('BAB III. METODOLOGI PENELITIAN', level=1)
    doc.add_paragraph(
        'Wilayah kajian: 116,55°E–116,90°E dan 0,82°S–1,18°S (1.557,67 km² / 155.767,18 ha). Komposit musim kemarau dibangun untuk 1 April – 31 Oktober (2019, 2021, 2024).'
    )
    add_docx_table(doc, ['Parameter', 'Sentinel-2 L2A', 'Landsat 8/9 C2 L2', 'Dynamic World V1'], [
        ['Resolusi Spasial', '10 m & 20 m (B2–B12)', '30 m (SR_B2–SR_B7)', '10 m (NRT)'],
        ['Cloud Masking', 'Cloud <35%, CS+ (>=0,50) & SCL', 'Cloud <60%, QA_PIXEL bit 1–4', 'Mask label != 8'],
        ['Scene (2019|21|24)', '56 | 32 | 16 scene', '23 | 9 | 33 scene', '73 | 36 | 30 scene'],
        ['Fitur / Kelas', '15 fitur (10 band + 5 indeks)', '11 fitur (6 band + 5 indeks)', '9 kelas -> 7 kelas lokal'],
    ])
    for fig_name in ['fig_aoi_diagram.png', 'fig_flowchart_uas.png']:
        fp = os.path.join(ASSETS_DIR, fig_name)
        if os.path.exists(fp):
            pi = doc.add_paragraph()
            pi.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pi.add_run().add_picture(fp, width=Inches(5.3))
    add_docx_table(doc, ['ID', 'Kelas LULC', 'Input Fitur', 'Dalam AOI', 'Piksel Latih', 'Piksel Validasi'], [
        ['0', 'Badan Air', '11', '11', '8', '3'],
        ['1', 'Hutan/Pohon', '13', '13', '80', '50'],
        ['2', 'Semak Belukar', '7', '7', '80', '50'],
        ['3', 'Vegetasi Basah', '16', '16', '11', '34'],
        ['4', 'Lahan Pertanian', '5', '5', '80', '30'],
        ['5', 'Lahan Terbangun', '9', '9', '80', '50'],
        ['6', 'Tanah Terbuka', '5', '3', '60', '30'],
        ['-', 'TOTAL', '66', '64', '399', '247'],
    ])

    doc.add_heading('BAB IV. HASIL DAN PEMBAHASAN', level=1)
    add_docx_table(doc, ['Epoch', 'NDVI', 'SAVI', 'NBR', 'NDBI', 'NDWI'], [
        ['2019 (Pra-IKN)', '0,7317', '0,4926', '0,5722', '-0,2766', '-0,6247'],
        ['2021 (Persiapan)', '0,7556', '0,5071', '0,5996', '-0,2967', '-0,6467'],
        ['2024 (Konstruksi)', '0,7278', '0,4973', '0,5366', '-0,2392', '-0,6312'],
    ])
    add_docx_table(doc, ['Metode', 'Resolusi', 'Overall Accuracy', 'Kappa'], [
        ['RF Landsat 8/9', '30 m', '71,26%', '0,6504'],
        ['RF Sentinel-2', '10 m', '66,40%', '0,5938'],
        ['Dynamic World V1', '10 m', '46,96%', '0,3410'],
    ])
    add_docx_table(doc, ['Ref \\ Pred', 'Air', 'Hutan', 'Semak', 'Basah', 'Tani', 'Bangun', 'Terbuka', 'PA/UA (%)'], [
        ['0. Air', '3', '0', '0', '0', '0', '0', '0', '100 / 100'],
        ['1. Hutan', '0', '29', '3', '0', '15', '0', '3', '58,0 / 69,0'],
        ['2. Semak', '0', '7', '27', '0', '0', '3', '13', '54,0 / 71,1'],
        ['3. Basah', '0', '0', '0', '34', '0', '0', '0', '100 / 100'],
        ['4. Pertanian', '0', '1', '4', '0', '25', '0', '0', '83,3 / 62,5'],
        ['5. Terbangun', '0', '1', '3', '0', '0', '46', '0', '92,0 / 62,2'],
        ['6. Terbuka', '0', '4', '1', '0', '0', '25', '0', '0,0 / 0,0'],
    ])
    add_docx_table(doc, ['Kelas LULC', 'RF S2 2019', 'RF S2 2021', 'RF S2 2024', 'Delta 19->24', 'DW 2024', 'L8/9 2024'], [
        ['0. Badan Air', '5.568,32', '5.489,32', '6.086,06', '+517,74', '6.770,48', '5.765,14'],
        ['1. Hutan/Pohon', '44.221,43', '50.292,77', '31.389,36', '-12.832,07', '115.484,94', '36.493,33'],
        ['2. Semak Belukar', '36.228,87', '24.488,70', '29.285,64', '-6.943,23', '4.340,78', '31.260,11'],
        ['3. Veg. Basah', '1.618,18', '1.295,13', '1.636,10', '+17,92', '301,61', '1.768,12'],
        ['4. Pertanian', '46.705,39', '47.460,16', '42.086,55', '-4.618,84', '213,00', '41.993,14'],
        ['5. Terbangun', '5.132,84', '2.726,53', '7.059,70', '+1.926,86', '3.563,16', '6.831,35'],
        ['6. Tnh. Terbuka', '15.404,42', '22.550,23', '37.142,94', '+21.738,52', '2.837,93', '30.346,40'],
    ])
    add_docx_table(doc, ['Dari (2019) \\ Ke (2024)', 'Air', 'Hutan', 'Semak', 'Basah', 'Tani', 'Bangun', 'Terbuka'], [
        ['0. Air', '5.427,87', '29,40', '4,84', '71,51', '0,04', '23,58', '0,68'],
        ['1. Hutan', '56,31', '20.444,28', '6.542,53', '489,51', '9.166,24', '2.050,14', '5.395,88'],
        ['2. Semak', '41,33', '3.370,15', '12.582,22', '47,01', '7.140,66', '2.043,81', '10.904,27'],
        ['3. Basah', '287,24', '229,88', '57,18', '987,54', '4,15', '28,64', '5,72'],
        ['4. Pertanian', '60,70', '5.863,63', '4.862,19', '24,99', '22.086,90', '906,48', '12.783,19'],
        ['5. Terbangun', '15,22', '791,97', '1.295,52', '6,45', '944,12', '1.565,46', '507,89'],
        ['6. Terbuka', '36,51', '656,39', '3.931,47', '8,62', '2.738,32', '437,55', '7.539,08'],
    ])

    for fig_name in ['fig_indeks_spektral.png', 'fig_feature_importance.png',
                     'fig_perbandingan_akurasi.png', 'fig_luas_lulc_2019_2024.png', 'fig_transisi_perubahan.png']:
        fp = os.path.join(ASSETS_DIR, fig_name)
        if os.path.exists(fp):
            pi = doc.add_paragraph()
            pi.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pi.add_run().add_picture(fp, width=Inches(5.5))

    doc.add_heading('Peta Tematik Layout QGIS', level=2)
    for fname, cap in QGIS_MAP_SLOTS:
        fpath = os.path.join(MAPS_DIR, fname)
        if os.path.exists(fpath):
            pm = doc.add_paragraph()
            pm.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pm.add_run().add_picture(fpath, width=Inches(5.5))
            doc.add_paragraph(cap).alignment = WD_ALIGN_PARAGRAPH.CENTER
        else:
            doc.add_paragraph(f'[Tempel gambar {fname} dari Print Layout QGIS di sini] — {cap}')

    doc.add_heading('BAB V. KESIMPULAN DAN SARAN', level=1)
    doc.add_paragraph(
        '1. Integrasi Sentinel-2 L2A, Landsat 8/9, dan 5 indeks spektral di GEE berhasil memetakan dinamika LULC IKN 2019–2024.\n'
        '2. Hutan berkurang -12.832,07 ha (-29,0%), Tanah Terbuka naik +21.738,52 ha (+141,1%), Lahan Terbangun naik +1.926,86 ha (+37,5%), deforestasi bruto 23.700,61 ha, dan urbanisasi bruto 5.490,20 ha.\n'
        '3. RF Landsat 8/9 (OA 71,26%) dan RF Sentinel-2 (OA 66,40%; OOB 89,22%) mengungguli Dynamic World V1 (OA 46,96%).\n'
        '4. Saran: Memperbanyak poligon sampel terverifikasi di dalam AOI khususnya kelas Tanah Terbuka, Pertanian, dan Badan Air serta memadukan citra radar Sentinel-1 SAR.'
    )

    doc.save(out_docx)
    print(f'Laporan DOCX created: {out_docx}')


if __name__ == '__main__':
    build_pdf()
    build_docx()
