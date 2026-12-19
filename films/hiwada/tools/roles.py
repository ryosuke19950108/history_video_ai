# roles → pictures and film clips found (public domain / CC0 / GSI; see SOURCES.jsonl, SOURCES_clips.jsonl).
# No film shows bark harvesting or roofing with bark: every clip is marked 参考映像. A picture role may also be filled by a clip.
R = {}
STAMP = {}
CLIPS = {
    'c_itsu_roofs': ('clip_miyajima1946_itsukushima_roofs', '参考映像：厳島神社 1946年'),
    'c_itsu_torii': ('clip_miyajima1946_torii_pagoda', '参考映像：厳島神社 1946年'),
    'c_chionin': ('clip_kyoto1946_chionin_procession', '参考映像：知恩院 1946年'),
    'toji': ('clip_kyoto1946_toji_pagoda_torii', '参考映像：東寺の瓦屋根 1946年'),
    'heian': ('clip_kyoto1946_heian_shrine_halls', '参考映像：平安神宮（大極殿を模した瓦屋根）1946年'),
    'c_eaves': ('clip_kyoto1946_heian_shrine_eaves', '参考映像：平安神宮 1946年'),
    'c_bell': ('clip_kyoto1946_shrine_bell_prayer', '参考映像：京都の神社 1946年'),
    'c_rooftops': ('clip_kyoto1946_rooftops', '参考映像：京都の家並み 1946年'),
    'c_honganji': ('clip_kyoto1946_honganji_roofs', '参考映像：本願寺の瓦屋根 1946年'),
    'c_roofpan': ('clip_kyoto1946_roofscape_pan', '参考映像：京都の屋根 1946年'),
    'c_wagon': ('clip_kyoto1946_wagonsmith_workshop', '参考映像：金槌を使う職人・京都 1946年'),
    'c_pines': ('clip_niihama1946_pine_trees_trimming', '参考映像：松の手入れ・新居浜 1946年'),
    'c_sawmill': ('clip_maizuru1946_sawmill_logs', '参考映像：製材所・舞鶴 1946年'),
    'c_hut': ('clip_maizuru1946_log_pond_hillside_hut', '参考映像：山すその小屋・舞鶴 1946年'),
    'c_carts': ('clip_kudamatsu1946_pine_root_carts', '参考映像：山の荷運び・下松 1946年'),
    'c_chop': ('clip_kudamatsu1946_root_chopping', '参考映像：根を割る・下松 1946年'),
    'c_house': ('clip_hiroshima1946_country_house', '参考映像：広島県の農村 1946年'),
    'c_slope': ('clip_hiroshima1946_pine_slope_smoke_clearing', '参考映像：山の斜面・広島県 1946年'),
    'logc': ('clip_hiroshima1946_hillside_logs_clearing', '参考映像：伐採の山・広島県 1946年'),
    'c_felling': ('clip_hiroshima1946_tree_felling_saw', '参考映像：木を伐る・広島県 1946年'),
    'c_nikko': ('clip_nikko1959_valley_cedar_torii', '参考映像：日光の杉木立 1959年'),
    'c_nikko2': ('clip_nikko1959_cedar_approach_crowds', '参考映像：日光の杉並木 1959年'),
    'c_toshogu': ('clip_nikko1959_toshogu_buildings', '参考映像：日光東照宮 1959年'),
    'c_kinkaku': ('clip_kyoto1959_kinkakuji', '参考映像：金閣 1959年'),
    'c_todaiji': ('clip_nara1959_todaiji', '参考映像：東大寺の瓦屋根 1959年'),
    'c_kasuga': ('clip_nara1959_kasuga_torii_lanterns', '参考映像：春日大社 1959年'),
    'c_drawknife': ('clip_japan1943_thatched_village_timber', '参考映像：丸太の皮をむく 1930年代末'),
    'handwork': ('clip_japan1943_wood_bamboo_crafts', '参考映像：木工の職人 1930年代末'),
    'c_gorge': ('clip_hozu1900_boat_rapids', '参考映像：山あいの急流 1900年頃'),
    'c_raft': ('clip_hozu1900_log_raft_rapids', '参考映像：筏で木を運ぶ 1900年頃'),
}
for k, (c, st) in CLIPS.items(): R[k] = c; STAMP[c] = st
PICS = {
    'p_kiyo_a': ('rk_kiyomizu_1890a', '明治の清水寺（古写真）'), 'p_kiyo_b': ('rk_kiyomizu_1890b', '明治の清水寺（古写真）'),
    'p_kiyo_h': ('aic_kiyomizu_hiroshige', '歌川広重「京都名所 清水」'),
    'p_itsu_above': ('rk_itsukushima_above', '明治の厳島神社（古写真）'), 'p_itsu_torii': ('rk_miyajima_torii', '明治の厳島の鳥居（古写真）'),
    'p_itsu_fest': ('aic_itsukushima_festival', '広重「安芸 厳島祭礼」'), 'p_itsu_screen': ('met_itsukushima_screen', '「厳島・吉野花見図屏風」'),
    'p_izumo': ('aic_izumo_hotohoto', '広重「出雲 大社ほとほと祭」'),
    'p_kasuga': ('rk_kasuga_part', '明治の春日大社（古写真）'), 'p_kitano': ('rk_kitano', '明治の北野天満宮（古写真）'),
    'p_shimogamo': ('rk_shimogamo_road', '明治の下鴨神社への道（古写真）'), 'p_byodoin': ('rk_byodoin', '参考：明治の平等院（古写真）'),
    'p_todaiji': ('rk_todaiji_hall', '参考：明治の東大寺大仏殿（古写真）'),
    'p_daigoku': ('rk_daigokuden_heian_jingu', '参考：平安神宮（大極殿を模した建物）明治'),
    'p_daigoku2': ('met_daigokuden_painting', '参考：平安神宮 大極殿（明治の絵）'),
    'p_heiji': ('met_hogen_heiji', '「保元・平治物語絵」屏風'), 'p_kitano_engi': ('met_kitano_tenjin_engi', '「北野天神縁起絵巻」'),
    'p_kamo': ('cma_kamo_horse_race', '「賀茂競馬図」'),
    'p_carpenters': ('rk_carpenters_planing', '明治の大工（古写真）'), 'p_haruna': ('rk_forest_road_haruna', '明治の榛名の森の道（古写真）'),
    'p_sawyers': ('met_totomi_sawyers', '葛飾北斎「遠江山中」'), 'p_woodcutters': ('met_goshun_woodcutters', '呉春「樵漁図屏風」'),
    'p_kiso_snow': ('met_kiso_gorge_snow', '「木曽路の雪」'), 'p_timberyards': ('aic_timber_yards', '橋から見た材木置き場（版画）'),
    'p_lumber': ('cma_hokusai_lumber_yard', '葛飾北斎「材木置き場」'), 'p_fukagawa': ('met_fukagawa_lumber', '広重「深川木場」'),
    'p_mist': ('aic_mishima_mist', '広重「三島 朝霧」'), 'p_shono': ('cma_shono_rain', '広重「庄野 白雨」'),
    'p_miyanokoshi': ('aic_kiso_miyanokoshi', '広重「木曽海道 宮ノ越」'), 'p_suhara': ('aic_kiso_suhara_shower', '広重「木曽海道 須原」'),
    'p_tsumagome': ('aic_kiso_tsumagome', '広重「木曽海道 妻籠」'), 'p_agematsu': ('aic_kiso_agematsu', '広重「木曽海道 上松」'),
    'p_midono': ('aic_kiso_midono', '広重「木曽海道 三留野」'), 'p_ochiai': ('aic_kiso_ochiai', '広重「木曽海道 落合」'),
    'p_yuzu': ('aic_yuzu_nembutsu', '「融通念仏縁起」'),
    'p_kaki': ('met_hoitsu_persimmon', '酒井抱一「柿図屏風」'), 'p_kaki2': ('aic_picking_persimmons', '柿の実をとる（版画）'),
    'p_kaki3': ('met_utamaro_persimmons', '喜多川歌麿「柿もぎ」'),
}
for k, (f, st) in PICS.items(): R[k] = f; STAMP[f] = st
for g, st in {'gosho': '京都御所（紫宸殿・清涼殿は檜皮葺き）', 'izumo': '出雲大社', 'kiyomizu': '清水寺',
              'itsuku': '厳島神社', 'nagiso': '長野県南木曽町', 'zenkoji': '善光寺', 'kansai': '近畿の山々'}.items():
    STAMP[g] = '空中写真：' + st + '（国土地理院）'
