# PROPOSAL PROJEK PENGINDERAAN JARAK JAUH
## Analisis Perubahan Tutupan Lahan di Kawasan IKN & Kabupaten Penajam Paser Utara, Kalimantan Timur (2019–2024) Berbasis Sentinel-2 & Landsat 8/9 Menggunakan Dynamic World dan Random Forest di Google Earth Engine

---

> [!IMPORTANT]
> **Mata Kuliah:** Penginderaan Jarak Jauh
> **Tema Projek:** Replikasi dan Pengembangan Alur Kerja Analisis Spasial Berbasis Citra Satelit

---

## 1. Jurnal Referensi

| Atribut | Detail |
|---|---|
| **Judul** | Dynamic World, Near real-time global 10 m land use land cover mapping |
| **Penulis** | Christopher F. Brown, Steven P. Brumby, Brookie Guzder-Williams, dkk. |
| **Jurnal** | *Scientific Data* (Nature Publishing Group) |
| **Tahun** | 2022 |
| **Volume/Halaman** | Vol. 9, Article No. 251 |
| **DOI** | [https://doi.org/10.1038/s41597-022-01307-4](https://doi.org/10.1038/s41597-022-01307-4) |

### Ringkasan Metodologi Jurnal Referensi

Jurnal *Dynamic World* memperkenalkan pendekatan baru klasifikasi tutupan lahan global secara **Near Real-Time (NRT)** menggunakan:
- **Data:** Citra Sentinel-2 Level-1C resolusi 10 m
- **Model:** Fully Convolutional Neural Network (FCNN) berbasis deep learning
- **Platform:** Google Earth Engine + Google Cloud AI Platform
- **9 Kelas LULC:** water, trees, grass, flooded_vegetation, crops, shrub_and_scrub, built, bare, snow_and_ice
- **Keluaran:** Probabilitas per kelas di setiap piksel, diperbarui setiap ada akuisisi Sentinel-2 baru

---

## 2. Rencana Wilayah Kajian Baru (Area of Interest / AOI)

### Lokasi
**Kawasan Ibu Kota Nusantara (IKN) dan Kabupaten Penajam Paser Utara (PPU), Kalimantan Timur**

```
Koordinat bounding box AOI (perkiraan):
- Longitude: 116.35° E – 117.10° E
- Latitude:  0.70° S  – 1.40° S
- Luas estimasi: ± 85.000 ha (850 km²)
```

### Peta Lokasi
```
        KALIMANTAN TIMUR
        
   Balikpapan ●────────────────────────────
              │   ╔══════════════════════╗  │
              │   ║   AOI: IKN & PPU     ║  │
              │   ║  Penajam Paser Utara ║  │
              │   ╚══════════════════════╝  │
   Teluk Balikpapan ──────────────────────
```

> [!NOTE]
> Kawasan ini mencakup Titik Nol IKN di Kecamatan Sepaku serta wilayah penyangga sekitarnya yang mengalami tekanan konversi lahan yang sangat masif sejak diumumkannya pemindahan ibu kota pada tahun 2019.

---

## 3. Alasan Pemilihan Wilayah dan Tujuan Modifikasi/Pengembangan

### 3.1 Alasan Pemilihan Wilayah IKN & PPU

| # | Alasan | Penjelasan |
|---|---|---|
| 1 | **Relevansi kebijakan tinggi** | Pembangunan IKN adalah proyek strategis nasional yang berdampak langsung pada perubahan tutupan lahan berskala besar dan belum banyak dikaji secara kuantitatif berbasis citra satelit resolusi tinggi |
| 2 | **Dinamika perubahan ekstrem** | Periode 2019–2024 mencakup *before* (pra-pembangunan), *during* (konstruksi awal), hingga tahap awal operasional IKN, sehingga magnitude perubahan LULC sangat signifikan |
| 3 | **Ketersediaan data** | Sentinel-2 dan Landsat 8/9 memiliki tutupan arsip yang baik untuk wilayah Kalimantan Timur sejak 2015 |
| 4 | **Ancaman deforestasi** | Kawasan ini merupakan hutan tropis yang menjadi *carbon sink* penting; pemantauan konversinya krusial untuk isu perubahan iklim |
| 5 | **Kebaruan topik** | Belum banyak penelitian yang menggabungkan Dynamic World V1 dengan klasifikasi lokal berbasis Random Forest untuk wilayah IKN |

### 3.2 Modifikasi dan Pengembangan dari Jurnal Asli

Projek ini **mereplikasi kerangka Dynamic World** tetapi dengan beberapa **pengembangan signifikan**:

| Aspek | Jurnal Asli (Dynamic World) | Pengembangan Projek Ini |
|---|---|---|
| **Skala** | Global (seluruh dunia) | Lokal / regional (AOI IKN & PPU) |
| **Model** | FCNN (Deep Learning) eksklusif Google | **Kombinasi** Dynamic World + Random Forest lokal sebagai perbandingan |
| **Data** | Sentinel-2 L1C saja | **Kombinasi** Sentinel-2 L2A + Landsat 8/9 (multi-sensor) |
| **Analisis waktu** | NRT (tiap akuisisi) | **Multi-temporal** 5 titik waktu: 2019, 2020, 2021, 2022, 2023, 2024 |
| **Indeks spektral** | Bands S2 mentah | Tambahan: **NDVI, NDWI, NDBI, NBR** sebagai fitur klasifikasi |
| **Change Detection** | Tidak dilakukan | **Post-classification change detection** antar tahun |
| **Validasi** | Global benchmark dataset | **Validasi lokal** berbasis Google Maps / high-res imagery + confusion matrix |
| **Output akhir** | Peta probabilitas global | **Peta tematik perubahan lahan** beserta statistik luasan per kelas |

---

## 4. Tujuan Penelitian

1. Menganalisis dan mengkuantifikasi perubahan tutupan lahan (LULC) di kawasan IKN & Kabupaten Penajam Paser Utara selama periode 2019–2024.
2. Membandingkan performa klasifikasi antara produk **Dynamic World V1** (berbasis FCNN) dengan **Random Forest** lokal yang dilatih menggunakan data latih hasil digitasi manual.
3. Mengidentifikasi kelas lahan yang mengalami konversi paling signifikan, terutama perubahan hutan menjadi lahan terbangun.
4. Menghasilkan peta tematik perubahan lahan yang dapat digunakan sebagai baseline monitoring pembangunan IKN.

---

## 5. Luaran yang Diharapkan

- ✅ Peta klasifikasi LULC tiap tahun (2019, 2021, 2024) — 3 epoch
- ✅ Peta change detection 2019→2024
- ✅ Tabel statistik luasan per kelas LULC
- ✅ Matriks konfusi & nilai Overall Accuracy + Kappa
- ✅ Script GEE (JavaScript) yang terdokumentasi & reproducible
- ✅ Laporan ilmiah lengkap

---

*Proposal ini disusun sebagai bagian dari Tahap 1 Projek Penginderaan Jarak Jauh.*
