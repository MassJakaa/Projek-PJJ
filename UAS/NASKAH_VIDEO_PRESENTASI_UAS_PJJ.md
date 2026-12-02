# NASKAH VIDEO PRESENTASI KELOMPOK (SPEAKING SCRIPT)
## Projek Ujian Akhir Semester (UAS) — Penginderaan Jarak Jauh
**Judul:** Analisis Perubahan Tutupan Lahan (LULC) Kawasan IKN & Sepaku (2019–2024) Berbasis Sentinel-2, Landsat 8/9, Dynamic World V1, dan Random Forest  
**Mata Kuliah:** Penginderaan Jarak Jauh (123210553 / 3 SKS) — IF-B UPN "Veteran" Yogyakarta  
**Dosen Pengampu:** Budi Santosa, S.Si., M.T.  
**Estimasi Durasi Total:** ~10 – 12 Menit (6 Presenter, ~1,5 – 2 Menit per Anggota)

---

## Pembagian Peran & Urutan Presentasi

| Urutan | Presenter | Slide | Materi yang Dibawakan | Estimasi |
|---|---|---|---|---|
| 1 | **Jaka** (Rafi Dzaka Pratama Putra / `123240104`) | Slide 1 – 2 | Opening, Perkenalan Kelompok, Latar Belakang IKN & Jurnal Referensi *Dynamic World* | ~2 menit |
| 2 | **Affan** | Slide 3 – 4 | Wilayah Kajian AOI (`1.557,67 km²`), Data Multi-Sensor & Pra-Pengolahan (*Cloud Score+* / `QA_PIXEL`) | ~1,5 menit |
| 3 | **Atallah** | Slide 5 – 6 | Alur Metodologi, 7 Kelas LULC, Sampel Referensi & Tren 5 Indeks Spektral (2019–2024) | ~1,5 menit |
| 4 | **Fiernaz** | Slide 7 – 8 | Pemodelan Random Forest, *Feature Importance* (`B11`, `NBR`) & Uji Akurasi Komparatif (RF vs DW) | ~2 menit |
| 5 | **Hisyam** | Slide 9 – 10 | Dinamika Luas LULC (2019–2024) & Pemaparan Peta Tematik Layout QGIS | ~1,5 menit |
| 6 | **Nabil** | Slide 11 – 12 | *Change Detection* (Deforestasi & Urbanisasi), Keterbatasan, Kesimpulan & Penutup | ~2 menit |

---

## Panduan Rekaman Kelompok (Pro-Tips)
1. **Format:** Rekam via OBS Studio / Zoom / PowerPoint *Record* (layar menampilkan `Presentasi_Projek_UAS_PJJ.pptx` + kamera wajah presenter di pojok). Jika rekam terpisah per anggota, gunakan rasio 16:9 (1080p) lalu gabungkan sesuai urutan Slide 1–12.
2. **Transisi Antara Anggota:** Setiap presenter menutup bagiannya dengan kalimat serah terima ke presenter berikutnya agar video terasa menyatu.

---

## Naskah Lengkap per Slide

### BAGIAN 1 — JAKA (SLIDE 1 & 2)

#### Slide 1: Cover & Opening
> "Assalamu’alaikum Warahmatullahi Wabarakatuh. Selamat pagi/siang/sore kepada Bapak Budi Santosa, S.Si., M.T. selaku dosen pengampu mata kuliah Penginderaan Jarak Jauh, serta rekan-rekan sekalian.  
> Saya **Jaka**, Rafi Dzaka Pratama Putra, NIM 123240104, mewakili kelompok kami dari kelas Informatika B, Prodi Informatika, UPN 'Veteran' Yogyakarta. Bersama lima rekan saya: **Affan, Atallah, Fiernaz, Hisyam, dan Nabil**, kami akan mempresentasikan hasil Projek Akhir Semester bertajuk: **Analisis Perubahan Tutupan Lahan Kawasan IKN dan Sepaku Tahun 2019 hingga 2024 Berbasis Sentinel-2, Landsat 8/9, Dynamic World V1, dan Random Forest di Google Earth Engine**."

