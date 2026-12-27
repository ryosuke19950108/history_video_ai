# roles → pictures and film actually found (public domain / CC0; SOURCES.jsonl, SOURCES_clips.jsonl) — exec'd by make_scenes.py
R.update({
 'hero': 'ndl_himeji_guide_keep_1934', 'himeji1': 'commons_himeji_castle_painting_early_meiji', 'world_wall': 'loc_pantheon_rome_exterior', 'pyramid': 'loc_pyramids_gizeh_two',
 'castle_wall': 'rijks_nijo_castle_walls_1890s', 'plasterer': 'ndl_sakan_hinagata_1876', 'hero2': 'met_shunman_various_seaweed', 'plaster_wall': 'ndl_himeji_guide_watari_yagura_1934',
 'white_wall': 'aic_hiroshige_kasumigaseki_walls', 'oyster': 'aic_toyokuni_shellfish_low_tide', 'himeji2': 'ndl_himeji_guide_keep_trees_1934', 'great_wall': 'loc_great_wall_nankow_1902',
 'coast': 'aic_hiroshige_harima_maiko', 'kura1': 'aic_hiroshige_yoroi_ferry_kura', 'jomon': 'met_jomon_deep_vessel', 'shells': 'aic_utamaro_shells_low_tide',
 'mural': 'ndl_horyuji_mural_bodhisattva_1920', 'tennyo': 'met_wall_painting_plaster_layers', 'kiln': 'ndl_meisan_zue_lime_kilns', 'rice': 'ndl_meisan_zue_brewery_vats',
 'temple_wall': 'loc_nijo_castle_kyoto_1890', 'castle_view': 'loc_hiroshige_kuwana_castle', 'kura_town': 'aic_hiroshige_nihonbashi_snow_kura', 'edo_fire': 'cma_people_fleeing_fire',
 'rain': 'aic_hiroshige_hamamatsu_castle', 'himeji3': 'ndl_himeji_guide_turret_1934', 'plasterer2': 'met_plasterer_hawk_trowel_tintype', 'kura_inside': 'aic_kiyonaga_opening_storehouse',
 'edo_town': 'aic_hokusai_nihonbashi_kura_castle', 'town_people': 'aic_hiroshige_surugacho_kura', 'wakan': 'ndl_wakan_sansai_zue_tsunomata_1824', 'fushin': 'aic_hokusai_mitsui_surugacho_roofers',
 'rice_bags': 'aic_hokusai_tatekawa_lumberyard', 'beach': 'aic_hiroshige_woman_gathering_seaweed', 'castle_sun': 'rijks_nagoya_castle_1884', 'castles': 'loc_osaka_castle_wall_moat_1904',
 'himeji_roof': 'ndl_himeji_guide_crest_tiles_1934', 'fushin2': 'loc_nara_hauling_timbers_1901', 'kura2': 'aic_hiroshige_yoroi_ferry_koto', 'cloth': 'met_hiroshige_dye_house_kanda',
 'himeji_old': 'loc_himeji_castle_stereo_1905', 'himeji_walls': 'ndl_himeji_guide_gate_wall_1934', 'castle_tiles': 'rijks_edo_castle_kikyo_gate', 'fushin3': 'aic_hiroshige_fukagawa_lumberyards',
 'himeji4': 'ndl_himeji_guide_keep_hill_1934', 'kura3': 'ndl_dozo_hinagata_kura_1897', 'kura4': 'met_hiroshige_nihonbashi_kura', 'kura_door': 'aic_hiroshige_nihonbashi_edobashi',
 'kura5': 'rijks_shimonoseki_street', 'castle_view2': 'rijks_edo_castle_nijubashi', 'end': 'aic_shigenobu_banshu_maiko', 'end2': 'rijks_nagoya_castle_moat_1890s', 'end3': 'aic_hiroshige_omori_nori_fan',
 'snow': 'loc_hiroshige_kameyama_castle_snow',
})
STAMP.update({k: '参考' for k in ('met_jomon_deep_vessel', 'aic_utamaro_shells_low_tide', 'aic_toyokuni_shellfish_low_tide', 'ndl_horyuji_mural_bodhisattva_1920', 'met_wall_painting_plaster_layers',
   'ndl_meisan_zue_brewery_vats', 'aic_hokusai_tatekawa_lumberyard', 'met_plasterer_hawk_trowel_tintype', 'met_plasterer_cigar_trowel_tintype', 'rijks_nagoya_castle_1884', 'loc_nijo_castle_kyoto_1890',
   'rijks_nijo_castle_walls_1890s', 'aic_hiroshige_hamamatsu_castle', 'loc_hiroshige_kuwana_castle', 'loc_hiroshige_kameyama_castle_snow', 'rijks_edo_castle_kikyo_gate', 'rijks_edo_castle_nijubashi',
   'rijks_nagoya_castle_moat_1890s', 'loc_nara_hauling_timbers_1901', 'aic_hiroshige_fukagawa_lumberyards', 'loc_ainu_fishermen_yezo_1906', 'met_egyptian_trowel', 'loc_kusunoki_castle_siege_shunko',
   'loc_chihaya_castle_siege_yoshifuji', 'aic_hokusai_mitsui_surugacho_roofers', 'met_hiroshige_dye_house_kanda', 'rijks_shimonoseki_street', 'aic_hiroshige_shitaya_hirokoji', 'loc_osaka_castle_wall_moat_1904')})
