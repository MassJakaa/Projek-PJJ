# PROPOSAL PROJEK AKHIR (UAS) PENGINDERAAN JARAK JAUH
## Analisis Perubahan Tutupan Lahan (LULC) Kawasan Ibu Kota Nusantara (IKN) & Sepaku, Kabupaten Penajam Paser Utara (2019–2024) Berbasis Sentinel-2, Landsat 8/9, Dynamic World V1, dan Random Forest

---

> [!IMPORTANT]
> **Mata Kuliah:** Penginderaan Jarak Jauh (123210553 / 3 SKS)  
> **Dosen Pengampu:** Budi Santosa, S.Si., M.T.  
> **Institusi:** Program Studi Informatika, Fakultas Teknik Industri, UPN "Veteran" Yogyakarta  
> **Tema Projek:** Replikasi dan Pengembangan Alur Kerja Analisis Spasial Berbasis Citra Satelit

### Identitas Anggota Kelompok
1. **Rafi Dzaka Pratama Putra (Jaka)** — NIM `123240104`
2. **Affan** — NIM *(Lengkapi NIM)*
3. **Atallah** — NIM *(Lengkapi NIM)*
4. **Fiernaz** — NIM *(Lengkapi NIM)*
5. **Hisyam** — NIM *(Lengkapi NIM)*
6. **Nabil** — NIM *(Lengkapi NIM)*

---

## 1. Jurnal Referensi Utama

| Atribut | Detail |
|---|---|
| **Judul** | *Dynamic World, Near real-time global 10 m land use land cover mapping* |
| **Penulis** | Christopher F. Brown, Steven P. Brumby, Brookie Guzder-Williams, Tanya Birch, et al. (17 penulis) |
| **Jurnal & Tahun** | *Scientific Data* (Nature Portfolio), Vol. 9, Article No. 251, 2022 |
| **DOI / Tautan** | [https://doi.org/10.1038/s41597-022-01307-4](https://doi.org/10.1038/s41597-022-01307-4) |

### Ringkasan Metodologi Jurnal Acuan
Jurnal *Dynamic World* menyajikan produk pemetaan *Land Use / Land Cover* (LULC) global beresolusi **10 m** secara **Near Real-Time (NRT)** berbasis citra **Sentinel-2 L1C**, model *deep learning* **Fully Convolutional Neural Network (FCNN)** pada **Google Earth Engine (GEE)** + Google Cloud AI Platform, dengan 9 kelas LULC (`water`, `trees`, `grass`, `flooded_vegetation`, `crops`, `shrub_and_scrub`, `built`, `bare`, `snow_and_ice`).

---

## 2. Rencana Wilayah Kajian Baru (Area of Interest / AOI)

* **Lokasi:** Kawasan Inti Ibu Kota Nusantara (IKN) & Kecamatan Sepaku, Kabupaten Penajam Paser Utara hingga pesisir utara Teluk Balikpapan, Kalimantan Timur.
* **Batas Koordinat AOI:** `116,55° BT – 116,90° BT` dan `0,82° LS – 1,18° LS`.
* **Luas Wilayah Kajian:** **`1.557,67 km²`** (`155.767,18 ha`).
* **Titik Referensi Utama:** Titik Nol IKN (`116,709°E, 0,973°S`), Bendungan Sepaku Semoi (`116,840°E, 0,909°S`), dan Desa/Sungai Mentawir (`116,771°E, 1,022°S`).

![Peta Skematis AOI IKN & Sepaku](assets/fig_aoi_diagram.png)

---

## 3. Alasan Pemilihan Wilayah dan Modifikasi / Pengembangan Metodologi

### 3.1 Alasan Pemilihan Wilayah
1. **Transformasi Lahan Ekstrem & Kebijakan Strategis:** Sejak diumumkannya pemindahan ibu kota pada 2019 dan disahkannya UU No. 3 Tahun 2022, kawasan Sepaku (IKN) mengalami perubahan lanskap masif dari hutan, semak belukar, dan pertanian menjadi lahan terbuka konstruksi serta kawasan terbangun.
2. **Representasi Periode *Before–During–Early Operational*:** Rentang **2019–2024** menangkap kondisi sebelum pembangunan (2019), fase persiapan awal (2021), hingga konstruksi masif (2024).
3. **Keragaman 7 Kelas Tutupan Lahan:** AOI mencakup badan air (Teluk Balikpapan & Waduk Sepaku Semoi), hutan tropis, semak belukar, vegetasi basah/mangrove Mentawir, lahan pertanian, lahan terbangun KIPP, dan tanah terbuka (*land clearing*).

### 3.2 Modifikasi dan Pengembangan dari Jurnal Asli

| Aspek | Jurnal Asli (*Dynamic World*, 2022) | Pengembangan Projek Kelompok Ini |
|---|---|---|
| **Cakupan Spasial** | Global (seluruh dunia) | Lokal/regional terfokus: **Kawasan IKN & Sepaku (`1.557,67 km²`)** |
| **Sumber Data** | Sentinel-2 L1C tunggal | **Multi-sensor:** Sentinel-2 L2A (`Cloud Score+` & `SCL`) + Landsat 8/9 C2 L2 (`QA_PIXEL`) |
| **Rentang Waktu** | Snapshot NRT per akuisisi | **Multi-temporal 3 epoch kemarau (Apr–Okt):** **2019, 2021, dan 2024** |
| **Fitur Spektral** | Band optik Sentinel-2 ternormalisasi | Penambahan **5 indeks spektral:** `NDVI`, `NDWI` (McFeeters), `NDBI`, `NBR`, `SAVI` |
| **Algoritma** | FCNN (*Deep Learning* global) | **Perbandingan 3 model:** *Dynamic World V1* (mask `label=8` -> 7 kelas) vs **Random Forest S2 (10m)** vs **Random Forest L8/9 (30m)** |
| **Analisis Lanjutan** | Tidak membahas matriks perubahan antar tahun | **Post-Classification Change Detection (2019→2024):** matriks transisi `7×7`, deteksi **deforestasi** & **urbanisasi** |
| **Validasi & Kartografi** | Benchmark global | Validasi lokal terstratifikasi (70/30 per fitur/poligon) + **layout peta tematik di QGIS** |

---

## 4. Tujuan dan Luaran Projek

1. Menganalisis dinamika tutupan lahan (7 kelas LULC) dan tren 5 indeks spektral di kawasan IKN & Sepaku pada 2019, 2021, dan 2024.
2. Membandingkan akurasi (*Overall Accuracy*, *Kappa*, *Confusion Matrix*) antara *Dynamic World V1* dan *Random Forest* multi-sensor (Sentinel-2 vs Landsat 8/9).
3. Mengkuantifikasi laju deforestasi, urbanisasi, dan jalur konversi lahan (2019→2024).
4. **Luaran:** Proposal (1–2 halaman), script GEE yang *reproducible*, dataset & dokumentasi citra, peta tematik layout **QGIS**, laporan akhir ilmiah, serta slide dan video presentasi kelompok.
