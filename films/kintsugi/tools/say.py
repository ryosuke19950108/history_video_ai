import re
# readings for VOICEVOX (the subtitles keep the script's own words); longer keys first where they overlap
PAIRS = (('下宅部', 'しもやけべ'), ('刻苧', 'こくそ'), ('山や川', 'やまやかわ'), ('その間', 'そのあいだ'), ('楽茶碗', 'らくぢゃわん'), ('雪峯', 'せっぽう'),
         ('唐物', 'からもの'), ('角倉家', 'すみのくらけ'), ('龍泉窯', 'りゅうせんよう'), ('馬蝗絆', 'ばこうはん'), ('割れ口', 'われぐち'), ('呼び継ぎ', 'よびつぎ'),
         ('都へ', 'みやこへ'), ('室と', 'むろと'), ('室で', 'むろで'))
def say(i, t):
    for a, b in PAIRS: t = t.replace(a, b)
    t = re.sub(r'日本(?!橋)', 'にほん', t)
    return t
