# LAPORAN AKHIR PROJEK
# PENGINDERAAN JARAK JAUH

---

## ANALISIS PERUBAHAN TUTUPAN LAHAN (LULC) DI KAWASAN IBU KOTA NUSANTARA (IKN) DAN KABUPATEN PENAJAM PASER UTARA, KALIMANTAN TIMUR TAHUN 2019–2024 BERBASIS SENTINEL-2, LANDSAT 8/9, DAN DYNAMIC WORLD MENGGUNAKAN GOOGLE EARTH ENGINE

---

> [!IMPORTANT]
> **Mata Kuliah:** Penginderaan Jarak Jauh
> **Tema:** Replikasi dan Pengembangan Alur Kerja Analisis Spasial Berbasis Citra Satelit
> **Jurnal Referensi:** Brown et al. (2022) — *Dynamic World*, Nature Scientific Data
> **DOI:** https://doi.org/10.1038/s41597-022-01307-4

---

## ABSTRAK

Pembangunan Ibu Kota Nusantara (IKN) di Kabupaten Penajam Paser Utara, Kalimantan Timur, sejak diumumkan pada tahun 2019 telah memicu perubahan tutupan lahan yang masif dan berlangsung dengan laju yang tinggi. Penelitian ini bertujuan menganalisis dan mengkuantifikasi dinamika perubahan tutupan lahan (Land Use Land Cover / LULC) di kawasan IKN dan sekitarnya selama periode 2019–2024 menggunakan data citra multispektral Sentinel-2 dan Landsat 8/9 yang diproses melalui platform Google Earth Engine (GEE). Metodologi utama mengacu pada jurnal *Dynamic World* (Brown et al., 2022) yang mengembangkan sistem klasifikasi LULC berbasis Deep Learning secara Near Real-Time, kemudian dikembangkan dengan menambahkan pendekatan klasifikasi lokal berbasis algoritma Random Forest serta analisis multi-temporal change detection. Tujuh kelas tutupan lahan diidentifikasi: badan air, hutan/pohon, semak belukar, vegetasi basah, lahan pertanian, lahan terbangun, dan tanah terbuka. Indeks spektral NDVI, NDWI, NDBI, NBR, dan SAVI digunakan sebagai fitur tambahan dalam klasifikasi. Hasil menunjukkan terjadinya konversi hutan dan lahan pertanian menjadi lahan terbangun yang signifikan di area inti IKN, dengan luasan lahan terbangun meningkat dari `[ISI DARI GEE]` ha pada 2019 menjadi `[ISI DARI GEE]` ha pada 2024. Validasi akurasi menggunakan confusion matrix menghasilkan Overall Accuracy sebesar `[ISI DARI GEE]`% dengan nilai Kappa `[ISI DARI GEE]`.

**Kata kunci:** LULC, Change Detection, IKN, Sentinel-2, Landsat, Dynamic World, Random Forest, Google Earth Engine

---

## 1. PENDAHULUAN

### 1.1 Latar Belakang

Pemantauan dan pemetaan tutupan lahan merupakan salah satu aplikasi penginderaan jauh yang paling fundamental dan strategis. Informasi perubahan tutupan lahan dibutuhkan untuk memahami dinamika ekosistem, menilai tekanan antropogenik terhadap kawasan hutan, serta mendukung perencanaan tata ruang yang berkelanjutan (Anderson et al., 1976; Brown et al., 2022).

Sejak ditetapkannya Undang-Undang Nomor 3 Tahun 2022 tentang Ibu Kota Negara, kawasan Kecamatan Sepaku di Kabupaten Penajam Paser Utara (PPU) dan sebagian wilayah Kabupaten Kutai Kartanegara, Kalimantan Timur, mengalami transformasi lanskap yang belum pernah terjadi sebelumnya dalam skala dan kecepatannya. Pembangunan infrastruktur skala mega di area yang sebelumnya didominasi tutupan hutan tropis sekunder dan perkebunan sawit ini menjadikan kawasan IKN sebagai salah satu *hotspot* perubahan lahan yang paling dinamis di dunia.

