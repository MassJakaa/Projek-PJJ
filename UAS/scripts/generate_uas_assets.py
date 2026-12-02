# -*- coding: utf-8 -*-
"""
Generator grafik & diagram ilmiah untuk Projek UAS Penginderaan Jarak Jauh
Menggunakan data aktual output Google Earth Engine (STEP 1 - STEP 5).
"""

import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ASSETS_DIR = os.path.join(BASE_DIR, 'assets')
os.makedirs(ASSETS_DIR, exist_ok=True)

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#CBD5E1'
plt.rcParams['axes.linewidth'] = 0.8

# ============================================================================
# DATA AKTUAL DARI GEE (STEP 1 - STEP 5)
# ============================================================================
CLASSES = [
    'Badan Air',
    'Hutan/Pohon',
    'Semak Belukar',
    'Vegetasi Basah',
    'Lahan Pertanian',
    'Lahan Terbangun',
    'Tanah Terbuka',
]
CLASS_SHORT = ['Air', 'Hutan', 'Semak', 'Veg. Basah', 'Pertanian', 'Terbangun', 'Tnh. Terbuka']
CLASS_COLORS = ['#419BDF', '#397D49', '#88B053', '#7A87C6', '#E49635', '#C4281B', '#A59B8F']

INDICES_DATA = {
    '2019': {'NDVI': 0.7317, 'NDWI': -0.6247, 'NDBI': -0.2766, 'NBR': 0.5722, 'SAVI': 0.4926},
    '2021': {'NDVI': 0.7556, 'NDWI': -0.6467, 'NDBI': -0.2967, 'NBR': 0.5996, 'SAVI': 0.5071},
    '2024': {'NDVI': 0.7278, 'NDWI': -0.6312, 'NDBI': -0.2392, 'NBR': 0.5366, 'SAVI': 0.4973},
}

FEATURE_IMP = [
    ('B11 (SWIR-1)', 28.855),
    ('NBR', 27.473),
    ('B2 (Blue)', 24.377),
    ('B7 (Red Edge 3)', 24.289),
    ('B8 (NIR)', 23.911),
    ('B8A (Narrow NIR)', 23.859),
    ('B12 (SWIR-2)', 23.428),
    ('B5 (Red Edge 1)', 22.802),
    ('NDVI', 22.526),
    ('B6 (Red Edge 2)', 22.392),
    ('NDBI', 20.602),
    ('B4 (Red)', 20.164),
    ('NDWI', 19.035),
    ('SAVI', 16.353),
    ('B3 (Green)', 16.053),
]

ACCURACY_COMP = {
    'RF Landsat 8/9 (30m)': (71.26, 0.6504),
    'RF Sentinel-2 (10m)': (66.40, 0.5938),
    'Dynamic World V1 (10m)': (46.96, 0.3410),
}

CM_RF_S2 = np.array([
    [3, 0, 0, 0, 0, 0, 0],
    [0, 29, 3, 0, 15, 0, 3],
    [0, 7, 27, 0, 0, 3, 13],
    [0, 0, 0, 34, 0, 0, 0],
    [0, 1, 4, 0, 25, 0, 0],
    [0, 1, 3, 0, 0, 46, 0],
    [0, 4, 1, 0, 0, 25, 0],
])

RF_S2_AREA = {
    '2019': [5568.32, 44221.43, 36228.87, 1618.18, 46705.39, 5132.84, 15404.42],
    '2021': [5489.32, 50292.77, 24488.70, 1295.13, 47460.16, 2726.53, 22550.23],
    '2024': [6086.06, 31389.36, 29285.64, 1636.10, 42086.55, 7059.70, 37142.94],
}

DW_2024_AREA = [6770.48, 115484.94, 4340.78, 301.61, 213.00, 3563.16, 2837.93]
L8_2024_AREA = [5765.14, 36493.33, 31260.11, 1768.12, 41993.14, 6831.35, 30346.40]