PICS.update({
    'p_eaves_toji': ('wc_hiwada_eaves_toji', '参考：檜皮葺の軒先（東寺 御影堂）'), 'p_toyokuni': ('wc_hiwada_roof_toyokuni', '参考：檜皮葺の屋根の反り（豊国神社）'),
    'p_eitoku': ('wc_eitoku_cypress_screen', '狩野永徳「檜図屏風」'), 'p_siebold': ('wc_hinoki_siebold', 'ヒノキの植物図（シーボルト『日本植物誌』）'),
    'p_ishizaki': ('wc_hinoki_ishizaki', 'ヒノキの枝（石崎融思の写生）'), 'p_genji': ('aic_genji_screen', '参考：「源氏物語図屏風」の御殿'),
    'p_zenkoji_fire': ('wc_zenkoji_fire_engi', '『善光寺縁起』の火災の場面'), 'p_zenkoji': ('wc_zenkoji_print', '信濃 善光寺（江戸後期の版画）'),
    'p_onofalls': ('cma_kiso_ono_falls', '葛飾北斎「木曽海道小野ノ瀑布」'), 'p_plum': ('aic_kameido_plum', '歌川広重「亀戸梅屋舗」'),
    'p_norway': ('wc_norway_kvitveggen', 'ノルウェー山村の草屋根（1880年代）'), 'p_norway2': ('wc_norway_old_stue', 'ノルウェーの草屋根の家'),
})
for k, (f, st) in PICS.items(): R[k] = f; STAMP[f] = st
# script roles → the above
R.update({
    'forest': 'p_haruna', 'hinoki': 'p_eitoku', 'kiyomizu': 'p_kiyo_a', 'itsukushima': 'c_itsu_roofs',
    'hiwada': 'p_itsu_above', 'hiwada2': 'p_toyokuni', 'eave': 'p_eaves_toji', 'roofer': 'c_wagon', 'bark': 'c_drawknife',
    'shrine': 'c_kasuga', 'hiwada3': 'p_kitano', 'shrine2': 'c_bell', 'izumo': 'p_izumo', 'forest2': 'c_nikko2',
    'tiles': 'c_honganji', 'tiles2': 'c_todaiji', 'shishinden': 'gosho', 'fire': 'p_heiji', 'fire2': 'p_zenkoji_fire',
    'palace': 'p_genji', 'shrine3': 'c_itsu_torii', 'forest3': 'p_woodcutters', 'hinoki2': 'p_siebold',
    'hinoki3': 'p_ishizaki', 'forest4': 'p_ochiai', 'forest5': 'c_pines', 'mountain': 'p_onofalls', 'timber': 'p_sawyers',
    'forest6': 'c_slope', 'carpenter': 'p_carpenters', 'logging': 'c_felling', 'timber2': 'c_sawmill', 'rain': 'p_shono',
    'hut': 'c_hut', 'rain2': 'p_suhara', 'bark2': 'p_lumber', 'forest7': 'c_chop', 'timber3': 'c_raft',
    'mountain2': 'c_gorge', 'slope': 'c_carts', 'timber4': 'p_fukagawa', 'village': 'c_house', 'village2': 'c_rooftops',
    'cedar': 'c_nikko', 'mist': 'p_mist', 'irori': 'p_yuzu', 'village3': 'p_tsumagome', 'izumo2': 'izumo',
    'shrine4': 'p_kasuga', 'shishinden2': 'gosho', 'itsukushima2': 'p_itsu_screen', 'palace2': 'p_kamo',
    'mountain3': 'p_agematsu', 'kiyomizu2': 'p_kiyo_h', 'sacred': 'c_nikko', 'forest8': 'c_raft', 'hiwada4': 'c_itsu_roofs',
    'forest9': 'p_kiso_snow', 'mountain4': 'p_woodcutters', 'kaki': 'p_kaki', 'ume': 'p_plum', 'eave2': 'p_eaves_toji',
    'hinoki4': 'p_midono',
})
EXTRA = {39: 'p_norway', 231: 'p_kitano_engi', 243: 'p_kiyo_b'}
# cards over moving film: every plain card gets a clip behind it, from a pool that suits its chapter
POOL = [(1, ['c_itsu_roofs', 'c_nikko', 'c_roofpan', 'c_felling']),            # opening
        (17, ['c_itsu_roofs', 'c_eaves', 'c_wagon', 'handwork', 'c_bell']),      # 木の皮の屋根
        (50, ['toji', 'c_honganji', 'heian', 'c_chionin', 'c_todaiji']),         # 飛鳥の宮の屋根
        (78, ['c_nikko', 'c_slope', 'c_nikko2', 'c_pines']),                     # 縄1本で木に登る
        (118, ['c_slope', 'c_felling', 'c_pines', 'c_nikko2']),                  # 80本のヒノキ
        (150, ['c_felling', 'logc', 'c_sawmill', 'c_drawknife', 'c_hut']),       # 倒れた木が教えた
        (174, ['c_raft', 'c_gorge', 'c_carts', 'c_house']),                      # 山を守る知恵
        (200, ['c_house', 'c_rooftops', 'c_pines', 'c_chop']),                   # 季節を読む暦
        (225, ['c_kasuga', 'c_toshogu', 'c_itsu_torii', 'c_bell', 'c_kinkaku']), # 神と帝の屋根
        (263, ['c_felling', 'c_nikko', 'handwork', 'c_itsu_roofs', 'c_eaves'])]  # 25人の山仕事
BGCLIP = {}
_k = {}
for _i, _s in enumerate(S):
    _n = _i + 1
    if _s.get('layout') not in ('card', 'rows', 'bars') or '_role' in _s or '_clip' in _s: continue
    _start = max(a for a, _ in POOL if a <= _n); _pool = dict(POOL)[_start]
    _j = _k.get(_start, 0); _k[_start] = _j + 1
    BGCLIP[_n] = _pool[_j % len(_pool)]
