with open(r'.\static\app.js', encoding='utf-8') as f:
    js = f.read()

idx1 = js.find('function renderFindingsList')
idx2 = js.find('function updateElaOpacity')
print(js[idx1:idx2])
