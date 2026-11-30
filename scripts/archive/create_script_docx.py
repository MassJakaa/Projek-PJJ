import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import re
import os

doc = docx.Document()

# Set margins
for sec in doc.sections:
    sec.top_margin = Inches(0.8)
    sec.bottom_margin = Inches(0.8)
    sec.left_margin = Inches(0.8)
    sec.right_margin = Inches(0.8)

# Title
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p_title.add_run('NASKAH VIDEO PRESENTASI (SPEAKING SCRIPT)\nANALISIS KRITIS JURNAL ILMIAH PENGINDERAAN JAUH')
r.bold = True
r.font.size = Pt(14)
r.font.name = 'Arial'
r.font.color.rgb = RGBColor(0x00, 0x33, 0x66)

# Meta
p_meta = doc.add_paragraph()
p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_meta.paragraph_format.space_after = Pt(14)
r_meta = p_meta.add_run('Mata Kuliah: Penginderaan Jarak Jauh (123210553) | Dosen: Budi Santosa, S.Si., M.T.\nPresenter: Rafi Dzaka Pratama Putra (NIM: 123240104 / IF-B) | Estimasi Durasi: 6 - 8 Menit')
r_meta.font.size = Pt(10)
r_meta.font.italic = True
r_meta.font.name = 'Arial'

# Read markdown content
with open('Naskah_Video_Presentasi_ETS_PJJ.md', 'r', encoding='utf-8') as f:
    text = f.read()

slides = re.split(r'###\s+SLIDE\s+', text)[1:]

for idx, slide_block in enumerate(slides, 1):
    lines = slide_block.strip().splitlines()
    header_line = lines[0]
    
    # Add slide heading
    h = doc.add_heading(f'SLIDE {header_line}', level=1)
    h.paragraph_format.space_before = Pt(14)
    h.paragraph_format.space_after = Pt(4)
    for run in h.runs:
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.name = 'Arial'
        run.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
    
    # Extract Visual, Gestur, and Speech
    visual_text = ''
    gestur_text = ''
    speech_lines = []
    in_speech = False
    
    for l in lines[1:]:
        l_str = l.strip()
        if l_str.startswith('* **Tampilan Visual:**'):
            visual_text = l_str.replace('* **Tampilan Visual:**', '').strip()
        elif l_str.startswith('* **Gestur:**'):
            gestur_text = l_str.replace('* **Gestur:**', '').strip()
        elif '> **[NASKAH UCAPAN]:**' in l_str:
            in_speech = True
        elif in_speech:
            if l_str.startswith('>'):
                speech_lines.append(l_str.lstrip('>').strip())
            elif l_str == '---' or l_str.startswith('## '):
                in_speech = False
    
    # Table for Cue (Visual & Gestur)
    if visual_text or gestur_text:
        tbl = doc.add_table(rows=1, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.rows[0].cells[0].width = Inches(3.3)
        tbl.rows[0].cells[1].width = Inches(3.3)
        
        c0 = tbl.rows[0].cells[0].paragraphs[0]
        c0.paragraph_format.space_after = Pt(2)
        r0 = c0.add_run(f'📌 Visual: {visual_text}')
        r0.font.size = Pt(9)
        r0.font.italic = True
        r0.font.name = 'Calibri'
        
        c1 = tbl.rows[0].cells[1].paragraphs[0]
        c1.paragraph_format.space_after = Pt(2)
        r1 = c1.add_run(f'🎯 Gestur: {gestur_text}')
        r1.font.size = Pt(9)
        r1.font.italic = True
        r1.font.name = 'Calibri'
    
    # Speech Paragraphs
    clean_speech = '\n'.join([s for s in speech_lines if s]).strip('\"')
    speech_paras = clean_speech.split('\n\n')
    for sp in speech_paras:
        if sp.strip():
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.left_indent = Inches(0.2)
            r_sp = p.add_run(sp.strip())
            r_sp.font.size = Pt(11)
            r_sp.font.name = 'Calibri'

# Add Timing Table at end
doc.add_heading('TABEL ALOKASI WAKTU (TARGET 7 MENIT)', level=1)
timing_data = [
    ("Slide 1: Pembuka", "Salam, Identitas Mahasiswa UPN, Dosen, & Judul", "45 detik", "00:45"),
    ("Slide 2: Pendahuluan", "Masalah Peta Tahunan, Metadata Jurnal Nature Q1, 6 Pilar PJJ", "50 detik", "01:35"),
    ("Slide 3: Data & Sensor", "Sentinel-2 MSI, L1C/L2A, 4 Dimensi Resolusi Satelit", "55 detik", "02:30"),
    ("Slide 4: Metodologi", "7 Tahapan, Diagram Alur Metodologi, Pra-Pengolahan Citra", "60 detik", "03:30"),
    ("Slide 5: Algoritma FCNN", "FCNN Ultra-Ringan, Dual-Pathway Loss, Google Cloud & GEE", "60 detik", "04:30"),
    ("Slide 6: Hasil & Akurasi", "Produk GEE, Overall Accuracy 73,8%, Komparasi Produk ESA", "60 detik", "05:30"),
    ("Slide 7: Evaluasi Kritis", "Kelebihan, Keterbatasan Data/Metode, Rekomendasi Solusi", "70 detik", "06:40"),
    ("Slide 8: Penutup", "Kesimpulan Saintifik, Refleksi Informatika, Salam Penutup", "45 detik", "07:25")
]

tbl_t = doc.add_table(rows=len(timing_data)+1, cols=4)
tbl_t.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ["Bagian Presentasi", "Materi Pokok", "Durasi", "Kumulatif"]
for j, h in enumerate(headers):
    hdr_cell = tbl_t.rows[0].cells[j].paragraphs[0].add_run(h)
    hdr_cell.bold = True
    hdr_cell.font.size = Pt(9.5)

for i, row in enumerate(timing_data):
    for j, val in enumerate(row):
        c = tbl_t.rows[i+1].cells[j].paragraphs[0].add_run(val)
        c.font.size = Pt(9)

docx_path = 'Naskah_Video_Presentasi_ETS_PJJ.docx'
doc.save(docx_path)
print(f'Successfully generated {docx_path}!')
