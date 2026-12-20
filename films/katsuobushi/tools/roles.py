# roles for 鰹節はなぜ硬いのか — exec'd by make_scenes.py (S, R, STAMP, EXTRA, BGCLIP, CHBG in scope)
# picture role → asset key (photos: assets/<key>.jpg; film clips: clip:<key>); every picture is public domain / CC0 (SOURCES.jsonl, SOURCES_clips.jsonl)
R.update({
 'fish_print': 'aic_hiroshige_bonito', 'fish_market': 'clip_market_fishmonger', 'mold_micro': 'wc_aspergillus_conidia_phil',
 'kitchen': 'aic_utamaro_kitchen', 'kitchen2': 'loc_kitchen_1900', 'soba': 'aic_shunsho_soba', 'chef': 'clip_kitchen_cutting_vegetables',
 'brittany': 'wc_concarneau_retour_1913', 'fish_print2': 'met_hiroshige_katsuo', 'coast': 'clip_sea_tuna_clipper_coast',
 'kojiki': 'wc_kojiki_shinpukuji', 'ise': 'wc_ise_sangu_hiroshige', 'ise2': 'wc_ise_sengyo_kuniyoshi', 'shrine_roof': 'wc_katsuogi_yukiden',
 'sengoku': 'wc_tanegashima_matchlock', 'sengoku2': 'aic_hokkei_dried_bonito', 'castle': 'rk_nagoya_castle', 'edo': 'met_hokusai_nihonbashi',
 'catch': 'clip_catch_brailing_tuna', 'smoke': 'clip_fire_salt_pans_flames', 'sky': 'clip_sea_sunset_fishing_boat',
 'lab': 'clip_lab_cultures', 'mold_micro2': 'wc_aspergillus_niger', 'lab2': 'wc_aspergillus_flavus_dish', 'lab3': 'clip_lab_microbes',
 'edo_people': 'aic_utamaro_kitchen2', 'rain': 'loc_drying_fish', 'boats': 'aic_hokusai_choshi_boats', 'beach': 'wc_tosa_58', 'rain2': 'loc_wakasa_karei',
 'fire': 'clip_fire_brick_vat_ovens', 'tosa': 'aic_tosa_katsuobushi', 'tosa2': 'ndl_sankai_tosa_katsuo_fishing', 'maldives': 'wc_maldives_dhoni',
 'market': 'clip_tropics_canal_market', 'spice': 'rk_malacca_view', 'ryukyu_ship': 'wc_ryukyu_junk_1831', 'ship': 'wc_ryukyu_ship_1721',
 'voyage': 'clip_sea_bow_wave', 'port': 'rk_malacca_sea', 'cargo': 'wc_cargo_ships_yoshitoyo', 'kura': 'clip_market_shop_street_1959',
 'kura2': 'met_shunman_kitchen_utensils', 'brew': 'ndl_sankai_itami_sake', 'koji': 'ndl_sankai_koji_making', 'edo_town': 'wc_edo_odenmacho_hiroshige',
 'edo_town2': 'met_eisen_nihonbashi', 'restaurant': 'met_utamaro_sashimi', 'samurai': 'met_nihonbashi_morning', 'gift': 'cma_kunisada_hatsugatsuo',
 'nihonbashi': 'wc_hatsugatsuo_nihonbashi_1864', 'shop': 'rk_nihonbashi_merchants', 'smokehut': 'ndl_sankai_katsuo_boiling_drying',
 'readers': 'wc_onsen_banzuke_1851', 'smoketown': 'clip_port_beppu_harbor', 'smokehouse': 'wc_chuuk_dried_bonito_1931', 'frozen': 'clip_port_hiroshima_boats',
 'meal': 'clip_food_family_meal', 'kombu': 'wc_kombu_drying_1905',
 'x_spoil': 'wc_skipjack_market', 'x_kagoshima': 'wc_katsuo_kagoshima', 'x_keiga': 'wc_katsuo_keiga', 'x_block': 'wc_katsuobushi_block', 'x_ishizaki': 'wc_katsuo_ishizaki',
 'x_suzaku': 'wc_heijo_suzakumon', 'x_heijo': 'wc_heijo_model', 'x_boildry': 'ndl_sankai_katsuo_boiling_drying', 'x_hatsu': 'met_bonito_card',
 'x_butcher': 'ndl_sankai_katsuo_butchering', 'x_landing': 'ndl_sankai_katsuo_landing', 'x_moronobu': 'met_moronobu_kitchen', 'x_maple': 'aic_harunobu_maple_fire',
 'x_fishers': 'rk_fishers_boat_1884', 'x_rbr': 'wc_maldives_rbr1', 'x_yodo': 'rk_osaka_yodo_ship', 'x_ajikawa': 'rk_osaka_ajikawa', 'x_eisen': 'wc_eisen_april_katsuo',
 'x_shiba': 'rk_shiba_fishmarket', 'x_kitchen': 'loc_kitchen_house', 'x_shimada': 'wc_skipjack_shimada_1951', 'x_1884': 'wc_katsuo_1884', 'x_miso': 'wc_miso_soup',
 'x_stove': 'loc_cookstove_inn', 'x_shoal': 'wc_skipjack_shoal', 'x_quercus': 'wc_quercus_serrata', 'x_planing': 'clip_craft_planing_wood', 'x_seine': 'clip_catch_boats_full_of_fish',
 'x_cannery': 'clip_factory_cannery_1919', 'x_steam': 'clip_steam_barrels', 'x_frying': 'clip_food_frying_fish', 'x_chop': 'clip_fire_chopping_wood', 'x_dry': 'clip_dry_grain_mats',
})
# cards that become pictures (line number → role; the card's two lines become kicker and title)
EXTRA.update({3: 'x_spoil', 45: 'x_kagoshima', 54: 'x_keiga', 59: 'x_block', 61: 'x_ishizaki', 67: 'x_suzaku', 70: 'x_heijo', 72: 'x_boildry', 95: 'x_hatsu',
              102: 'x_butcher', 105: 'x_landing', 111: 'x_chop', 128: 'x_dry', 157: 'x_moronobu', 168: 'x_maple', 177: 'x_fishers', 189: 'x_rbr', 203: 'x_yodo',
              215: 'x_ajikawa', 250: 'x_eisen', 257: 'x_shiba', 285: 'x_kitchen', 290: 'x_shimada', 295: 'x_1884', 301: 'x_miso', 303: 'x_stove',
              39: 'x_planing', 40: 'x_seine', 46: 'x_cannery', 142: 'x_steam', 172: 'x_shoal', 292: 'x_frying'})