def make_flowchart():
    fig, ax = plt.subplots(figsize=(11, 6.6), dpi=220)
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 6.6)
    ax.axis('off')

    def box(x, y, w, h, title, sub, bg='#F8FAFC', edge='#1E3A8A', title_color='#0F172A'):
        patch = FancyBboxPatch(
            (x, y), w, h,
            boxstyle='round,pad=0.06,rounding_size=0.15',
            facecolor=bg, edgecolor=edge, linewidth=1.6
        )
        ax.add_patch(patch)
        ax.text(x + w / 2, y + h * 0.64, title, ha='center', va='center',
                fontsize=9.2, fontweight='bold', color=title_color)
        if sub:
            ax.text(x + w / 2, y + h * 0.28, sub, ha='center', va='center',
                    fontsize=7.6, color='#334155', linespacing=1.2)

    def arrow(x1, y1, x2, y2):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='-|>', color='#475569', lw=1.5, shrinkA=2, shrinkB=2))

    ax.text(5.5, 6.32, 'Alur Kerja Replikasi Dynamic World & Pengembangan Multi-Sensor (IKN 2019–2024)',
            ha='center', va='center', fontsize=11.5, fontweight='bold', color='#0F172A')

    # Tahap 1-2: Data & Preprocessing
    box(0.4, 4.9, 3.0, 1.0, 'Sentinel-2 L2A Harmonized', '56 (2019) | 32 (2021) | 16 (2024) scene\nCloud Score+ (>=0.50) & SCL Mask', bg='#EFF6FF', edge='#2563EB')
    box(4.0, 4.9, 3.0, 1.0, 'Landsat 8 & 9 C2 L2', '23 (2019) | 9 (2021) | 33 (2024) scene\nQA_PIXEL Bit 1-4 Cloud Mask', bg='#EFF6FF', edge='#2563EB')
    box(7.6, 4.9, 3.0, 1.0, 'Dynamic World V1 (Replikasi)', '73 (2019) | 36 (2021) | 30 (2024) scene\nMask label=8 -> mode() -> 7 Kelas', bg='#FEF3C7', edge='#D97706')

    # Komposit & Indeks
    box(1.1, 3.35, 5.2, 0.95, 'Komposit Median Musim Kemarau (Apr–Okt) & 5 Indeks Spektral',
        'AOI IKN–Sepaku (1.557,67 km²) | NDVI, NDWI (McFeeters), NDBI, NBR, SAVI\nTotal Fitur: 15 Band Sentinel-2 (10m) & 11 Band Landsat 8/9 (30m)', bg='#ECFDF5', edge='#059669')

    # Sampel
    box(7.6, 3.35, 3.0, 0.95, 'Sampel Latih & Validasi (GEE)',
        '7 Layer Geometry Imports (399 latih, 247 val)\nStratified Split 70/30 per Kelas (Anti-Leakage)', bg='#FDF2F8', edge='#DB2777')

    # Model
    box(0.4, 1.75, 4.6, 1.0, 'Klasifikasi Supervised: Random Forest',
        'RF Sentinel-2 (10m, 60 trees) & RF Landsat 8/9 (30m, 60 trees)\nFeature Importance + OOB Error (10,78%)', bg='#ECFDF5', edge='#047857')
    box(6.0, 1.75, 4.6, 1.0, 'Uji Akurasi Apple-to-Apple (247 Titik Val)',
        'Confusion Matrix, OA, Kappa, PA, UA\nRF L8 (71,26%) vs RF S2 (66,40%) vs DW (46,96%)', bg='#F3E8FF', edge='#7C3AED')

    # Output akhir
    box(0.4, 0.25, 4.6, 0.95, 'Change Detection (2019 -> 2024)',
        'Matriks Transisi 7x7 | Deforestasi: 23.700,61 ha\nUrbanisasi: 5.490,20 ha | Terbangun +37,5%', bg='#FEF2F2', edge='#DC2626')
    box(6.0, 0.25, 4.6, 0.95, 'Ekspor GeoTIFF & Layout Peta QGIS',
        'Peta Tematik 3 Epoch + Peta Indeks + Peta Perubahan\nLaporan Ilmiah, Slide & Video Presentasi Kelompok', bg='#F1F5F9', edge='#334155')

    arrow(1.9, 4.9, 2.7, 4.3)
    arrow(5.5, 4.9, 4.7, 4.3)
    arrow(9.1, 4.9, 9.1, 4.3)
    arrow(3.7, 3.35, 2.7, 2.75)
    arrow(7.6, 3.82, 6.3, 3.82)
    arrow(7.6, 3.35, 4.0, 2.75)
    arrow(9.1, 3.35, 8.8, 2.75)
    arrow(5.0, 2.25, 6.0, 2.25)
    arrow(2.7, 1.75, 2.7, 1.2)
    arrow(5.0, 0.72, 6.0, 0.72)
    arrow(8.3, 1.75, 8.3, 1.2)

    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'fig_flowchart_uas.png'), dpi=220, bbox_inches='tight')
    plt.close()


