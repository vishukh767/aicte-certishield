with open(r'.\static\app.js', encoding='utf-8') as f:
    js = f.read()

import re
print("Functions in app.js:")
for m in re.findall(r'function\s+([a-zA-Z0-9_]+)\s*\(', js):
    print(" -", m)
