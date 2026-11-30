# NASKAH VIDEO PRESENTASI (SPEAKING SCRIPT)
## Evaluasi Capaian Pembelajaran Tengah Semester Gasal 2026/2027
**Mata Kuliah:** Penginderaan Jarak Jauh (123210553 / 3 SKS)  
**Program Studi:** S1 Informatika, Fakultas Teknik Industri, UPN "Veteran" Yogyakarta  
**Dosen Penguji:** Budi Santosa, S.Si., M.T.  
**Presenter:** Rafi Dzaka Pratama Putra (NIM: 123240104 / Kelas: Informatika B)  
**Estimasi Total Durasi:** 6 – 8 Menit (Ideal untuk tugas evaluasi ETS)

---

## 🎬 PANDUAN CEPAT SEBELUM TAKE VIDEO (PRO-TIPS)
1. **Format Perekaman:** 
   - Disarankan format *Picture-in-Picture* (Layar presentasi/slide terlihat jelas di area utama, wajah presenter terlihat di sudut kanan atas melalui webcam/kamera HP).
   - Gunakan software gratis seperti **OBS Studio**, **Canva Video Recorder**, **Microsoft PowerPoint (Record Slide Show)**, atau **Loom**.
2. **Posisi Kamera:** Sejajar dengan mata (*eye-level*), pencahayaan cukup dari depan (hindari *backlight*).
3. **Intonasi & Tempo:** Berbicara lugas, tempo sedang, artikulasi jelas, dan gunakan kontak mata ke lensa kamera secara berkala.
4. **Tips Teleprompter:** Anda bisa membuka naskah ini di aplikasi floating teleprompter (seperti *Teleprompter for Windows*, *PromptSmart*, atau letakkan jendela catatan tepat di bawah webcam).

---

## 📜 NASKAH LENGKAP PER SLIDE (VERBATIM & PETUNJUK GESTUR)

---

### SLIDE 1: COVER & OPENING (Durasi: ~45 Detik)
* **Tampilan Visual:** Tampilkan Slide Judul Laporan (Logo UPN, Judul Analisis Kritis, Identitas Lengkap Rafi Dzaka Pratama Putra).
* **Gestur:** Duduk tegak, tatap kamera, senyum ramah dan percaya diri.

> **[NASKAH UCAPAN]:**
> 
> "Assalamu’alaikum Warahmatullahi Wabarakatuh.  
> Selamat pagi/siang/sore kepada Bapak Budi Santosa, S.Si., M.T. selaku dosen pengampu mata kuliah Penginderaan Jarak Jauh, serta rekan-rekan mahasiswa Informatika sekalian.
> 
> Perkenalkan, saya **Rafi Dzaka Pratama Putra**, NIM **123240104**, dari kelas **Informatika B**, Program Studi S1 Informatika, Fakultas Teknik Industri, Universitas Pembangunan Nasional 'Veteran' Yogyakarta.
> 
> Pada kesempatan kali ini, saya akan mempresentasikan hasil **Analisis Kritis Jurnal Ilmiah Penginderaan Jauh** untuk Evaluasi Capaian Pembelajaran Tengah Semester Gasal 2026/2027.  
> 
> Artikel ilmiah bereputasi global yang saya kaji berjudul:  
> *'Dynamic World: Near real-time global 10 m land use land cover mapping'* yang dipublikasikan pada portofolio **Nature: Scientific Data** tahun 2022.  
> Mari kita mulai pembahasannya."

---

### SLIDE 2: IDENTITAS JURNAL & LATAR BELAKANG (Durasi: ~50 Detik)
* **Tampilan Visual:** Tampilkan Slide Metadata Jurnal (Tabel 1.1) dan 6 Poin Relevansi MK Penginderaan Jauh.
* **Gestur:** Tangan terbuka mengarahkan perhatian ke metadata jurnal.

