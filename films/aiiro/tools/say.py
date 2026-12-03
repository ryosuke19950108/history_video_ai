"""What VOICEVOX reads where the engine's own reading is wrong (checked with the engine's accent_phrases)."""
def say(i, t):
    for a, b in (('都の役人', 'みやこの役人'), ('熟させる', 'じゅくさせる'), ('農家', 'のうか'), ('山道', 'やまみち'),
                 ('東京2020大会', 'とうきょうにいぜろにいぜろ大会'), ('布団の表', '布団のおもて')):
        t = t.replace(a, b)
    return t
