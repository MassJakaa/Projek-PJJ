# Penginderaan Jarak Jauh — Projek UTS & Projek UAS
**Semester Gasal 2026/2027**  
**Program Studi S1 Informatika – Fakultas Teknik Industri – UPN "Veteran" Yogyakarta**

---

## 👤 Identitas Mahasiswa & Mata Kuliah
* **Nama Mahasiswa:** Rafi Dzaka Pratama Putra
* **NIM:** 123240104
* **Kelas / Plug:** Informatika B (IF-B)
* **Mata Kuliah:** Penginderaan Jarak Jauh (123210553 / 3 SKS)
* **Dosen Penguji:** Budi Santosa, S.Si., M.T.
* **Artikel Jurnal Acuan:**  
  *Dynamic World, Near real-time global 10 m land use land cover mapping*  
  Christopher F. Brown et al. (Nature *Scientific Data*, Vol. 9, Art. 251, 2022. DOI: `10.1038/s41597-022-01307-4`).

---

## 📁 Struktur Direktori & Berkas

```text
Penginderaan Jarak Jauh/
│
├── README.md                                                  # Dokumentasi struktur repository
├── .gitignore                                                 # Aturan pengabaian berkas sementara
│
├── referensi/                                                 # Jurnal acuan utama (digunakan di UTS & UAS)
│   └── s41597-022-01307-4.pdf                                 # Jurnal Asli Nature Scientific Data (17 Hal)
│
├── UTS/                                                       # Projek UTS (ETS): Analisis Kritis Jurnal Dynamic World
│   ├── Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.pdf   # Dokumen PDF Laporan Resmi (8 Halaman termasuk Cover)
│   ├── Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.docx  # Dokumen Microsoft Word (Siap Edit, Layout Identik)
│   ├── Naskah_Video_Presentasi_ETS_PJJ.md                     # Naskah Lengkap Take Video Presentasi (Speaking Script)
│   ├── Naskah_Video_Presentasi_ETS_PJJ.docx                   # Naskah Presentasi Format Word / Teleprompter
│   ├── Naskah_Video_Presentasi_ETS_PJJ.pdf                    # Naskah Presentasi Format PDF
│   ├── Video.pdf                                              # Berkas tautan video presentasi UTS
│   ├── assets/                                                # Aset gambar, logo, dan diagram
│   │   ├── logo_upn.png
│   │   ├── flowchart_metodologi_dynamic_world_compact.png
│   │   ├── flowchart_metodologi_dynamic_world.png
│   │   ├── dw_model_arch.png
│   │   └── image1.png
│   ├── preview/                                               # Pratinjau render halaman 1–8 (PNG)
│   └── scripts/                                               # Script otomatisasi Python laporan UTS
│       ├── generate_8pages_upn_report.py
│       └── archive/
│
└── UAS/                                                       # Projek UAS: Replikasi & Pengembangan Dynamic World (IKN & Sepaku)
    ├── PROPOSAL_PROJEK_PJJ.md                                 # Tahap 1: Proposal projek (Markdown)
    ├── Proposal_Projek_PJJ_IKN.pdf                            # Tahap 1: Proposal resmi (PDF 2 Halaman)
    ├── Proposal_Projek_PJJ_IKN.docx                           # Tahap 1: Proposal resmi (Microsoft Word)
    ├── GEE_LULC_IKN_Script.js                                 # Tahap 2–3: Script GEE (S2 + L8/9 + Dynamic World + RF)
    ├── PANDUAN_LAYOUT_QGIS.md                                 # Panduan kartografi QGIS Print Layout untuk GeoTIFF GEE
    ├── LAPORAN_AKHIR_PJJ.md                                   # Tahap 4: Laporan akhir projek (Markdown)
    ├── Laporan_Akhir_Projek_PJJ_IKN.pdf                       # Tahap 4: Laporan akhir projek (PDF 8 Halaman)
    ├── Laporan_Akhir_Projek_PJJ_IKN.docx                      # Tahap 4: Laporan akhir projek (Microsoft Word)
    ├── Presentasi_Projek_UAS_PJJ.pptx                         # Slide presentasi kelompok 6 presenter (12 Slide 16:9)
    ├── NASKAH_VIDEO_PRESENTASI_UAS_PJJ.md                     # Naskah video presentasi kelompok (Markdown)
    ├── Naskah_Video_Presentasi_UAS_PJJ.docx                   # Naskah video presentasi kelompok (Word/Teleprompter)
    ├── Naskah_Video_Presentasi_UAS_PJJ.pdf                    # Naskah video presentasi kelompok (PDF 4 Halaman)
    ├── assets/                                                # Grafik & diagram kuantitatif (7 figur PNG 300 DPI)
    │   ├── fig_aoi_diagram.png
    │   ├── fig_flowchart_uas.png
    │   ├── fig_indeks_spektral.png
    │   ├── fig_feature_importance.png
    │   ├── fig_perbandingan_akurasi.png
    │   ├── fig_luas_lulc_2019_2024.png
    │   └── fig_transisi_perubahan.png
    ├── maps/                                                  # Direktori ekspor peta tematik QGIS Print Layout (300 DPI)
    └── scripts/                                               # Script Python generator grafik, dokumen & PPTX
        ├── generate_uas_assets.py
        ├── generate_proposal_docs.py
        ├── generate_laporan_docs.py
        ├── generate_pptx.py
        └── generate_naskah_video.py
```

