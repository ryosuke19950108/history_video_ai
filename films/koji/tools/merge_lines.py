"""Join runs of very short sentences into one narration line (one scene each), then renumber."""
import json, sys
p = sys.argv[1]; L = json.load(open(p, encoding='utf-8'))
for a, b in (('米を蒸す。', '種を残す。'), ('温度計もない。', '頼りになるのは手のひらと鼻と舌だけである。')):
    i = next(k for k, l in enumerate(L) if l['text'] == a); j = next(k for k, l in enumerate(L) if l['text'] == b)
    L[i]['text'] = ''.join(l['text'] for l in L[i:j + 1]); del L[i + 1:j + 1]
for k, l in enumerate(L): l['id'] = f's{k+1:02d}'
json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(L), 'lines')
