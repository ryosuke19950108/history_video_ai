import re
# readings for VOICEVOX (the subtitles keep the script's own words); longer keys first where they overlap
PAIRS = (('水引', 'みずひき'), ('固めた', 'かためた'), ('同じ力', 'おなじちから'), ('明と', 'ミンと'), ('明から', 'ミンから'), ('飛鳥の宮', 'あすかのみや'),
         ('村の社', 'むらのやしろ'), ('なぜ日本で', 'なぜ、にほんで'), ('日本髪', 'ニホンガミ'), ('作り手', 'つくりて'), ('黒白', 'コクビャク'), ('2組合わせた', 'ふたくみ あわせた'),
         ('結び切り', 'ムスビキリ'), ('米や', 'こめや'), ('桜井文七', 'サクライブンシチ'), ('文七', 'ブンシチ'), ('大銀杏', 'おおいちょう'), ('同じ紙', 'おなじかみ'),
         ('国中', 'くにじゅう'))
def say(i, t):
    for a, b in sorted(PAIRS, key=lambda p: -len(p[0])): t = t.replace(a, b)
    t = re.sub(r'日本(?!橋)', 'にほん', t)
    return t
