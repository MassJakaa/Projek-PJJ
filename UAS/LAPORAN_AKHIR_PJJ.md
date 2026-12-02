# LAPORAN AKHIR PROJEK (UAS)
# PENGINDERAAN JARAK JAUH

---

## ANALISIS PERUBAHAN TUTUPAN LAHAN (LULC) DI KAWASAN IBU KOTA NUSANTARA (IKN) DAN SEPAKU, KABUPATEN PENAJAM PASER UTARA TAHUN 2019–2024 BERBASIS SENTINEL-2, LANDSAT 8/9, DYNAMIC WORLD V1, DAN RANDOM FOREST

---

> [!IMPORTANT]
> **Mata Kuliah:** Penginderaan Jarak Jauh (123210553 / 3 SKS)  
> **Dosen Pengampu:** Budi Santosa, S.Si., M.T.  
> **Program Studi:** Informatika — Fakultas Teknik Industri — UPN "Veteran" Yogyakarta  
> **Tema Projek:** Replikasi dan Pengembangan Alur Kerja Analisis Spasial Berbasis Citra Satelit  
> **Jurnal Referensi:** Brown et al. (2022) — *Dynamic World*, *Scientific Data* (Nature Portfolio)  
> **DOI:** [https://doi.org/10.1038/s41597-022-01307-4](https://doi.org/10.1038/s41597-022-01307-4)

### Anggota Kelompok
1. **Rafi Dzaka Pratama Putra (Jaka)** — NIM `123240104`
2. **Affan** — NIM *(Lengkapi NIM)*
3. **Atallah** — NIM *(Lengkapi NIM)*
4. **Fiernaz** — NIM *(Lengkapi NIM)*
5. **Hisyam** — NIM *(Lengkapi NIM)*
6. **Nabil** — NIM *(Lengkapi NIM)*

---

## ABSTRAK

Pembangunan Ibu Kota Nusantara (IKN) di Kecamatan Sepaku, Kabupaten Penajam Paser Utara, Kalimantan Timur, sejak penetapannya pada tahun 2019 telah memicu transformasi tutupan lahan (*Land Use and Land Cover* / LULC) yang berlangsung sangat cepat. Penelitian ini mereplikasi sekaligus mengembangkan alur kerja klasifikasi LULC dari jurnal *Dynamic World* (Brown et al., 2022) pada area kajian terfokus seluas **1.557,67 km²** (**155.767,18 ha**) yang mencakup Kawasan Inti Pusat Pemerintahan (KIPP) IKN, Kecamatan Sepaku, Bendungan Sepaku Semoi, hingga pesisir utara Teluk Balikpapan selama tiga epoch musim kemarau (**2019, 2021, dan 2024**). Data citra multi-sensor **Sentinel-2 L2A** (10 m) dengan *masking* **Cloud Score+** (`cs >= 0,50`) + SCL dan **Landsat 8/9 C2 L2** (30 m) dengan `QA_PIXEL` diproses di **Google Earth Engine (GEE)** serta diperkaya dengan lima indeks spektral (**NDVI, NDWI McFeeters, NDBI, NBR, SAVI**). Hasil reklasifikasi produk global *Dynamic World V1* (7 kelas) dibandingkan secara *apple-to-apple* terhadap algoritma lokal **Random Forest** (60 pohon) pada 247 piksel validasi terstratifikasi. Hasil menunjukkan **Random Forest Landsat 8/9** mencapai *Overall Accuracy* (OA) tertinggi sebesar **71,26%** ($\kappa = 0,650$), diikuti **Random Forest Sentinel-2** dengan **OA = 66,40%** ($\kappa = 0,594$; *OOB Accuracy* latih = **89,22%**), sementara **Dynamic World V1** mencapai **OA = 46,96%** ($\kappa = 0,341$) akibat kecenderungan mengklasifikasikan semak dan lahan pertanian tropis ke kelas pohon serta keterbatasan liputan bebas awan pada 2019 dan 2021. Analisis tren spektral dan *post-classification change detection* (2019–2024) pada RF Sentinel-2 menunjukkan kenaikan rata-rata **NDBI** dari **-0,277** menjadi **-0,239**, penurunan **Hutan/Pohon** sebesar **-12.832,07 ha (-29,0%)**, lonjakan **Tanah Terbuka** sebesar **+21.738,52 ha (+141,1%)**, peningkatan **Lahan Terbangun** sebesar **+1.926,86 ha (+37,5%)**, serta total deforestasi bruto sebesar **23.700,61 ha** dan urbanisasi sebesar **5.490,20 ha**.

**Kata kunci:** LULC, *Change Detection*, IKN, *Dynamic World*, Random Forest, Sentinel-2, Landsat 8/9, Google Earth Engine, QGIS

---

## BAB I — PENDAHULUAN

### 1.1 Latar Belakang
Pemantauan dinamika tutupan lahan (*Land Use / Land Cover* — LULC) secara akurat dan berkala merupakan komponen kunci dalam pengelolaan tata ruang, inventarisasi sumber daya hutan, estimasi cadangan karbon, serta mitigasi dampak pembangunan infrastruktur (Anderson et al., 1976; Brown et al., 2022). Sebelumnya, produk peta tutupan lahan global seperti MODIS MCD12Q1 (500 m) atau ESA CCI (300 m) dirilis secara tahunan dengan resolusi spasial kasar sehingga sulit menangkap perubahan berskala lokal seperti pembukaan lahan konstruksi atau permukiman baru.

Di Indonesia, transformasi lanskap paling intensif dalam lima tahun terakhir terjadi di **Kecamatan Sepaku, Kabupaten Penajam Paser Utara, Kalimantan Timur**, setelah ditetapkan sebagai lokasi **Ibu Kota Nusantara (IKN)** pada tahun 2019 dan diperkuat melalui Undang-Undang Nomor 3 Tahun 2022. Wilayah yang sebelumnya didominasi hutan tropis sekunder, semak belukar, hutan tanaman industri, serta lahan pertanian masyarakat ini kini mengalami pembukaan lahan (*land clearing*), pembangunan jaringan jalan, kawasan inti pemerintahan (KIPP), serta pengisian Waduk Sepaku Semoi.

Untuk memantau perubahan tersebut secara kuantitatif dan *reproducible*, proyek ini mereplikasi metodologi pemetaan LULC 10 m dari artikel ilmiah **Brown et al. (2022)** (*Dynamic World*) yang menjadi acuan Evaluasi Tengah Semester (ETS), lalu mengembangkannya melalui integrasi multi-sensor (Sentinel-2 dan Landsat 8/9), penambahan lima indeks spektral, klasifikasi lokal berbasis *Random Forest*, uji akurasi komparatif, deteksi perubahan multi-temporal, serta penyusunan peta tematik menggunakan **QGIS**.

### 1.2 Rumusan Masalah
1. Bagaimana dinamika indeks spektral (`NDVI`, `NDWI`, `NDBI`, `NBR`, `SAVI`) dan perubahan luasan 7 kelas tutupan lahan di kawasan IKN & Sepaku pada tahun 2019, 2021, dan 2024?
2. Bagaimana perbandingan performa akurasi (*Overall Accuracy*, *Kappa*, *Producer's/User's Accuracy*) antara produk global **Dynamic World V1** dengan klasifikasi lokal **Random Forest** berbasis **Sentinel-2 (10 m)** dan **Landsat 8/9 (30 m)**?
3. Jalur konversi lahan apa yang mendominasi perubahan tutupan lahan 2019–2024, khususnya terkait laju deforestasi dan urbanisasi kawasan IKN?

### 1.3 Tujuan Penelitian
1. Mengolah komposit citra bebas awan multi-sensor (Sentinel-2 L2A dan Landsat 8/9 C2 L2) beserta lima indeks spektral di Google Earth Engine untuk periode 2019, 2021, dan 2024.
2. Menguji dan membandingkan akurasi klasifikasi *Dynamic World V1* terhadap model *Random Forest* lokal yang dilatih menggunakan data sampel visual terstratifikasi.
3. Mengkuantifikasi perubahan luas, matriks transisi, deforestasi, dan urbanisasi kawasan IKN & Sepaku (2019–2024) serta menyajikannya dalam peta tematik layout QGIS.

---

## BAB II — TINJAUAN PUSTAKA

### 2.1 Jurnal Referensi Utama (*Dynamic World*, Brown et al., 2022)
**Brown et al. (2022)** dalam *Scientific Data* (Nature Portfolio, Vol. 9, Art. 251, DOI: `10.1038/s41597-022-01307-4`) memperkenalkan **Dynamic World V1**, dataset tutupan lahan global beresolusi **10 m** pertama yang dihasilkan secara **Near Real-Time (NRT)** untuk seluruh arsip Sentinel-2 sejak Juni 2015. Sistem ini melatih arsitektur *deep learning* **Fully Convolutional Neural Network (FCNN)** pada lebih dari 24.000 *tile* citra Sentinel-2 (510×510 piksel) yang dianotasi secara padat oleh 70 *annotator* ahli dan non-ahli. Keluaran `GOOGLE/DYNAMICWORLD/V1` mencakup probabilitas 9 kelas LULC (*water, trees, grass, flooded_vegetation, crops, shrub_and_scrub, built, bare, snow_and_ice*) serta band `label` dominan.

Pada bagian *Uncertainties* dalam makalah tersebut, penulis mencatat dua keterbatasan penting: (1) akurasi sangat bergantung pada kualitas *cloud masking* — awan yang lolos kerap salah diklasifikasikan sebagai *Snow & Ice* (kelas `8`) dan bayangan awan sebagai *Water*; (2) kelas campuran seperti *shrub & scrub* dan *crops* memiliki kesepakatan terendah dibanding kelas air, pohon, dan lahan terbangun. Temuan ini menjadi dasar modifikasi kami untuk memfilter `label != 8` di Kalimantan Timur serta membandingkan produk global tersebut dengan klasifikasi lokal terlatih.

### 2.2 Sensor Satelit dan Indeks Spektral
* **Sentinel-2 L2A Harmonized (`COPERNICUS/S2_SR_HARMONIZED`):** Menyediakan reflektan permukaan (*Bottom-of-Atmosphere*) pada 10–20 m untuk band optik-SWIR (`B2–B12`) dengan siklus ulang 5 hari. Pada proyek ini digunakan **Cloud Score+** (`GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED`) bersama band `SCL` untuk menyaring awan dan bayangan awan secara piksel.
* **Landsat 8 OLI & Landsat 9 OLI-2 Collection 2 Level-2:** Menyediakan data reflektan permukaan 30 m (`SR_B2–SR_B7`) dengan *quality assessment* `QA_PIXEL` untuk penyaringan awan, sirius, dan bayangan awan, berfungsi sebagai sensor pembanding multi-resolusi.
* **Lima Indeks Spektral Turunan:**

| Indeks | Rumus (Sentinel-2) | Kegunaan dalam Klasifikasi |
|---|---|---|
| **NDVI** | `(B8 - B4) / (B8 + B4)` | Mengukur kerapatan dan kehijauan kanopi vegetasi |
| **NDWI** | `(B3 - B8) / (B3 + B8)` | Indeks air terbuka (McFeeters, 1996) untuk memisahkan badan air |
| **NDBI** | `(B11 - B8) / (B11 + B8)` | Mengidentifikasi permukaan terbangun dan tanah terbuka kering |
| **NBR** | `(B8 - B12) / (B8 + B12)` | Membedakan vegetasi rapat lembap dengan lahan terbakar/terkupas |
| **SAVI** | `1,5 * (B8 - B4) / (B8 + B4 + 0,5)` | Menekan pengaruh pantulan latar tanah pada vegetasi jarang |

### 2.3 Klasifikasi *Random Forest* dan Uji Akurasi
*Random Forest* (Breiman, 2001) membangun sekumpulan pohon keputusan independen melalui *bootstrap aggregating* (*bagging*) dan pemilihan fitur acak pada setiap percabangan. Metode ini tahan terhadap *noise* multispektral dan efektif menggabungkan band reflektansi dengan indeks spektral (Belgiu & Drăguț, 2016). Evaluasi akurasi dilakukan menggunakan *Confusion Matrix* untuk memperoleh *Overall Accuracy* (OA), koefisien *Kappa* ($\kappa$), *Producer's Accuracy* (PA), dan *User's Accuracy* (UA).

---

## BAB III — METODOLOGI PENELITIAN

### 3.1 Wilayah Kajian dan Rentang Waktu
Wilayah kajian (*Area of Interest* / AOI) dibatasi pada koordinat **`116,55° BT – 116,90° BT`** dan **`0,82° LS – 1,18° LS`** dengan luas presisi **`1.557,67 km²`** (**`155.767,18 ha`**). Cakupan ini meliputi Titik Nol IKN di KIPP Sepaku (`116,709°E, 0,973°S`), Bendungan Sepaku Semoi (`116,840°E, 0,909°S`), koridor mangrove Desa/Sungai Mentawir (`116,771°E, 1,022°S`), dan perairan utara Teluk Balikpapan. Analisis dilakukan pada tiga epoch musim kemarau (**1 April – 31 Oktober**) tahun **2019** (pra-pembangunan), **2021** (persiapan awal), dan **2024** (konstruksi masif).

![Peta Skematis AOI IKN & Sepaku](assets/fig_aoi_diagram.png)

### 3.2 Dokumentasi Parameter Data Citra (Luaran Tahap 2)

| Parameter | Sentinel-2 L2A (`S2_SR_HARMONIZED`) | Landsat 8/9 C2 L2 (`LC08` & `LC09`) | Dynamic World V1 (`GOOGLE/DYNAMICWORLD/V1`) |
|---|---|---|---|
| **Resolusi Spasial** | 10 m (`B2,B3,B4,B8`) & 20 m (`B5,B6,B7,B8A,B11,B12`) | 30 m (`SR_B2` s/d `SR_B7`) | 10 m (berbasis Sentinel-2 L1C) |
| **Resolusi Temporal** | ~5 hari (komposit median Apr–Okt) | ~8–16 hari (L8 pada 2019/2021; L8+L9 pada 2024) | 2–5 hari (agregasi `mode()` Apr–Okt) |
| **Filter & Cloud Mask** | `CLOUDY_PIXEL_PERCENTAGE < 35%`, `Cloud Score+ cs >= 0,50`, `SCL` (hindari 3,8,9,10) | `CLOUD_COVER < 60%`, `QA_PIXEL` bit 1–4 (awan, bayangan, sirius) | Mask `label != 8` (eliminasi artefak awan *Snow & Ice*) |
| **Jumlah Scene (2019)** | **56** scene | **23** scene (Landsat 8) | **73** scene |
| **Jumlah Scene (2021)** | **32** scene | **9** scene (Landsat 8) | **36** scene |
| **Jumlah Scene (2024)** | **16** scene | **33** scene (Landsat 8 + 9) | **30** scene |
| **Jumlah Fitur Input** | **15 fitur** (10 band optik + 5 indeks) | **11 fitur** (6 band optik + 5 indeks) | 9 kelas direklasifikasi menjadi **7 kelas lokal** |

### 3.3 Diagram Alur dan Desain Klasifikasi
![Alur Kerja Projek UAS](assets/fig_flowchart_uas.png)

Seluruh pemrosesan dikodekan secara *reproducible* dalam [GEE_LULC_IKN_Script.js](GEE_LULC_IKN_Script.js). Sembilan kelas asli *Dynamic World* diselaraskan menjadi **7 kelas lokal**: `0 = Badan Air`, `1 = Hutan/Pohon`, `2 = Semak Belukar` (gabungan *grass* + *shrub_and_scrub*), `3 = Vegetasi Basah`, `4 = Lahan Pertanian`, `5 = Lahan Terbangun`, dan `6 = Tanah Terbuka`.

Sampel referensi dibangun melalui **7 layer `Geometry Imports`** hasil digitasi visual pada komposit RGB Sentinel-2 tahun 2024. Untuk mencegah kebocoran spasial (*spatial autocorrelation*) dan batas memori GEE, fitur tiap kelas dipisah secara *stratified* **70% latih / 30% validasi** sebelum ekstraksi piksel dan dibatasi maksimal 80 titik latih serta 50 titik validasi per kelas, menghasilkan total **399 piksel latih** dan **247 piksel validasi** di dalam AOI (Tabel 3.1).

**Tabel 3.1. Distribusi Geometri dan Sampel Piksel per Kelas (Sentinel-2 @ 10 m)**

| ID | Kelas LULC | Total Fitur Input | Fitur Dalam AOI | Piksel Latih | Piksel Validasi |
|---|---|---|---|---|---|
| 0 | Badan Air | 11 | 11 | 8 | 3 |
| 1 | Hutan/Pohon | 13 | 13 | 80 | 50 |
| 2 | Semak Belukar | 7 | 7 | 80 | 50 |
| 3 | Vegetasi Basah | 16 | 16 | 11 | 34 |
| 4 | Lahan Pertanian | 5 | 5 | 80 | 30 |
| 5 | Lahan Terbangun | 9 | 9 | 80 | 50 |
| 6 | Tanah Terbuka | 5 | 3 | 60 | 30 |
| | **Total** | **66** | **64** | **399** | **247** |

Model `ee.Classifier.smileRandomForest` dilatih dengan `numberOfTrees = 60`, `minLeafPopulation = 2`, `bagFraction = 0,632`, `seed = 42` (`variablesPerSplit = 4` untuk S2 dan `3` untuk L8/9). Ketiga model (**RF S2**, **RF L8/9**, dan **Dynamic World V1**) diuji pada himpunan **247 piksel validasi yang sama**, sedangkan statistik luas di Console dihitung pada `STATS_SCALE = 20 m` dan ekspor GeoTIFF untuk layout **QGIS** menggunakan resolusi penuh `10 m` (S2/DW) dan `30 m` (L8/9).

---

## BAB IV — HASIL DAN PEMBAHASAN

### 4.1 Tren Rata-rata Indeks Spektral (2019–2024)
Hasil komputasi rata-rata lima indeks spektral di seluruh AOI menunjukkan sinyal perubahan biofisik yang sejalan dengan tahapan pembangunan IKN (Tabel 4.1 & Gambar 4.1).

**Tabel 4.1. Nilai Rata-rata Indeks Spektral Kawasan IKN & Sepaku (Sentinel-2)**

| Epoch | NDVI | SAVI | NBR | NDBI | NDWI (McFeeters) |
|---|---|---|---|---|---|
| **2019** (Pra-IKN) | 0,7317 | 0,4926 | 0,5722 | -0,2766 | -0,6247 |
| **2021** (Persiapan Awal) | 0,7556 | 0,5071 | 0,5996 | -0,2967 | -0,6467 |
| **2024** (Konstruksi Masif) | **0,7278** | 0,4973 | **0,5366** | **-0,2392** | -0,6312 |

![Tren Indeks Spektral 2019-2024](assets/fig_indeks_spektral.png)

Pada periode 2019–2021, indeks kehijauan (`NDVI` dan `NBR`) sempat meningkat sedikit sebelum konstruksi fisik skala besar dimulai. Sebaliknya, pada 2021–2024 ketika pembangunan KIPP IKN, jalan tol akses, dan *land clearing* dipercepat, rata-rata **`NDVI`** turun dari **0,7556** menjadi **0,7278**, **`NBR`** turun tajam dari **0,5996** menjadi **0,5366**, dan **`NDBI`** naik dari **-0,2967** menjadi **-0,2392** — mengindikasikan bertambahnya permukaan terbuka dan material terbangun di dalam AOI.

### 4.2 *Feature Importance* Random Forest Sentinel-2
Model Random Forest Sentinel-2 mencatat *Out-of-Bag* (OOB) Error sebesar **0,1078** (**89,22%** akurasi internal data latih). Kontribusi ke-15 fitur disajikan pada Gambar 4.2.

![Feature Importance RF S2](assets/fig_feature_importance.png)

Kanal **SWIR-1 (`B11` = 28,85)** dan indeks **`NBR` (27,47)** menempati peringkat teratas, diikuti oleh `B2` (24,38), `B7` (24,29), `B8` (23,91), `B8A` (23,86), dan `B12` (23,43). Dominasi kanal inframerah gelombang pendek (*Short-Wave Infrared* `B11`/`B12`) dan *Red-Edge* (`B5`, `B7`) menunjukkan bahwa informasi kelembapan kanopi dan sifat pantulan tanah kering/material atap sangat menentukan dalam memisahkan hutan tropis, lahan pertanian, tanah terbuka, dan kawasan terbangun.

### 4.3 Perbandingan Uji Akurasi Antar Metode (2024)
Evaluasi *apple-to-apple* terhadap **247 titik validasi** disajikan pada Tabel 4.2, Tabel 4.3, dan Gambar 4.3.

**Tabel 4.2. Ringkasan Uji Akurasi pada Data Validasi (n = 247 Piksel)**

| Metode Klasifikasi | Resolusi | Overall Accuracy (OA) | Kappa ($\kappa$) | Kategori Kesepakatan (Landis & Koch, 1977) |
|---|---|---|---|---|
| **Random Forest Landsat 8/9** | 30 m | **71,26%** | **0,6504** | Baik (*Substantial*) |
| **Random Forest Sentinel-2** | 10 m | **66,40%** | **0,5938** | Sedang–Baik (*Moderate–Substantial*) |
| **Dynamic World V1** | 10 m | **46,96%** | **0,3410** | Lemah (*Fair*) |

**Tabel 4.3. *Confusion Matrix* Random Forest Sentinel-2 (Baris = Referensi, Kolom = Prediksi)**

| Referensi \ Prediksi | Air (0) | Hutan (1) | Semak (2) | Veg. Basah (3) | Pertanian (4) | Terbangun (5) | Tnh. Terbuka (6) | PA (%) | UA (%) |
|---|---|---|---|---|---|---|---|---|---|
| **0. Badan Air** | **3** | 0 | 0 | 0 | 0 | 0 | 0 | 100,0 | 100,0 |
| **1. Hutan/Pohon** | 0 | **29** | 3 | 0 | 15 | 0 | 3 | 58,0 | 69,0 |
| **2. Semak Belukar** | 0 | 7 | **27** | 0 | 0 | 3 | 13 | 54,0 | 71,1 |
| **3. Vegetasi Basah** | 0 | 0 | 0 | **34** | 0 | 0 | 0 | 100,0 | 100,0 |
| **4. Lahan Pertanian** | 0 | 1 | 4 | 0 | **25** | 0 | 0 | 83,3 | 62,5 |
| **5. Lahan Terbangun** | 0 | 1 | 3 | 0 | 0 | **46** | 0 | 92,0 | 62,2 |
| **6. Tanah Terbuka** | 0 | 4 | 1 | 0 | 0 | 25 | **0** | 0,0 | 0,0 |

![Perbandingan Akurasi & Confusion Matrix](assets/fig_perbandingan_akurasi.png)

Terdapat tiga temuan analitis penting dari hasil uji akurasi ini:
1. **Keunggulan Model Lokal (*Random Forest*) dibanding Produk Global (*Dynamic World*):** Baik RF Landsat 8/9 (71,26%) maupun RF Sentinel-2 (66,40%) mengungguli *Dynamic World V1* (46,96%) secara signifikan. Pada matriks konfusi *Dynamic World*, seluruh 50 titik validasi semak belukar, 30 titik pertanian, dan 33 dari 34 titik vegetasi basah diklasifikasikan oleh DW sebagai **Hutan/Pohon (`1`)**, sehingga *User's Accuracy* kelas hutan pada DW turun menjadi hanya `30,49%`. Hal ini mengonfirmasi bahwa model FCNN global *Dynamic World* kesulitan membedakan mozaik kebun rakyat/agroforestri dan belukar tropis Kalimantan dari hutan primer/sekunder.
2. **Alasan *Overall Accuracy* RF S2 (66,40%) Lebih Rendah dari *OOB Accuracy* (89,22%) dan RF L8/9 (71,26%):**
   * **Misklasifikasi Tanah Terbuka vs Lahan Terbangun:** Dari 5 poligon `fc_terbuka`, hanya 3 poligon yang berada di dalam batas AOI, sehingga hanya **1 poligon tunggal (30 titik)** yang menjadi set validasi kelas `6`. Pada poligon uji tersebut, `25/30` piksel diprediksi sebagai `Lahan Terbangun` (pada RF S2) dan `29/30` pada RF L8/9 karena reflektan permukaan kapur/perkerasan proyek IKN sangat mirip dengan beton bangunan terbangun.
   * **Efek Pengambilan Rata-rata Spektral 30 m pada Landsat:** Pada kelas hutan dan pertanian/semak yang memiliki tekstur kanopi heterogen di resolusi 10 m Sentinel-2, resolusi 30 m Landsat 8/9 meredam variabilitas bayangan antar-mahkota pohon, sehingga pada sampel validasi berjumlah terbatas menghasilkan batas pemisah hutan (`9/50` tertukar ke pertanian pada L8 vs `15/50` pada S2) yang sedikit lebih bersih (`PA Pertanian L8 = 96,7%`, `PA Semak L8 = 96,0%`).

### 4.4 Statistik Luas Tutupan Lahan (2019–2024)
Perbandingan luas ketujuh kelas LULC dari hasil RF Sentinel-2 (2019, 2021, 2024), Dynamic World V1 (2019, 2021, 2024), serta RF Landsat 8/9 (2024) ditunjukkan pada Tabel 4.4 dan Gambar 4.4.

**Tabel 4.4. Luas Tutupan Lahan per Kelas pada Kawasan IKN & Sepaku (Hektar)**

| Kelas LULC | RF S2 2019 | RF S2 2021 | RF S2 2024 | Δ RF S2 (19→24) | DW 2019 | DW 2024 | RF L8/9 2024 |
|---|---|---|---|---|---|---|---|
| **0. Badan Air** | 5.568,32 | 5.489,32 | **6.086,06** | **+517,74 (+9,3%)** | 6.093,59 | 6.770,48 | 5.765,14 |
| **1. Hutan/Pohon** | 44.221,43 | 50.292,77 | **31.389,36** | **-12.832,07 (-29,0%)** | 84.797,04 | 115.484,94 | 36.493,33 |
| **2. Semak Belukar** | 36.228,87 | 24.488,70 | **29.285,64** | **-6.943,23 (-19,2%)** | 2.597,04 | 4.340,78 | 31.260,11 |
| **3. Vegetasi Basah** | 1.618,18 | 1.295,13 | **1.636,10** | **+17,92 (+1,1%)** | 405,29 | 301,61 | 1.768,12 |
| **4. Lahan Pertanian** | 46.705,39 | 47.460,16 | **42.086,55** | **-4.618,84 (-9,9%)** | 591,76 | 213,00 | 41.993,14 |
| **5. Lahan Terbangun** | 5.132,84 | 2.726,53 | **7.059,70** | **+1.926,86 (+37,5%)** | 1.216,25 | 3.563,16 | 6.831,35 |
| **6. Tanah Terbuka** | 15.404,42 | 22.550,23 | **37.142,94** | **+21.738,52 (+141,1%)** | 413,18 | 2.837,93 | 30.346,40 |
| **Total Terpetakan** | **154.879,45** | **154.302,84** | **154.686,35** | *(~99,3% AOI)* | **96.114,15** | **133.511,90** | **154.457,59** |

![Perubahan Luas LULC 2019-2024](assets/fig_luas_lulc_2019_2024.png)

Dari Tabel 4.4 terlihat dinamika spasial yang sangat konsisten:
* **Ekspansi Tanah Terbuka & Lahan Terbangun:** Pada RF Sentinel-2, **Tanah Terbuka** melonjak lebih dari dua kali lipat dari **15.404,42 ha** (2019) menjadi **37.142,94 ha** (2024) (`+141,1%`), sedangkan **Lahan Terbangun** bertambah dari **5.132,84 ha** menjadi **7.059,70 ha** (`+37,5%`). Tren serupa juga tertangkap jelas oleh **RF Landsat 8/9 2024** (`6.831,35 ha` terbangun; `30.346,40 ha` tanah terbuka) maupun **Dynamic World V1** (Lahan Terbangun naik hampir **3× lipat** dari `1.216,25 ha` menjadi `3.563,16 ha`, dan Tanah Terbuka naik hampir **7× lipat** dari `413,18 ha` menjadi `2.837,93 ha`).
* **Penurunan Tutupan Hutan & Peningkatan Badan Air:** Kelas **Hutan/Pohon** berkurang neto sebesar **-12.832,07 ha (-29,0%)** seiring pembukaan lahan untuk infrastruktur dan aktivitas pertanian. Sementara itu, **Badan Air** meningkat **+517,74 ha (+9,3%)** yang antara lain dipengaruhi oleh genangan **Bendungan Sepaku Semoi**.
* **Kesenjangan Data Awan pada Dynamic World (2019 & 2021):** Berbeda dengan komposit median Sentinel-2 + *Cloud Score+* yang memetakan >99% luas AOI di seluruh tahun, produk *Dynamic World V1* hanya memiliki piksel bebas awan pada **61,7% AOI** (`96.114,15 ha`) pada 2019 dan **44,1% AOI** (`68.627,26 ha`) pada 2021 (lalu 85,7% pada 2024). Hal ini menegaskan keunggulan alur prapengolahan *Cloud Score+* untuk kawasan tropis berawan tebal seperti Kalimantan.

### 4.5 Analisis *Change Detection* dan Matriks Transisi (2019 → 2024)
Hasil *post-classification change detection* berbasis RF Sentinel-2 disajikan pada Tabel 4.5, Tabel 4.6, dan Gambar 4.5.

**Tabel 4.5. Matriks Transisi Tutupan Lahan 2019 → 2024 RF Sentinel-2 (Hektar)**

| **Dari (2019) \ Ke (2024)** | Air (0) | Hutan (1) | Semak (2) | Veg. Basah (3) | Pertanian (4) | Terbangun (5) | Tnh. Terbuka (6) |
|---|---|---|---|---|---|---|---|
| **0. Badan Air** | **5.427,87** | 29,40 | 4,84 | 71,51 | 0,04 | 23,58 | 0,68 |
| **1. Hutan/Pohon** | 56,31 | **20.444,28** | 6.542,53 | 489,51 | 9.166,24 | **2.050,14** | **5.395,88** |
| **2. Semak Belukar** | 41,33 | 3.370,15 | **12.582,22** | 47,01 | 7.140,66 | **2.043,81** | **10.904,27** |
| **3. Vegetasi Basah** | 287,24 | 229,88 | 57,18 | **987,54** | 4,15 | 28,64 | 5,72 |
| **4. Lahan Pertanian** | 60,70 | 5.863,63 | 4.862,19 | 24,99 | **22.086,90** | **906,48** | **12.783,19** |
| **5. Lahan Terbangun** | 15,22 | 791,97 | 1.295,52 | 6,45 | 944,12 | **1.565,46** | 507,89 |
| **6. Tanah Terbuka** | 36,51 | 656,39 | 3.931,47 | 8,62 | 2.738,32 | **437,55** | **7.539,08** |

**Tabel 4.6. Ringkasan Perubahan Lahan Kritis Kawasan IKN & Sepaku (2019 → 2024)**

| Kategori Perubahan | Luas (ha) | Keterangan Utama |
|---|---|---|
| **Deforestasi Bruto (Hutan → Non-Hutan)** | **23.700,61** | Terbesar ke Pertanian (9.166,24 ha), Semak (6.542,53 ha), Tanah Terbuka (5.395,88 ha), Terbangun (2.050,14 ha) |
| **Urbanisasi Bruto (Non-Terbangun → Terbangun)** | **5.490,20** | Terbesar berasal dari Hutan (2.050,14 ha), Semak Belukar (2.043,81 ha), dan Pertanian (906,48 ha) |
| **Total Area Berubah** | **83.861,91** | 54,28% dari total piksel terklasifikasi di kedua epoch |
| **Total Area Stabil** | **70.633,35** | 45,72% tetap pada kelas yang sama (terbanyak Pertanian 22.086,90 ha & Hutan 20.444,28 ha) |

![Change Detection & Jalur Konversi Lahan](assets/fig_transisi_perubahan.png)

### 4.6 Visualisasi Peta Tematik (Layout QGIS)
> [!NOTE]
> *Peta tematik di bawah disiapkan melalui layout **QGIS** (Print Layout 300 DPI) dari hasil ekspor GeoTIFF Google Earth Engine mengikuti panduan pada [PANDUAN_LAYOUT_QGIS.md](PANDUAN_LAYOUT_QGIS.md).*

1. **Gambar 4.6 — Peta Komposit Citra RGB Sentinel-2 Tahun 2019 vs 2024** (`maps/peta_1_komposit_rgb.png`)
2. **Gambar 4.7 — Peta Indeks Spektral NDVI & NDBI Kawasan IKN** (`maps/peta_2_indeks_ndvi_ndbi.png`)
3. **Gambar 4.8 — Peta Klasifikasi Tutupan Lahan Random Forest Sentinel-2 (2019, 2021, 2024)** (`maps/peta_3_lulc_rf_s2.png`)
4. **Gambar 4.9 — Peta Perbandingan Dynamic World V1 vs Random Forest (2024)** (`maps/peta_4_perbandingan_dw_rf.png`)
5. **Gambar 4.10 — Peta *Change Detection* (Deforestasi & Urbanisasi 2019–2024)** (`maps/peta_5_change_detection.png`)

### 4.7 Keterbatasan Penelitian
1. **Kesamaan Spektral Tanah Konstruksi dan Bangunan:** Pada tahap konstruksi IKN, lahan kupasan berbatu/perkerasan sering memantulkan sinyal tinggi di band `SWIR` dan `Visible` sehingga tertukar dengan kelas `Lahan Terbangun` (terlihat pada 25 dari 30 titik validasi `Tanah Terbuka`).
2. **Sampel Historis Tahun 2019 & 2021:** Pengklasifikasi `rfS2` dilatih menggunakan sampel spektral komposit 2024 dan diterapkan ke citra 2019 serta 2021, sehingga variasi fenologi/atmosfer antar-tahun dapat menyebabkan fluktuasi kelas transisi (misalnya sebagian `Lahan Terbangun` 2019 atau `Tanah Terbuka` terbaca sebagai semak/pertanian pada tahun berbeda).
3. **Keterbatasan Jumlah Fitur Sampel Kelas Minor:** Pada kelas `Tanah Terbuka`, 2 dari 5 poligon input jatuh di luar batas persegi AOI sehingga validasi hanya bertumpu pada 1 poligon (30 titik); sedangkan pada `Badan Air` hanya terdapat 3 titik validasi independen.

---

## BAB V — KESIMPULAN DAN SARAN

### 5.1 Kesimpulan
1. Replikasi dan pengembangan metodologi *Dynamic World* di Google Earth Engine untuk kawasan **IKN & Sepaku (1.557,67 km²)** periode **2019–2024** berhasil dijalankan secara *reproducible* menggunakan kombinasi Sentinel-2 L2A (*Cloud Score+* + SCL), Landsat 8/9 C2 L2, dan 5 indeks spektral (`NDVI`, `NDWI`, `NDBI`, `NBR`, `SAVI`).
2. Pembangunan IKN memicu perubahan lanskap signifikan pada 2019–2024: **Hutan/Pohon** berkurang **-12.832,07 ha (-29,0%)**, **Tanah Terbuka** meningkat tajam **+21.738,52 ha (+141,1%)**, **Lahan Terbangun** bertambah **+1.926,86 ha (+37,5%)**, dengan deforestasi bruto **23.700,61 ha** dan urbanisasi bruto **5.490,20 ha**. Tren ini juga tercermin dari kenaikan rata-rata **NDBI** (`-0,277` ke `-0,239`) dan penurunan **NBR** (`0,572` ke `0,537`).
3. Dalam perbandingan akurasi pada 247 piksel validasi, model lokal **Random Forest Landsat 8/9 (OA = 71,26%; $\kappa = 0,650$)** dan **Random Forest Sentinel-2 (OA = 66,40%; $\kappa = 0,594$; OOB = 89,22%)** jauh mengungguli **Dynamic World V1 (OA = 46,96%; $\kappa = 0,341$)** karena *Dynamic World* cenderung menggeneralisasi semak belukar dan lahan pertanian tropis ke kelas pohon serta memiliki kekosongan data awan hingga 55,9% AOI pada 2021.

### 5.2 Saran Pengembangan
1. Memperbanyak poligon sampel terverifikasi di dalam batas AOI (minimal 10 poligon tersebar per kelas) khususnya untuk `Tanah Terbuka`, `Lahan Pertanian`, dan `Badan Air`, serta menambah sampel validasi khusus untuk epoch 2019.
2. Mengintegrasikan data radar **Sentinel-1 SAR** (VV/VH) dan data tekstur (*GLCM*) atau tinggi kanopi (*GEDI*) untuk membantu memisahkan tanah konstruksi datar dari bangunan bertingkat serta perkebunan sawit dari hutan alam.

---

## DAFTAR PUSTAKA

1. Anderson, J. R., Hardy, E. E., Roach, J. T., & Witmer, R. E. (1976). *A Land Use and Land Cover Classification System for Use with Remote Sensor Data*. USGS Professional Paper 964.
2. Belgiu, M., & Drăguț, L. (2016). Random forest in remote sensing: A review of applications and future directions. *ISPRS Journal of Photogrammetry and Remote Sensing*, 114, 24–31. https://doi.org/10.1016/j.isprsjprs.2016.01.011
3. Breiman, L. (2001). Random forests. *Machine Learning*, 45(1), 5–32.
4. Brown, C. F., Brumby, S. P., Guzder-Williams, B., Birch, T., Brooks Hyde, S., Mazzariello, J., ... & Tait, A. M. (2022). Dynamic World, Near real-time global 10 m land use land cover mapping. *Scientific Data*, 9(1), 251. https://doi.org/10.1038/s41597-022-01307-4
5. Gorelick, N., Hancher, M., Dixon, M., Ilyushchenko, S., Thau, D., & Moore, R. (2017). Google Earth Engine: Planetary-scale geospatial analysis for everyone. *Remote Sensing of Environment*, 202, 18–27.
6. Landis, J. R., & Koch, G. G. (1977). The measurement of observer agreement for categorical data. *Biometrics*, 33(1), 159–174.
7. McFeeters, S. K. (1996). The use of the Normalized Difference Water Index (NDWI) in the delineation of open water features. *International Journal of Remote Sensing*, 17(7), 1425–1432.
8. Olofsson, P., Foody, G. M., Herold, M., Stehman, S. V., Woodcock, C. E., & Wulder, M. A. (2014). Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment*, 148, 42–57.
9. Pasquarella, V. J., Brown, C. F., Czerwinski, W., & Rucklidge, W. J. (2023). Comprehensive quality assessment of optical satellite imagery using weakly supervised video learning in Google Earth Engine (*Cloud Score+*). *Proceedings of the IEEE/CVF CVPR Workshops*.
10. Undang-Undang Nomor 3 Tahun 2022 tentang Ibu Kota Negara. Lembaran Negara Republik Indonesia.