#### Slide 2: Latar Belakang & Jurnal Referensi
> "Mengapa kami memilih kawasan Ibu Kota Nusantara atau IKN? Sejak diumumkan pada tahun 2019 dan disahkannya UU No. 3 Tahun 2022, Kecamatan Sepaku di Kabupaten Penajam Paser Utara mengalami transformasi lanskap paling cepat di Indonesia. Periode 2019 hingga 2024 memungkinkan kami mengamati tiga fase penting: sebelum pembangunan pada 2019, persiapan awal pada 2021, dan konstruksi masif pada 2024.  
> Metodologi dasar proyek ini mereplikasi jurnal *Dynamic World* karya Christopher Brown dkk. tahun 2022 di *Nature Scientific Data*, yang memanfaatkan *deep learning* FCNN pada Sentinel-2 global 10 meter. Dari metodologi asli tersebut, kami mengembangkannya ke skala lokal IKN dengan menggabungkan dua sensor—Sentinel-2 L2A dan Landsat 8/9—menambahkan lima indeks spektral, melatih algoritma *Random Forest* lokal sebagai pembanding, melakukan *change detection*, dan menyusun peta tematiknya di QGIS. Untuk pembahasan wilayah kajian dan pengumpulan data, saya serahkan ke **Affan**."

---

### BAGIAN 2 — AFFAN (SLIDE 3 & 4)

#### Slide 3: Wilayah Kajian (AOI)
> "Terima kasih Jaka. Saya **Affan** akan menjelaskan wilayah kajian dan data yang kami gunakan.  
> Pada Slide 3 ini terlihat *Area of Interest* atau AOI kami yang berfokus di Kecamatan Sepaku hingga pesisir utara Teluk Balikpapan pada koordinat **116,55° sampai 116,90° Bujur Timur** dan **0,82° sampai 1,18° Lintang Selatan**. Luas presisi yang terukur di Google Earth Engine adalah **1.557,67 kilometer persegi** atau **155.767,18 hektar**. Area ini mencakup tiga titik penting: Titik Nol IKN di kawasan inti pemerintahan, Bendungan Sepaku Semoi di timur laut, serta koridor mangrove di Sungai Mentawir."

#### Slide 4: Pengumpulan Data & Pra-Pengolahan Citra
> "Beralih ke Slide 4, karena Kalimantan Timur memiliki tutupan awan yang tinggi sepanjang tahun, kami menyusun komposit median musim kemarau dari **1 April hingga 31 Oktober** untuk tahun 2019, 2021, dan 2024. Kami membandingkan tiga sumber data: pertama, **Sentinel-2 L2A** resolusi 10–20 meter dengan 56, 32, dan 16 *scene* menggunakan penyaringan awal awan di bawah 35 persen serta kombinasi *Cloud Score+* ambang 0,50 dan band SCL—tanpa membuang kelas salju pada SCL agar kupasan tanah konstruksi yang terang tidak ikut terhapus. Kedua, **Landsat 8 dan 9** resolusi 30 meter menggunakan `QA_PIXEL` bit 1–4. Ketiga, **Dynamic World V1**, di mana kami secara khusus me-mask label 8 (*Snow & Ice*) sebelum agregasi `mode()` karena di daerah tropis Kalimantan kelas 8 merupakan artefak awan residual sebagaimana dijelaskan pada bagian *Uncertainties* di jurnal Brown dkk. Selanjutnya, alur metode dan indeks spektral akan dijelaskan oleh **Atallah**."

---

### BAGIAN 3 — ATALLAH (SLIDE 5 & 6)

#### Slide 5: Alur Kerja & 7 Kelas LULC
> "Terima kasih Affan. Saya **Atallah** akan memaparkan alur kerja dan analisis indeks spektral.  
> Seperti pada diagram di Slide 5, sembilan kelas asli *Dynamic World* kami reklasifikasi menjadi **7 kelas lokal** agar relevan dengan bentang alam IKN, yaitu Badan Air, Hutan/Pohon, Semak Belukar, Vegetasi Basah/Mangrove, Lahan Pertanian, Lahan Terbangun, dan Tanah Terbuka.  
> Untuk melatih dan menguji model secara objektif, kami mendigitasi sampel referensi pada 7 layer *Geometry Imports* di GEE berdasarkan komposit RGB Sentinel-2 tahun 2024. Sampel dipecah secara *stratified* 70 persen latih dan 30 persen validasi di level fitur poligon untuk menghindari *spatial leakage*, sehingga diperoleh **399 piksel latih** dan **247 piksel validasi** di dalam AOI."

