# -*- coding: utf-8 -*-
with open('generate_compact_upn_report.py', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('width=14.0*cm, height=6.4*cm', 'width=13.0*cm, height=5.5*cm')
text = text.replace("('TOPPADDING', (0,0), (-1,-1), 1.0)", "('TOPPADDING', (0,0), (-1,-1), 0.6)")
text = text.replace("('BOTTOMPADDING', (0,0), (-1,-1), 1.0)", "('BOTTOMPADDING', (0,0), (-1,-1), 0.6)")
text = text.replace("fontSize=8.5, leading=12", "fontSize=8, leading=10.5")

with open('generate_compact_upn_report.py', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated settings via adjust_to_6pages.py!')