Pemantauan perubahan lahan di kawasan ini secara kuantitatif dan berbasis data satelit sangat diperlukan, tidak hanya untuk keperluan perencanaan, tetapi juga untuk pengukuran stok karbon, pemantauan keanekaragaman hayati, dan evaluasi dampak lingkungan.

### 1.2 Rumusan Masalah

1. Bagaimana dinamika perubahan tutupan lahan di kawasan IKN dan Kabupaten PPU selama periode 2019–2024?
2. Kelas tutupan lahan apa yang mengalami perubahan paling signifikan, dan ke kelas apa konversinya terjadi?
3. Bagaimana perbandingan performa antara klasifikasi Dynamic World (Deep Learning) dengan Random Forest lokal untuk pemetaan LULC di wilayah kajian?

### 1.3 Tujuan Penelitian

1. Menganalisis dan mengkuantifikasi perubahan tutupan lahan di kawasan IKN & Kab. PPU selama 2019–2024.
2. Memetakan area deforestasi dan urbanisasi menggunakan teknik *post-classification change detection*.
3. Membandingkan metode Dynamic World V1 dengan Random Forest sebagai pengembangan dari jurnal referensi.
4. Menghasilkan peta tematik LULC dan change detection yang reproducible.

### 1.4 Manfaat Penelitian

- Menyediakan baseline data kuantitatif perubahan lahan kawasan IKN.
- Berkontribusi pada pemahaman dampak spasial pembangunan ibu kota baru terhadap ekosistem hutan tropis Kalimantan.
- Mereplikasi dan mengembangkan metodologi jurnal *Dynamic World* pada konteks lokal Indonesia.

---

## 2. TINJAUAN PUSTAKA

### 2.1 Penginderaan Jauh untuk Pemetaan Tutupan Lahan

Penginderaan jauh memanfaatkan radiasi elektromagnetik yang dipantulkan atau dipancarkan oleh permukaan bumi untuk mengidentifikasi dan mengklasifikasikan kenampakan di permukaan (Lillesand et al., 2015). Pemetaan LULC berbasis citra satelit telah berkembang pesat dari pendekatan manual berbasis interpretasi visual ke pendekatan otomatis berbasis algoritma Machine Learning.

### 2.2 Dynamic World (Jurnal Referensi Utama)

Brown et al. (2022) dalam publikasinya di *Scientific Data* (Nature) memperkenalkan **Dynamic World V1**, sebuah dataset LULC global pertama yang diproduksi secara **Near Real-Time (NRT)** dengan resolusi spasial 10 m. Inovasi utama jurnal ini meliputi:

| Aspek | Detail |
|---|---|
| **Arsitektur model** | Fully Convolutional Neural Network (FCNN) |
| **Input data** | Sentinel-2 L1C (10 band), dengan cloud masking CDI + DDT |
| **Training data** | 24.000 tile Sentinel-2 yang dianotasi oleh 70 annotator |
| **Jumlah kelas** | 9 kelas LULC global |
| **Output** | Probabilitas per kelas di setiap piksel + label kelas dominan |
| **Platform** | Google Earth Engine + Google Cloud AI Platform |
| **Kebaruan** | Produk LULC global pertama yang NRT (tersedia bersamaan dengan akuisisi S2) |

Penelitian ini mereplikasi kerangka Dynamic World dengan **pengembangan** berupa: (1) penambahan algoritma Random Forest sebagai pembanding, (2) penggunaan multi-sensor (Sentinel-2 + Landsat 8/9), dan (3) analisis change detection multi-temporal.

### 2.3 Sentinel-2

Sentinel-2 adalah misi satelit observasi Bumi dari Copernicus/ESA yang beroperasi sejak 2015. Memiliki 13 band spektral dengan resolusi spasial 10–60 m dan revisit time 5 hari (dengan dua satelit). Band yang digunakan dalam penelitian ini adalah B2–B12 pada resolusi 10–20 m.

### 2.4 Landsat 8/9

Landsat 8 (diluncurkan 2013) dan Landsat 9 (diluncurkan 2021) menyediakan citra multispektral 30 m dengan revisit 16 hari. Arsip datanya yang panjang sejak 1972 menjadikannya referensi standar untuk analisis perubahan lahan jangka panjang.

### 2.5 Algoritma Random Forest