#### Slide 6: Ekstraksi & Tren 5 Indeks Spektral
> "Pada Slide 6, kami menambahkan lima indeks spektral ke dalam komposit citra: NDVI untuk kerapatan vegetasi, NDWI McFeeters untuk badan air, NDBI untuk lahan terbangun, NBR untuk lahan kering/terkupas, dan SAVI untuk meminimalkan pengaruh tanah latar.  
> Grafik batang menunjukkan tren fisik yang konsisten dengan pembangunan IKN. Pada 2019 ke 2021, rata-rata NDVI dan NBR sempat naik ringan. Namun dari **2021 ke 2024**, rata-rata **NDVI** turun dari **0,756 menjadi 0,728** dan **NBR** turun dari **0,600 menjadi 0,537**, sementara rata-rata **NDBI** naik signifikan dari **-0,297 menjadi -0,239**. Ini membuktikan berkurangnya kerapatan vegetasi dan meluasnya permukaan kedap air serta tanah terbuka. Selanjutnya, pemodelan *Random Forest* dan uji akurasi akan dijelaskan oleh **Fiernaz**."

---

### BAGIAN 4 — FIERNAZ (SLIDE 7 & 8)

#### Slide 7: Pemodelan Random Forest & *Feature Importance*
> "Terima kasih Atallah. Saya **Fiernaz** akan menjelaskan hasil pemodelan *Random Forest* dan uji akurasi.  
> Pada Slide 7, model `smileRandomForest` dengan 60 pohon dilatih menggunakan 15 fitur pada Sentinel-2 dan 11 fitur pada Landsat 8/9. Pada data latih Sentinel-2, model mencatat *Out-of-Bag Error* sebesar **10,78 persen**, atau akurasi OOB sebesar **89,22 persen**.  
> Grafik *Feature Importance* memperlihatkan bahwa band inframerah gelombang pendek **SWIR-1 (`B11`)** memiliki skor tertinggi sebesar **28,86**, disusul indeks **NBR (27,47)**, `B2`, serta band *Red-Edge* dan *NIR*. Ini menunjukkan bahwa respons kelembapan tanah dan material permukaan di kanal SWIR sangat krusial untuk memisahkan lahan konstruksi dan vegetasi di IKN."

#### Slide 8: Uji Akurasi Komparatif (n = 247 Titik Validasi)
> "Pada Slide 8, ketiga model diuji pada **247 piksel validasi yang sama**. Hasilnya, **Random Forest Landsat 8/9** meraih *Overall Accuracy* tertinggi sebesar **71,26 persen** ($\kappa = 0,650$), diikuti **Random Forest Sentinel-2** sebesar **66,40 persen** ($\kappa = 0,594$), sedangkan produk global **Dynamic World V1** meraih **46,96 persen** ($\kappa = 0,341$).  
> Mengapa *Dynamic World* lebih rendah? Dari matriks konfusi terlihat bahwa DW mengklasifikasikan seluruh 50 titik validasi semak belukar dan 30 titik pertanian sebagai Hutan/Pohon, karena model global kurang sensitif terhadap mozaik perkebunan dan belukar tropis Kalimantan. Sementara pada RF Sentinel-2, terlihat di *heatmap* kanan bahwa penurunan akurasi terutama berasal dari kelas Tanah Terbuka yang hanya tersisa 1 poligon validasi di dalam AOI dan 25 dari 30 pikselnya mirip secara spektral dengan Lahan Terbangun. Hasil perubahan luas dan peta QGIS akan dilanjutkan oleh **Hisyam**."

---

### BAGIAN 5 — HISYAM (SLIDE 9 & 10)