> **[NASKAH UCAPAN]:**
> 
> "Mengapa penelitian ini sangat penting dan fenomenal?  
> Selama bertahun-tahun, peta tutupan lahan global konvensional memiliki kelemahan mendasar: sifatnya statis, hanya dirilis tahunan, dan memiliki jeda waktu rilis atau latensi berbulan-bulan hingga bertahun-tahun. Akibatnya, kita tidak bisa memantau bencana banjir, kebakaran hutan, atau deforestasi secara cepat.
> 
> Artikel ini ditulis oleh tim gabungan peneliti dari **Google, National Geographic Society, dan World Resources Institute**, serta terindeks **Scopus Q1** dengan *Impact Factor* tinggi sebesar 8,5.  
> 
> Bagi kita di bidang Informatika, riset ini sangat relevan karena mengintegrasikan langsung 6 pilar perkuliahan Penginderaan Jauh: mulai dari interaksi spektral gelombang elektromagnetik, pemanfaatan empat resolusi satelit, pra-pengolahan citra digital, transisi metode klasifikasi menuju Deep Learning FCNN, hingga komputasi geospasial skala petabyte di **Google Earth Engine**."

---

### SLIDE 3: DATA PENGINDERAAN JAUH & SENSOR (Durasi: ~55 Detik)
* **Tampilan Visual:** Tampilkan Slide Karakteristik Sensor Sentinel-2 MSI dan Tabel Empat Dimensi Resolusi (Tabel 2.1).
* **Gestur:** Tekankan poin empat resolusi dengan gestur jari atau kursor mouse.

> **[NASKAH UCAPAN]:**
> 
> "Masuk ke aspek data. Penelitian ini menggunakan data primer dari sensor **MultiSpectral Instrument (MSI)** pada konstelasi satelit kembar milik Badan Antariksa Eropa (ESA), yaitu **Sentinel-2A dan Sentinel-2B**.
> 
> Ada empat dimensi resolusi utama yang dieksploitasi:
> 1. **Resolusi Spasial:** Mencapai 10 meter untuk kanal tampak dan NIR, yang sangat tajam untuk mendeteksi batas petak sawah, kanopi pohon, hingga permukiman.
> 2. **Resolusi Spektral:** Memiliki 13 pita spektral sempit dari *Visible*, *Red Edge*, hingga *Short-Wave Infrared (SWIR)*, di mana 9 kanal kunci digunakan sebagai input model untuk membedakan respon spektral vegetasi, air, dan tanah.
> 3. **Resolusi Temporal:** 5 hari sekali pada ekuator berkat konfigurasi dua satelit berfase 180 derajat. Ini adalah fondasi terwujudnya sistem *Near Real-Time*.
> 4. **Resolusi Radiometrik:** 12-bit dinamis yang mampu membedakan gradasi pantulan objek sangat gelap seperti air hingga sangat terang seperti salju.
> 
> Selain itu, untuk operasional harian digunakan data **Level-1C Top-of-Atmosphere (TOA)** agar data bisa langsung diproses tanpa menunggu waktu koreksi atmosferik."

---

### SLIDE 4: METODOLOGI & ALUR PENELITIAN (Durasi: ~60 Detik)
* **Tampilan Visual:** Tampilkan Diagram Alur Metodologi (Gambar 3.1) dan poin pra-pengolahan citra.
* **Gestur:** Gerakkan kursor mengikuti panah flowchart dari kiri atas ke kanan bawah.

> **[NASKAH UCAPAN]:**
> 
> "Selanjutnya, mari kita cermati alur metodologi penelitian yang dirancang dalam 7 tahapan sistematis, seperti terlihat pada diagram alur di layar.
> 
> Tahap pertama dimulai dari **stratifikasi global** membagi bumi ke dalam 14 bioma terrestrial dunia menurut WWF, untuk menjamin keterwakilan ekosistem secara adil.  
> Tahap kedua adalah pembangunan dataset latih masif berupa lebih dari **24.000 tile citra berukuran 510 kali 510 piksel** yang dianotasi manual piksel-ke-piksel oleh panel pakar geospasial ke dalam taksonomi 9 kelas tutupan lahan.
> 
> Pada tahap pra-pengolahan citra digital, peneliti menerapkan teknik cerdas:
> * Pertama, penyelarasan spasial menggunakan **Bilinear Resampling** untuk membawa kanal 20 meter ke grid seragam 10 meter.
> * Kedua, sistem **masking awan dan bayangan terpadu** yang memadukan model s2cloudless, *Cloud Displacement Index (CDI)* untuk membedakan awan dengan salju, dan *Directional Distance Transform (DDT)* untuk memproyeksikan jatuhnya bayangan awan.
> * Dan ketiga, **normalisasi spektral logaritmik** pada persentil 30% dan 70% agar gradien model stabil saat dilatih."

---