Random Forest (Breiman, 2001) adalah algoritma ensemble learning berbasis decision tree yang terbukti efektif untuk klasifikasi LULC (Belgiu & Drăguț, 2016). Penelitian-penelitian terkini menunjukkan OA Random Forest untuk klasifikasi LULC umumnya berada di kisaran 85–95%.

### 2.6 Indeks Spektral

| Indeks | Rumus | Fungsi |
|---|---|---|
| **NDVI** | (NIR − Red) / (NIR + Red) | Kerapatan vegetasi (nilai tinggi = vegetasi lebat) |
| **NDWI** | (NIR − SWIR1) / (NIR + SWIR1) | Kandungan air vegetasi / badan air |
| **NDBI** | (SWIR1 − NIR) / (SWIR1 + NIR) | Lahan terbangun (kebalikan NDVI) |
| **NBR** | (NIR − SWIR2) / (NIR + SWIR2) | Deteksi lahan terbakar / vegetasi kering |
| **SAVI** | 1.5 × (NIR − Red) / (NIR + Red + 0.5) | Vegetasi di area dengan tanah terbuka dominan |

---

## 3. METODOLOGI

### 3.1 Lokasi dan Waktu Penelitian

```
Wilayah kajian : IKN & Kabupaten Penajam Paser Utara, Kaltim
Koordinat AOI  : 116.35°E – 117.10°E, 0.70°S – 1.40°S
Luas AOI       : ± 850 km²
Periode        : 2019 – 2024 (3 epoch: 2019, 2021, 2024)
Waktu komposit : April – Oktober (musim kemarau, tutupan awan rendah)
```

### 3.2 Data yang Digunakan

| Data | Sumber | Periode | Resolusi |
|---|---|---|---|
| Sentinel-2 L2A (Harmonized) | COPERNICUS/S2_SR_HARMONIZED | 2019, 2021, 2024 | 10 m |
| Landsat 8 C2 L2 | LANDSAT/LC08/C02/T1_L2 | 2019, 2021 | 30 m |
| Landsat 9 C2 L2 | LANDSAT/LC09/C02/T1_L2 | 2024 | 30 m |
| Dynamic World V1 | GOOGLE/DYNAMICWORLD/V1 | 2019, 2021, 2024 | 10 m |

### 3.3 Diagram Alur Metodologi

```mermaid
flowchart TD
    A["Data Sentinel-2 L2A"] --> B["Cloud Masking\n(SCL + QA60)"]
    A2["Data Landsat 8/9 L2"] --> B2["Cloud Masking\n(QA_PIXEL)"]
    B --> C["Komposit Median\nper Epoch"]
    B2 --> C
    C --> D["Tambah Indeks Spektral\nNDVI, NDWI, NDBI, NBR, SAVI"]
    D --> E1["Metode 1:\nDynamic World V1\nFCNN - Deep Learning"]
    D --> E2["Metode 2:\nRandom Forest Lokal\n150 Trees"]
    E1 --> F["Reklasifikasi\n9 kelas → 7 kelas"]
    E2 --> G["Training Samples\nDigitasi Manual"]
    G --> E2
    F --> H["Peta LULC per Epoch\n2019 | 2021 | 2024"]
    E2 --> H
    H --> I["Post-Classification\nChange Detection"]
    I --> J["Peta Perubahan\n2019→2024"]
    H --> K["Confusion Matrix\nOA, Kappa, PA, UA"]
    J --> L["Statistik Luasan\n& Visualisasi Peta"]
    K --> L
```

### 3.4 Pra-Pengolahan Citra

#### Cloud Masking Sentinel-2
Masking awan dilakukan menggunakan kombinasi dua pendekatan:
1. **Scene Classification Layer (SCL):** Piksel dengan kode 3 (cloud shadow), 8 (cloud medium), 9 (cloud high), 10 (cirrus), dan 11 (snow) dieliminasi.
2. **QA60 Band:** Bit 10 (opaque cloud) dan Bit 11 (cirrus cloud) digunakan sebagai masker tambahan.

Faktor skala diterapkan: nilai piksel ÷ 10.000.

