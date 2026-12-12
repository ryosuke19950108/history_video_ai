"""Join the one-word sentences 刈る。…干す。 into a single narration line (one scene), then renumber."""
import json, sys
p = sys.argv[1]; L = json.load(open(p, encoding='utf-8'))
i = next(k for k, l in enumerate(L) if l['text'] == '刈る。')
j = next(k for k, l in enumerate(L) if l['text'] == '干す。')
L[i]['text'] = ''.join(l['text'] for l in L[i:j + 1]); del L[i + 1:j + 1]
for k, l in enumerate(L): l['id'] = f's{k+1:02d}'
json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(L), 'lines')