def make_aoi_diagram():
    fig, ax = plt.subplots(figsize=(7.5, 5.6), dpi=220)
    ax.set_facecolor('#F0F9FF')

    # AOI Rectangle: [116.55, -1.18, 116.90, -0.82]
    rect = mpatches.Rectangle((116.55, -1.18), 0.35, 0.36,
                              facecolor='#DCFCE7', edgecolor='#DC2626', linewidth=2.2, zorder=2)
    ax.add_patch(rect)

    # Sketsa indikatif Teluk Balikpapan (sisi selatan-tengah AOI)
    bay_x = [116.71, 116.74, 116.77, 116.80, 116.78, 116.74, 116.71]
    bay_y = [-1.18, -1.11, -1.04, -1.02, -1.13, -1.18, -1.18]
    ax.fill(bay_x, bay_y, color='#93C5FD', alpha=0.8, zorder=3, label='Area Perairan Teluk Balikpapan (indikatif)')

    # Landmarks
    pts = [
        (116.708833, -0.973028, 'Titik Nol IKN (KIPP Sepaku)\n(116,709°E, 0,973°S)', '#DC2626', 'D', (116.575, -0.945)),
        (116.8402, -0.9093, 'Bendungan Sepaku Semoi\n(116,840°E, 0,909°S)', '#1D4ED8', 'o', (116.740, -0.865)),
        (116.770677, -1.021818, 'Sungai / Desa Mentawir\n(116,771°E, 1,022°S)', '#047857', 's', (116.755, -1.080)),
    ]
    for lon, lat, label, col, marker, txt_pos in pts:
        ax.scatter([lon], [lat], color=col, s=85, marker=marker, zorder=5, edgecolor='white', linewidth=1.0)
        ax.annotate(label, xy=(lon, lat), xytext=txt_pos,
                    fontsize=8.2, fontweight='bold', color='#0F172A',
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor=col, alpha=0.92),
                    arrowprops=dict(arrowstyle='->', color=col, lw=1.2), zorder=6)

    ax.set_xlim(116.51, 116.94)
    ax.set_ylim(-1.22, -0.78)
    ax.set_xlabel('Bujur Timur (°E)', fontsize=9.5, fontweight='bold')
    ax.set_ylabel('Lintang Selatan (°)', fontsize=9.5, fontweight='bold')
    ax.set_title('Peta Skematis Area of Interest (AOI): Kawasan IKN & Sepaku\nLuas AOI = 1.557,67 km² (155.767,18 ha) | Kab. Penajam Paser Utara',
                 fontsize=10.5, fontweight='bold', pad=10)
    ax.grid(True, linestyle='--', alpha=0.5, color='#94A3B8', zorder=1)
    ax.legend(loc='upper left', fontsize=7.6, frameon=True)
    ax.text(116.56, -1.162, 'Batas AOI: 116,55°E – 116,90°E | 0,82°S – 1,18°S',
            fontsize=8, color='#B91C1C', fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.25', facecolor='white', edgecolor='#FCA5A5'))
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'fig_aoi_diagram.png'), dpi=220, bbox_inches='tight')
    plt.close()


