import re
def say(i, t):
    s = re.sub(r'(\d+)m(\d+)cm', r'\1メートル\2センチ', t)
    s = re.sub(r'(\d+)km(?![a-zA-Z])', r'\1キロ', s)
    s = re.sub(r'(\d+)cm(?![a-zA-Z])', r'\1センチ', s)
    s = re.sub(r'(\d+)m(?![a-zA-Z])', r'\1メートル', s)
    s = s.replace('運び手', 'はこびて').replace('日本のカサガイ', 'にほんのカサガイ')
    s = re.sub(r'(\d+)メートル下', r'\1メートルした', s)
    return s
