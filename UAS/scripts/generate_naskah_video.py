# -*- coding: utf-8 -*-
"""
Generator Naskah Video Presentasi UAS (.docx & .pdf) untuk 6 anggota kelompok.
Mengonversi markdown (heading, tabel, bold, italic, blockquote, list) menjadi
dokumen Word dan PDF yang rapi dan siap pakai sebagai teleprompter.
"""

import os
import re
import pymupdf
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
UAS_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..'))
MD_PATH = os.path.join(UAS_DIR, 'NASKAH_VIDEO_PRESENTASI_UAS_PJJ.md')

font_dir = r'C:\Windows\Fonts'
pdfmetrics.registerFont(TTFont('TNR', os.path.join(font_dir, 'times.ttf')))
pdfmetrics.registerFont(TTFont('TNR-Bold', os.path.join(font_dir, 'timesbd.ttf')))
pdfmetrics.registerFont(TTFont('TNR-Italic', os.path.join(font_dir, 'timesi.ttf')))
pdfmetrics.registerFont(TTFont('TNR-BoldItalic', os.path.join(font_dir, 'timesbi.ttf')))
pdfmetrics.registerFontFamily(
    'TNR',
    normal='TNR',
    bold='TNR-Bold',
    italic='TNR-Italic',
    boldItalic='TNR-BoldItalic',
)


def clean_inline_tokens(text):
    """Normalize inline LaTeX math and strip markdown code backticks."""
    text = re.sub(r'\$([^$]+)\$', r'\1', text)
    text = text.replace(r'\kappa', 'κ')
    text = text.replace('`', '')
    return text.strip()


def md_to_rl_html(text):
    """Convert inline markdown (**bold**, *italic*, `code`, math) to ReportLab XML."""
    s = clean_inline_tokens(text)
    s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    s = re.sub(r'\*\*([^*\n]+)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'<i>\1</i>', s)
    return s


def add_formatted_runs(paragraph, text, font_size=10.5, base_color=None):
    """Add formatted python-docx runs preserving **bold** and *italic* spans."""
    s = clean_inline_tokens(text)
    tokens = re.split(r'(\*\*[^*\n]+\*\*|\*[^*\n]+\*)', s)
    for tok in tokens:
        if not tok:
            continue
        is_bold = False
        is_italic = False
        content = tok
        if tok.startswith('**') and tok.endswith('**') and len(tok) > 4:
            is_bold = True
            content = tok[2:-2]
        elif tok.startswith('*') and tok.endswith('*') and len(tok) > 2:
            is_italic = True
            content = tok[1:-1]
        run = paragraph.add_run(content)
        run.bold = is_bold
        run.italic = is_italic
        run.font.name = 'Times New Roman'
        run.font.size = Pt(font_size)
        if base_color is not None:
            run.font.color.rgb = base_color


def is_table_separator(line):
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    return bool(cells) and all(re.fullmatch(r':?-{3,}:?', c) for c in cells)


def parse_markdown_blocks(lines):
    """Parse markdown lines into structured blocks including grouped tables and quotes."""
    blocks = []
    i = 0
    n = len(lines)
    while i < n:
        raw = lines[i]
        s = raw.strip()
        if not s:
            i += 1
            continue
        if s == '---':
            blocks.append(('hr', None))
            i += 1
            continue
        if s.startswith('|') and '|' in s[1:]:
            rows = []
            while i < n and lines[i].strip().startswith('|'):
                row_line = lines[i].strip()
                if not is_table_separator(row_line):
                    cells = [c.strip() for c in row_line.strip('|').split('|')]
                    rows.append(cells)
                i += 1
            if rows:
                blocks.append(('table', rows))
            continue
        if s.startswith('> '):
            quote_lines = []
            while i < n and lines[i].strip().startswith('>'):
                qline = lines[i].strip()
                quote_lines.append(qline[1:].strip())
                i += 1
            blocks.append(('quote', quote_lines))
            continue
        if s.startswith('# '):
            blocks.append(('h1', s[2:].strip()))
        elif s.startswith('## '):
            blocks.append(('h2', s[3:].strip()))
        elif s.startswith('### '):
            blocks.append(('h3', s[4:].strip()))
        elif s.startswith('#### '):
            blocks.append(('h4', s[5:].strip()))
        elif re.match(r'^\d+\.\s+', s):
            blocks.append(('list', s))
        else:
            blocks.append(('para', s))
        i += 1
    return blocks


def set_cell_shading(cell, hex_color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)


def add_left_border_shading(paragraph, border_hex='1E3A8A', fill_hex='F8FAFC'):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="18" w:space="8" w:color="{border_hex}"/>'
        '</w:pBdr>'
    )
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    pPr.append(pBdr)
    pPr.append(shd)


