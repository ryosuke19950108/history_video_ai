# roles → keys of pictures and film clips actually found (public domain / CC0; SOURCES.jsonl, SOURCES_clips.jsonl). exec'd by make_scenes.py
R.update({
 'hero': 'rijks_kunisada_futamigaura_sunrise', 'nyear': 'rijks_gakutei_moon_shimekazari', 'torii': 'loc_torii_hirano_tenjin', 'house_door': 'loc_farmhouse_miyanoshita_1880',
 'bale': 'loc_baling_rice_field_1905', 'hero2': 'cma_kuniyoshi_futamigaura_triptych', 'izumo': 'loc_sadahide_izumo_taisha', 'torii2': 'rijks_torii_nikko_1860s',
 'sacred_tree': 'loc_big_tree_shrine_myogi', 'nyear2': 'met_new_year_decorations_shinsai', 'straw': 'loc_rice_harvest_homeward_1905', 'wakazari': 'aic_new_year_decorations_shinsai',
 'year_end': 'met_kadomatsu_shunman', 'shrine_many': 'loc_shinto_entrance_nara', 'korea': 'loc_korea_thatched_hut_family_1901', 'sea_village': 'rijks_nias_village_1900s',
 'jomon_site': 'cma_jomon_cooking_vessel', 'jomon_pot': 'met_jomon_cord_marked_vessel', 'net': 'loc_philippines_hand_twisting_rope_1907', 'jomon_pot2': 'cma_jomon_deep_vessel_cord',
 'kojiki': 'ndl_kojiki_kanei_1644_cover', 'straw_ends': 'ndl_kojiki_kanei_1644_text', 'manyo': 'ndl_manyoshu_keicho_vol1', 'izumo2': 'aic_hiroshige_izumo_taisha_hotohoto',
 'snow_village': 'met_farmers_twelve_months_screen', 'winter_straw': 'met_farm_laborer_mino_1870s', 'winter_work': 'met_zeshin_rice_drying_frame', 'izumo3': 'ndl_izumo_taisha_panorama_1942',
 'straw_hands': 'ndl_oshiegusa_rice_threshing_straw_1873', 'mushiro': 'loc_rice_drying_straw_mats_1902', 'izumo4': 'loc_torii_hirano_tenjin', 'izumo5': 'rijks_haruna_shrine_kusakabe',
 'jomon_obj': 'met_jomon_deep_pot', 'old_book': 'ndl_ise_meisho_myth_1797', 'shrine_rite': 'loc_shinto_priests_consecrating', 'purify': 'rijks_shunman_gohei_staff',
 'farmhouse': 'loc_farmhouse_miyanoshita_1880', 'irori': 'loc_new_year_home_1905', 'irori2': 'loc_farmer_straw_raincoat_1901', 'kojiki2': 'ndl_kojiki_kanei_1644_text',
 'iwato': 'loc_ama_no_iwato_print_1890', 'iwato2': 'cma_hokkei_uzume', 'iwato3': 'cma_hokkei_tajikarao', 'torii3': 'loc_torii_nagasaki', 'shrine_winter': 'met_hokusai_women_shrine_visit',
 'iwato4': 'aic_hokkei_iwato_drummer', 'nyear3': 'aic_hiroshige_futami_fuji', 'nyear4': 'rijks_kuniyasu_new_year_decoration', 'snake': 'met_netsuke_coiled_snake_red',
 'snake2': 'met_hokusai_pheasant_snake', 'izumo6': 'ndl_taisha_ryujajin_scroll', 'raijin': 'rijks_kiyomitsu_raijin_girl', 'farmer': 'loc_rice_harvest_sickle_1905',
 'farmer2': 'loc_farmers_returning_rice_1900', 'korea2': 'loc_korea_village_seoul_1904', 'korea3': 'loc_korea_grass_rope_wall_1904', 'korea4': 'loc_korea_house_thatch_1910',
 'sea_village2': 'loc_philippines_hand_twisting_rope_1907', 'sea_village3': 'rijks_nias_village_1900s', 'korea_winter': 'rijks_korea_village_1907', 'korea5': 'rijks_korea_man_pottery_1907',
 'old_rope': 'loc_shrine_miyagino_1901', 'izumo7': 'loc_sadahide_izumo_taisha', 'shrine_many2': 'loc_shinto_priest_shrine_tokyo', 'ise': 'ndl_ise_meisho_futamigaura_1797',
 'izumo8': 'aic_hiroshige_izumo_taisha_hotohoto', 'villagers': 'loc_rice_planters_1904', 'izumo9': 'ndl_izumo_taisha_panorama_1942', 'thatch': 'loc_cutting_grass_thatch_1905',
 'bale2': 'met_netsuke_daikoku_rice_bale', 'market': 'met_courtesan_new_year_decoration', 'izumo10': 'met_zeshin_rice_stacks', 'old_rope2': 'loc_sacred_pine_karasaki',
 'shrine_new': 'met_hiroshige_kakegawa_torii_rice', 'year_end2': 'met_preparations_new_year_hokkei', 'doma': 'loc_new_year_greeting_yokohama', 'nyear5': 'loc_kiyonaga_kadomatsu',
 'nyear6': 'rijks_hokuga_sacred_pine', 'shrine_end': 'loc_worship_maiden_shrine', 'torii4': 'loc_futami_okitama_shrine_1900', 'end': 'loc_hiroshige_ise_futamigaura', 'end2': 'loc_shunsen_futamigaura',
})
STAMP.update({k: '参考' for k in ('loc_philippines_hand_twisting_rope_1907', 'met_farmers_twelve_months_screen', 'rijks_nias_village_1900s', 'loc_korea_thatched_hut_family_1901',
   'loc_korea_village_seoul_1904', 'loc_korea_grass_rope_wall_1904', 'loc_korea_house_thatch_1910', 'rijks_korea_village_1907', 'rijks_korea_man_pottery_1907', 'loc_new_year_home_1905',
   'cma_jomon_cooking_vessel', 'met_jomon_cord_marked_vessel', 'cma_jomon_deep_vessel_cord', 'met_jomon_deep_pot', 'loc_torii_hirano_tenjin', 'rijks_haruna_shrine_kusakabe',
   'met_zeshin_rice_drying_frame', 'met_zeshin_rice_stacks', 'loc_shrine_miyagino_1901', 'loc_sacred_pine_karasaki', 'met_hokusai_pheasant_snake', 'loc_farmhouse_miyanoshita_1880')})
