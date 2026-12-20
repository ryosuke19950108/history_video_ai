"""No joins for this film; renumber only."""
import json, sys
p = sys.argv[1]; L = json.load(open(p, encoding='utf-8'))
for k, l in enumerate(L): l['id'] = f's{k+1:02d}'
json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(L), 'lines')
