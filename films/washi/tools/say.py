import re
def say(i, t):
    # readings VOICEVOX gets wrong even with the dictionary (checked against the kana output)
    for a, b in (('仏の教え', 'ほとけの教え'), ('写す経や', '写すきょうや'), ('写した経の', '写したきょうの'), ('時を越えて', 'ときを越えて'),
                 ('漉き上がった紙', 'すきあがったかみ'), ('漉いた紙', 'すいたかみ'), ('強い紙だ', 'つよいかみだ'), ('粉に', 'こなに'),
                 ('乾くまでの間にも', '乾くまでのあいだにも')):
        t = t.replace(a, b)
    t = re.sub(r'都(?!合)', 'みやこ', t)
    t = re.sub(r'表(?=[にのと])', 'おもて', t)
    t = re.sub(r'日本(?!書紀)', 'にほん', t)
    return t
