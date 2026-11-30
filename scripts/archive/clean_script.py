# -*- coding: utf-8 -*-
with open('build_perfect_7pages.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

clean_lines = lines[:518]
clean_lines.append("\nif __name__ == '__main__':\n    build_pdf()\n")

with open('build_perfect_7pages.py', 'w', encoding='utf-8') as f:
    f.writelines(clean_lines)

print('Cleaned build_perfect_7pages.py successfully!')