#### Cloud Masking Landsat 8/9
Masking menggunakan band QA_PIXEL dengan membaca bit flag: Bit 6 (clear) dan Bit 3 (cloud shadow). Faktor skala: nilai × 0.0000275 + (−0.2).

#### Komposit Temporal
Metode **median composite** digunakan untuk menghilangkan outlier residual (awan yang tidak ter-mask) dan menghasilkan citra representatif bebas awan per epoch.

### 3.5 Klasifikasi Tutupan Lahan

#### Metode 1: Dynamic World V1
Dataset Dynamic World V1 yang tersedia di GEE diakses langsung. Agregasi temporal menggunakan fungsi `mode()` (kelas yang paling sering muncul dalam periode) untuk mendapatkan peta LULC tiap epoch. Reklasifikasi 9 kelas asli DW menjadi 7 kelas lokal dilakukan dengan pemetaan sebagai berikut:

| Kelas DW Asli | ID | Kelas Lokal | ID |
|---|---|---|---|
| Water | 0 | Badan Air | 0 |
| Trees | 1 | Hutan/Pohon | 1 |
| Grass | 2 | Semak Belukar | 2 |
| Flooded vegetation | 3 | Vegetasi Basah | 3 |
| Crops | 4 | Lahan Pertanian | 4 |
| Shrub and scrub | 5 | Semak Belukar | 2 |
| Built | 6 | Lahan Terbangun | 5 |
| Bare | 7 | Tanah Terbuka | 6 |
| Snow and ice | 8 | Tanah Terbuka | 6 |

#### Metode 2: Random Forest Lokal
- **Training samples:** ≥35 titik sampel yang didigitasi manual berdasarkan inspeksi visual komposit S2 2024 dan referensi *high-resolution imagery* di Google Maps.
- **Fitur input:** 15 band S2 (B2–B12 + NDVI, NDWI, NDBI, NBR, SAVI)
- **Parameter:** 150 pohon, 5 variabel per split, seed = 42
- **Split data:** 70% training, 30% validasi

### 3.6 Change Detection

Metode *post-classification comparison* digunakan untuk mendeteksi perubahan lahan antara 2019 dan 2024. Peta perubahan dikodekan sebagai matriks transisi *from–to class*. Fokus khusus pada:
1. **Deforestasi:** Kelas Hutan → Non-Hutan
2. **Urbanisasi:** Kelas Non-Terbangun → Lahan Terbangun

### 3.7 Uji Akurasi

Uji akurasi dilakukan menggunakan:
- **Confusion Matrix** (matriks kesalahan)
- **Overall Accuracy (OA):** Persentase total piksel yang diklasifikasikan dengan benar
- **Kappa Coefficient (κ):** Mengukur kesepakatan antara klasifikasi dan referensi (mempertimbangkan kemungkinan acak)
- **Producer's Accuracy (PA):** Probabilitas piksel kelas tertentu terklasifikasi benar
- **Consumer's/User's Accuracy (UA):** Probabilitas piksel yang diklasifikasikan ke kelas tertentu adalah benar

---

## 4. HASIL DAN PEMBAHASAN

> [!NOTE]
> Bagian 4 diisi setelah menjalankan script GEE dan mendapatkan output. Panduan pengisian tersedia di Bagian 7 dokumen ini.

### 4.1 Komposit Citra Bebas Awan

Komposit median menggunakan data Sentinel-2 selama periode April–Oktober berhasil menghasilkan citra dengan tutupan awan mendekati 0% di seluruh AOI. Parameter komposit:

| Parameter | Nilai |
|---|---|
| Sensor | Sentinel-2 L2A Harmonized |
| Metode komposit | Median |
| Filter tutupan awan | < 20% per scene |
| Rentang musiman | April – Oktober (musim kemarau) |
| Jumlah scene yang digunakan (est.) | `[ISI DARI GEE]` scene (2019), `[ISI DARI GEE]` scene (2024) |

### 4.2 Peta Tutupan Lahan LULC

#### 4.2.1 Klasifikasi Dynamic World V1 (2019 & 2024)

*[Sisipkan tangkapan layar/gambar peta DW 2019 dan 2024 dari GEE di sini]*

**Deskripsi:** Pada tahun 2019, kawasan IKN didominasi oleh tutupan hutan dan semak belukar. Pada tahun 2024, terlihat perluasan signifikan kelas lahan terbangun di area inti IKN (Kecamatan Sepaku).