def make_spectral_indices_chart():
    names = ['NDVI\n(Vegetasi)', 'SAVI\n(Veg. Tanah)', 'NBR\n(Terbakar/Kering)', 'NDBI\n(Terbangun)', 'NDWI\n(Air McFeeters)']
    keys = ['NDVI', 'SAVI', 'NBR', 'NDBI', 'NDWI']
    y19 = [INDICES_DATA['2019'][k] for k in keys]
    y21 = [INDICES_DATA['2021'][k] for k in keys]
    y24 = [INDICES_DATA['2024'][k] for k in keys]

    x = np.arange(len(keys))
    w = 0.25
    fig, ax = plt.subplots(figsize=(8.6, 4.6), dpi=220)
    b1 = ax.bar(x - w, y19, width=w, label='2019 (Pra-IKN)', color='#2E7D32')
    b2 = ax.bar(x,     y21, width=w, label='2021 (Awal Persiapan)', color='#F59E0B')
    b3 = ax.bar(x + w, y24, width=w, label='2024 (Konstruksi Masif)', color='#DC2626')

    ax.axhline(0, color='#334155', linewidth=0.8)
    for bars in (b1, b2, b3):
        for bar in bars:
            val = bar.get_height()
            va = 'bottom' if val >= 0 else 'top'
            offset = 0.018 if val >= 0 else -0.022
            ax.text(bar.get_x() + bar.get_width() / 2, val + offset, f'{val:.3f}',
                    ha='center', va=va, fontsize=7.2, fontweight='bold', color='#1E293B')

    ax.set_xticks(x)
    ax.set_xticklabels(names, fontsize=8.8)
    ax.set_ylabel('Nilai Rata-rata Indeks Spektral', fontsize=9.5, fontweight='bold')
    ax.set_ylim(-0.78, 0.88)
    ax.set_title('Tren Rata-rata Indeks Spektral Kawasan IKN & Sepaku (Sentinel-2, 2019–2024)',
                 fontsize=10.5, fontweight='bold', pad=10)
    ax.legend(frameon=True, loc='upper right', fontsize=8.5)
    ax.grid(axis='y', linestyle='--', alpha=0.45)
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'fig_indeks_spektral.png'), dpi=220, bbox_inches='tight')
    plt.close()


def make_feature_importance_chart():
    sorted_imp = sorted(FEATURE_IMP, key=lambda t: t[1])
    labels = [t[0] for t in sorted_imp]
    vals = [t[1] for t in sorted_imp]
    colors = ['#0D9488' if any(idx in lbl for idx in ['NDVI', 'NDWI', 'NDBI', 'NBR', 'SAVI']) else '#2563EB' for lbl in labels]

    fig, ax = plt.subplots(figsize=(8.2, 5.2), dpi=220)
    bars = ax.barh(labels, vals, color=colors, height=0.68)
    for bar, v in zip(bars, vals):
        ax.text(v + 0.35, bar.get_y() + bar.get_height() / 2, f'{v:.2f}',
                va='center', fontsize=8, fontweight='bold', color='#1E293B')

    p1 = mpatches.Patch(color='#2563EB', label='Band Spektral Sentinel-2')
    p2 = mpatches.Patch(color='#0D9488', label='Indeks Spektral Turunan')
    ax.legend(handles=[p1, p2], loc='lower right', fontsize=8.5)
    ax.set_xlim(0, 33)
    ax.set_xlabel('Importance Score (Gini Impurity Decrease)', fontsize=9.2, fontweight='bold')
    ax.set_title('Feature Importance Random Forest Sentinel-2 (15 Fitur, 60 Pohon)',
                 fontsize=10.5, fontweight='bold', pad=10)
    ax.grid(axis='x', linestyle='--', alpha=0.45)
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'fig_feature_importance.png'), dpi=220, bbox_inches='tight')
    plt.close()


