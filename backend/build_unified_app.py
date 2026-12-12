# -*- coding: utf-8 -*-
"""
Builder to generate unified static/index.html and static/app.js for AICTE CertiShield
Integrating:
- All 4 Stitch Screens (Hero Scrutiny Workspace, Review Queue, Institution Portal, Director Radar)
- Benchmark Evaluation Dashboard (PRD G2, Blind Test, Confusion Matrix, 60-doc dataset)
- APH Statutory Rules Handbook & Editor
- Live Upload & Forensics Lab
- Role Switcher (Institution, Scrutiny Officer, Regional Director)
- Dynamic Bounding Boxes, ELA slider, Keyboard Shortcuts (j/k, a/r/x, e)
- Compliance with frontend-rules.md (tabular-nums, accessibility, visible focus, high contrast)
"""
import os
import re

BASE_DIR = r'.'
STITCH_DIR = os.path.join(BASE_DIR, 'stitch_screens')
STATIC_DIR = os.path.join(BASE_DIR, 'static')

def read_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def write_file(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Builder initialized...")
