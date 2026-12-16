"""Write the text of every page of a PDF to a JSON list (page 1 first), running head and folio removed.
python3 -I pagetexts.py book.pdf out.json"""
import sys, json, fitz
d = fitz.open(sys.argv[1]); out = []
for p in d:
    h = p.rect.height
    blocks = [b for b in p.get_text('blocks', sort=False) if b[6] == 0]
    body = [b[4] for b in blocks if b[1] > 50 and b[3] < h - 40]
    head = [b[4] for b in blocks if b[1] <= 50]
    out.append({'head': ' '.join(' '.join(head).split()), 'text': '\n'.join(body)})
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False)
print(len(out), 'pages', sum(len(x['text'].split()) for x in out), 'words')