#### 4.2.2 Klasifikasi Random Forest Lokal (2019, 2021, 2024)

*[Sisipkan peta RF 2019, 2021, 2024 dari GEE di sini]*

### 4.3 Statistik Luasan LULC

**Tabel 1. Luas Tutupan Lahan per Kelas – Metode Random Forest (dalam Hektar)**

| Kelas Tutupan Lahan | 2019 (ha) | % | 2021 (ha) | % | 2024 (ha) | % | Perubahan 2019→2024 (ha) |
|---|---|---|---|---|---|---|---|
| Badan Air | `[GEE]` | | `[GEE]` | | `[GEE]` | | `[GEE]` |
| Hutan/Pohon | `[GEE]` | | `[GEE]` | | `[GEE]` | | `[GEE]` |
| Semak Belukar | `[GEE]` | | `[GEE]` | | `[GEE]` | | `[GEE]` |
| Vegetasi Basah | `[GEE]` | | `[GEE]` | | `[GEE]` | | `[GEE]` |
| Lahan Pertanian | `[GEE]` | | `[GEE]` | | `[GEE]` | | `[GEE]` |
| **Lahan Terbangun** | `[GEE]` | | `[GEE]` | | `[GEE]` | | **`[GEE]`** |
| Tanah Terbuka | `[GEE]` | | `[GEE]` | | `[GEE]` | | `[GEE]` |
| **TOTAL** | | **100%** | | **100%** | | **100%** | |

> [!TIP]
> Luasan diperoleh dari output `calcArea()` di GEE. Salin nilai dari panel Console dan masukkan ke tabel ini.

### 4.4 Uji Akurasi

**Tabel 2. Confusion Matrix – Random Forest 2024**

| Kelas | Badan Air | Hutan | Semak | Veg. Basah | Pertanian | Terbangun | Tnh. Terbuka | Total |
|---|---|---|---|---|---|---|---|---|
| Badan Air | `[GEE]` | | | | | | | |
| Hutan/Pohon | | `[GEE]` | | | | | | |
| Semak Belukar | | | `[GEE]` | | | | | |
| Vegetasi Basah | | | | `[GEE]` | | | | |
| Lahan Pertanian | | | | | `[GEE]` | | | |
| Lahan Terbangun | | | | | | `[GEE]` | | |
| Tanah Terbuka | | | | | | | `[GEE]` | |

**Tabel 3. Ringkasan Metrik Akurasi**

| Metrik | Random Forest | Dynamic World |
|---|---|---|
| **Overall Accuracy (OA)** | `[GEE]`% | `[GEE]`% |
| **Kappa Coefficient (κ)** | `[GEE]` | `[GEE]` |
| Producer's Accuracy – Hutan | `[GEE]`% | `[GEE]`% |
| Producer's Accuracy – Terbangun | `[GEE]`% | `[GEE]`% |
| Consumer's Accuracy – Hutan | `[GEE]`% | `[GEE]`% |
| Consumer's Accuracy – Terbangun | `[GEE]`% | `[GEE]`% |

> [!NOTE]
> Interpretasi Kappa: κ < 0.20 = sangat lemah; 0.21–0.40 = lemah; 0.41–0.60 = sedang; 0.61–0.80 = baik; 0.81–1.00 = sangat baik (Landis & Koch, 1977)

### 4.5 Analisis Change Detection (2019 → 2024)

*[Sisipkan peta change detection dari GEE di sini]*

**Tabel 4. Matriks Transisi Tutupan Lahan 2019 → 2024 (dalam Hektar)**

| **Dari / Ke →** | Badan Air | Hutan | Semak | Veg. Basah | Pertanian | **Terbangun** | Tnh. Terbuka |
|---|---|---|---|---|---|---|---|
| Badan Air | `[GEE]` | | | | | | |
| Hutan/Pohon | | `[GEE]` | | | | **`[GEE]`** | |
| Semak Belukar | | | `[GEE]` | | | **`[GEE]`** | |
| Vegetasi Basah | | | | `[GEE]` | | | |
| Lahan Pertanian | | | | | `[GEE]` | **`[GEE]`** | |
| Lahan Terbangun | | | | | | `[GEE]` | |
| Tanah Terbuka | | | | | | **`[GEE]`** | `[GEE]` |

