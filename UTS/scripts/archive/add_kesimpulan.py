# -*- coding: utf-8 -*-
with open('generate_compact_upn_report.py', 'r', encoding='utf-8') as f:
    text = f.read()

kesimpulan_pdf = """
    story.append(Paragraph("<b>5.6. Kesimpulan Ringkas Evaluasi Kritis</b>", sub_title))
    story.append(Paragraph(
        "Penelitian <i>Dynamic World</i> sukses mendisrupsi pemetaan tutupan lahan satelit melalui penerapan arsitektur FCNN ultra-ringan (~100x lebih kompak dari U-Net) pada platform Google Earth Engine. Menghasilkan produk LULC 10m kontinu Near Real-Time pertama di dunia dengan Overall Accuracy 73,8% yang menyamai tingkat konsistensi annotator manusia (77,8%). Studi ini menjadi model integrasi ideal antara kecerdasan artifisial, komputasi awan terdistribusi, dan sains penginderaan jauh bagi mahasiswa Informatika.",
        body_style
    ))
"""

kesimpulan_docx = """
    add_heading("5.6. Kesimpulan Ringkas Evaluasi Kritis", 2)
    add_p("Penelitian Dynamic World sukses mendisrupsi pemetaan tutupan lahan satelit melalui penerapan arsitektur FCNN ultra-ringan (~100x lebih kompak dari U-Net) pada platform Google Earth Engine. Menghasilkan produk LULC 10m kontinu Near Real-Time pertama di dunia dengan Overall Accuracy 73,8% yang menyamai tingkat konsistensi annotator manusia (77,8%). Studi ini menjadi model integrasi ideal antara kecerdasan artifisial, komputasi awan terdistribusi, dan sains penginderaan jauh bagi mahasiswa Informatika.")
"""

# Insert before DAFTAR PUSTAKA
text = text.replace('    # ==========================\n    # DAFTAR PUSTAKA\n    # ==========================\n    story.append(Paragraph("<b>DAFTAR PUSTAKA</b>", bab_title))',
                    kesimpulan_pdf + '\n    # ==========================\n    # DAFTAR PUSTAKA\n    # ==========================\n    story.append(Paragraph("<b>DAFTAR PUSTAKA</b>", bab_title))')

text = text.replace('    # DAFTAR PUSTAKA\n    add_heading("DAFTAR PUSTAKA", 1)',
                    kesimpulan_docx + '\n    # DAFTAR PUSTAKA\n    add_heading("DAFTAR PUSTAKA", 1)')

with open('generate_compact_upn_report.py', 'w', encoding='utf-8') as f:
    f.write(text)

print('Added Kesimpulan to generate_compact_upn_report.py!')
