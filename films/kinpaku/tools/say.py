"""What VOICEVOX reads where the engine's own reading is wrong (checked with the engine's accent_phrases)."""
def say(i, t):
    for a, b in (('叩けば', 'たたけば'), ('要であること', 'かなめであること'), ('要だった', 'かなめだった'), ('守る人', '守るひと'),
                 ('表の戸', 'おもての戸'), ('表に出た', 'おもてに出た'), ('椀の縁', '椀のふち'), ('紙の間に', 'かみのあいだに'), ('百万石', 'ひゃくまんごく'), ('槌の跡', 'つちの跡')):
        t = t.replace(a, b)
    return t