# film (SOURCES_clips.jsonl)
R.update({
 'shrine': 'clip_shrine_kyoto1946_suzu_rope_prayer', 'rice_field': 'clip_rice_japan1946_group_planting', 'rope_work': 'clip_rope_usa1942_ropewalk', 'rice_field2': 'clip_rice_japan1946_terraces_straw',
 'rope_hands': 'clip_rope_usa1942_hand_twisting_fiber', 'rope_long': 'clip_rope_usa1942_ropewalk', 'fields_old': 'clip_mountain_nikko1959_snow_lake', 'rope_hands2': 'clip_rope_usa1942_hand_twisting_fiber',
 'rice_plant': 'clip_rice_japan1959_ox_plow_planting', 'rice_harvest': 'clip_straw_japan1959_sheaves_drying', 'rice_plant2': 'clip_rice_japan1946_family_planting', 'rice_dry': 'clip_straw_japan1946_ricks',
 'lift': 'clip_village_japan1943_thatching', 'pull': 'clip_rice_japan1946_threshing', 'pull2': 'clip_village_japan1943_thatching', 'lab': 'clip_straw_japan1946_ricks', 'lab2': 'clip_straw_japan1959_sheaves_drying',
 'dawn': 'clip_torii_miyajima1946_sea_torii', 'dawn2': 'clip_rice_japan1946_sunset_fields', 'life': 'clip_rice_japan1959_ox_plow_planting', 'paddy': 'clip_rice_japan1946_family_planting',
 'rice_field3': 'clip_rice_japan1946_group_planting', 'storm': 'clip_rice_japan1946_sunset_fields', 'rice_field4': 'clip_straw_japan1959_sheaves_drying', 'rain': 'clip_rice_japan1946_terraces_straw',
 'aze': 'clip_rice_japan1959_ox_plow_planting', 'korea_village': 'clip_village_korea1950s_paddy_thatch', 'rice_field5': 'clip_village_korea1950s_paddy_thatch', 'rice_plant3': 'clip_rice_japan1946_group_planting',
 'crowd_work': 'clip_village_japan1943_thatching', 'rice_harvest2': 'clip_rice_japan1946_threshing', 'combine': 'clip_straw_japan1946_ricks', 'truck': 'clip_mountain_nikko1959_snow_lake',
 'crane': 'clip_shrine_miyajima1946_itsukushima', 'crowd_work2': 'clip_festival_kyoto1946_lion_rickshaw', 'rope_hands3': 'clip_rope_usa1942_hand_twisting_fiber',
})
STAMP.update({k: '参考映像' for k in ('clip_rope_usa1942_ropewalk', 'clip_rope_usa1942_hand_twisting_fiber', 'clip_village_korea1950s_paddy_thatch', 'clip_mountain_nikko1959_snow_lake',
   'clip_shrine_miyajima1946_itsukushima', 'clip_festival_kyoto1946_lion_rickshaw', 'clip_sea_inlandsea1946_boats')})
