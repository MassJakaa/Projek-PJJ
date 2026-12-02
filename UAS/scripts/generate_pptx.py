# -*- coding: utf-8 -*-
"""
Generator Slide Presentasi Projek UAS Penginderaan Jarak Jauh (12 Slide, 16:9)
Pembagian merata untuk 6 anggota kelompok:
- Jaka (Slide 1-2)
- Affan (Slide 3-4)
- Atallah (Slide 5-6)
- Fiernaz (Slide 7-8)
- Hisyam (Slide 9-10)
- Nabil (Slide 11-12)
"""

import os
from PIL import Image as PILImage
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
UAS_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..'))
ROOT_DIR = os.path.abspath(os.path.join(UAS_DIR, '..'))

LOGO_PATH = os.path.join(ROOT_DIR, 'UTS', 'assets', 'logo_upn.png')
ASSETS_DIR = os.path.join(UAS_DIR, 'assets')
MAPS_DIR = os.path.join(UAS_DIR, 'maps')

NAVY = RGBColor(0x0F, 0x17, 0x2A)
BLUE = RGBColor(0x1E, 0x3A, 0x8A)
TEAL = RGBColor(0x04, 0x78, 0x57)
SLATE = RGBColor(0x47, 0x55, 0x69)
LIGHT_BG = RGBColor(0xF8, 0xFA, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)
ACCENT = RGBColor(0xD9, 0x77, 0x06)


def add_header_footer(slide, title_text, speaker, slide_num, total=12):
    # Top bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.95))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Accent strip
    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.95), Inches(13.333), Inches(0.06))
    strip.fill.solid()
    strip.fill.fore_color.rgb = TEAL
    strip.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.16), Inches(9.5), Inches(0.65))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = 'Calibri'
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Speaker badge
    badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.3), Inches(0.22), Inches(2.55), Inches(0.5))
    badge.fill.solid()
    badge.fill.fore_color.rgb = TEAL
    badge.line.fill.background()
    btf = badge.text_frame
    btf.vertical_anchor = MSO_ANCHOR.MIDDLE
    bp = btf.paragraphs[0]
    bp.text = f'Presenter: {speaker}'
    bp.alignment = PP_ALIGN.CENTER
    bp.font.name = 'Calibri'
    bp.font.size = Pt(12)
    bp.font.bold = True
    bp.font.color.rgb = WHITE

    # Footer
    ft = slide.shapes.add_textbox(Inches(0.55), Inches(7.08), Inches(12.2), Inches(0.32))
    ftf = ft.text_frame
    fp = ftf.paragraphs[0]
    fp.text = f'Projek UAS Penginderaan Jarak Jauh – UPN "Veteran" Yogyakarta | Slide {slide_num}/{total}'
    fp.font.name = 'Calibri'
    fp.font.size = Pt(10.5)
    fp.font.color.rgb = SLATE


def add_picture_fit(slide, img_path, left, top, max_w, max_h, center_x=True, center_y=True):
    with PILImage.open(img_path) as im:
        iw, ih = im.size
    scale = min(max_w / iw, max_h / ih)
    w = iw * scale
    h = ih * scale
    x = left + (max_w - w) / 2.0 if center_x else left
    y = top + (max_h - h) / 2.0 if center_y else top
    slide.shapes.add_picture(img_path, Inches(x), Inches(y), width=Inches(w), height=Inches(h))


def add_card(slide, left, top, width, height, title, bullets, fill_rgb=LIGHT_BG, title_rgb=BLUE):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.adjustments[0] = 0.035
    box.fill.solid()
    box.fill.fore_color.rgb = fill_rgb
    box.line.color.rgb = BORDER
    box.line.width = Pt(1.0)

    tb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.14), Inches(width - 0.36), Inches(height - 0.24))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.name = 'Calibri'
    p0.font.size = Pt(15)
    p0.font.bold = True
    p0.font.color.rgb = title_rgb
    p0.space_after = Pt(6)

    for b in bullets:
        p = tf.add_paragraph()
        p.text = f'• {b}'
        p.font.name = 'Calibri'
        p.font.size = Pt(12.5)
        p.font.color.rgb = NAVY
        p.space_after = Pt(4)