#### Slide 9: Dinamika Luas Tutupan Lahan 2019–2024
> "Terima kasih Fiernaz. Saya **Hisyam** akan memaparkan dinamika luasan tutupan lahan serta peta tematiknya.  
> Dari tabel dan grafik pada Slide 9, hasil klasifikasi Random Forest Sentinel-2 menunjukkan perubahan dramatis selama 2019–2024. Kelas **Hutan/Pohon** menyusut dari **44.221 ha** pada 2019 menjadi **31.389 ha** pada 2024, atau berkurang **12.832 ha (-29 persen)**. Sebaliknya, **Tanah Terbuka** melonjak **141,1 persen** dari **15.404 ha** menjadi **37.143 ha**, dan **Lahan Terbangun** meningkat **37,5 persen** dari **5.133 ha** menjadi **7.060 ha**. Badan Air juga naik **9,3 persen** seiring pengisian Bendungan Sepaku Semoi.  
> Menariknya, di grafik kanan terlihat bahwa *Dynamic World* tidak hanya melebih-lebihkan kelas Hutan hingga 115 ribu ha pada 2024, tetapi pada tahun 2021 hanya mampu memetakan **44,1 persen** luas AOI akibat celah awan, sedangkan komposit *Cloud Score+* kami memetakan **lebih dari 99 persen** AOI."

#### Slide 10: Peta Tematik Layout QGIS
> "Pada Slide 10 adalah visualisasi peta tematik yang kami tata ulang di **QGIS Print Layout** beresolusi 300 DPI dari file GeoTIFF hasil ekspor Google Earth Engine. Setiap peta menggunakan kode warna seragam tujuh kelas dan dilengkapi unsur kartografi standar seperti judul, grid koordinat WGS 84, skala bar, arah utara, dan legenda—baik untuk peta komposit tutupan lahan 2019–2024 maupun peta *change detection* deforestasi dan urbanisasi. Bagian penutup mengenai analisis *change detection* dan kesimpulan akan disampaikan oleh **Nabil**."

---

### BAGIAN 6 — NABIL (SLIDE 11 & 12)

#### Slide 11: Analisis *Change Detection* (2019 → 2024)
> "Terima kasih Hisyam. Saya **Nabil** akan menutup presentasi dengan analisis *change detection* dan kesimpulan.  
> Berdasarkan matriks transisi 2019 ke 2024 di Slide 11, dari seluruh AOI terdapat **83.861,91 ha** atau **54,28 persen** area yang mengalami perubahan kelas, dan **70.633,35 ha** yang stabil. Secara kritis, tercatat **deforestasi bruto sebesar 23.700,61 ha**, terutama berubah menjadi lahan pertanian (9.166 ha), semak belukar (6.543 ha), tanah terbuka (5.396 ha), dan langsung menjadi lahan terbangun (2.050 ha). Sementara itu, **urbanisasi bruto mencapai 5.490,20 ha** yang berasal dari konversi hutan, semak belukar, dan lahan pertanian di sekitar koridor IKN."

#### Slide 12: Keterbatasan, Kesimpulan & Penutup
> "Sebagai kesimpulan pada Slide 12: pertama, alur kerja *reproducible* di GEE berhasil mengintegrasikan Sentinel-2 L2A, Landsat 8/9, dan 5 indeks spektral pada area kajian IKN–Sepaku seluas 1.557,67 km². Kedua, dampak pembangunan IKN terlihat nyata dari penyusutan hutan 29 persen, lonjakan tanah terbuka 141,1 persen, pertumbuhan lahan terbangun 37,5 persen, dan kenaikan rata-rata NDBI. Ketiga, algoritma lokal *Random Forest* terbukti lebih akurat dan bebas celah awan dibanding produk global *Dynamic World V1* pada skala lokal tropis.  
> Untuk pengembangan ke depan, kami menyarankan penambahan poligon sampel di dalam AOI untuk kelas minor serta penggabungan data radar Sentinel-1 SAR untuk memisahkan tanah konstruksi datar dari gedung bertingkat.  
> Demikian presentasi dari kelompok kami. Terima kasih atas perhatiannya, Wassalamu’alaikum Warahmatullahi Wabarakatuh."