### SLIDE 5: ARSITEKTUR DEEP LEARNING FCNN & CLOUD GEE (Durasi: ~60 Detik)
* **Tampilan Visual:** Tampilkan Arsitektur FCNN Dual-Pathway, formula Loss Function gabungan, dan platform Google Earth Engine.
* **Gestur:** Tekankan keunggulan arsitektur ultra-ringan.

> **[NASKAH UCAPAN]:**
> 
> "Inti inovasi kecerdasan artifisial pada penelitian ini terletak pada algoritma **Fully Convolutional Neural Network (FCNN)** spasial-kontekstual.
> 
> Berbeda dari model segmentasi citra medis standar seperti U-Net yang sangat berat, peneliti merancang arsitektur **ultra-ringan** yang parameternya hampir **100 kali lebih kompak**. Ini kunci agar inferensi global bisa dieksekusi secara masif di cloud!
> 
> Inovasi kedua adalah metode pelatihan **Dual-Pathway Training**:
> Jalur pertama, *Forward Labeling*, memprediksi distribusi probabilitas 9 kelas tutupan lahan.  
> Sedangkan jalur kedua, *Synthesis Pathway*, bertugas merekonstruksi kembali nilai reflektansi fisik citra satelit aslinya.  
> Melalui fungsi kerugian gabungan antara Cross-Entropy dan L1-Reconstruction Loss, jalur sintesis ini berfungsi sebagai regularisasi mandiri yang sangat ampuh menangkal kesalahan label (*label noise*) dari annotator manusia.
> 
> Dengan pipeline ini di Google Cloud AI, sistem sanggup memproses **1 citra satelit global setiap 14,4 detik**, atau lebih dari 12.000 citra setiap harinya langsung ke katalog publik Google Earth Engine."

---

### SLIDE 6: HASIL PENELITIAN & ASESMEN AKURASI (Durasi: ~60 Detik)
* **Tampilan Visual:** Tampilkan Tabel Matriks Akurasi (Tabel 4.1) dan grafik perbandingan dengan produk ESA CCI / ESA CGLS.
* **Gestur:** Tunjuk baris kelas dengan akurasi tertinggi dan baris Overall Accuracy.

> **[NASKAH UCAPAN]:**
> 
> "Bagaimana dengan hasil dan kinerjanya?  
> Produk *Dynamic World* berhasil dirilis sebagai dataset LULC global 10 meter operasional pertama di dunia. Setiap citra Sentinel-2 yang masuk secara otomatis menghasilkan 9 layer probabilitas kontinu dari nol hingga satu, plus 1 layer label dominan (*Top-1 label*).
> 
> Dari hasil evaluasi independen pada 409 tile uji acak global terhadap panel ahli, *Dynamic World* mencatatkan **Overall Accuracy sebesar 73,8%**.  
> Angka 73,8% ini sangat istimewa karena mendekati batas konsistensi antar-annotator manusia sendiri yang berada di angka 77,8%!
> 
> Kelas dengan akurasi tertinggi diraih oleh kelas **Air (*Water*) sebesar 98,6%** dan **Salju/Es (*Snow & Ice*) sebesar 98,4%**, disusul **Pepohonan (*Trees*) sebesar 87,5%** dan **Area Terbangun (*Built Area*) sebesar 86%**.  
> Produk ini terbukti mengungguli peta global eksisting seperti **ESA CCI 300 meter (61,6%)** dan **ESA CGLS Proba-V 100 meter (66,3%)** dengan selisih keunggulan lebih dari 7,5%."

---

### SLIDE 7: EVALUASI KRITIS: KELEBIHAN, LIMITASI & SARAN (Durasi: ~70 Detik)
* **Tampilan Visual:** Tampilkan Poin Analisis Kritis: Kelebihan, Kekurangan, Limitasi Data/Metode, dan Rekomendasi Solusi.
* **Gestur:** Nada bicara analitis, kritis, dan solutif.

