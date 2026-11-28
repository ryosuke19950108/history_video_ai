import re
def say(i, t):
    s = re.sub(r'(\d+)m(\d+)cm', r'\1メートル\2センチ', t)
    s = re.sub(r'(\d+)m(?![a-zA-Z])', r'\1メートル', s)
    s = s.replace('柵', 'さく').replace('4つ立て', '4つたて').replace('ひざ下', 'ひざした')
    return s
