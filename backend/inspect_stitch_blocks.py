with open(r'.\stitch_screens\document_review_hero_scrutiny_workspace\code.html', encoding='utf-8') as f:
    text = f.read()

import re

# Find major layout blocks in the original Stitch file
sections = re.findall(r'(<!--.*?-->|<header[\s\S]*?</header>|<aside[\s\S]*?</aside>|<main[\s\S]*?>)', text)
for s in sections[:20]:
    if s.startswith('<!--'):
        print(s.strip())
    elif s.startswith('<header'):
        print(f"<HEADER: {len(s)} chars>")
    elif s.startswith('<aside'):
        print(f"<ASIDE: {len(s)} chars>")
    elif s.startswith('<main'):
        print(s)