def make_accuracy_and_cm_chart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.9), dpi=220,
                                   gridspec_kw={'width_ratios': [1.0, 1.35]})

    models = list(ACCURACY_COMP.keys())
    oas = [ACCURACY_COMP[m][0] for m in models]
    kappas = [ACCURACY_COMP[m][1] * 100 for m in models]
    x = np.arange(len(models))
    w = 0.33

    b1 = ax1.bar(x - w / 2, oas, width=w, label='Overall Accuracy (%)', color='#2563EB')
    b2 = ax1.bar(x + w / 2, kappas, width=w, label='Kappa x 100', color='#F59E0B')
    for bar in b1:
        ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5,
                 f'{bar.get_height():.2f}%', ha='center', fontsize=8, fontweight='bold')
    for bar, m in zip(b2, models):
        ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5,
                 f'{ACCURACY_COMP[m][1]:.3f}', ha='center', fontsize=8, fontweight='bold')

    ax1.set_xticks(x)
    ax1.set_xticklabels(['RF Landsat 8/9\n(30m)', 'RF Sentinel-2\n(10m)', 'Dynamic World\nV1 (10m)'], fontsize=8.5)
    ax1.set_ylim(0, 92)
    ax1.set_ylabel('Skor (%) / Kappa x 100', fontsize=9, fontweight='bold')
    ax1.set_title('(a) Perbandingan Akurasi Uji Validasi (n = 247)', fontsize=9.8, fontweight='bold')
    ax1.legend(loc='upper right', fontsize=8)
    ax1.grid(axis='y', linestyle='--', alpha=0.45)

    # Confusion Matrix Heatmap RF S2
    im = ax2.imshow(CM_RF_S2, cmap='YlGnBu')
    ax2.set_xticks(np.arange(7))
    ax2.set_yticks(np.arange(7))
    ax2.set_xticklabels(CLASS_SHORT, rotation=32, ha='right', fontsize=8)
    ax2.set_yticklabels(CLASS_SHORT, fontsize=8)
    ax2.set_xlabel('Kelas Prediksi (RF Sentinel-2)', fontsize=9, fontweight='bold')
    ax2.set_ylabel('Kelas Referensi (Validasi)', fontsize=9, fontweight='bold')
    ax2.set_title('(b) Confusion Matrix RF Sentinel-2 (OA = 66,40%, κ = 0,594)', fontsize=9.8, fontweight='bold')

    thresh = CM_RF_S2.max() / 2.0
    for i in range(7):
        for j in range(7):
            val = CM_RF_S2[i, j]
            col = 'white' if val > thresh else '#0F172A'
            weight = 'bold' if i == j or val > 0 else 'normal'
            ax2.text(j, i, str(val), ha='center', va='center', color=col, fontsize=8.5, fontweight=weight)

    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'fig_perbandingan_akurasi.png'), dpi=220, bbox_inches='tight')
    plt.close()


def make_lulc_area_chart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.0), dpi=220,
                                   gridspec_kw={'width_ratios': [1.2, 1.0]})

    x = np.arange(7)
    w = 0.26
    b19 = ax1.bar(x - w, [v / 1000 for v in RF_S2_AREA['2019']], width=w, label='2019', color='#2E7D32')
    b21 = ax1.bar(x,     [v / 1000 for v in RF_S2_AREA['2021']], width=w, label='2021', color='#F59E0B')
    b24 = ax1.bar(x + w, [v / 1000 for v in RF_S2_AREA['2024']], width=w, label='2024', color='#DC2626')

    for bar in b19:
        ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.6,
                 f'{bar.get_height():.1f}', ha='center', fontsize=6.8, rotation=90)
    for bar in b24:
        ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.6,
                 f'{bar.get_height():.1f}', ha='center', fontsize=6.8, rotation=90, fontweight='bold', color='#991B1B')

    ax1.set_xticks(x)
    ax1.set_xticklabels(CLASS_SHORT, rotation=22, ha='right', fontsize=8.2)
    ax1.set_ylabel('Luas (Ribu Hektar)', fontsize=9.2, fontweight='bold')
    ax1.set_ylim(0, 58)
    ax1.set_title('(a) Dinamika Luas LULC RF Sentinel-2 (2019–2024)', fontsize=9.8, fontweight='bold')
    ax1.legend(loc='upper right', fontsize=8.5)
    ax1.grid(axis='y', linestyle='--', alpha=0.45)

    # Perbandingan 3 metode pada tahun 2024
    brf = ax2.bar(x - w, [v / 1000 for v in RF_S2_AREA['2024']], width=w, label='RF Sentinel-2 (10m)', color='#2563EB')
    bl8 = ax2.bar(x,     [v / 1000 for v in L8_2024_AREA], width=w, label='RF Landsat 8/9 (30m)', color='#059669')
    bdw = ax2.bar(x + w, [v / 1000 for v in DW_2024_AREA], width=w, label='Dynamic World V1 (10m)', color='#9333EA')

    ax2.set_xticks(x)
    ax2.set_xticklabels(CLASS_SHORT, rotation=22, ha='right', fontsize=8.2)
    ax2.set_ylabel('Luas Tahun 2024 (Ribu Hektar)', fontsize=9.2, fontweight='bold')
    ax2.set_ylim(0, 128)
    ax2.set_title('(b) Perbandingan Estimasi Luas 2024 Antar Metode', fontsize=9.8, fontweight='bold')
    ax2.legend(loc='upper right', fontsize=8)
    ax2.grid(axis='y', linestyle='--', alpha=0.45)

    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'fig_luas_lulc_2019_2024.png'), dpi=220, bbox_inches='tight')
    plt.close()


