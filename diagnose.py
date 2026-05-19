import fitz
import sys

doc = fitz.open(sys.argv[1])

import sys
sys.stdout.reconfigure(encoding='utf-8')

for p_num, page in enumerate(doc):
    blocks = page.get_text('dict')['blocks']
    for b in blocks:
        if b['type'] == 0:
            for l in b['lines']:
                for s in l['spans']:
                    text = s['text'].strip()
                    if "KÍ" in text or "ĐĂNG" in text or "HỌC" in text:
                        print(f"Page {p_num} Text: '{text}' at {s['bbox']}")
