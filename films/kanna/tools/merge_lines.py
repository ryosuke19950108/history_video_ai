"""Join the five one-word steps (打つ。研ぐ。台を整える。刃を出す。引く。) into one line, then renumber."""
import json, sys
p = sys.argv[1]; L = json.load(open(p, encoding='utf-8'))
i = next(k for k, l in enumerate(L) if l['text'] == '打つ。')
if L[i + 4]['text'] == '引く。':
    L[i]['text'] = ''.join(l['text'] for l in L[i:i + 5]); del L[i + 1:i + 5]
for k, l in enumerate(L): l['id'] = f's{k+1:02d}'
json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(L), 'lines')