def make_change_detection_chart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.6), dpi=220,
                                   gridspec_kw={'width_ratios': [1.0, 1.35]})

    # Panel (a): Ringkasan Perubahan Kritis
    crit_labels = ['Area Stabil\n(Tidak Berubah)', 'Total Area\nBerubah', 'Deforestasi\n(Hutan -> Non-Hutan)', 'Urbanisasi\n(Non-Terbangun -> Terbangun)']
    crit_vals = [70633.35, 83861.91, 23700.61, 5490.20]
    crit_cols = ['#16A34A', '#EA580C', '#991B1B', '#DC2626']

    bars = ax1.barh(crit_labels[::-1], [v / 1000 for v in crit_vals[::-1]], color=crit_cols[::-1], height=0.55)
    for bar, v in zip(bars, crit_vals[::-1]):
        ax1.text(bar.get_width() + 1.2, bar.get_y() + bar.get_height() / 2,
                 f'{v:,.2f} ha', va='center', fontsize=8.2, fontweight='bold', color='#0F172A')

    ax1.set_xlim(0, 122)
    ax1.set_xlabel('Luas (Ribu Hektar)', fontsize=9, fontweight='bold')
    ax1.set_title('(a) Ringkasan Perubahan Kritis 2019 -> 2024', fontsize=9.8, fontweight='bold')
    ax1.grid(axis='x', linestyle='--', alpha=0.45)

    # Panel (b): Top Aliran Konversi Lahan (ha)
    flows = [
        ('Pertanian -> Tanah Terbuka', 12783.19, '#A59B8F'),
        ('Semak -> Tanah Terbuka', 10904.27, '#A59B8F'),
        ('Hutan -> Lahan Pertanian', 9166.24, '#E49635'),
        ('Semak -> Lahan Pertanian', 7140.66, '#E49635'),
        ('Hutan -> Semak Belukar', 6542.53, '#88B053'),
        ('Hutan -> Tanah Terbuka', 5395.88, '#991B1B'),
        ('Hutan -> Lahan Terbangun', 2050.14, '#DC2626'),
        ('Semak -> Lahan Terbangun', 2043.81, '#DC2626'),
    ]
    f_labels = [f[0] for f in flows][::-1]
    f_vals = [f[1] for f in flows][::-1]
    f_cols = [f[2] for f in flows][::-1]

    bars2 = ax2.barh(f_labels, f_vals, color=f_cols, height=0.62)
    for bar, v in zip(bars2, f_vals):
        ax2.text(v + 200, bar.get_y() + bar.get_height() / 2,
                 f'{v:,.2f} ha', va='center', fontsize=7.8, fontweight='bold', color='#0F172A')

    ax2.set_xlim(0, 15800)
    ax2.set_xlabel('Luas Konversi (Hektar)', fontsize=9, fontweight='bold')
    ax2.set_title('(b) Jalur Konversi Lahan Terbesar (2019 -> 2024)', fontsize=9.8, fontweight='bold')
    ax2.grid(axis='x', linestyle='--', alpha=0.45)

    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, 'fig_transisi_perubahan.png'), dpi=220, bbox_inches='tight')
    plt.close()


if __name__ == '__main__':
    make_flowchart()
    make_aoi_diagram()
    make_spectral_indices_chart()
    make_feature_importance_chart()
    make_accuracy_and_cm_chart()
    make_lulc_area_chart()
    make_change_detection_chart()
    print('Generated 7 assets in:', ASSETS_DIR)
