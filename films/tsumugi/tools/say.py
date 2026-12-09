import re
def say(i, t):
    for a, b in (('綿のような', 'わたのような'), ('その間に', 'そのあいだに'), ('細かったり', 'ほそかったり')):
        t = t.replace(a, b)
    t = t.replace('柄', 'がら')
    # 機 alone is はた (loom); keep 機械・織機・機関・機会・試験機・地機・高機・機織り
    return re.sub(r'(?<![織験地高])機(?![械関会織])', 'ハタ', t)