# stamps: what a picture is when it is not literally the thing named (参考)
for k in ('clip_market_fishmonger', 'clip_kitchen_cutting_vegetables', 'clip_sea_tuna_clipper_coast', 'clip_catch_brailing_tuna', 'clip_fire_salt_pans_flames', 'clip_sea_sunset_fishing_boat',
          'clip_lab_cultures', 'clip_lab_microbes', 'clip_fire_brick_vat_ovens', 'clip_tropics_canal_market', 'clip_sea_bow_wave', 'clip_market_shop_street_1959', 'clip_port_beppu_harbor',
          'clip_port_hiroshima_boats', 'clip_food_family_meal', 'clip_craft_planing_wood', 'clip_catch_boats_full_of_fish', 'clip_factory_cannery_1919', 'clip_steam_barrels',
          'clip_food_frying_fish', 'clip_fire_chopping_wood', 'clip_dry_grain_mats'):
    STAMP[k] = '参考映像'
STAMP.update({'wc_kombu_drying_1905': '参考：昆布を干す浜（明治期）', 'wc_aspergillus_conidia_phil': '参考：コウジカビの仲間（顕微鏡写真）', 'wc_aspergillus_niger': '参考：コウジカビの仲間（顕微鏡写真）', 'wc_aspergillus_flavus_dish': '参考：培養したカビ',
              'wc_concarneau_retour_1913': '参考：ブルターニュの港（1913年）', 'wc_tanegashima_matchlock': '参考：火縄銃（戦国時代）', 'rk_nagoya_castle': '参考：名古屋城（明治期の写真）',
              'loc_drying_fish': '参考：魚を干す浜（明治期の写真）', 'wc_maldives_dhoni': '参考：モルディブの船（現代）', 'wc_maldives_rbr1': '参考：モルディブの浜（現代）',
              'rk_malacca_view': '参考：マラッカ（18世紀の版画）', 'rk_malacca_sea': '参考：海から見たマラッカ（1764年）', 'met_shunman_kitchen_utensils': '参考',
              'wc_onsen_banzuke_1851': '参考：番付の刷り物（温泉の番付、1851年）', 'wc_chuuk_dried_bonito_1931': '参考：鰹節工場（1931年）', 'aic_harunobu_maple_fire': '参考',
              'met_inro_bonito': '参考：カツオを描いた印籠', 'rk_fishers_boat_1884': '参考', 'loc_cookstove_inn': '参考', 'met_nihonbashi_morning': '参考：日本橋の大名行列',
              'aic_shunsho_soba': '参考', 'met_moronobu_kitchen': '参考', 'wc_skipjack_shimada_1951': '参考：カツオを調べる研究者（1951年）'})