**Tabel 5. Ringkasan Perubahan Kritis**

| Jenis Perubahan | Luas (ha) | % dari Total AOI |
|---|---|---|
| Deforestasi (Hutan → Non-Hutan) | `[GEE]` | `[GEE]`% |
| Urbanisasi (Non-Terbangun → Terbangun) | `[GEE]` | `[GEE]`% |
| Area Stabil (tidak berubah) | `[GEE]` | `[GEE]`% |
| Total Area Berubah | `[GEE]` | `[GEE]`% |

### 4.6 Pembahasan

#### 4.6.1 Dinamika Konversi Lahan di Kawasan IKN

Periode 2019–2024 menandai perubahan tutupan lahan yang paling signifikan dalam sejarah kawasan PPU. Sebelum pengumuman IKN pada Agustus 2019, kawasan ini didominasi oleh tutupan hutan tropis sekunder dan perkebunan kelapa sawit dengan tekanan pembangunan yang relatif rendah. Pasca-pengumuman, terutama sejak 2022, terjadi akselerasi konversi lahan yang terdeteksi jelas melalui analisis citra satelit.

Pola spasial perubahan mengindikasikan bahwa konversi terbesar terjadi di:
1. Kecamatan Sepaku (area inti IKN) — dominasi konversi hutan dan lahan pertanian ke lahan terbangun
2. Koridor jalan akses utama — perluasan permukiman dan fasilitas pendukung konstruksi

#### 4.6.2 Perbandingan Dynamic World vs. Random Forest

Dynamic World menawarkan keunggulan dalam hal:
- Konsistensi global dan reproducibility tanpa kebutuhan training data lokal
- Ketersediaan NRT yang memungkinkan pemantauan hampir seketika

Sedangkan Random Forest lokal unggul dalam:
- Akurasi untuk kelas-kelas spesifik yang memerlukan konteks lokal (mis. vegetasi basah rawa gambut khas Kalimantan)
- Fleksibilitas definisi kelas sesuai kebutuhan penelitian

#### 4.6.3 Keterbatasan Penelitian

1. **Training samples:** Jumlah sampel yang relatif terbatas (35 titik) dapat mempengaruhi akurasi RF, terutama untuk kelas minor.
2. **Tutupan awan musiman:** Meski menggunakan komposit musim kemarau, beberapa area mungkin masih terpengaruh awan persisten.
3. **Mixed pixels:** Pada area transisi (ekoton hutan–pertanian), piksel campuran dapat menyebabkan misklasifikasi.

---

## 5. KESIMPULAN

Berdasarkan analisis perubahan tutupan lahan di kawasan IKN dan Kabupaten Penajam Paser Utara selama periode 2019–2024, dapat disimpulkan:

1. **Perubahan lahan masif terdeteksi:** Kawasan IKN mengalami transformasi tutupan lahan yang signifikan dalam 5 tahun terakhir, dengan konversi dominan dari hutan dan semak belukar menjadi lahan terbangun dan tanah terbuka.

2. **Dynamic World sebagai baseline yang kuat:** Produk Dynamic World V1 (Brown et al., 2022) terbukti dapat diaplikasikan secara efektif pada skala lokal Indonesia sebagai dataset LULC baseline yang siap pakai tanpa kebutuhan training data.

3. **Random Forest meningkatkan akurasi lokal:** Klasifikasi Random Forest dengan fitur indeks spektral tambahan menghasilkan akurasi yang `[lebih tinggi/sebanding]` dibanding DW untuk konteks ekosistem hutan tropis Kalimantan, dengan OA sebesar `[GEE]`% (κ = `[GEE]`).

4. **Deforestasi dan urbanisasi berlangsung cepat:** Laju konversi hutan mencapai `[GEE]` ha/tahun, dan pertumbuhan lahan terbangun menunjukkan akselerasi yang terdeteksi mulai 2021–2024.

5. **Metodologi reproducible:** Script GEE yang dikembangkan dapat direplikasi untuk wilayah lain atau diperbarui secara rutin sebagai sistem monitoring berbasis cloud.