def build_docx(blocks, out_docx):
    doc = Document()
    for s in doc.sections:
        s.top_margin = Cm(1.8)
        s.bottom_margin = Cm(1.8)
        s.left_margin = Cm(2.2)
        s.right_margin = Cm(2.0)

    normal = doc.styles['Normal']
    normal.font.name = 'Times New Roman'
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.25

    navy = RGBColor(0x0F, 0x17, 0x2A)
    blue = RGBColor(0x1E, 0x3A, 0x8A)
    emerald = RGBColor(0x04, 0x78, 0x57)
    slate = RGBColor(0x1E, 0x29, 0x3B)

    for btype, payload in blocks:
        if btype == 'hr':
            continue
        elif btype == 'h1':
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(clean_inline_tokens(payload))
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.size = Pt(15)
            r.font.color.rgb = navy
        elif btype == 'h2':
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(clean_inline_tokens(payload))
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.size = Pt(12.5)
            r.font.color.rgb = blue
        elif btype == 'h3':
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(3)
            r = p.add_run(clean_inline_tokens(payload))
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.size = Pt(11.5)
            r.font.color.rgb = blue
        elif btype == 'h4':
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(2)
            add_formatted_runs(p, payload, font_size=10.8, base_color=emerald)
            for run in p.runs:
                run.bold = True
        elif btype == 'list':
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.5)
            p.paragraph_format.space_after = Pt(3)
            add_formatted_runs(p, payload, font_size=10.5, base_color=navy)
        elif btype == 'quote':
            for qline in payload:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.6)
                p.paragraph_format.right_indent = Cm(0.2)
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.line_spacing = 1.28
                add_left_border_shading(p)
                add_formatted_runs(p, qline, font_size=10.5, base_color=slate)
        elif btype == 'table':
            nrows = len(payload)
            ncols = len(payload[0])
            table = doc.add_table(rows=nrows, cols=ncols)
            table.autofit = False
            set_table_borders(table)
            col_widths_cm = [1.5, 4.1, 2.0, 7.4, 1.8] if ncols == 5 else [16.8 / ncols] * ncols
            for r_idx, row in enumerate(payload):
                for c_idx in range(ncols):
                    cell = table.cell(r_idx, c_idx)
                    cell.width = Cm(col_widths_cm[c_idx])
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.line_spacing = 1.15
                    text_val = row[c_idx] if c_idx < len(row) else ''
                    if r_idx == 0:
                        set_cell_shading(cell, '0F172A')
                        run = p.add_run(clean_inline_tokens(text_val))
                        run.bold = True
                        run.font.name = 'Times New Roman'
                        run.font.size = Pt(9.5)
                        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                    else:
                        if r_idx % 2 == 0:
                            set_cell_shading(cell, 'F8FAFC')
                        add_formatted_runs(p, text_val, font_size=9.5, base_color=navy)
            sp = doc.add_paragraph()
            sp.paragraph_format.space_after = Pt(2)
        else:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(3)
            add_formatted_runs(p, payload, font_size=10.5, base_color=navy)

    doc.save(out_docx)