# film (SOURCES_clips.jsonl)
C = {'himeji_clip': 'castle_nagoya1945_white_keep', 'himeji_clip2': 'castle_nagoya1945_white_keep', 'temple_clip': 'temple_kyoto1946_honganji_roofs', 'asuka_temple': 'todaiji_nara1959_daibutsuden',
     'hokaiji': 'kinkakuji_kyoto1959_pond', 'fire_clip': 'saltpans_japan1946_boiling_seawater', 'builder_clip': 'frame_japan1946_lath_shed', 'sky_clip': 'roofs_kyoto1946_white_walls',
     'plasterers_clip': 'adobe1936_laying_mud_wall', 'harvest': 'farmhouse_japan1946_plaster_walls', 'winter_clip': 'street_kyoto1946_old_machiya', 'snow_clip': 'firemen_kyoto1946_hose_wall',
     'hands_clip': 'saltpans_japan1946_scooping_salt', 'sea_clip': 'coast_japan1945_rocky_islets', 'europe': 'rome1900_arch_colosseum', 'summer_clip': 'carpenters1955_raising_frame',
     'dawn_clip': 'vats_japan1946_charging_pot', 'sea2_clip': 'coast_japan1945_sea_cliffs', 'craft_clip': 'village_japan1943_thatch_work', 'road_clip': 'harbor_beppu1946_boats',
     'town_clip': 'street_kyoto1959_shops', 'kura_clip': 'farmhouse_japan1946_plaster_walls'}
R.update({k: 'clip_' + v for k, v in C.items()})
STAMP.update({'clip_' + k: '参考映像' for k in ('castle_nagoya1945_white_keep', 'temple_kyoto1946_honganji_roofs', 'todaiji_nara1959_daibutsuden', 'kinkakuji_kyoto1959_pond', 'saltpans_japan1946_boiling_seawater',
   'saltpans_japan1946_scooping_salt', 'frame_japan1946_lath_shed', 'adobe1936_laying_mud_wall', 'street_kyoto1946_old_machiya', 'firemen_kyoto1946_hose_wall', 'coast_japan1945_rocky_islets',
   'coast_japan1945_sea_cliffs', 'carpenters1955_raising_frame', 'vats_japan1946_charging_pot', 'village_japan1943_thatch_work', 'harbor_beppu1946_boats', 'firebreak_kyoto1946_town_edge',
   'firemen_kyoto1946_pump_drill', 'fire_hiroshima1946_burning_hall', 'cement_tsuruga1946_limestone_hill', 'furnace_japan1946_firebox_row', 'ama_japan1959_tubs_diving', 'ama_japan1959_return_tubs',
   'north_sea1945_seabird_rocks', 'farmhouse_japan1946_plaster_walls')})
# cards that become pictures (line → key), with their text
EXTRA.update({11: 'loc_sphinx_cheops_1901', 53: 'ndl_wakan_sansai_zue_sekkai_1824', 73: 'ndl_meisan_zue_omi_lime_quarry', 91: 'ndl_useful_seaweeds_plate_1903', 120: 'ndl_wakan_sansai_zue_kabe_1824',
              137: 'met_kuniyoshi_seaweed_omori', 218: 'loc_pantheon_interior_1905', 228: 'loc_kusunoki_castle_siege_shunko', 245: 'loc_chihaya_castle_siege_yoshifuji', 262: 'met_yoshiiku_gathering_seaweed',
              282: 'loc_ainu_fishermen_yezo_1906', 283: 'loc_seaweed_drying_rack', 290: 'aic_hokkei_seaweed_ritual_nagato', 305: 'aic_hiroshige_shitaya_hirokoji', 309: 'met_egyptian_trowel',
              313: 'met_plasterer_cigar_trowel_tintype', 233: 'ndl_himeji_castle_plan_1838', 279: 'ndl_himeji_castle_map_1913', 74: 'aic_visscher_large_lime_kiln'})
