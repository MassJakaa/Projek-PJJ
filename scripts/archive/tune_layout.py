# -*- coding: utf-8 -*-
import re

with open('generate_report.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Update styles for compact, elegant academic layout
text = text.replace("leading=18,\n        spaceAfter=8,", "leading=17,\n        spaceAfter=3,")
text = text.replace("spaceBefore=14,\n        spaceAfter=6,", "spaceBefore=6,\n        spaceAfter=2,")
text = text.replace("spaceBefore=10,\n        spaceAfter=4,", "spaceBefore=5,\n        spaceAfter=2,")
text = text.replace("Spacer(1, 8)", "Spacer(1, 3)")
text = text.replace("Spacer(1, 6)", "Spacer(1, 2)")
text = text.replace("Spacer(1, 10)", "Spacer(1, 3)")
text = text.replace("width=15.0*cm, height=8.1*cm", "width=13.5*cm, height=6.8*cm")
text = text.replace("('TOPPADDING', (0,0), (-1,-1), 4)", "('TOPPADDING', (0,0), (-1,-1), 1.5)")
text = text.replace("('BOTTOMPADDING', (0,0), (-1,-1), 4)", "('BOTTOMPADDING', (0,0), (-1,-1), 1.5)")
text = text.replace("('TOPPADDING', (0,0), (-1,-1), 3)", "('TOPPADDING', (0,0), (-1,-1), 1.5)")
text = text.replace("('BOTTOMPADDING', (0,0), (-1,-1), 3)", "('BOTTOMPADDING', (0,0), (-1,-1), 1.5)")

with open('generate_report.py', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated generate_report.py successfully.')
