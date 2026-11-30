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
└── UAS/                                                       # Projek UAS: Replikasi & Pengembangan Dynamic World (IKN & PPU)
    ├── PROPOSAL_PROJEK_PJJ.md                                 # Tahap 1: Proposal singkat (AOI IKN & PPU, 2019–2024)
    ├── GEE_LULC_IKN_Script.js                                 # Tahap 2–3: Script GEE (S2 + L8/9 + Dynamic World + RF)
    └── LAPORAN_AKHIR_PJJ.md                                   # Tahap 4: Laporan akhir projek analisis perubahan LULC
```

---

## 🛰️ Projek UAS — Replikasi & Pengembangan Dynamic World (IKN & PPU, 2019–2024)

* **Berkas Utama:**
  * [`UAS/PROPOSAL_PROJEK_PJJ.md`](UAS/PROPOSAL_PROJEK_PJJ.md) — Proposal singkat Tahap 1
  * [`UAS/GEE_LULC_IKN_Script.js`](UAS/GEE_LULC_IKN_Script.js) — Script Google Earth Engine (JavaScript)
  * [`UAS/LAPORAN_AKHIR_PJJ.md`](UAS/LAPORAN_AKHIR_PJJ.md) — Laporan Akhir Projek
* **Wilayah Kajian (AOI):** Kawasan Ibu Kota Nusantara (IKN) & Kabupaten Penajam Paser Utara, Kalimantan Timur (`116.35°E–117.10°E`, `0.70°S–1.40°S`)
* **Rentang Waktu:** 2019, 2021, 2024 (komposit April–Oktober)
* **Data & Platform:** Sentinel-2 L2A Harmonized, Landsat 8/9 C2 L2, Dynamic World V1 di Google Earth Engine
* **Metode:** Replikasi `GOOGLE/DYNAMICWORLD/V1` + pengembangan klasifikasi Random Forest lokal (150 trees) dengan indeks spektral (`NDVI`, `NDWI`, `NDBI`, `NBR`, `SAVI`) serta *post-classification change detection*.

### Cara Menjalankan Script GEE (UAS)
1. Buka [Google Earth Engine Code Editor](https://code.earthengine.google.com).
2. Salin isi [`UAS/GEE_LULC_IKN_Script.js`](UAS/GEE_LULC_IKN_Script.js) ke editor baru, lalu klik **Run**.
3. Sesuaikan titik sampel latih (*training points*) di Bagian 6 sesuai basemap resolusi tinggi bila diperlukan, lalu catat hasil statistik luasan dan akurasi ke [`UAS/LAPORAN_AKHIR_PJJ.md`](UAS/LAPORAN_AKHIR_PJJ.md).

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
