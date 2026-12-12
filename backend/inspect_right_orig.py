with open(r'.\stitch_screens\document_review_hero_scrutiny_workspace\code.html', encoding='utf-8') as f:
    text = f.read()

idx_right = text.find('<!-- RIGHT COLUMN: Inspector Notebook & Field Diff')
print("Right column starts at:", idx_right)
print("Context around right column start (500 chars before, 800 chars after):")
print(text[idx_right-500:idx_right+800].encode('ascii', errors='replace').decode('ascii'))