# chapter cards over moving film
CHBG.update({'01': 'clip_kitchen_stove_pot', '02': 'clip_sea_tuna_clipper_coast', '03': 'clip_fire_salt_pans_flames', '04': 'clip_lab_cultures', '05': 'clip_sea_drift_net_1919',
             '06': 'clip_tropics_harbor_ships', '07': 'clip_sea_bow_wave', '08': 'clip_market_asakusa_1959', '09': 'clip_port_hiroshima_boats'})
# every remaining plain card (and bars) gets moving film behind it, from its chapter's pool; two cards in a row share one clip
POOL = [['clip_sea_poleline_fishing', 'clip_kitchen_stove_pot'],
        ['clip_craft_planing_wood', 'clip_food_table_chopsticks', 'clip_kitchen_stove_pot', 'clip_steam_barrels'],
        ['clip_sea_tuna_clipper_coast', 'clip_catch_beach_seine_1916', 'clip_sea_hawaii_fishpond_coast', 'clip_market_kyoto_stalls'],
        ['clip_fire_brick_vat_ovens', 'clip_fire_salt_pans_row', 'clip_dry_grain_sun', 'clip_fire_chopping_wood', 'clip_salt_round_brine_pans'],
        ['clip_lab_microbes', 'clip_lab_cultures', 'clip_steam_barrels'],
        ['clip_sea_drift_net_1919', 'clip_catch_boats_full_of_fish', 'clip_nets_mending_drying', 'clip_sea_sunset_fishing_boat'],
        ['clip_tropics_batavia_canal', 'clip_tropics_harbor_ships', 'clip_tropics_canal_market', 'clip_sea_bow_wave'],
        ['clip_port_moored_boats', 'clip_market_shop_street_1959', 'clip_factory_cannery_1919', 'clip_sea_tuna_seiner_net'],
        ['clip_market_asakusa_1959', 'clip_market_openair_crowd', 'clip_market_fishcake_stall', 'clip_market_kyoto_stalls'],
        ['clip_port_hiroshima_boats', 'clip_sea_ama_divers', 'clip_food_family_meal', 'clip_food_frying_fish', 'clip_port_beppu_harbor']]
_ch, _j, _run = 0, 0, 0
for _n, _s in enumerate(S, 1):
    if _s.get('layout') == 'chapter': _ch += 1; _j = 0; _run = 0; continue
    if _n in EXTRA: continue
    if _s.get('layout') in ('card', 'bars') and not _s.get('bg'):
        _p = POOL[_ch]; BGCLIP[_n] = _p[(_j // 2) % len(_p)]; _j += 1

XTEXT = {3: ('放っておけば', 'その日のうちに傷む'), 45: ('6匹ぶんの魚が', '1匹ほどの重さに'), 54: ('では、鰹節は', 'いつ生まれたのか'), 59: ('堅い魚と書いて', '「かつお」と読む'), 61: ('干して硬くした姿のほうが', '身近だったから'), 67: ('同じ時代の法律', '都へ納める品にカツオ'), 70: ('そして', '煮汁を煮詰めた調味料'), 72: ('だしの文化の', '遠い祖先'), 95: ('刺身とは', '正反対の物差し'), 102: ('機械が進んだ今でも', '手でなければ'), 105: ('煮た身はもろく', '持ち上げただけで割れる'), 111: ('1度に', '乾かしきることはできない'), 128: ('火加減を間違えても', '途中で傷んでしまう'), 157: ('それでも', '正しい道を選び取った'), 168: ('しかも煙には', '腐るのを防ぐ働き'), 177: ('よその浜に知られれば', '商売の強みが失われる'), 189: ('形も作り方も', '鰹節とよく似ている'), 203: ('腐らず、かさばらず', 'どの港でも売れる'), 215: ('荷を開けた商人は', 'がっかりしたに違いない'), 250: ('値が高くても売れるなら', '手間を惜しまない'), 257: ('節が高く売れれば', '産地どうしの競争も'), 285: ('便利な小袋や液体のだし', '台所の音が静かに'), 290: ('育てるカビが選び抜かれても', '待つ時間は昔と同じ'), 295: ('見る人が見れば', '誰の手がかかったかまで'), 301: ('その一瞬のために', '半年という月日'), 303: ('毎朝の汁物は', '感心されるためではない'), 39: ('同じ1本の節が', '刃の当て方で別の顔に'), 40: ('数字で見ると', 'その変わりようがわかる'), 46: ('それだけ目方が減るものを', 'なぜ作り続けたのか'), 142: ('どんなカビでも', 'よいわけではない'), 172: ('このままでは', '全部だめになる'), 292: ('昔のままでは', '続けられないことも多い')}
