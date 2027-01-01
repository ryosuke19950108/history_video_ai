# roles → pictures and film actually found (public domain / CC0; SOURCES.jsonl, SOURCES_clips.jsonl) — exec'd by make_scenes.py
# No public-domain film of the Kintai Bridge itself was found: the bridge is shown in prints (広重・北斎・二代広重・国貞) and 1904-1918 photographs;
# film lines use Japanese wooden trestle bridges 1946 (由良川), Iwakuni station 1946, carpentry, forests and timber, floods (US 1928-1938), stone arches
# (Tokyo, Rome, Mexico) and Japanese streets 1946-1959 — stamped 参考映像 where a stand-in. No portrait of 吉川広嘉 or 独立 is used.
R.update({
 'kintai_print': ['ndl_hiroshige_rokujuyoshu_iwakuni', 'cma_hokusai_kintai'], 'kintai_print2': ['aic_hiroshige2_kintai', 'ndl_kintai_tomie_1852', 'cma_hokusai_kintai'],
 'kintai_photo': ['rk_kintai_photo', 'loc_iwakuni1904', 'ndl_kintai_photo1918'], 'kintai_under': ['loc_iwakuni1904', 'rk_kintai_photo'],
 'aqueduct': ['rk_pontdugard_photo', 'rk_pontdugard_photo3'], 'megane': ['rk_nagasaki_bridges'], 'megane2': ['loc_nagasaki_map1801', 'rk_nagasaki_view'],
 'iwakuni_map': 'loc_iwakuni1904', 'kikkawa': ['ndl_hiroshige_rokujuyoshu_iwakuni', 'aic_hiroshige2_kintai'], 'daimyo_bridge': ['aic_hiroshige_okazaki_procession', 'aic_hokusai_yahagi'],
 'ming_monk': 'ndl_xihu_zenzu', 'westlake': ['cma_westlake_pano1', 'ndl_xihu_zenzu'], 'westlake2': ['ndl_xihu_islands', 'ndl_xihu_sudi', 'cma_westlake_taiga'],
 'westlake3': ['loc_westlake_hangchow', 'ndl_xihu_santan', 'cma_westlake_pano2'], 'saruhashi': ['loc_saruhashi_hiroshige', 'cma_monkeybridge_taito'],
 'saruhashi2': ['aic_monkeybridge_hokkei', 'aic_monkeybridge_taito'], 'euro_bridge': ['ia_arch_pressure_lines', 'ia_arch_voussoir_fig'],
})
STAMP.update({'ia_arch_pressure_lines': '参考', 'ia_arch_voussoir_fig': '参考', 'aic_hiroshige_okazaki_procession': '参考', 'aic_hokusai_yahagi': '参考', 'rk_nagasaki_bridges': '参考', 'rk_nagasaki_view': '参考'})
C = {
 'kintai_open': ['bridge_yura1946_log_trestle', 'bridge_kyoto1946_pedestrians_railing'], 'timber': ['lumber_us1946_drying_yard_stacks', 'maizuru1946_sawmill_logs'], 'timber2': ['logs_us1946_log_pond_rafts'],
 'timber3': ['lumber_us1940_sawmill_boards_stacks'], 'timber4': ['hiroshima1946_hillside_logs_clearing'], 'logs': ['hozu1900_log_raft_rapids', 'logs_us1946_log_pond_rafts'],
 'bridge_posts': ['bridge_yura1946_log_trestle', 'bridge_yura1946_cart_truck_crossing'], 'stone_arch': ['bridge_tokyo1957_palace_moat_stone_arch', 'procession_kyoto1946_bridge'],
 'stone_arch2': ['rome1900_arch_colosseum', 'aqueduct_mexico1921_guadalupe_old_arches'],
 'carpenter': ['carp_japan1943_logs_timber_work', 'carpenters1955_raising_frame'], 'carpenter2': ['carp_japan1943_workshop_boards_floor', 'frame_japan1946_lath_shed'],
 'carpenter3': ['plane_us1940_bench_hand_plane'], 'carpenter4': ['saw_us1940_handsaw_bench'], 'carpenter5': ['drawknife_us1941_shaving_horse_froe'], 'carpenter6': ['log_us1941_log_wall_notching'],
 'carpenter7': ['frame_us1940_house_framing'], 'edo_town': ['street_kyoto1946_old_machiya', 'street_kyoto1946_townspeople'],
 'river': ['river_yura1946_wide_river_hills'], 'river2': ['hozu1900_boat_rapids'], 'river3': ['flood_newengland1938_rain_river'], 'river4': ['nikko1959_valley_cedar_torii'],
 'flood': ['flood_pennsylvania1936_raging_river', 'flood_ohio1937_river_overflow_fields'], 'flood2': ['flood_stfrancis1928_wave_down_valley', 'flood_stfrancis1928_torrent_closeup'],
 'flood3': ['flood_ohio1937_houses_wreckage', 'flood_pennsylvania1936_flooded_streets'], 'castle': ['castle_nagoya1945_white_keep'], 'castle2': ['kochi1945_city_from_castle'],
 'samurai': ['procession_kyoto1946_bridge'], 'crowd_bridge': ['bridge_kyoto1946_pedestrians_railing', 'bridge_kyoto1946_willow_brook_footbridge'], 'crowd_bridge2': ['festival_japan1920_street_crowd'],
 'rain': ['flood_newengland1938_rain_river'], 'rain2': ['flood_pennsylvania1936_raging_river'], 'ferry': ['boat_ohio1937_rowboat_rescue', 'harbor_hiroshima1946_boats'],
 'night_lights': ['street_kyoto1959_shops'], 'stonework': ['bridge_tokyo1957_palace_moat_stone_arch'], 'stonework2': ['aqueduct_mexico1921_guadalupe_old_arches'], 'stonework3': ['rome1900_arch_colosseum'],
 'school': ['students_kyoto1959_kinkakuji_school_crowd'], 'forest': ['forest_us1946_pine_forest_vista', 'forest_japan1946_hillside_pines_logcart'], 'forest2': ['forest_us1946_mountain_conifers', 'niihama1946_pine_trees_trimming'],
 'blacksmith': ['smith_us1939_forge_anvil_sparks', 'iron_hopewell_furnace_molten_pour'], 'saw': ['hiroshima1946_tree_felling_saw', 'logging_us1946_felling_big_tree', 'logging_us1940_redwood_felling_saw'],
 'plane': ['plane_us1940_bench_hand_plane'], 'engineers': ['mill_us1940_woodworking_mill_machines'], 'engineers2': ['frame_us1940_house_framing'], 'students': ['students_kamakura1959_school_trip_street_crowd'],
 'sandbags': ['flood_ohio1937_sandbag_levee'], 'walk_bridge': ['bridge_kyoto1946_willow_brook_footbridge', 'garden_kyoto1959_stepping_stones_pond'],
 'walk_bridge2': ['garden_kyoto1959_wisteria_pond_visitors', 'cherry_tokyo1959_blossoms_temple_crowd'], 'walk_bridge3': ['procession_kyoto1946_bridge', 'garden_kyoto1946_pond_walk'],
 'river_evening': ['torii_nikko1959_chuzenji'], 'lamp': ['street_kyoto1959_shops'], 'gorge': ['hozu1900_boat_rapids'], 'gorge2': ['nikko1959_valley_cedar_torii'],
 'writing': ['garden_nikko1959_pond_azaleas'], 'travelers': ['station_iwakuni1946_repatriates_platform', 'festival_japan1920_street_crowd'], 'river_bed': ['flood_stfrancis1928_scoured_valley'],
 'port': ['harbor_hiroshima1946_boats'], 'port2': ['sea_inlandsea1946_boats', 'miyajima1946_torii_pagoda'], 'stones_hand': ['bridge_yura1946_washed_out_remains'],
 'sunset': ['torii_nikko1959_chuzenji'], 'temple_eaves': ['miyajima1946_torii_pagoda'], 'shipwright': ['carp_japan1943_workshop_boards_floor'], 'workshop': ['mill_us1940_woodworking_mill_machines', 'carp_japan1943_logs_timber_work'],
 'mist': ['forest_us1946_mountain_conifers'], 'typhoon': ['flood_newengland1938_rain_river', 'flood_stfrancis1928_wave_down_valley'],
 'flood_damage': ['bridge_stfrancis1928_wrecked_bridge', 'bridge_yura1946_washed_out_remains', 'quake_niigata1964_collapsed_bridge'], 'gravel': ['flood_ohio1937_aftermath_debris_clearing', 'cleanup_newengland1938_storm_debris'],
 'town_meeting': ['rebuild_japan_postwar_rubble_clearing', 'flood_stfrancis1928_rescuers_wading'], 'cars': ['bridge_yura1946_cart_truck_crossing'], 'concrete': ['flood_ohio1937_aerial_submerged_town', 'flood_newengland1938_flooded_town_boat'],
 'apprentice': ['carpenters1955_raising_frame', 'carp_japan1943_logs_timber_work'], 'apprentice2': ['plane_us1940_bench_hand_plane', 'drawknife_us1941_shaving_horse_froe'],
 'tourists': ['tourists_nikko1959_school_group_families', 'students_kamakura1959_school_trip_daibutsu'], 'comment_bg': ['bridge_kyoto1946_willow_brook_footbridge'],
}
R.update({k: ['clip_' + x for x in v] for k, v in C.items()})
STAMP.update({'clip_' + k: '参考映像' for k in set(x for v in C.values() for x in v) if k != 'station_iwakuni1946_repatriates_platform'})
CHBG.update({k: 'clip_' + v for k, v in {'01': 'river_yura1946_wide_river_hills', '02': 'castle_nagoya1945_white_keep', '03': 'carpenters1955_raising_frame', '04': 'bridge_yura1946_log_trestle',
     '05': 'flood_pennsylvania1936_raging_river', '06': 'hozu1900_boat_rapids', '07': 'forest_us1946_pine_forest_vista', '08': 'bridge_tokyo1957_palace_moat_stone_arch', '09': 'plane_us1940_bench_hand_plane'}.items()})