def build_pdf(blocks, out_pdf):
    pdf = SimpleDocTemplate(
        out_pdf,
        pagesize=A4,
        leftMargin=2.0 * cm,
        rightMargin=1.8 * cm,
        topMargin=1.6 * cm,
        bottomMargin=1.6 * cm,
    )
    avail_w = A4[0] - 3.8 * cm

    s_title = ParagraphStyle(
        'Title', fontName='TNR-Bold', fontSize=14, leading=18,
        spaceBefore=2, spaceAfter=2, textColor=colors.HexColor('#0F172A'),
    )
    s_h2 = ParagraphStyle(
        'H2', fontName='TNR-Bold', fontSize=11.5, leading=15,
        spaceBefore=8, spaceAfter=4, textColor=colors.HexColor('#1E3A8A'),
    )
    s_h3 = ParagraphStyle(
        'H3', fontName='TNR-Bold', fontSize=10.8, leading=14,
        spaceBefore=8, spaceAfter=3, textColor=colors.HexColor('#0F172A'),
    )
    s_h4 = ParagraphStyle(
        'H4', fontName='TNR-Bold', fontSize=10.2, leading=13.5,
        spaceBefore=5, spaceAfter=2, textColor=colors.HexColor('#047857'),
    )
    s_body = ParagraphStyle(
        'Body', fontName='TNR', fontSize=9.8, leading=13.5,
        spaceAfter=3, alignment=4, textColor=colors.HexColor('#0F172A'),
    )
    s_list = ParagraphStyle(
        'List', fontName='TNR', fontSize=9.8, leading=13.5,
        leftIndent=12, spaceAfter=3, alignment=4, textColor=colors.HexColor('#0F172A'),
    )
    s_quote = ParagraphStyle(
        'Quote', fontName='TNR', fontSize=9.8, leading=13.6,
        spaceBefore=1, spaceAfter=2, alignment=4, textColor=colors.HexColor('#1E293B'),
    )
    s_th = ParagraphStyle(
        'TH', fontName='TNR-Bold', fontSize=9.0, leading=11.5,
        textColor=colors.white,
    )
    s_td = ParagraphStyle(
        'TD', fontName='TNR', fontSize=8.8, leading=11.5,
        textColor=colors.HexColor('#0F172A'),
    )
    s_td_c = ParagraphStyle(
        'TDC', fontName='TNR', fontSize=8.8, leading=11.5,
        alignment=1, textColor=colors.HexColor('#0F172A'),
    )

    story = []
    for btype, payload in blocks:
        if btype == 'hr':
            story.append(Spacer(1, 3))
            story.append(HRFlowable(width='100%', thickness=0.6, color=colors.HexColor('#CBD5E1')))
            story.append(Spacer(1, 4))
        elif btype == 'h1':
            story.append(Paragraph(md_to_rl_html(payload), s_title))
        elif btype == 'h2':
            story.append(Paragraph(md_to_rl_html(payload), s_h2))
        elif btype == 'h3':
            story.append(Paragraph(md_to_rl_html(payload), s_h3))
        elif btype == 'h4':
            story.append(Paragraph(md_to_rl_html(payload), s_h4))
        elif btype == 'list':
            story.append(Paragraph(md_to_rl_html(payload), s_list))
        elif btype == 'quote':
            quote_paras = [[Paragraph(md_to_rl_html(ql), s_quote)] for ql in payload]
            q_tbl = Table(quote_paras, colWidths=[avail_w])
            q_tbl.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F8FAFC')),
                ('LINEBEFORE', (0, 0), (0, -1), 2.5, colors.HexColor('#1E3A8A')),
                ('LEFTPADDING', (0, 0), (-1, -1), 9),
                ('RIGHTPADDING', (0, 0), (-1, -1), 8),
                ('TOPPADDING', (0, 0), (-1, -1), 3),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
            ]))
            story.append(q_tbl)
            story.append(Spacer(1, 4))
        elif btype == 'table':
            ncols = len(payload[0])
            col_widths = (
                [1.45 * cm, 4.0 * cm, 1.9 * cm, avail_w - 9.15 * cm, 1.8 * cm]
                if ncols == 5 else [avail_w / ncols] * ncols
            )
            tbl_data = []
            for r_idx, row in enumerate(payload):
                row_cells = []
                for c_idx in range(ncols):
                    val = row[c_idx] if c_idx < len(row) else ''
                    if r_idx == 0:
                        row_cells.append(Paragraph(clean_inline_tokens(val), s_th))
                    else:
                        st = s_td_c if (ncols == 5 and c_idx in (0, 2, 4)) else s_td
                        row_cells.append(Paragraph(md_to_rl_html(val), st))
                tbl_data.append(row_cells)
            t = Table(tbl_data, colWidths=col_widths, repeatRows=1)
            t.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0F172A')),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
                ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#CBD5E1')),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('LEFTPADDING', (0, 0), (-1, -1), 5),
                ('RIGHTPADDING', (0, 0), (-1, -1), 5),
                ('TOPPADDING', (0, 0), (-1, -1), 4),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
            ]))
            story.append(t)
            story.append(Spacer(1, 6))
        else:
            story.append(Paragraph(md_to_rl_html(payload), s_body))

    pdf.build(story)


def build_naskah_docs():
    with open(MD_PATH, 'r', encoding='utf-8') as f:
        lines = f.read().splitlines()

    blocks = parse_markdown_blocks(lines)

    out_docx = os.path.join(UAS_DIR, 'Naskah_Video_Presentasi_UAS_PJJ.docx')
    out_pdf = os.path.join(UAS_DIR, 'Naskah_Video_Presentasi_UAS_PJJ.pdf')

    build_docx(blocks, out_docx)
    build_pdf(blocks, out_pdf)

    pdoc = pymupdf.open(out_pdf)
    print(f'Naskah DOCX created: {out_docx}')
    print(f'Naskah PDF created: {out_pdf} ({pdoc.page_count} pages)')


if __name__ == '__main__':
    build_naskah_docs()
