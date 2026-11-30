# Penginderaan Jarak Jauh — ETS & Tugas Projek LULC (Dynamic World)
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
├── PROPOSAL_PROJEK_PJJ.md                               # [PROJEK] Proposal singkat Tahap 1 (AOI: IKN & PPU, 2019–2024)
├── GEE_LULC_IKN_Script.js                               # [PROJEK] Script Google Earth Engine (S2 + L8/9 + Dynamic World + RF)
├── LAPORAN_AKHIR_PJJ.md                                 # [PROJEK] Laporan akhir projek analisis perubahan LULC
│
├── Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.pdf  # [ETS] Dokumen PDF Laporan Resmi (Tepat 8 Halaman termasuk Cover)
├── Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.docx # [ETS] Dokumen Microsoft Word (Siap Edit, Layout Identik)
├── Naskah_Video_Presentasi_ETS_PJJ.md                    # [ETS] Naskah Lengkap Take Video Presentasi (Speaking Script)
├── Naskah_Video_Presentasi_ETS_PJJ.docx                  # [ETS] Naskah Presentasi Format Word / Teleprompter
├── Naskah_Video_Presentasi_ETS_PJJ.pdf                   # [ETS] Naskah Presentasi Format PDF
├── Video.pdf                                             # [ETS] Berkas pendukung presentasi video
├── s41597-022-01307-4.pdf                                # [LAMPIRAN] Berkas Jurnal Asli Nature Scientific Data (17 Hal)
├── README.md                                             # Berkas dokumentasi struktur folder & petunjuk tugas
│
├── assets/                                               # Aset gambar, logo, dan diagram
│   ├── logo_upn.png                                      # Logo resmi UPN "Veteran" Yogyakarta untuk cover
│   ├── flowchart_metodologi_dynamic_world_compact.png    # Diagram alur metodologi 6 tahap (Gambar 3.1)
│   ├── flowchart_metodologi_dynamic_world.png            # Versi diagram alur resolusi tinggi alternatif
│   └── dw_model_arch.png                                 # Diagram arsitektur model Dynamic World
│
├── preview/                                              # Pratinjau render halaman 1-8 (format PNG)
│   ├── page_1.png                                        # Pratinjau Cover resmi UPN
│   ├── page_2.png                                        # Pratinjau Bab I Pendahuluan
│   ├── page_3.png                                        # Pratinjau Bab II Data PJJ
│   ├── page_4.png                                        # Pratinjau Bab III Metodologi & Flowchart
│   ├── page_5.png                                        # Pratinjau Bab III FCNN & Bab IV Hasil
│   ├── page_6.png                                        # Pratinjau Bab IV Akurasi & Bab V Analisis
│   ├── page_7.png                                        # Pratinjau Bab V Keterbatasan & Saran
│   └── page_8.png                                        # Pratinjau Bab V Kesimpulan & Daftar Pustaka
│
└── scripts/                                              # Script otomatisasi Python
    ├── generate_8pages_upn_report.py                     # Script pembuat dokumen PDF & DOCX 8 halaman
    └── archive/                                          # Arsip script iterasi dan uji coba sebelumnya
```

---

## 🛰️ Tugas Projek: Replikasi & Pengembangan Dynamic World (IKN & PPU, 2019–2024)

* **Wilayah Kajian (AOI):** Kawasan Ibu Kota Nusantara (IKN) & Kabupaten Penajam Paser Utara, Kalimantan Timur (`116.35°E–117.10°E`, `0.70°S–1.40°S`)
* **Rentang Waktu:** 2019, 2021, 2024 (komposit April–Oktober)
* **Data & Platform:** Sentinel-2 L2A Harmonized, Landsat 8/9 C2 L2, Dynamic World V1 di Google Earth Engine
* **Metode:** Replikasi `GOOGLE/DYNAMICWORLD/V1` + pengembangan klasifikasi Random Forest lokal (150 trees) dengan indeks spektral (`NDVI`, `NDWI`, `NDBI`, `NBR`, `SAVI`) serta *post-classification change detection*.

### Cara Menjalankan Script GEE
1. Buka [Google Earth Engine Code Editor](https://code.earthengine.google.com).
2. Salin isi [`GEE_LULC_IKN_Script.js`](GEE_LULC_IKN_Script.js) ke editor baru, lalu klik **Run**.
3. Sesuaikan titik sampel latih (*training points*) di Bagian 6 sesuai basemap resolusi tinggi bila diperlukan, lalu catat hasil statistik luasan dan akurasi ke [`LAPORAN_AKHIR_PJJ.md`](LAPORAN_AKHIR_PJJ.md).

---

## 🚀 Petunjuk Menjalankan Script Pembuat Laporan

Jika ingin memodifikasi teks dan menghasilkan ulang berkas PDF & DOCX secara otomatis:

```bash
python scripts/generate_8pages_upn_report.py
```

Luaran PDF dan DOCX akan langsung diperbarui di direktori root dengan presisi tepat 8 halaman.
