"""Generate a portable, offline edition from the repository data."""
from pathlib import Path
import json
root = Path(__file__).resolve().parent

def read(name):
    return (root / name).read_text(encoding='utf8')

cards = read('cards.txt').split()
assert len(cards) == 144
data = json.loads(read('cases.json'))
assert data and all(isinstance(n,int) and 1 <= n <= 144
                    for case in data for row in case['rows'] for n in row['cards'])
def encode(value):
    return json.dumps(value, ensure_ascii=False, indent=2).replace('<', r'\u003c')
page = read('app.in').replace('/*CARDS*/', encode(cards)).replace('/*DATA*/', encode(data))
(root / '史局.html').write_text(page, encoding='utf8')
