with open(r'.\stitch_screens\document_review_hero_scrutiny_workspace\code.html', encoding='utf-8') as f:
    text = f.read()

import re

# Look for split screen workstation body
idx = text.find('<!-- Split Screen Workstation Body -->')
print("Split Screen starts at:", idx)
# Print the next 2000 chars
print(text[idx:idx+1500].encode('ascii', errors='replace').decode('ascii'))