def add_table(slide, left, top, width, height, headers, rows, font_size=11):
    shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top), Inches(width), Inches(height))
    tbl = shape.table
    for j, h in enumerate(headers):
        cell = tbl.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = 'Calibri'
        p.font.size = Pt(font_size)
        p.font.bold = True
        p.font.color.rgb = WHITE
    for i, row in enumerate(rows):
        bg = WHITE if i % 2 == 0 else LIGHT_BG
        for j, val in enumerate(row):
            cell = tbl.cell(i + 1, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            p = cell.text_frame.paragraphs[0]
            p.text = str(val)
            p.font.name = 'Calibri'
            p.font.size = Pt(font_size)
            p.font.color.rgb = NAVY


def build_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # === SLIDE 1: COVER (JAKA) ===
    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()

    accent_side = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.28), Inches(7.5))
    accent_side.fill.solid()
    accent_side.fill.fore_color.rgb = TEAL
    accent_side.line.fill.background()

    if os.path.exists(LOGO_PATH):
        s1.shapes.add_picture(LOGO_PATH, Inches(0.75), Inches(0.6), width=Inches(1.15))

    tb1 = s1.shapes.add_textbox(Inches(2.1), Inches(0.62), Inches(10.5), Inches(1.1))
    tf1 = tb1.text_frame
    p = tf1.paragraphs[0]
    p.text = 'PROJEK UJIAN AKHIR SEMESTER (UAS) — PENGINDERAAN JARAK JAUH'
    p.font.name = 'Calibri'
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0x5E, 0xEA, 0xD4)
    p2 = tf1.add_paragraph()
    p2.text = 'Program Studi Informatika | Fakultas Teknik Industri | UPN "Veteran" Yogyakarta'
    p2.font.name = 'Calibri'
    p2.font.size = Pt(13)
    p2.font.color.rgb = WHITE

    tb_title = s1.shapes.add_textbox(Inches(0.75), Inches(2.05), Inches(11.8), Inches(2.1))
    ttf = tb_title.text_frame
    ttf.word_wrap = True
    pt = ttf.paragraphs[0]
    pt.text = 'Analisis Perubahan Tutupan Lahan (LULC) Kawasan IKN & Sepaku (2019–2024)'
    pt.font.name = 'Calibri'
    pt.font.size = Pt(31)
    pt.font.bold = True
    pt.font.color.rgb = WHITE
    pt2 = ttf.add_paragraph()
    pt2.text = 'Replikasi & Pengembangan Dynamic World V1 Menggunakan Sentinel-2, Landsat 8/9, dan Random Forest di Google Earth Engine'
    pt2.font.name = 'Calibri'
    pt2.font.size = Pt(17)
    pt2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    add_card(
        s1, 0.75, 4.45, 7.3, 2.35,
        'Anggota Kelompok (Informatika B)',
        [
            '1. Rafi Dzaka Pratama Putra / Jaka (123240104)',
            '2. Affan',
            '3. Atallah',
        ],
        fill_rgb=RGBColor(0x1E, 0x29, 0x3B), title_rgb=RGBColor(0x5E, 0xEA, 0xD4)
    )
    for p in s1.shapes[-1].text_frame.paragraphs[1:]:
        p.font.color.rgb = WHITE

    tb_r = s1.shapes.add_textbox(Inches(5.55), Inches(4.94), Inches(2.35), Inches(1.7))
    tfr = tb_r.text_frame
    tfr.word_wrap = True
    for r_i, txt_r in enumerate(['• 4. Fiernaz', '• 5. Hisyam', '• 6. Nabil']):
        pr = tfr.paragraphs[0] if r_i == 0 else tfr.add_paragraph()
        pr.text = txt_r
        pr.font.name = 'Calibri'
        pr.font.size = Pt(12.5)
        pr.font.color.rgb = WHITE
        pr.space_after = Pt(4)

    add_card(
        s1, 8.35, 4.45, 4.2, 2.35,
        'Dosen Pengampu & Acuan',
        [
            'Dosen: Budi Santosa, S.Si., M.T.',
            'Jurnal: Brown et al. (2022)',
            'Nature Scientific Data (Dynamic World)',
        ],
        fill_rgb=RGBColor(0x1E, 0x29, 0x3B), title_rgb=RGBColor(0x5E, 0xEA, 0xD4)
    )
    for p in s1.shapes[-1].text_frame.paragraphs[1:]:
        p.font.color.rgb = WHITE

    # === SLIDE 2: LATAR BELAKANG & JURNAL REFERENSI (JAKA) ===
    s2 = prs.slides.add_slide(blank)
    add_header_footer(s2, 'Latar Belakang & Replikasi Jurnal Referensi', 'Jaka', 2)
    add_card(s2, 0.55, 1.3, 5.9, 5.4, 'Mengapa Kawasan IKN & Sepaku (2019–2024)?', [
        'Penetapan IKN (2019) & UU No. 3/2022 memicu transformasi lanskap tercepat di Indonesia.',
        'Rentang 2019–2024 menangkap fase Pra-IKN (2019), Persiapan (2021), hingga Konstruksi Masif (2024).',
        'Kawasan hutan sekunder, pertanian, semak, dan mangrove Mentawir tertekan konversi lahan.',
        'Diperlukan pemantauan kuantitatif beresolusi tinggi (10 m) berbasis cloud & Machine Learning.'
    ])
    add_card(s2, 6.75, 1.3, 6.0, 5.4, 'Replikasi & Pengembangan dari Jurnal UTS', [
        'Jurnal Acuan: Brown et al. (2022), Dynamic World V1 (Nature Scientific Data).',
        'Metodologi Asli: FCNN Deep Learning pada Sentinel-2 L1C global (9 kelas NRT).',
        'Pengembangan 1: Fokus lokal IKN–Sepaku (1.557,67 km²) dengan 3 epoch (2019, 2021, 2024).',
        'Pengembangan 2: Multi-sensor Sentinel-2 L2A + Landsat 8/9 + 5 indeks spektral.',
        'Pengembangan 3: Bandingkan Dynamic World V1 vs Random Forest lokal + Change Detection + QGIS.'
    ], title_rgb=TEAL)

    # === SLIDE 3: WILAYAH KAJIAN AOI (AFFAN) ===
    s3 = prs.slides.add_slide(blank)
    add_header_footer(s3, 'Wilayah Kajian (Area of Interest / AOI)', 'Affan', 3)
    aoi_fig = os.path.join(ASSETS_DIR, 'fig_aoi_diagram.png')
    if os.path.exists(aoi_fig):
        add_picture_fit(s3, aoi_fig, 0.45, 1.18, 7.15, 5.65)
    add_card(s3, 7.75, 1.3, 5.0, 5.35, 'Spesifikasi Spasial AOI', [
        'Lokasi: Kec. Sepaku (KIPP IKN), Kab. Penajam Paser Utara – Teluk Balikpapan Utara.',
        'Koordinat: 116,55°E – 116,90°E | 0,82°S – 1,18°S.',
        'Luas Terukur GEE: 1.557,67 km² (155.767,18 ha).',
        'Titik Nol IKN: 116,709°E, 0,973°S.',
        'Bendungan Sepaku Semoi: 116,840°E, 0,909°S.',
        'Sungai / Desa Mentawir: 116,771°E, 1,022°S.'
    ])

    # === SLIDE 4: DATA MULTI-SENSOR & PRA-PENGOLAHAN (AFFAN) ===
    s4 = prs.slides.add_slide(blank)
    add_header_footer(s4, 'Pengumpulan Data & Pra-Pengolahan Citra (Tahap 2)', 'Affan', 4)
    add_table(s4, 0.55, 1.3, 12.2, 3.0,
              ['Parameter', 'Sentinel-2 L2A Harmonized', 'Landsat 8/9 C2 L2', 'Dynamic World V1'],
              [
                  ['Resolusi Spasial', '10 m (B2,B3,B4,B8) & 20 m (SWIR/RedEdge)', '30 m (SR_B2–SR_B7)', '10 m (NRT)'],
                  ['Cloud Masking', 'Cloud <35%, Cloud Score+ (>=0,50) & SCL', 'Cloud <60%, QA_PIXEL bit 1–4', 'Mask label != 8 (Snow/Ice)'],
                  ['Jumlah Scene (19|21|24)', '56 | 32 | 16 scene (Apr–Okt)', '23 | 9 | 33 scene (L8 + L9)', '73 | 36 | 30 scene'],
                  ['Fitur / Skema Kelas', '15 fitur (10 band optik + 5 indeks)', '11 fitur (6 band optik + 5 indeks)', '9 kelas -> 7 kelas lokal'],
              ], font_size=12)
    add_card(s4, 0.55, 4.6, 12.2, 2.15, 'Inovasi Pra-Pengolahan & Pengisian Celah Data Tropis', [
        'Komposit median musim kemarau (1 April – 31 Oktober) menekan pengaruh tutupan awan persisten di Kalimantan Timur.',
        'Ambang Cloud Score+ cs >= 0,50 & pelepasan mask SCL=11 mencegah tanah konstruksi terang IKN terbuang sebagai awan/salju.',
        'Pada Dynamic World V1, kelas 8 (Snow & Ice) di-mask sebelum agregasi mode() karena di daerah tropis merupakan artefak awan.'
    ], title_rgb=TEAL)

    # === SLIDE 5: ALUR KERJA & 7 KELAS LULC (ATALLAH) ===
    s5 = prs.slides.add_slide(blank)
    add_header_footer(s5, 'Alur Kerja Metodologi & Desain 7 Kelas LULC', 'Atallah', 5)
    flow_fig = os.path.join(ASSETS_DIR, 'fig_flowchart_uas.png')
    if os.path.exists(flow_fig):
        add_picture_fit(s5, flow_fig, 0.45, 1.18, 8.55, 5.65)
    add_card(s5, 9.15, 1.3, 3.65, 5.4, '7 Kelas & Sampel GEE', [
        '0: Badan Air (8 latih | 3 val)',
        '1: Hutan/Pohon (80 | 50)',
        '2: Semak Belukar (80 | 50)',
        '3: Veg. Basah (11 | 34)',
        '4: Pertanian (80 | 30)',
        '5: Terbangun (80 | 50)',
        '6: Tnh. Terbuka (60 | 30)',
        'Total: 399 latih & 247 val (stratified 70/30 anti-leakage).'
    ])

    # === SLIDE 6: EKSTRAKSI & TREN INDEKS SPEKTRAL (ATALLAH) ===
    s6 = prs.slides.add_slide(blank)
    add_header_footer(s6, 'Ekstraksi 5 Indeks Spektral & Tren 2019–2024', 'Atallah', 6)
    idx_fig = os.path.join(ASSETS_DIR, 'fig_indeks_spektral.png')
    if os.path.exists(idx_fig):
        add_picture_fit(s6, idx_fig, 0.45, 1.18, 7.75, 5.55)
    add_card(s6, 8.35, 1.3, 4.45, 5.35, 'Interpretasi Tren Spektral', [
        'NDVI: 0,732 (2019) -> 0,756 (2021) -> 0,728 (2024). Penurunan kehijauan terlihat pada fase konstruksi 2021–2024.',
        'NBR: Turun dari 0,600 (2021) menjadi 0,537 (2024), menandai meningkatnya lahan kering/terkupas.',
        'NDBI: Naik dari -0,297 (2021) menjadi -0,239 (2024), sinyal jelas ekspansi bangunan & lahan terbuka.',
        'NDWI (McFeeters): Stabil negatif di daratan, naik tipis pada 2024 seiring pengisian Waduk Sepaku Semoi.'
    ], title_rgb=TEAL)

    # === SLIDE 7: RANDOM FOREST & FEATURE IMPORTANCE (FIERNAZ) ===
    s7 = prs.slides.add_slide(blank)
    add_header_footer(s7, 'Pemodelan Random Forest & Feature Importance', 'Fiernaz', 7)
    fi_fig = os.path.join(ASSETS_DIR, 'fig_feature_importance.png')
    if os.path.exists(fi_fig):
        add_picture_fit(s7, fi_fig, 0.45, 1.18, 7.65, 5.55)
    add_card(s7, 8.25, 1.3, 4.55, 5.35, 'Konfigurasi & Fitur Dominan', [
        'Classifier: smileRandomForest (60 pohon, minLeaf=2, seed=42).',
        'OOB Error latih RF S2: 10,78% (89,22% OOB Accuracy).',
        'Top-1: Band SWIR-1 B11 (28,86) — sangat peka terhadap kadar air tanah & material bangunan.',
        'Top-2: Indeks NBR (27,47) — efektif memisahkan hutan lembap vs land clearing.',
        'Kanal Red-Edge (B5, B7) & NIR (B8, B8A) turut memperkuat pemisahan tipe vegetasi.'
    ])

    # === SLIDE 8: PERBANDINGAN AKURASI ANTAR MODEL (FIERNAZ) ===
    s8 = prs.slides.add_slide(blank)
    add_header_footer(s8, 'Uji Akurasi Komparatif (n = 247 Titik Validasi)', 'Fiernaz', 8)
    acc_fig = os.path.join(ASSETS_DIR, 'fig_perbandingan_akurasi.png')
    if os.path.exists(acc_fig):
        add_picture_fit(s8, acc_fig, 0.45, 1.14, 12.4, 4.18)
    add_card(s8, 0.45, 5.42, 12.4, 1.48, 'Temuan Uji Akurasi', [
        'RF Landsat 8/9 (OA 71,26%; κ=0,650) & RF Sentinel-2 (OA 66,40%; κ=0,594) mengungguli Dynamic World V1 (OA 46,96%; κ=0,341).',
        'Dynamic World mengklasifikasikan 50/50 semak belukar & 30/30 pertanian sebagai Hutan; pada RF S2 tanah konstruksi IKN mirip beton terbangun (25/30).'
    ], title_rgb=BLUE)

    # === SLIDE 9: DINAMIKA LUAS LULC 2019-2024 (HISYAM) ===
    s9 = prs.slides.add_slide(blank)
    add_header_footer(s9, 'Dinamika Luas Tutupan Lahan 2019–2024', 'Hisyam', 9)
    lulc_fig = os.path.join(ASSETS_DIR, 'fig_luas_lulc_2019_2024.png')
    if os.path.exists(lulc_fig):
        add_picture_fit(s9, lulc_fig, 0.45, 1.12, 12.4, 3.92)
    add_table(s9, 0.45, 5.14, 12.4, 1.72,
              ['Kelas (ha)', 'Badan Air', 'Hutan/Pohon', 'Semak', 'Veg. Basah', 'Pertanian', 'Terbangun', 'Tnh. Terbuka'],
              [
                  ['RF S2 2019', '5.568,32', '44.221,43', '36.228,87', '1.618,18', '46.705,39', '5.132,84', '15.404,42'],
                  ['RF S2 2024', '6.086,06 (+9%)', '31.389,36 (-29%)', '29.285,64 (-19%)', '1.636,10 (+1%)', '42.086,55 (-10%)', '7.059,70 (+38%)', '37.142,94 (+141%)'],
                  ['DW 2024 (86%)', '6.770,48', '115.484,94', '4.340,78', '301,61', '213,00', '3.563,16', '2.837,93'],
              ], font_size=10)

    # === SLIDE 10: PETA TEMATIK LAYOUT QGIS (HISYAM) ===
    s10 = prs.slides.add_slide(blank)
    add_header_footer(s10, 'Peta Tematik Hasil Layout QGIS (300 DPI)', 'Hisyam', 10)
    map3 = os.path.join(MAPS_DIR, 'peta_3_lulc_rf_s2.png')
    map5 = os.path.join(MAPS_DIR, 'peta_5_change_detection.png')
    if os.path.exists(map3):
        add_picture_fit(s10, map3, 0.55, 1.3, 5.95, 4.1)
    else:
        add_card(s10, 0.55, 1.3, 5.95, 4.1, 'Slot Peta 1: Klasifikasi LULC 2019–2024 (QGIS)', [
            'Simpan ekspor Print Layout QGIS sebagai:',
            'UAS/maps/peta_3_lulc_rf_s2.png',
            'Simbologi Paletted/Unique Values (0..6) sesuai palet GEE.',
            'Dilengkapi grid koordinat WGS84, skala, north arrow & legenda.'
        ])
    if os.path.exists(map5):
        add_picture_fit(s10, map5, 6.8, 1.3, 5.95, 4.1)
    else:
        add_card(s10, 6.8, 1.3, 5.95, 4.1, 'Slot Peta 2: Change Detection 2019–2024 (QGIS)', [
            'Simpan ekspor Print Layout QGIS sebagai:',
            'UAS/maps/peta_5_change_detection.png',
            'Overlay Deforestation (#8B0000) & Urbanization (#FF4500)',
            'di atas basemap citra S2_RGB_IKN_2024.tif.'
        ], title_rgb=TEAL)

    add_card(s10, 0.55, 5.6, 12.2, 1.25, 'Alur Integrasi GEE -> QGIS', [
        'Raster GeoTIFF 10 m dari tab Tasks Google Earth Engine (PJJ_IKN_LULC) ditata ulang di QGIS Print Layout untuk menghasilkan peta tematik standar kartografi.'
    ])

    # === SLIDE 11: CHANGE DETECTION & MATRIKS TRANSISI (NABIL) ===
    s11 = prs.slides.add_slide(blank)
    add_header_footer(s11, 'Analisis Change Detection (2019 -> 2024)', 'Nabil', 11)
    cd_fig = os.path.join(ASSETS_DIR, 'fig_transisi_perubahan.png')
    if os.path.exists(cd_fig):
        add_picture_fit(s11, cd_fig, 0.45, 1.14, 12.4, 3.88)
    add_card(s11, 0.45, 5.14, 12.4, 1.72, 'Ringkasan Perubahan Kritis 2019 -> 2024 (RF Sentinel-2)', [
        'Deforestasi Bruto (Hutan -> Non-Hutan): 23.700,61 ha | Urbanisasi Bruto (Non-Terbangun -> Terbangun): 5.490,20 ha.',
        'Total Area Berubah: 83.861,91 ha (54,28%) vs Area Stabil: 70.633,35 ha (45,72%).',
        'Konversi terbesar menuju Tanah Terbuka berasal dari Pertanian (12.783 ha), Semak (10.904 ha), dan Hutan (5.396 ha).'
    ], title_rgb=RGBColor(0x99, 0x1B, 0x1B))

    # === SLIDE 12: KETERBATASAN, KESIMPULAN & PENUTUP (NABIL) ===
    s12 = prs.slides.add_slide(blank)
    add_header_footer(s12, 'Keterbatasan, Kesimpulan & Saran', 'Nabil', 12)
    add_card(s12, 0.55, 1.3, 5.9, 5.35, 'Kesimpulan Utama', [
        'Replikasi & pengembangan Dynamic World berhasil dijalankan pada AOI IKN–Sepaku (1.557,67 km²) periode 2019–2024.',
        'Pembangunan IKN tercermin dari lonjakan Tanah Terbuka (+141,1%), Lahan Terbangun (+37,5%), NDBI (-0,277 -> -0,239), dan deforestasi 23.700,61 ha.',
        'Model lokal RF L8/9 (71,26%) dan RF S2 (66,40%) lebih akurat dibanding Dynamic World V1 (46,96%) di bentang alam tropis heterogen.'
    ], title_rgb=TEAL)
    add_card(s12, 6.75, 1.3, 6.0, 5.35, 'Keterbatasan & Saran Pengembangan', [
        'Keterbatasan 1: Tanah konstruksi berbatu/kapur memiliki reflektan mirip beton terbangun (misklasifikasi kelas 6 -> 5).',
        'Keterbatasan 2: Classifier tahun 2024 diterapkan langsung ke komposit historis 2019 & 2021.',
        'Saran 1: Tambah poligon sampel di dalam AOI untuk Tanah Terbuka, Pertanian, dan Badan Air.',
        'Saran 2: Gabungkan data radar Sentinel-1 SAR & fitur tekstur untuk membedakan lahan konstruksi datar dari gedung.'
    ])

    out_pptx = os.path.join(UAS_DIR, 'Presentasi_Projek_UAS_PJJ.pptx')
    prs.save(out_pptx)
    print(f'Presentation PPTX created: {out_pptx} ({len(prs.slides)} slides)')


if __name__ == '__main__':
    build_pptx()
