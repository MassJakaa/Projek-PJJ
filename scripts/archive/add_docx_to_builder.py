# -*- coding: utf-8 -*-
"""
Appends build_docx to build_perfect_7pages.py and executes both
"""

docx_code = '''

def build_docx():
    docx_filename = "Laporan_Analisis_Kritis_Jurnal_Penginderaan_Jauh.docx"
    doc = Document()

    # Set page margins: Left 3cm, Right 2cm, Top 2cm, Bottom 2cm
    for section in doc.sections:
        section.top_margin = Inches(0.79)     # ~2.0 cm
        section.bottom_margin = Inches(0.79)  # ~2.0 cm
        section.left_margin = Inches(1.18)    # ~3.0 cm
        section.right_margin = Inches(0.79)   # ~2.0 cm

    # Base styling
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.space_after = Pt(4)

    def add_p(text, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=4, first_line_indent=Inches(0.3)):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        if first_line_indent:
            p.paragraph_format.first_line_indent = first_line_indent
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        return p

    def add_heading(text, level=1):
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        if level == 1:
            run.font.size = Pt(12.5)
            run.font.color.rgb = RGBColor(13, 71, 161)
        elif level == 2:
            run.font.size = Pt(11.5)
            run.font.color.rgb = RGBColor(21, 101, 192)
        return p

    # Cover Title
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_top1 = p_top.add_run("EVALUASI CAPAIAN PEMBELAJARAN TENGAH SEMESTER GASAL 2026/2027\\n")
    r_top1.bold = True
    r_top1.font.size = Pt(12.5)
    r_top1.font.color.rgb = RGBColor(13, 71, 161)
    r_top2 = p_top.add_run("PROGRAM STUDI S1 INFORMATIKA – FAKULTAS TEKNIK INDUSTRI\\nUNIVERSITAS PEMBANGUNAN NASIONAL \\\"VETERAN\\\" YOGYAKARTA\\n")
    r_top2.bold = True
    r_top2.font.size = Pt(11)

    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.line_spacing = 1.15
    r_m = p_meta.add_run("Mata Kuliah: Penginderaan Jarak Jauh (123210553 / 3 SKS) | Dosen Penguji: Budi Santosa, S.Si., M.T.\\n"
                         "CPL08: Geoinformatika, Kecerdasan Artifisial, dan Rekayasa Perangkat Lunak | Sifat: Take-Home Project\\n"
                         "Nama Mahasiswa: [Nama Lengkap Mahasiswa] | NIM: [Nomor Induk Mahasiswa] | Kelas: Informatika B\\n")
    r_m.font.size = Pt(9.5)
    r_m.italic = True

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t = p_title.add_run("LAPORAN ANALISIS KRITIS JURNAL ILMIAH PENGINDERAAN JARAK JAUH\\n"
                          "\\\"Dynamic World, Near real-time global 10 m land use land cover mapping\\\"\\n(Nature Scientific Data, 2022)")
    r_t.bold = True
    r_t.font.size = Pt(12.5)
    r_t.font.color.rgb = RGBColor(13, 71, 161)

    # Bagian A
    add_heading("A. IDENTITAS JURNAL ILMIAH (Bobot: 10 Poin)", 1)
    add_p("Rincian bibliografis lengkap artikel jurnal ilmiah internasional bereputasi yang dianalisis adalah sebagai berikut:", first_line_indent=0)
    
    t_id = doc.add_table(rows=8, cols=2)
    t_id.alignment = WD_TABLE_ALIGNMENT.CENTER
    rows = t_id.rows
    for row in rows:
        row.cells[0].width = Inches(2.0)
        row.cells[1].width = Inches(4.5)
    
    params = [
        ("1. Judul Jurnal", "Dynamic World, Near real-time global 10 m land use land cover mapping"),
        ("2. Penulis", "Christopher F. Brown, Steven P. Brumby, Brookie Guzder-Williams, Tanya Birch, Samantha B. Hyde, Joseph C. Mazzariello, Wanda Czerwinski, Valerie J. Pasquarella, Robert Haertel, Simon Ilyushchenko, Kurt Schwehr, Mikaela Weisse, Fred Stolle, Craig Hanson, Oliver Guinan, Rebecca Moore, dan Alexander M. Tait."),
        ("3. Afiliasi Penulis", "Google LLC (Google Earth Outreach & Cloud AI Platform), National Geographic Society, dan World Resources Institute (WRI), Amerika Serikat."),
        ("4. Tahun Publikasi", "2022 (Dipublikasikan secara resmi daring pada 08 Juni 2022)."),
        ("5. Nama Jurnal & DOI", "Scientific Data (Nature Portfolio / Springer Nature), Vol. 9, Art. 251 (2022). DOI: 10.1038/s41597-022-01307-4."),
        ("6. Reputasi / Indeksasi", "Terindeks Scopus Kuartil 1 (Q1), Web of Science (SCIE), Impact Factor 8,501 (kategori geoinformatika dan penginderaan jauh)."),
        ("7. Kategori Topik", "Deep Learning pada Citra Satelit, Google Earth Engine, Pemantauan Tutupan Lahan (LULC), dan Analisis Vegetasi NRT."),
        ("8. Tujuan Utama Penelitian", "a. Membangun sistem klasifikasi tutupan dan penggunaan lahan (LULC) global beresolusi 10 meter secara otomatis berbasis komputasi awan.\\nb. Mengatasi latensi peta tutupan lahan tahunan konvensional menjadi aliran data kontinu mendekati waktu nyata (Near Real-Time / NRT).\\nc. Menghasilkan estimasi probabilitas sub-piksel kontinu untuk 9 kelas tutupan lahan pada setiap citra Sentinel-2 yang diakuisisi.")
    ]
    for idx, (p_title, p_desc) in enumerate(params):
        c0 = rows[idx].cells[0].paragraphs[0]
        c0.paragraph_format.line_spacing = 1.15
        r0 = c0.add_run(p_title)
        r0.bold = True
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(9.5)

        c1 = rows[idx].cells[1].paragraphs[0]
        c1.paragraph_format.line_spacing = 1.15
        r1 = c1.add_run(p_desc)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(9.5)

    # Bagian B
    add_heading("B. ANALISIS DATA PENGINDERAAN JAUH (Bobot: 20 Poin)", 1)
    add_heading("1. Data Penginderaan Jauh yang Digunakan", 2)
    add_p("Penelitian ini memanfaatkan citra satelit optik dari instrumen MultiSpectral Instrument (MSI) pada konstelasi satelit kembar Sentinel-2 (Sentinel-2A dan Sentinel-2B) milik Badan Antariksa Eropa (ESA) di bawah Program Copernicus. Dua tingkatan produk utama yang diolah meliputi: (a) Sentinel-2 Level-1C (L1C): Data reflektansi lapisan atas atmosfer (Top-of-Atmosphere / TOA) yang telah terkoreksi geometrik dan radiometrik, digunakan sebagai masukan operasional pada pipeline inferensi NRT karena kecepatan distribusinya di cloud tanpa jeda koreksi atmosfer; (b) Sentinel-2 Level-2A (L2A): Data reflektansi permukaan dasar atmosfer (Bottom-of-Atmosphere / BOA) hasil koreksi Sen2Cor, digunakan khusus pada proses anotasi data latih (training data markup) agar annotator manusia terbebas dari bias hamburan atmosfer; serta (c) Sentinel-2 Cloud Probability (S2C 10m): Lapisan estimasi awan beresolusi 10 meter untuk penyaringan otomatis.", first_line_indent=0)

    add_heading("2. Alasan Peneliti Memilih Data Sentinel-2 MSI", 2)
    add_p("Pemilihan data Sentinel-2 MSI didasarkan pada empat keunggulan komparatif krusial: (1) Kombinasi Resolusi Spasial 10m dan Temporal 5 Hari: Menjadi satu-satunya konstelasi satelit terbuka yang mampu menyajikan pengamatan bentang lahan mikro secara kontinu dalam interval sub-mingguan (melampaui Landsat 30m / 16 hari dan MODIS 250m / harian); (2) Kekayaan Pita Spektral VNIR-SWIR: Menyediakan 13 pita sempit yang mencakup kanal Red Edge dan Shortwave Infrared yang sangat sensitif membedakan variasi klorofil, kelembapan tajuk, dan jenis material buatan; (3) Kebijakan Open Access Berkelanjutan: Data tersedia tanpa biaya dengan komitmen konstelasi jangka panjang; serta (4) Integrasi Cloud-Native di Google Earth Engine: Citra terunggah otomatis beberapa jam setelah sensor melintas, memfasilitasi pipeline komputasi terdistribusi tanpa kendala transfer data lokal.")

    add_heading("3. Karakteristik 4 Dimensi Resolusi Citra yang Digunakan", 2)
    add_p("Spesifikasi empat dimensi resolusi Sentinel-2 MSI dan relevansinya dalam Dynamic World diringkas pada tabel berikut:", first_line_indent=0)

    t_res = doc.add_table(rows=5, cols=3)
    t_res.alignment = WD_TABLE_ALIGNMENT.CENTER
    r_res = t_res.rows
    for row in r_res:
        row.cells[0].width = Inches(1.5)
        row.cells[1].width = Inches(2.5)
        row.cells[2].width = Inches(2.5)

    res_data = [
        ("Pilar Resolusi", "Spesifikasi Teknis Sentinel-2 MSI", "Implementasi & Signifikansi pada Dynamic World"),
        ("Resolusi Spasial", "• 10m: B2 (Blue), B3 (Green), B4 (Red), B8 (NIR).\\n• 20m: B5, 6, 7 (Red Edge), B8A, B11, B12.\\n• 60m: B1, 9, 10 (Atmosferik).", "Pita 20m di-resample secara bilinear ke grid 10m. Resolusi 10m menangkap objek lanskap mikro (pemukiman, petak sawah, kanopi hutan, badan air sempit)."),
        ("Resolusi Spektral", "13 pita spektral sempit dari gelombang tampak (443 nm) hingga inframerah gelombang pendek SWIR (2190 nm).", "Model FCNN mengeksploitasi 9 pita kunci (B2, B3, B4, B5, B6, B7, B8, B11, B12). Kanal Red Edge dan SWIR krusial memisahkan vegetasi lebat, semak, dan air."),
        ("Resolusi Temporal", "5 hari pada ekuator (konstelasi 2A & 2B). Pada lintang tinggi mencapai 2–3 hari akibat overlap swath.", "Waktu kunjung ulang 5 hari adalah fondasi utama konsep Near Real-Time (NRT), memungkinkan deteksi dini deforestasi, kebakaran, dan banjir."),
        ("Resolusi Radiometrik", "12-bit (4096 tingkat keabuan / Digital Number), format 16-bit integer dengan skala reflektansi 10.000.", "Rentang dinamis luas merekam variasi pantulan spektral yang sangat halus pada objek redup (perairan gelap) maupun sangat cerah (salju, atap seng).")
    ]
    for idx, (c0_t, c1_t, c2_t) in enumerate(res_data):
        for col_idx, text_val in enumerate([c0_t, c1_t, c2_t]):
            cell = r_res[idx].cells[col_idx]
            cp = cell.paragraphs[0]
            cp.paragraph_format.line_spacing = 1.15
            run_c = cp.add_run(text_val)
            run_c.font.name = 'Times New Roman'
            run_c.font.size = Pt(9.5)
            if idx == 0:
                run_c.bold = True

    add_heading("4. Kesesuaian Data terhadap Tujuan Penelitian", 2)
    add_p("Data Sentinel-2 terbukti sangat ideal dan selaras dengan misi penelitian. Resolusi spasial 10m membedakan tutupan heterogen yang tidak terdeteksi oleh Landsat (30m) maupun MODIS (250m). Selain itu, resolusi temporal 5 hari merupakan syarat mutlak bagi operasional NRT global yang adaptif. Sementara citra satelit komersial beresolusi sangat tinggi (seperti WorldView atau Planet 3m) tidak memiliki ketersediaan global bebas biaya, konstelasi Sentinel-2 memberikan keseimbangan sempurna antara resolusi spasial, temporal, spektral, radiometrik, dan keterbukaan akses data publik.")

    # Bagian C
    add_heading("C. ANALISIS METODOLOGI (Bobot: 25 Poin)", 1)
    add_heading("1. Tahapan Penelitian yang Dilakukan Penulis", 2)
    add_p("Penelitian Dynamic World menerapkan kerangka metodologi yang komprehensif, terstruktur, dan berskala planet, yang terbagi dalam 7 tahapan utama:", first_line_indent=0)
    add_p("1. Stratifikasi Geografis Global: Permukaan bumi dibagi ke dalam 3 belahan bujur melintasi 14 bioma terrestrial dunia (klasifikasi WWF/Resolve) untuk menjamin representasi ekologis yang merata.")
    add_p("2. Pembentukan Dataset Pelatihan Rapat (Dense Markup Annotation): Pengambilan sampel terstratifikasi menghasilkan lebih dari 24.000 tile citra berukuran 510 × 510 piksel (5,1 km × 5,1 km). Dilakukan pelabelan piksel-ke-piksel (wall-to-wall markup) oleh tim annotator terlatih dan divalidasi silang oleh panel ahli geospasial.")
    add_p("3. Standardisasi Taksonomi 9 Kelas LULC: Menetapkan taksonomi 9 kelas tutupan lahan harmonis: Water, Trees, Grass, Flooded Vegetation, Crops, Shrub & Scrub, Built Area, Bare Ground, dan Snow & Ice.")
    add_p("4. Pra-Pengolahan Citra Digital: Integrasi deteksi awan/bayangan awan (S2C, CDI, DDT), resampling bilinear pita 20m ke grid 10m, dan normalisasi reflektansi non-linear log-persentil.")
    add_p("5. Pelatihan Deep Learning Dual-Pathway: Melatih model Fully Convolutional Neural Network (FCNN) ultra-ringan dengan jalur sintesis (weak supervision) untuk regularisasi representasi fisik reflektansi.")
    add_p("6. Inferensi Operasional Near Real-Time Skala Cloud: Implementasi model pada Google Cloud AI Platform dan Google Earth Engine menggunakan ee.Model.predictImage dengan throughput ~12.000 citra/hari.")
    add_p("7. Validasi Teknis Independen: Evaluasi akurasi pada 409 tile uji acak global independen terhadap 4 skema voting konsensus ahli dan komparasi dengan produk LULC dunia lainnya.")

    add_heading("2. Diagram Alur (Flowchart) Metodologi Penelitian", 2)
    add_p("Alur kerja metodologi terpadu Dynamic World disajikan pada diagram alur Gambar 1 berikut:", first_line_indent=0)
    if os.path.exists("flowchart_metodologi_dynamic_world_compact.png"):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture("flowchart_metodologi_dynamic_world_compact.png", width=Inches(5.8))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Gambar 1. Diagram Alur Metodologi Penelitian Dynamic World (Brown et al., Nature Scientific Data, 2022)")
        r_cap.italic = True
        r_cap.font.size = Pt(9.5)

    add_heading("3. Metode Pengolahan Citra Digital yang Digunakan", 2)
    add_p("Penelitian ini menerapkan empat teknik pemrosesan citra digital mutakhir: (1) Koreksi Radiometrik dan Kalibrasi Atmosferik: Pemanfaatan data Level-1C TOA untuk kecepatan NRT dan Level-2A BOA (Sen2Cor) untuk akurasi anotasi data latih; (2) Masking Awan dan Bayangan Awan Multi-Level: Mengombinasikan probabilitas awan Sentinel-2 Cloud Probability (S2C), Cloud Displacement Index (CDI) yang memanfaatkan paralaks antar-detektor satelit untuk memisahkan awan dari permukaan cerah (seperti salju atau garam), serta Directional Distance Transform (DDT) untuk memproyeksikan vektor bayangan awan berdasarkan geometri azimut dan elevasi matahari; (3) Resampling Spasial: Interpolasi bilinear digunakan untuk menaikkan resolusi spasial band 20 meter menjadi 10 meter tanpa menimbulkan efek tangga (aliasing); serta (4) Normalisasi Spektral Non-Linear: Normalisasi reflektansi ke rentang [0, 1] berbasis persentil 30% dan 70% dari distribusi logaritmik reflektansi global, menjaga stabilitas gradien saat pelatihan jaringan.")

    add_heading("4. Algoritma Khusus: Deep Learning FCNN dengan Synthesis Pathway", 2)
    add_p("Penelitian ini merancang arsitektur Fully Convolutional Neural Network (FCNN) yang beroperasi secara spasial-kontekstual. Dua inovasi arsitektural utama yang dikembangkan meliputi: (1) Arsitektur Jaringan Ultra-Ringan: Model dirancang dengan jumlah parameter bobot hampir 100 kali lebih kecil dibandingkan arsitektur segmentasi semantik standar seperti U-Net atau DeepLab v3+. Rasio dimensi jaringan disetel dengan faktor m = 1.5 dan b = 2, menghasilkan efisiensi komputasi yang sangat tinggi tanpa mengorbankan kapasitas diskriminasi fitur; dan (2) Dual-Pathway Training (Weak Supervision via Synthesis Pathway): Arsitektur FCNN dilengkapi jalur ganda: (a) Labeling Pathway yang memetakan reflektansi Sentinel-2 menjadi 9 probabilitas kelas tutupan lahan; dan (b) Synthesis Pathway (pengklasifikasi balik / reverse classifier) yang merekonstruksi kembali nilai reflektansi fisik dari probabilitas kelas yang diprediksi. Fungsi kerugian gabungan dirumuskan sebagai: L_total = L_cross_entropy(P_pred, Y_true) + λ · L_reconstruction(X_synth, X_input). Jalur rekonstruksi ini memberikan regularisasi kuat yang mencegah overfitting dan mereduksi dampak kesalahan atau ketidakkonsistenan anotasi manual manusia.")

    add_heading("5. Alasan Pemilihan Metode Tersebut", 2)
    add_p("Metode FCNN dipilih dibandingkan algoritma machine learning piksel-tunggal klasik seperti Random Forest (RF) atau Support Vector Machine (SVM) karena: (1) Algoritma RF/SVM klasik hanya mengevaluasi nilai spektral piksel terisolasi sehingga rentan terhadap derau bintik (salt-and-pepper noise) dan gagal mengekstrak hubungan tekstur bentuk spasial (pola kanopi hutan vs pola atap bangunan); (2) Arsitektur FCNN yang ultra-ringan memungkinkan inferensi satu tile citra Sentinel-2 (100 km × 100 km) tuntas dalam ~45 menit, memproses ~12.000 citra per hari, atau menghasilkan satu citra LULC global baru setiap 14,4 detik di Google Cloud AI Platform; serta (3) Model menghasilkan vektor probabilitas kontinu untuk setiap piksel, memungkinkan pengguna melakukan penyesuaian ambang keyakinan (confidence thresholding) dan analisis sub-piksel.")

    # Bagian D
    add_heading("D. ANALISIS HASIL PENELITIAN (Bobot: 20 Poin)", 1)
    add_heading("1. Ringkasan Hasil Utama Penelitian", 2)
    add_p("Penelitian ini sukses merilis kumpulan data Dynamic World sebagai produk LULC global 10m pertama yang beroperasi secara Near Real-Time (NRT) dan diintegrasikan penuh ke katalog Google Earth Engine (GOOGLE/DYNAMICWORLD/V1). Setiap citra keluaran memuat 9 pita probabilitas kontinu dan 1 pita label diskrit dominan (Top-1 label), memproses seluruh akuisisi Sentinel-2 secara otomatis sejak tahun 2015 hingga saat ini.")

    add_heading("2. Temuan Paling Penting", 2)
    add_p("• Generalisasi Global Model Ringan: Terbukti bahwa arsitektur FCNN kompak (~100x lebih kecil dari U-Net) sanggup menggeneralisasi klasifikasi tutupan lahan di seluruh 14 bioma dunia secara konsisten tanpa gejala overfitting.")
    add_p("• Keunggulan Representasi Probabilistik Kontinu: Nilai probabilitas per kelas merefleksikan kondisi heterogenitas sub-piksel dan transisi lanskap alami jauh lebih akurat daripada peta diskrit kaku konvensional.")
    add_p("• Deteksi Perubahan Mendadak (NRT): Berhasil menangkap dinamika cepat seperti laju deforestasi mingguan, siklus panen tanaman pangan, perluasan tambang, dan bencana genangan banjir dalam hitungan hari.")

    add_heading("3. Tingkat Akurasi yang Diperoleh", 2)
    add_p("Pengujian pada 409 tile uji acak global independen terhadap konsensus panel ahli (Expert Consensus) menghasilkan tingkat kesesuaian keseluruhan (Overall Agreement / Overall Accuracy) sebesar 73,8%. Angka ini dinilai sangat impresif karena mendekati tingkat konsistensi antar-annotator manusia sendiri (kesesuaian non-ahli terhadap ahli adalah 77,8%). Rincian akurasi per kelas disajikan pada tabel berikut:", first_line_indent=0)

    t_acc = doc.add_table(rows=11, cols=4)
    t_acc.alignment = WD_TABLE_ALIGNMENT.CENTER
    r_acc = t_acc.rows
    for row in r_acc:
        row.cells[0].width = Inches(1.8)
        row.cells[1].width = Inches(1.2)
        row.cells[2].width = Inches(1.2)
        row.cells[3].width = Inches(2.3)

    acc_data = [
        ("Kelas Tutupan Lahan (LULC)", "User's Acc. (Precision)", "Producer's Acc. (Recall)", "Karakteristik & Analisis Kinerja"),
        ("Air (Water)", "98,6%", "96,4%", "Sangat tinggi; kontras serapan inframerah kuat."),
        ("Salju & Es (Snow/Ice)", "98,4%", "98,4%", "Sangat tinggi; respon tinggi pada kanal tampak, rendah di SWIR."),
        ("Pepohonan (Trees)", "87,5%", "94,0%", "Sangat baik; kanopi hutan stabil dan respon NIR kuat."),
        ("Area Terbangun (Built Area)", "86,0%", "93,3%", "Tinggi; tekstur bangunan dan pola jalan terdeteksi baik."),
        ("Pertanian (Crops)", "73,8%", "63,2%", "Sedang; dipengaruhi dinamika fase tanam dan bera."),
        ("Lahan Terbuka (Bare Ground)", "70,8%", "69,3%", "Cukup; tumpang tindih dengan tanah pertanian kering."),
        ("Semak Belukar (Shrub & Scrub)", "54,4%", "48,9%", "Rendah-Sedang; gradasi spektral antara rumput dan pohon."),
        ("Vegetasi Rawa (Flooded Veg.)", "86,0%", "42,1%", "Recall rendah; sinyal campuran spektral vegetasi basah dan air."),
        ("Padang Rumput (Grass)", "28,8%", "49,6%", "Paling menantang; ambiguitas semantik dengan semak dan rumput pakan."),
        ("Rata-rata Keseluruhan (Overall)", "73,8%", "73,8%", "Mendekati tingkat konsistensi annotator manusia (77,8%).")
    ]
    for idx, (c0_t, c1_t, c2_t, c3_t) in enumerate(acc_data):
        for col_idx, text_val in enumerate([c0_t, c1_t, c2_t, c3_t]):
            cell = r_acc[idx].cells[col_idx]
            cp = cell.paragraphs[0]
            cp.paragraph_format.line_spacing = 1.15
            run_c = cp.add_run(text_val)
            run_c.font.name = 'Times New Roman'
            run_c.font.size = Pt(9.5)
            if idx == 0 or idx == 10:
                run_c.bold = True

    add_p("Dynamic World terbukti mengungguli dataset global terkemuka lainnya pada tile uji yang sama: mengungguli ESA CCI 300m (61,6%) dan ESA CGLS Proba-V 100m (66,3%) dengan margin keunggulan +7,5%, serta sebanding dengan produk regional beresolusi lebih kasar seperti LCMAP AS 30m (75,0%) dan MapBiomas Brasil 30m (67,4%).", space_before=4)

    add_heading("4. Faktor-Faktor yang Mempengaruhi Hasil Penelitian", 2)
    add_p("Akurasi klasifikasi dipengaruhi oleh: (1) Sisa Masking Awan dan Kabut Tipis: Awan cirrus dan bayangan awan di daerah tropis basah terkadang meloloskan artefak reflektansi; (2) Ambiguitas Spektral Antar-Vegetasi: Kemiripan spektral antara rumput alami, semak kerdil, dan tanaman pangan muda; (3) Distorsi Bayangan Topografi: Lereng pegunungan terjal kerap terklasifikasi keliru sebagai air terbuka atau vegetasi lebat; serta (4) Fenologi Musiman: Pengguguran daun pohon saat kemarau dapat disalahartikan sebagai semak atau tanah terbuka.")

    # Bagian E
    add_heading("E. ANALISIS KRITIS (Bobot: 20 Poin)", 1)
    add_p("Evaluasi kritis terhadap kekuatan, kelemahan, limitasi data/metode, dan prospek pengembangan penelitian ini diuraikan sebagai berikut:", first_line_indent=0)

    add_heading("1. Kelebihan Penelitian", 2)
    add_p("• Disrupsi Paradigma Pemetaan Satelit: Menggeser konsep pemetaan satelit retrospektif tahunan menjadi sistem pemantauan Near Real-Time (NRT) berkecepatan tinggi yang diperbarui setiap beberapa hari.")
    add_p("• Representasi Probabilistik Sub-Piksel: Vektor probabilitas 9 kelas membuka fleksibilitas analisis sub-piksel, filtering ambang keyakinan, dan pembuatan komposit temporal bebas awan secara adaptif.")
    add_p("• Efisiensi Rekayasa Model FCNN: Berhasil membuktikan bahwa model konvolusi ultra-kompak (~100x lebih kecil dari U-Net) mampu menangani komputasi skala planet tanpa degradasi akurasi.")
    add_p("• Prinsip Sains Terbuka (Open Science): Pembukaan bobot model TensorFlow, kode sumber inferensi, dan katalog data di Google Earth Engine mendorong kolaborasi riset geoinformatika global.")

    add_heading("2. Kekurangan Penelitian", 2)
    add_p("• Inferensi Citra Tunggal (Single-Image Inference): Model memproses satu citra independen tanpa memanfaatkan deret waktu temporal citra sebelum/sesudahnya, sehingga kehilangan konteks fenologi tanaman musiman.")
    add_p("• Akurasi Rendah pada Kelas Transisi Vegetasi: Presisi padang rumput (Grass) yang hanya 28,8% dan recall vegetasi rawa (Flooded Veg.) 42,1% menunjukkan kerentanan model membedakan vegetasi bergradasi halus.")
    add_p("• Kelemahan Masking Heuristik: Ambang batas masking terkadang memotong objek daratan yang sangat terang (atap seng, pasir pantai) dan meloloskan kabut tipis di area tropis.")

    add_heading("3. Keterbatasan Data yang Digunakan", 2)
    add_p("• Ketergantungan Mutlak pada Sensor Optik: Di wilayah tropis khatulistiwa dengan tutupan awan persisten sepanjang tahun (seperti Indonesia), akuisisi optik sering mengalami kesenjangan data (data gaps) berkepanjangan.")
    add_p("• Kompromi Reflektansi Level-1C (TOA): Demi kecepatan komputasi NRT, model operasional memakai data TOA yang belum terkoreksi atmosfer sempurna, sehingga fluktuasi uap air dan aerosol musiman dapat mempengaruhi akurasi.")

    add_heading("4. Keterbatasan Metode yang Digunakan", 2)
    add_p("• Receptive Field Konvolusi Terbatas: Lapisan konvolusi lokal FCNN belum mampu mengekstrak konteks spasial makro jarak jauh (seperti pola daerah aliran sungai berskala regional) yang dapat dimodelkan oleh Vision Transformer (ViT).")
    add_p("• Efek Penghalusan Batas Spasial: Resampling bilinear pita 20m ke grid 10m menimbulkan efek kabur (edge blurring) pada batas-batas objek tajam.")

    add_heading("5. Saran Pengembangan Penelitian di Masa Mendatang", 2)
    add_p("• Fusi Multimodal Optik-Radar (Sentinel-1 SAR + Sentinel-2 MSI): Mengintegrasikan data radar SAR gelombang mikro Sentinel-1 (polarisasi VV/VH) yang kebal terhadap hambatan awan dan cuaca buruk, sangat krusial untuk pemantauan wilayah Indonesia.")
    add_p("• Implementasi Arsitektur Spatio-Temporal Deep Learning: Menerapkan model berbasis ConvLSTM atau Spatio-Temporal Transformer yang memproses time-series citra guna mendongkrak akurasi kelas Crops dan Grass.")
    add_p("• Fine-Tuning Khusus Ekosistem Indonesia: Melakukan penyesuaian bobot transfer learning pada bioma nusantara (membedakan hutan hujan primer, perkebunan kelapa sawit, karet, mangrove pesisir, dan persawahan terasering).")
    add_p("• Modul Cloud-Removal End-to-End: Mengintegrasikan jaringan generatif (GAN) untuk rekonstruksi piksel berawan secara otomatis.")

    # Bagian F
    add_heading("F. KETERKAITAN DENGAN MATERI KULIAH PENGINDERAAN JARAK JAUH (Bobot: 5 Poin)", 1)
    add_p("Artikel jurnal Dynamic World memiliki korelasi kurikuler yang sangat erat dan komprehensif dengan Capaian Pembelajaran Mata Kuliah (CPMK) Penginderaan Jarak Jauh di Program Studi Sarjana Informatika UPN \"Veteran\" Yogyakarta. Keterkaitan tersebut tercermin dalam 6 konsep fundamental perkuliahan:", first_line_indent=0)
    add_p("1. Hukum Radiasi Elektromagnetik & Tanda Tangan Spektral (Spectral Signature): Penelitian ini mengaplikasikan konsep pantulan gelombang elektromagnetik objek bumi. Pemanfaatan pita Red, Red Edge, NIR, dan SWIR pada model FCNN berakar langsung pada pemahaman biopisik bahwa klorofil daun menyerap gelombang merah kuat (absorpsi fotosintesis) dan memantulkan gelombang inframerah dekat secara masif, sedangkan air menyerap hampir seluruh gelombang inframerah.")
    add_p("2. Konsep Empat Resolusi Citra Satelit: Pemilihan Sentinel-2 merupakan implementasi nyata pemahaman resolusi spasial (10m), spektral (13 pita), temporal (5 hari), dan radiometrik (12-bit). Hal ini mengonfirmasi materi kuliah bahwa pemilihan sensor satelit harus disesuaikan secara presisi dengan skala detail spasial dan laju dinamika temporal fenomena yang diteliti.")
    add_p("3. Pra-Pengolahan Citra Digital (Digital Image Preprocessing): Tahapan kalibrasi radiometrik, konversi digital number ke reflektansi fisik TOA/BOA, interpolasi spasial, serta penyaringan derau awan/bayangan awan (cloud masking) merupakan perwujudan konkret dari materi perbaikan kualitas citra sebelum klasifikasi.")
    add_p("4. Evolusi Klasifikasi Citra Digital dalam Informatika: Makalah ini menggambarkan evolusi metode klasifikasi yang dipelajari di kelas: bermula dari pengklasifikasi statistik parametrik (Maximum Likelihood), berkembang ke algoritma Machine Learning non-parametrik (Random Forest, Support Vector Machine), hingga lompatan ke Deep Learning (Convolutional Neural Networks / FCNN) yang mampu mempelajari fitur tekstur dan spasial secara otomatis.")
    add_p("5. Evaluasi Akurasi dan Validasi Tematik Geospasial: Penggunaan tabel matriks konfusi (confusion matrix), perhitungan akurasi keseluruhan (Overall Accuracy), akurasi pembuat (Producer's Accuracy / Recall), dan akurasi pengguna (User's Accuracy / Precision) mencerminkan standar evaluasi hasil klasifikasi inderaja yang diajarkan dalam perkuliahan.")
    add_p("6. Geoinformatika dan Komputasi Geospasial Awan (Google Earth Engine): Mengintegrasikan keilmuan Informatika (rekayasa perangkat lunak, sistem terdistribusi, dan kecerdasan buatan) dengan platform komputasi awan geospasial Google Earth Engine untuk memproses data berukuran petabyte secara efisien.")

    # Daftar Pustaka
    add_heading("DAFTAR PUSTAKA ACUAN", 1)
    p_b1 = doc.add_paragraph()
    p_b1.paragraph_format.line_spacing = 1.15
    p_b1.paragraph_format.space_after = Pt(3)
    p_b1.add_run("[1] C. F. Brown, S. P. Brumby, B. Guzder-Williams, T. Birch, S. B. Hyde, J. C. Mazzariello, W. Czerwinski, V. J. Pasquarella, R. Haertel, S. Ilyushchenko, K. Schwehr, M. Weisse, F. Stolle, C. Hanson, O. Guinan, R. Moore, and A. M. Tait, \"Dynamic World, Near real-time global 10 m land use land cover mapping,\" Scientific Data, vol. 9, no. 1, art. no. 251, pp. 1–17, Jun. 2022. DOI: 10.1038/s41597-022-01307-4.")

    p_b2 = doc.add_paragraph()
    p_b2.paragraph_format.line_spacing = 1.15
    p_b2.paragraph_format.space_after = Pt(3)
    p_b2.add_run("[2] N. Gorelick, M. Hancher, M. Dixon, S. Ilyushchenko, D. Thau, and R. Moore, \"Google Earth Engine: Planetary-scale geospatial analysis for everyone,\" Remote Sensing of Environment, vol. 202, pp. 18–27, Dec. 2017. DOI: 10.1016/j.rse.2017.06.031.")

    p_b3 = doc.add_paragraph()
    p_b3.paragraph_format.line_spacing = 1.15
    p_b3.paragraph_format.space_after = Pt(3)
    p_b3.add_run("[3] M. Drusch, U. Del Bello, S. Carlier, O. Colin, V. Fernandez, F. Gascon, B. Hoersch, C. Isola, P. Laberinti, P. Martimort, A. Meygret, F. Spoto, O. Sy, F. Marchese, and P. Bargellini, \"Sentinel-2: ESA's Optical High-Resolution Mission for GMES Operational Services,\" Remote Sensing of Environment, vol. 120, pp. 25–36, May 2012. DOI: 10.1016/j.rse.2011.11.026.")

    p_b4 = doc.add_paragraph()
    p_b4.paragraph_format.line_spacing = 1.15
    p_b4.paragraph_format.space_after = Pt(3)
    p_b4.add_run("[4] J. Long, E. Shelhamer, and T. Darrell, \"Fully Convolutional Networks for Semantic Segmentation,\" in Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR), Boston, MA, USA, Jun. 2015, pp. 3431–3440.")

    p_b5 = doc.add_paragraph()
    p_b5.paragraph_format.line_spacing = 1.15
    p_b5.paragraph_format.space_after = Pt(3)
    p_b5.add_run("[5] S. V. Stehman and R. L. Czaplewski, \"Design and analysis for thematic map accuracy assessment: Fundamental principles,\" Remote Sensing of Environment, vol. 64, no. 3, pp. 331–344, Jun. 1998.")

    p_b6 = doc.add_paragraph()
    p_b6.paragraph_format.line_spacing = 1.15
    p_b6.paragraph_format.space_after = Pt(3)
    p_b6.add_run("[6] T. Lillesand, R. W. Kiefer, and J. Chipman, Remote Sensing and Image Interpretation, 7th ed. Hoboken, NJ, USA: John Wiley & Sons, 2015.")

    doc.save(docx_filename)
    print(f"DOCX successfully built: {docx_filename}")

'''

with open('build_perfect_7pages.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace the end to call build_docx()
text = text.replace('if __name__ == \'__main__\':\n    build_pdf()', docx_code + '\nif __name__ == \'__main__\':\n    build_pdf()\n    build_docx()\n')

with open('build_perfect_7pages.py', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated build_perfect_7pages.py with docx builder!')
