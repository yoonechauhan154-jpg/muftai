#!/usr/bin/env python3
"""Assembles the complete generate_site.py from parts in scripts/parts/."""
import os, glob

PARTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'parts')
OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'generate_site.py')

parts = sorted(glob.glob(os.path.join(PARTS_DIR, '*.py')))
with open(OUTPUT, 'w', encoding='utf-8') as out:
    for p in parts:
        with open(p, 'r', encoding='utf-8') as f:
            out.write(f.read())
        out.write('\n\n')
print(f'Assembled {len(parts)} parts into generate_site.py')