STAMP.update({k: '参考' for k in ('met_straw_raincoat_mino', 'loc_korea_farmer_grass_load', 'cma_jomon_urn_cord_marked', 'cma_yayoi_vessel', 'met_jomon_flame_pot', 'met_kyosai_pheasant_snake',
   'met_netsuke_coiled_snake_black', 'loc_harvesting_rice_1905')})
EXTRA.update({17: 'met_straw_raincoat_mino', 61: 'loc_korea_farmer_grass_load', 68: 'cma_jomon_urn_cord_marked', 73: 'loc_harvesting_rice_1905', 89: 'cma_yayoi_vessel',
              125: 'aic_hiroshige_planting_rice', 139: 'met_jomon_flame_pot', 162: 'rijks_shinto_priest_1884', 174: 'aic_hokkei_iwato_uzume', 209: 'met_kyosai_pheasant_snake',
              216: 'met_netsuke_coiled_snake_black', 286: 'met_zeshin_rice_stack_dragonflies', 300: 'ndl_oshiegusa_rice_planting_1873'})
XTEXT = {17: ('それがいつから', '何も縛らない縄になったのか'), 61: ('海の向こうにも', '何も縛らない縄があった'), 68: ('日本で最も古い縄', 'と紹介されている'), 73: ('細い草も、1本なら', '指でちぎれる'),
         89: ('その境目は', 'まだ見えていない'), 125: ('それだけの手間をかけて', '何も縛らない縄を作る'), 139: ('大昔の左縄に特別な意味は', 'あったのか、わかっていない'),
         162: ('左ならいつでも尊いほど', '話は単純ではない'), 174: ('力ずくでも', '重い石を積むのでもない'), 209: ('追い払うことも', '声を上げることもない'),
         216: ('左でなければならない理由は', '見えてこない'), 286: ('今は、同じ物を', '長くもたせる時代'), 300: ('理由を知らないまま守るのを', 'いい加減と笑うこともできる')}
CHBG.update({'01': 'clip_shrine_kyoto1946_suzu_rope_prayer', '02': 'clip_rice_japan1946_terraces_straw', '03': 'clip_straw_japan1959_sheaves_drying', '04': 'clip_farm_japan1943_thatched_houses',
             '05': 'clip_torii_miyajima1946_sea_torii', '06': 'clip_rice_japan1946_family_planting', '07': 'clip_village_korea1950s_paddy_thatch', '08': 'clip_shrine_heian1946_halls', '09': 'clip_mountain_nikko1959_snow_lake'})
POOL = [['clip_shrine_kyoto1946_women_fence', 'clip_torii_nikko1959_chuzenji', 'clip_straw_japan1959_sheaves_drying'],
        ['clip_shrine_heian1946_halls', 'clip_torii_nara1959_kasuga_lanterns', 'clip_farm_japan1946_farmhouse_kura', 'clip_rope_usa1942_hand_twisting_fiber'],
        ['clip_sea_inlandsea1946_boats', 'clip_farm_japan1943_thatched_houses', 'clip_rice_japan1946_terraces_straw'],
        ['clip_straw_japan1959_sheaves_drying', 'clip_village_japan1943_thatching', 'clip_rice_japan1946_threshing'],
        ['clip_shrine_nikko1959_miko_priest', 'clip_farm_japan1946_farmhouse_kura', 'clip_shrine_heian1946_wedding', 'clip_torii_heian1946_great_torii'],
        ['clip_torii_miyajima1946_sea_torii', 'clip_shrine_kyoto1946_women_fence', 'clip_torii_nikko1959_chuzenji'],
        ['clip_rice_japan1946_family_planting', 'clip_rice_japan1946_sunset_fields', 'clip_straw_japan1946_ricks'],
        ['clip_village_korea1950s_paddy_thatch', 'clip_farm_japan1943_thatched_houses', 'clip_rice_japan1959_ox_plow_planting'],
        ['clip_shrine_heian1946_halls', 'clip_shrine_kyoto1946_suzu_rope_prayer', 'clip_torii_nara1959_kasuga_lanterns'],
        ['clip_mountain_nikko1959_snow_lake', 'clip_sea_iseshima1959_ama_ropes', 'clip_straw_japan1959_sheaves_drying', 'clip_shrine_nikko1959_miko_priest']]
_ch, _j = 0, 0
for _n, _s in enumerate(S, 1):
    if _s.get('layout') == 'chapter': _ch += 1; _j = 0; continue
    if _n in EXTRA: continue
    if _s.get('layout') in ('card', 'bars') and not _s.get('bg'):
        _p = POOL[_ch]; BGCLIP[_n] = _p[(_j // 2) % len(_p)]; _j += 1
