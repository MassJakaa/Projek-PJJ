# PANDUAN LAYOUT PETA TEMATIK DI QGIS
## Projek UAS Penginderaan Jarak Jauh — Kawasan IKN & Sepaku (2019–2024)

Panduan ini menjelaskan langkah mengubah raster GeoTIFF hasil ekspor Google Earth Engine (folder Google Drive `PJJ_IKN_LULC`) menjadi peta tematik standar kartografi di **QGIS**.

---

## 1. Unduh Raster dari Google Drive
1. Di GEE Code Editor, buka tab **Tasks** (pojok kanan atas) → klik **RUN** pada layer yang dibutuhkan:
   * **Citra RGB:** `S2_RGB_IKN_2019`, `S2_RGB_IKN_2024`
   * **Peta LULC Random Forest:** `RF_S2_LULC_IKN_2019`, `RF_S2_LULC_IKN_2021`, `RF_S2_LULC_IKN_2024`, `RF_L8_LULC_IKN_2024`
   * **Peta LULC Dynamic World:** `DW_LULC_IKN_2019`, `DW_LULC_IKN_2024`
   * **Indeks Spektral & Change Detection:** `S2_NDVI_IKN_2019`, `S2_NDVI_IKN_2024`, `S2_NDBI_IKN_2024`, `Deforestation_2019_2024`, `Urbanization_2019_2024`
2. Setelah status berubah **Completed** (ikon centang biru), buka Google Drive → folder `PJJ_IKN_LULC` → download file `.tif` dan simpan di folder lokal (misalnya `UAS/qgis_data/`).

---

## 2. Pengaturan Simbologi Raster di QGIS

### A. Peta Klasifikasi LULC (`RF_S2_LULC_*`, `DW_LULC_*`, `RF_L8_LULC_*`)
1. Drag & drop file `.tif` ke kanvas QGIS (atau menu **Layer → Add Layer → Add Raster Layer**).
2. Klik kanan layer → **Properties → Symbology**.
3. Pada **Render type**, pilih **`Paletted/Unique values`**.
4. Klik tombol **Classify**, lalu sesuaikan warna (Hex) dan label tiap nilai agar seragam dengan script GEE:

| Value | Label Legenda | Kode Hex Warna |
|---|---|---|
| `0` | Badan Air | `#419BDF` |
| `1` | Hutan / Pohon | `#397D49` |
| `2` | Semak Belukar | `#88B053` |
| `3` | Vegetasi Basah / Mangrove | `#7A87C6` |
| `4` | Lahan Pertanian | `#E49635` |
| `5` | Lahan Terbangun | `#C4281B` |
| `6` | Tanah Terbuka | `#A59B8F` |

5. Klik **Apply → OK**. *(Tip: klik kanan layer → **Styles → Copy Style** lalu **Paste Style** ke raster tahun lainnya agar warnanya konsisten!)*

### B. Peta Indeks Spektral (`S2_NDVI_IKN_*` dan `S2_NDBI_IKN_2024`)
1. **Properties → Symbology → Render type:** pilih **`Singleband pseudocolor`**.
2. Untuk **NDVI:** Min = `-0.1`, Max = `0.85`, Color ramp = **`RdYlGn`** (merah untuk non-vegetasi, kuning untuk jarang, hijau tua untuk vegetasi lebat).
3. Untuk **NDBI:** Min = `-0.4`, Max = `0.35`, Color ramp = **`RdYlGn`** lalu centang **Invert Color Ramp** (merah untuk lahan terbangun/terbuka, hijau untuk vegetasi).

### C. Peta Change Detection (`Deforestation_2019_2024` & `Urbanization_2019_2024`)
1. Jadikan `S2_RGB_IKN_2024` (atau `OpenStreetMap` dari **XYZ Tiles**) sebagai basemap latar di lapisan paling bawah.
2. Pada layer `Deforestation_2019_2024` / `Urbanization_2019_2024`:
   * **Render type:** `Paletted/Unique values` → **Classify**.
   * Nilai `0` (tidak berubah): klik ganda kolom warna → turunkan **Opacity menjadi 0%** (transparan) atau hapus baris `0`.
   * Nilai `1`: beri warna merah tua **`#8B0000`** (Deforestasi) atau merah-oranye **`#FF4500`** (Urbanisasi).

---

## 3. Membuat Peta Siap Cetak dengan Print Layout
1. Buka **Project → New Print Layout**, beri nama misalnya `Layout_LULC_IKN`.
2. Atur ukuran kertas A4 **Landscape** (klik kanan kanvas → **Page Properties**).
3. Tambahkan komponen wajib kartografi (toolbar kiri):
   * **Add Map:** gambar frame peta utama → atur skala & posisi AOI (`116,55°E–116,90°E, 0,82°S–1,18°S`).
   * **Grid Koordinat:** di tab **Item Properties** peta → **Grids → + → Modify Grid**:
     * Interval `X = 0.05`, `Y = 0.05` (derajat), aktifkan **Draw Coordinates** (format *Decimal with Suffix* atau *Degree Minute*).
   * **Add Scale Bar:** di bawah peta, satuan **Kilometers** (`km`).
   * **Add North Arrow:** arah utara di pojok kanan atas peta.
   * **Add Legend:** matikan **Auto update**, hapus layer yang tidak perlu, tampilkan label kelas bersih.
   * **Add Label (Judul & Sumber):** contoh judul `PETA PERUBAHAN TUTUPAN LAHAN KAWASAN IKN & SEPAKU (2019–2024)`, sumber data `Sentinel-2 L2A, Landsat 8/9, Dynamic World V1 (GEE)`, penyusun `Kelompok PJJ IF-B UPN "Veteran" Yogyakarta`.
   * *(Opsional)* **Add Map (Inset):** peta Kalimantan Timur kecil di pojok kanan untuk menunjukkan lokasi kotak AOI.

---

## 4. Ekspor Peta & Integrasi Otomatis ke Laporan Akhir
Ekspor layout sebagai gambar **PNG 300 DPI** (**Layout → Export as Image**) dan simpan ke folder `UAS/maps/` dengan nama berikut:

| Nama File Target di `UAS/maps/` | Isi Peta Layout |
|---|---|
| `peta_1_komposit_rgb.png` | Perbandingan Citra Komposit RGB Sentinel-2 Tahun 2019 vs 2024 |
| `peta_2_indeks_ndvi_ndbi.png` | Peta Indeks Spektral NDVI (2019 vs 2024) & NDBI (2024) |
| `peta_3_lulc_rf_s2.png` | Peta Klasifikasi LULC Random Forest Sentinel-2 (2019, 2021, 2024) |
| `peta_4_perbandingan_dw_rf.png` | Perbandingan Klasifikasi LULC 2024: Dynamic World V1 vs RF S2 vs RF L8/9 |
| `peta_5_change_detection.png` | Peta Change Detection: Deforestasi & Urbanisasi Kawasan IKN (2019–2024) |

> [!TIP]
> Setelah file `peta_1_*.png` s/d `peta_5_*.png` ditaruh di folder `UAS/maps/`, jalankan ulang perintah:
> ```bash
> python UAS/scripts/generate_laporan_docs.py
> python UAS/scripts/generate_pptx.py
> ```
> maka seluruh peta hasil layout QGIS otomatis masuk ke `Laporan_Akhir_Projek_PJJ_IKN.pdf/.docx` dan `Presentasi_Projek_UAS_PJJ.pptx`!