XTEXT = {11: ('そこまでは多くの土地の', '人々が気づいていた'), 53: ('石灰の中国での読み方が', 'なまって、しっくいに'), 73: ('とはいえ', '漆喰は長いあいだ特別なもの'), 91: ('採ってすぐに', '使うわけではない'),
         120: ('現代の研究は', '古い漆喰の中身にも'), 137: ('海藻や米のような材料は', '長い年月で分解されやすい'), 218: ('土の壁に漆喰を塗る国は', '日本のほかにもあったはず'),
         228: ('米を煮ていては', 'とても間に合わない'), 245: ('白い城と海藻を結ぶ', '直接の証しがない'), 262: ('たまたま手元にあったから', '使ってみた、と'), 282: ('ところが', 'その海藻が手に入らなくなった'),
         283: ('食用のほうが利益になり', '壁用の海藻を作る人がいない'), 290: ('城の壁を支える海は', '地球の裏側までつながっていた'), 305: (None, '夏でもひんやりとした空気'),
         309: ('壁は', 'ほめられることの少ない仕事'), 313: ('すごいと声高に', '言う必要はないのかもしれない'), 233: ('材料の確保は', '城主にとっても一大事'), 279: ('2024年の新聞の取材', '塀の屋根に漆喰を塗る左官職人'),
         74: ('石や貝を焼くには', 'たくさんの薪がいる')}
STAMP.update({'aic_visscher_large_lime_kiln': '参考', 'met_kuniyoshi_seaweed_omori': '参考', 'aic_hokkei_seaweed_ritual_nagato': '参考', 'met_yoshiiku_gathering_seaweed': '参考', 'loc_seaweed_drying_rack': '参考',
              'loc_pantheon_interior_1905': '参考', 'ndl_meisan_zue_omi_lime_quarry': '参考'})
CHBG.update({k: 'clip_' + v for k, v in {'01': 'cement_tsuruga1946_limestone_hill', '02': 'todaiji_nara1959_daibutsuden', '03': 'saltpans_japan1946_boiling_seawater', '04': 'street_kyoto1946_old_machiya',
     '05': 'furnace_japan1946_firebox_row', '06': 'frame_japan1946_lath_shed', '07': 'castle_nagoya1945_white_keep', '08': 'roofs_kyoto1946_white_walls', '09': 'ama_japan1959_tubs_diving'}.items()})
POOL = [['castle_nagoya1945_white_keep', 'roofs_kyoto1946_white_walls', 'coast_japan1945_rocky_islets'],
        ['cement_tsuruga1946_limestone_hill', 'roofs_kyoto1946_white_walls', 'rome1900_colosseum_interior', 'greatwall1944_map_aerial'],
        ['temple_kyoto1946_honganji_roofs', 'kinkakuji_kyoto1959_pond', 'firebreak_kyoto1946_town_edge', 'fire_hiroshima1946_burning_hall'],
        ['saltpans_japan1946_boiling_seawater', 'ama_japan1959_tubs_diving', 'frame_japan1946_lath_shed', 'firemen_kyoto1946_pump_drill'],
        ['street_kyoto1946_old_machiya', 'vats_japan1946_charging_pot', 'carpenters1955_raising_frame'],
        ['ama_japan1959_return_tubs', 'coast_japan1945_sea_cliffs', 'furnace_japan1946_firebox_row'],
        ['adobe1936_laying_mud_wall', 'kochi1945_city_from_castle', 'frame_japan1946_lath_shed'],
        ['castle_nagoya1945_white_keep', 'village_japan1943_thatch_work', 'carpenters1955_raising_frame'],
        ['roofs_kyoto1946_white_walls', 'saltpans_japan1946_scooping_salt', 'street_kyoto1959_shops'],
        ['north_sea1945_seabird_rocks', 'ama_japan1959_tubs_diving', 'farmhouse_japan1946_plaster_walls', 'street_kyoto1946_old_machiya', 'harbor_beppu1946_boats']]
_ch, _j = 0, 0
for _n, _s in enumerate(S, 1):
    if _s.get('layout') == 'chapter': _ch += 1; _j = 0; continue
    if _n in EXTRA: continue
    if _s.get('layout') in ('card', 'bars') and not _s.get('bg'):
        _p = POOL[_ch]; BGCLIP[_n] = 'clip_' + _p[(_j // 2) % len(_p)]; _j += 1
