# roles → pictures and film clips found (public domain / CC0; see SOURCES.jsonl). Roles without a picture fall back to cards.
R = {}
STAMP = {}
# film clips (public domain; none shows Takayama or chasen-making: marked 参考映像)
CLIPS = {'craft': ('clip_kyoto1946_bamboo_splitting', '参考映像：竹を割る・京都 1946年'), 'craft2': ('clip_kyoto1946_basket_weaver', '参考映像：竹細工・京都 1946年'),
         'fan': ('clip_kyoto1946_bamboo_fan_frame', '参考映像：竹の骨・京都 1946年'), 'potter': ('clip_kyoto1946_tea_bowl_potter', '参考映像：茶碗づくり・京都 1946年'),
         'meal': ('clip_kyoto1946_family_meal_tea', '参考映像：家の食卓・京都 1946年'), 'kitchen': ('clip_kyoto1946_kitchen_hands', '参考映像：台所・京都 1946年'),
         'street': ('clip_kyoto1946_kimono_women_street', '参考映像：京都の町 1946年'), 'teahouse': ('clip_kyoto1946_teahouse_street', '参考映像：京都の町家 1946年'),
         'roofs': ('clip_kyoto1946_rooftops', '参考映像：京都の家並み 1946年'), 'honganji': ('clip_kyoto1946_honganji_roofs', '参考映像：本願寺・京都 1946年'),
         'cloth': ('clip_kyoto1946_street_cloth_stretching', '参考映像：京都の通り 1946年'), 'chionin': ('clip_kyoto1946_chionin_procession', '参考映像：知恩院 1946年'),
         'toji': ('clip_kyoto1946_toji_pagoda_torii', '参考映像：東寺 1946年'), 'heian': ('clip_kyoto1946_heian_shrine', '参考映像：平安神宮 1946年'),
         'terrace': ('clip_japan1946_terraced_fields', '参考映像：冬の段々畑 1946年'), 'hoe': ('clip_japan1946_women_hoeing_terrace', '参考映像：冬の畑仕事 1946年'),
         'train': ('clip_japan1946_train_window_fields', '参考映像：車窓の田畑 1946年'), 'rice': ('clip_japan1946_rice_planting', '参考映像：田植え 1946年'),
         'winnow': ('clip_osaka_nara_road1946_barley_winnowing', '参考映像：大阪・奈良間 1946年'), 'thresh': ('clip_japan1946_barley_threshing', '参考映像：脱穀 1946年'),
         'plough': ('clip_japan1959_rice_planting_ox_plough', '参考映像：田おこし 1959年'), 'straw': ('clip_japan1959_harvested_paddies_straw', '参考映像：刈り取った田 1959年'),
         'teapick': ('clip_japan1959_tea_plantation_picking', '参考映像：茶摘み 1959年'), 'kinkaku': ('clip_kyoto1959_kinkakuji', '参考映像：金閣 1959年'),
         'todaiji': ('clip_nara1959_todaiji', '参考映像：東大寺 1959年'), 'deer': ('clip_nara1959_deer_park', '参考映像：奈良公園 1959年'),
         'kasuga': ('clip_nara1959_kasuga_lanterns', '参考映像：春日の灯籠 1959年'), 'grove': ('clip_bamboo1929_giant_bamboo_grove', '参考映像：竹林（ジャワ）1929年'),
         'boards': ('clip_bamboo1929_splitting_bamboo_boards', '参考映像：竹を開く（ジャワ）1929年'), 'pump': ('clip_kyoto1946_water_pump_street', '参考映像：京都の通り 1946年')}
for k, (c, st) in CLIPS.items(): R[k] = c; STAMP[c] = st
R.update({'bamboo': 'grove', 'bamboo2': 'boards', 'tea': 'teapick', 'tea2': 'meal', 'village': 'street', 'boat': 'train'})
