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
# pictures (public domain / CC0; see SOURCES_photos.jsonl). None shows Takayama itself: items from elsewhere are marked 参考
PICS = {'chasen': ('rk_zeshin_plum_chasen', '柴田是真「梅と茶筌」'), 'chasen2': ('wc_chasen_bamboo_whisk', '参考：宋代式の竹の茶筅（復元品）'),
        'chasen3': ('aic_hokusai_chasen_seller', '葛飾北斎「茶筌売りの僧」'), 'chasen4': ('met_utamaro_chasen_uri', '喜多川歌麿「茶筌売り」の仮装'),
        'tines': ('wc_chasen_bamboo_whisk', '参考：宋代式の竹の茶筅（復元品）'),
        'matcha': ('cma_woman_tea_ceremony', '茶を点てる女性（江戸時代の版画）'), 'matcha2': ('rk_ceremony_japanese', '明治の茶の湯（手彩色写真）'),
        'teabowl': ('aic_raku_bowl', '楽焼の茶碗'), 'teabowl2': ('cma_momoyama_teabowl', '桃山時代の茶碗'), 'chaire': ('cma_muromachi_chaire', '室町時代の茶入れ'),
        'chashaku': ('rk_shuraku_tea_utensils', '茶道具の版画（茶杓と茶碗）'), 'teaprint': ('met_zeshin_tea_apparatus', '柴田是真「茶道具」'),
        'teaprint2': ('aic_rintei_tea_utensil_box', '茶道具の箱（江戸時代の版画）'), 'teaphoto': ('rk_four_women_tea', '明治の茶会（手彩色写真）'),
        'tearoom': ('rk_enami_tea_party', '明治の茶の湯（T.Enami 撮影）'), 'song': ('wc_liu_songnian_niancha', '参考：劉松年「撵茶図」南宋'),
        'songbook': ('wc_chaju_tuzan_zhufushuai', '参考：『茶具図賛』の竹の茶筅「竺副帥」'), 'chinatea': ('wc_song_doucha', '参考：「闘茶図」南宋'),
        'monk': ('aic_kiyonaga_teahouse_yushima', '参考：江戸の茶屋（清長）'), 'juko': ('wc_juko_portrait_ndl', '村田珠光の肖像（後世の肖像集）'),
        'renga': ('wc_huizong_wenhui', '参考：「文会図」宋'), 'rikyu': ('wc_rikyu_portrait_tohaku', '千利休像'), 'hideyoshi': ('wc_hideyoshi_portrait', '豊臣秀吉像'),
        'hachiku': ('wc_henonis_huntington', 'ハチク（米国の植物園）'), 'bamboo_p': ('wc_bamboo_nodes', '参考：竹の節'), 'basket': ('aic_rinshi_basket', '参考：竹の花籠'),
        'night': ('aic_hiroshige_kanbara_snow', '参考：広重「蒲原 夜之雪」'), 'kyotobamboo': ('rk_road_bamboo_forest', '参考：明治の竹林の道'),
        'peddler': ('aic_kiyomitsu_chasen_peddler', '茶筌売りに扮した役者（清満）'), 'kuyo': ('wc_chasen_kuyo_josho_ji', '参考：茶筌塚（東京・浄正寺）'),
        'takayama': ('takawide', '高山の空中写真（国土地理院）'),
        'utensils': ('met_tea_utensil_display', '茶道具の飾り（古写真）'), 'kettle': ('cma_muromachi_kettle', '室町時代の茶釜'),
        'mizusashi': ('cma_momoyama_mizusashi', '桃山時代の水指'), 'jian': ('aic_song_jian_bowl', '参考：宋の建盞'), 'gongyu': ('cma_jian_gongyu_bowl', '参考：「供御」銘の建盞 宋'),
        'harefur': ('met_harefur_bowl_jp', '参考：禾目の天目茶碗'), 'oribe': ('met_oribe_clog_bowl', '織部の沓形茶碗'), 'tangyin': ('aic_tangyin_bamboo_tea_stove', '参考：唐寅「竹炉図」明'),
        'inkbamboo': ('cma_song_ink_bamboo', '参考：墨竹図'), 'bamboosnow': ('cma_bamboo_snow', '雪の竹（墨画）'), 'grovescreen': ('met_bamboo_grove_screen', '竹林図屏風'),
        'hokusaibamboo': ('met_hokusai_bamboo', '葛飾北斎「竹」'), 'hedge': ('met_hokusai_bamboo_hedge', '参考：北斎「久米村竹籬」'),
        'shoots': ('met_zeshin_bamboo_shoots', '柴田是真「筍」'), 'snowgrove': ('aic_harunobu_bamboo_grove', '鈴木春信「竹林を行く」'),
        'fukiage': ('rk_fukiage_bamboo_grove', '参考：明治の竹林'), 'bamboopath': ('rk_women_bamboo_path', '参考：明治の竹林の道'),
        'kettlefly': ('aic_buncho_flying_kettle', '「茶釜」の芝居絵（文調）'), 'teahouse_p': ('aic_hokusai_teahouse', '参考：北斎「街道の茶屋」'),
        'osen': ('met_harunobu_osen_teahouse', '春信「笠森お仙」'), 'gion': ('rk_harunobu_gion_teahouse', '春信「祇園の茶屋」'),
        'sakai': ('aic_hiroshige_sakai_sails', '広重「堺の帰帆」'), 'fanpeddler': ('aic_harunobu_fan_peddler', '参考：春信「扇売り」'),
        'kyotoview': ('rk_kyoto_from_maruyama', '明治の京都（円山から）'), 'kasuga_p': ('rk_nara_kasuga_lanterns', '明治の春日の灯籠'),
        'kitano': ('rk_kitano_tenmangu_kusakabe', '明治の北野天満宮（日下部金兵衛）'), 'shizugatake': ('rk_yoshitoshi_hideyoshi_shizugatake', '月岡芳年「賤ヶ岳月」'),
        'rikyu2': ('met_rikyu_portrait', '千利休像（辞世入り）'), 'tanuki': ('rk_tanuki_tea_ceremony', '参考：狸の茶の湯（戯画）')}
for k, (f, st) in PICS.items(): R[k] = f; STAMP[f] = st