> **[NASKAH UCAPAN]:**
> 
> "Sebagai mahasiswa Informatika, kita dituntut berpikir kritis dalam mengevaluasi karya ilmiah ini.
> 
> **Kelebihan utamanya:** Disrupsi paradigma dari peta statis tahunan ke pemantauan Near Real-Time, tersedianya estimasi probabilitas sub-piksel kontinu yang sangat fleksibel, efisiensi komputasi model, serta komitmen *Open Science* di mana seluruh bobot model dan katalog GEE dibuka gratis untuk publik.
> 
> Namun, ada **tiga limitasi penting** yang berhasil saya catat:
> 1. *Single-Image Inference:* Model memproses citra satu per satu secara terisolasi tanpa memori deret waktu masa lalu, sehingga rentan terkecoh oleh fenologi musiman seperti tanaman padi yang baru dipanen.
> 2. Akurasi pada vegetasi alami masih rendah, khususnya **Padang Rumput (*Grass*) yang presisinya hanya 28,8%** akibat kemiripan spektral dengan semak belukar.
> 3. Ketergantungan pada sensor optik menyebabkan kendala *data gaps* di kawasan tropis khatulistiwa yang sering tertutup awan tebal, termasuk wilayah Indonesia.
> 
> **Saran dan solusi pengembangan ke depan:**
> Pertama, perlu dilakukan **fusi multimodal dengan Radar Sentinel-1 SAR pita C** yang mampu menembus awan siang dan malam.  
> Kedua, mengadopsi arsitektur **Spatio-Temporal Deep Learning** seperti Spatio-Temporal Transformer atau ConvLSTM.  
> Dan ketiga, melakukan *fine-tuning* transfer learning khusus pada karakteristik bioma khas Indonesia seperti hutan hujan tropis, perkebunan kelapa sawit, mangrove pesisir, dan sistem persawahan bertingkat."

---

### SLIDE 8: KESIMPULAN & PENUTUP (Durasi: ~45 Detik)
* **Tampilan Visual:** Tampilkan Slide Kesimpulan Akhir, Ucapan Terima Kasih, dan Kontak/Identitas.
* **Gestur:** Senyum penutup, gestur salam hormat.

> **[NASKAH UCAPAN]:**
> 
> "Sebagai kesimpulan, publikasi *Dynamic World* merupakan terobosan monumental yang sukses memadukan disiplin *Artificial Intelligence*, komputasi awan terdistribusi, dan sains penginderaan jauh. Penelitian ini membuktikan bahwa arsitektur deep learning yang ringan dan efisien justru menjadi kunci keberhasilan implementasi geoinformatika operasional skala global.
> 
> Demikian presentasi analisis kritis jurnal ilmiah penginderaan jauh yang dapat saya sampaikan. Semoga memberikan gambaran yang utuh, komprehensif, dan bermanfaat bagi pengembangan keilmuan Informatika ke depan.
> 
> Mohon maaf apabila ada tutur kata yang kurang berkenan. Terima kasih banyak atas perhatian Bapak Budi Santosa dan rekan-rekan semua.  
> 
> Wabillahi taufiq wal hidayah,  
> Wassalamu’alaikum Warahmatullahi Wabarakatuh."

---

## ⏱️ TABEL ALOKASI WAKTU PRESENTASI (ESTIMASI 7 MENIT)

| Bagian Presentasi | Isi Materi Pokok | Estimasi Waktu | Target Kumulatif |
| :--- | :--- | :---: | :---: |
| **Slide 1: Pembuka** | Salam, Identitas Mahasiswa UPN, Dosen, & Judul | 45 detik | 00:45 |
| **Slide 2: Pendahuluan** | Masalah Peta Tahunan, Metadata Jurnal Nature Q1, 6 Pilar PJJ | 50 detik | 01:35 |
| **Slide 3: Data & Sensor** | Sentinel-2 MSI, L1C/L2A, 4 Dimensi Resolusi Satelit | 55 detik | 02:30 |
| **Slide 4: Metodologi** | 7 Tahapan, Diagram Alur Metodologi, Pra-Pengolahan Citra | 60 detik | 03:30 |
| **Slide 5: Algoritma FCNN** | FCNN Ultra-Ringan, Dual-Pathway Loss, Google Cloud & GEE | 60 detik | 04:30 |
| **Slide 6: Hasil & Akurasi** | Produk GEE, Overall Accuracy 73,8%, Komparasi Produk ESA | 60 detik | 05:30 |
| **Slide 7: Evaluasi Kritis** | Kelebihan, Keterbatasan Data/Metode, Rekomendasi Solusi | 70 detik | 06:40 |
| **Slide 8: Penutup** | Kesimpulan Saintifik, Refleksi Informatika, Salam Penutup | 45 detik | **07:25** |
