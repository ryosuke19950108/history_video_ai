"""Join runs of very short sentences into one narration line (one scene each), then renumber."""
import json, sys
p = sys.argv[1]; L = json.load(open(p, encoding='utf-8'))
for a, b in (('藁は赤くない。', '土も赤くない。'),):
    i = next(k for k, l in enumerate(L) if l['text'] == a); j = next(k for k, l in enumerate(L) if l['text'] == b)
    L[i]['text'] = ''.join(l['text'] for l in L[i:j + 1]); del L[i + 1:j + 1]
for k, l in enumerate(L): l['id'] = f's{k+1:02d}'
json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(L), 'lines')