---

## 🛰️ Projek UAS — Replikasi & Pengembangan Dynamic World (IKN & Sepaku, 2019–2024)

* **Anggota Kelompok (6 Mahasiswa — Informatika B):**
  1. Rafi Dzaka Pratama Putra / Jaka (`123240104`) — Slide 1–2
  2. Affan — Slide 3–4
  3. Atallah — Slide 5–6
  4. Fiernaz — Slide 7–8
  5. Hisyam — Slide 9–10
  6. Nabil — Slide 11–12
* **Berkas Utama:**
  * [`UAS/Proposal_Projek_PJJ_IKN.pdf`](UAS/Proposal_Projek_PJJ_IKN.pdf) ([`.docx`](UAS/Proposal_Projek_PJJ_IKN.docx) / [`.md`](UAS/PROPOSAL_PROJEK_PJJ.md)) — Proposal projek Tahap 1
  * [`UAS/GEE_LULC_IKN_Script.js`](UAS/GEE_LULC_IKN_Script.js) — Script Google Earth Engine (JavaScript)
  * [`UAS/PANDUAN_LAYOUT_QGIS.md`](UAS/PANDUAN_LAYOUT_QGIS.md) — Panduan simbologi & layout peta tematik QGIS
  * [`UAS/Laporan_Akhir_Projek_PJJ_IKN.pdf`](UAS/Laporan_Akhir_Projek_PJJ_IKN.pdf) ([`.docx`](UAS/Laporan_Akhir_Projek_PJJ_IKN.docx) / [`.md`](UAS/LAPORAN_AKHIR_PJJ.md)) — Laporan Akhir Projek
  * [`UAS/Presentasi_Projek_UAS_PJJ.pptx`](UAS/Presentasi_Projek_UAS_PJJ.pptx) & [`UAS/Naskah_Video_Presentasi_UAS_PJJ.pdf`](UAS/Naskah_Video_Presentasi_UAS_PJJ.pdf) — Slide & naskah video presentasi kelompok
* **Wilayah Kajian (AOI):** Kawasan Ibu Kota Nusantara (IKN) & Kecamatan Sepaku, Kabupaten Penajam Paser Utara (`116.55°E–116.90°E`, `0.82°S–1.18°S`, luas `1.557,67 km²` / `155.767,18 ha`)
* **Rentang Waktu:** 2019, 2021, 2024 (komposit musim kemarau April–Oktober)
* **Data & Platform:** Sentinel-2 L2A Harmonized (*Cloud Score+* + SCL), Landsat 8/9 C2 L2 (`QA_PIXEL`), dan `GOOGLE/DYNAMICWORLD/V1` di Google Earth Engine + layout peta di QGIS
* **Metode:** Replikasi `GOOGLE/DYNAMICWORLD/V1` (masking label 8) + pengembangan klasifikasi Random Forest lokal (60 trees) dengan 5 indeks spektral (`NDVI`, `NDWI`, `NDBI`, `NBR`, `SAVI`), *stratified split* 70/30 bebas *spatial leakage* (`399` piksel latih / `247` piksel validasi), serta *post-classification change detection*.

### Cara Menjalankan Script GEE & Reproduksi Dokumen (UAS)
1. Buka [Google Earth Engine Code Editor](https://code.earthengine.google.com).
2. Buat 7 layer titik/poligon *Geometry Imports* (`fc_air`, `fc_hutan`, `fc_semak`, `fc_pertanian`, `fc_terbangun`, `fc_terbuka`, `fc_basah`), salin isi [`UAS/GEE_LULC_IKN_Script.js`](UAS/GEE_LULC_IKN_Script.js), lalu klik **Run**.
3. Ekspor file GeoTIFF dari tab **Tasks** GEE, tata ulang di QGIS Print Layout sesuai [`UAS/PANDUAN_LAYOUT_QGIS.md`](UAS/PANDUAN_LAYOUT_QGIS.md), lalu simpan PNG peta ke `UAS/maps/`.
4. Jalankan ulang script di [`UAS/scripts/`](UAS/scripts/) untuk menyisipkan peta QGIS ke laporan `.docx`/`.pdf` dan slide `.pptx`.

---

## 📄 Projek UTS — Analisis Kritis Jurnal Ilmiah

* **Berkas Utama:**
  * [`UTS/Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.pdf`](UTS/Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.pdf) & [`.docx`](UTS/Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.docx)
  * [`UTS/Naskah_Video_Presentasi_ETS_PJJ.md`](UTS/Naskah_Video_Presentasi_ETS_PJJ.md), [`.docx`](UTS/Naskah_Video_Presentasi_ETS_PJJ.docx), [`.pdf`](UTS/Naskah_Video_Presentasi_ETS_PJJ.pdf)
  * [`UTS/Video.pdf`](UTS/Video.pdf)

### Petunjuk Menjalankan Script Pembuat Laporan UTS
Jika ingin memodifikasi teks dan menghasilkan ulang berkas PDF & DOCX secara otomatis:

```bash
python UTS/scripts/generate_8pages_upn_report.py
```

Luaran PDF dan DOCX akan diperbarui di dalam folder [`UTS/`](UTS/) dengan presisi tepat 8 halaman.