POOL = [['river_yura1946_wide_river_hills', 'bridge_kyoto1946_willow_brook_footbridge'], ['hozu1900_boat_rapids', 'lumber_us1946_drying_yard_stacks'],
        ['castle_nagoya1945_white_keep', 'street_kyoto1946_old_machiya'], ['carp_japan1943_logs_timber_work', 'bridge_yura1946_log_trestle'],
        ['flood_pennsylvania1936_raging_river', 'forest_us1946_mountain_conifers'], ['garden_kyoto1959_stepping_stones_pond', 'nikko1959_valley_cedar_torii'],
        ['forest_japan1946_hillside_pines_logcart', 'hozu1900_log_raft_rapids'], ['harbor_hiroshima1946_boats', 'bridge_tokyo1957_palace_moat_stone_arch'],
        ['drawknife_us1941_shaving_horse_froe', 'frame_japan1946_lath_shed'], ['garden_kyoto1946_pond_walk', 'torii_nikko1959_chuzenji']]
# more moving film where diagrams, pictures and the theory boards run long (no stretch over 20 s without film)
CONV = {2: 'river', 57: 'river2', 98: 'carpenter3', 102: 'carpenter5', 107: 'carpenter', 110: 'carpenter6', 114: 'carpenter7', 159: 'castle', 166: 'river3',
        189: 'gorge', 261: 'gorge2', 264: 'carpenter2', 322: 'gorge'}
for _n, _r in CONV.items():
    _s = S[_n - 1]
    if _s.get('layout') == 'card':
        _l = _s['lines']; S[_n - 1] = CL(_r, text=T(_l[0] if len(_l) > 1 else None, ' '.join(_l[1:]) if len(_l) > 1 else _l[0]))
    else: S[_n - 1] = CL(_r)
_ch, _j = 0, 0
for _n, _s in enumerate(S, 1):
    if _s.get('layout') == 'chapter': _ch += 1; _j = 0; continue
    if _s.get('layout') in ('card', 'bars') and not _s.get('bg'):
        _p = POOL[_ch]; BGCLIP[_n] = 'clip_' + _p[(_j // 2) % len(_p)]; _j += 1