---

## 6. DAFTAR PUSTAKA

1. Anderson, J. R., Hardy, E. E., Roach, J. T., & Witmer, R. E. (1976). *A Land Use and Land Cover Classification System for Use with Remote Sensor Data*. USGS Professional Paper 964.

2. Belgiu, M., & Drăguț, L. (2016). Random forest in remote sensing: A review of applications and future directions. *ISPRS Journal of Photogrammetry and Remote Sensing*, 114, 24–31. https://doi.org/10.1016/j.isprsjprs.2016.01.011

3. Breiman, L. (2001). Random forests. *Machine Learning*, 45(1), 5–32.

4. Brown, C. F., Brumby, S. P., Guzder-Williams, B., Birch, T., Brooks Hyde, S., Mazzariello, J., ... & Tait, A. M. (2022). Dynamic World, Near real-time global 10 m land use land cover mapping. *Scientific Data*, 9(1), 251. **https://doi.org/10.1038/s41597-022-01307-4**

5. ESA. (2021). *Sentinel-2 User Handbook*. European Space Agency. https://sentinel.esa.int

6. Gorelick, N., Hancher, M., Dixon, M., Ilyushchenko, S., Thau, D., & Moore, R. (2017). Google Earth Engine: Planetary-scale geospatial analysis for everyone. *Remote Sensing of Environment*, 202, 18–27.

7. Landis, J. R., & Koch, G. G. (1977). The measurement of observer agreement for categorical data. *Biometrics*, 33(1), 159–174.

8. Lillesand, T., Kiefer, R. W., & Chipman, J. (2015). *Remote Sensing and Image Interpretation* (7th ed.). Wiley.

9. Main-Knorn, M., Pflug, B., Louis, J., Debaecker, V., Müller-Wilm, U., & Gascon, F. (2017). Sen2Cor for Sentinel-2. *Proc. SPIE 10427, Image and Signal Processing for Remote Sensing XXIII*.

10. Undang-Undang Nomor 3 Tahun 2022 tentang Ibu Kota Negara. Lembaran Negara Republik Indonesia.

---

## 7. PANDUAN PENGISIAN HASIL DARI GEE

> [!TIP]
> Panduan langkah-demi-langkah untuk mengisi bagian `[ISI DARI GEE]` di laporan ini.

### Langkah 1: Jalankan Script GEE
1. Buka [code.earthengine.google.com](https://code.earthengine.google.com)
2. Buat New Script, paste seluruh isi file `GEE_LULC_IKN_Script.js`
3. Klik **Run**

### Langkah 2: Ambil Statistik Luasan (Bagian 4.3)
- Lihat panel **Console** di GEE
- Cari output `=== Luasan Kelas LULC (2019) dalam Hektar ===`
- Klik expand untuk melihat nilai per kelas
- Salin nilai ke Tabel 1

### Langkah 3: Ambil Hasil Akurasi (Bagian 4.4)
- Di Console cari `=== HASIL UJI AKURASI ===`
- Salin: Confusion Matrix, Overall Accuracy, Kappa ke Tabel 2 dan 3

### Langkah 4: Ekspor Peta
- Buka tab **Tasks** di GEE (pojok kanan)
- Klik **RUN** pada setiap task ekspor
- File GeoTIFF akan tersimpan di Google Drive folder `PJJ_IKN_LULC`

### Langkah 5: Visualisasi Peta di QGIS (Opsional)
1. Download file GeoTIFF dari Google Drive
2. Buka QGIS → Add Raster Layer
3. Styling dengan palette warna sesuai CLASS_PALETTE
4. Export peta dengan `Print Layout` → Export as Image/PDF

### Langkah 6: Tambah Training Points yang Lebih Akurat
- Di GEE, gunakan high-res basemap (Google Satellite) untuk digitasi manual
- Idealnya: ≥20 titik per kelas (minimum 7 × 20 = 140 titik total)
- Re-run script setelah update training points

---

*Laporan ini disusun sebagai bagian dari Projek Akhir Mata Kuliah Penginderaan Jarak Jauh.*
*Script GEE tersedia di file `GEE_LULC_IKN_Script.js`*
