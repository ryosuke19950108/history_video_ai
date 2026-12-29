# roles → pictures and film actually found (public domain / CC0; SOURCES.jsonl, SOURCES_clips.jsonl) — exec'd by make_scenes.py
# A list means: each new run of that role takes the next item (the film moves on instead of repeating).
# No public-domain film of a Japanese temple bell being struck was found: those lines use other bells (the Netherlands Carillon, a shrine bell rope),
# Japanese temples at New Year and the animated striking diagram, stamped 参考映像 where the film is a stand-in.
R.update({
 'old_bell_print': 'aic_hiroshige_ueno_evening_bells', 'caster_old': 'ia_encyclopedie_fonte_cloches_pouring', 'caster_old2': 'rk_weigel_bell_founder_rings_bell',
 'caster_old3': 'rk_endter_stuck_klocken_giesser', 'lotus': 'ndl_honzo_zufu_lotus_pink',
 'myoshinji': ['ndl_ito_chuta_bonsho_elevation_diagram', 'ndl_shuko_jisshu_myoshinji_bell_inscription_698', 'loc_kyoto_largest_bell_1896'],
 'myoshinji2': ['ndl_shuko_jisshu_myoshinji_bell_inscription_698', 'loc_chionin_great_bell_1905'],
 'kanzeonji': 'ndl_1934_kanzeonji_bell', 'chen_bell': ['met_chinese_bell_yongzhong', 'cma_goryeo_bronze_temple_bell_1226', 'met_chinese_bell_yongzhong'],
 'miidera': 'met_hiroshige_miidera_evening_bell', 'miidera2': 'ndl_1915_miidera_onjoji_photos', 'tsukiza': 'ndl_1929_kakumanji_bell_tsukiza', 'tsukiza2': 'ndl_1930_kofukuji_bell_727',
 'old_book': ['ia_biringuccio_pirotechnia_bell_mould_pit', 'ia_encyclopedie_fonte_cloches_mould_making'], 'edo_bell_print': 'met_hiroshige_zojoji_snow',
 'edo_bell_print2': 'ndl_ito_chuta_bonsho_kamakura_profiles', 'tsurezure': ['met_sukenobu_ehon_tsurezuregusa_hermitage', 'met_sukenobu_ehon_tsurezuregusa_hermitage'],
 'tsurezure2': 'cma_goshun_essays_in_idleness_1', 'kenko': 'met_ryosho_kenko_reading_lamplight', 'eikando': 'loc_chionin_great_bell_1905', 'inscription': 'ndl_1942_jingoji_bell_inscription',
})
STAMP.update({k: '参考' for k in ('ndl_ito_chuta_bonsho_elevation_diagram', 'loc_kyoto_largest_bell_1896', 'loc_chionin_great_bell_1905', 'met_chinese_bell_yongzhong', 'cma_goryeo_bronze_temple_bell_1226',
   'ia_encyclopedie_fonte_cloches_pouring', 'rk_weigel_bell_founder_rings_bell', 'rk_endter_stuck_klocken_giesser', 'ia_biringuccio_pirotechnia_bell_mould_pit', 'ia_encyclopedie_fonte_cloches_mould_making',
   'ndl_1929_kakumanji_bell_tsukiza', 'ndl_1930_kofukuji_bell_727', 'ndl_1942_jingoji_bell_inscription', 'met_hiroshige_zojoji_snow', 'aic_hiroshige_ueno_evening_bells')})
C = {
 'bell_strike': ['carillon_arlington_keyboard_bells', 'shrine_kyoto1946_suzu_rope_prayer', 'temple_sensoji1930s_crowd_prayer'], 'bell_open': ['newyear_shrine1957_lantern_hall_crowd'],
 'bell_strike2': ['shrine_kyoto1946_suzu_rope_prayer', 'kyoto1946_shrine_bell_prayer', 'carillon_arlington2019_bell_lowered', 'newyear_shrine1957_lanterns_crowd'],
 'bell_strike3': ['carillon_arlington2019_bell_lowered', 'kyoto1946_shrine_bell_prayer', 'newyear_shrine1957_lantern_hall_crowd'],
 'bell_night': ['newyear_shrine1957_night_crowd', 'snow_vallescaldera_forest_snowfall', 'newyear_shrine1957_lanterns_crowd'],
 'bell_night2': ['newyear_shrine1957_lanterns_crowd', 'newyear_shrine1957_lantern_hall_crowd', 'newyear_shrine1957_night_crowd'],
 'bell_night3': ['snow_yellowstone_falling_branch', 'newyear_shrine1957_night_crowd'],
 'winter_night': ['snow_vallescaldera_forest_snowfall', 'snow_yellowstone_falling_branch'], 'winter_night2': ['snow_glacier1930_buried_cabin'],
 'temple_roofs': ['kyoto1946_roofscape_pan'], 'church_bell': ['carillon_arlington_keyboard_bells'],
 'bell_closeup': ['daibutsu_kamakura1957_bronze_tilt', 'daibutsu_kamakura1957_great_buddha', 'carillon_arlington2019_bell_lowered', 'temple_nara1959_todaiji'],
 'bell_closeup2': ['carillon_arlington2019_bell_lowered', 'daibutsu_kamakura1957_bronze_tilt', 'daibutsu_kamakura1957_great_buddha'],
 'bell_tower': ['temple_nara1959_todaiji', 'kyoto1946_chionin_procession', 'nara_nara1959_todaiji_nandaimon_daibutsuden', 'temple_kyoto1946_toji_pagoda'],
 'bell_tower2': ['temple_kyoto1946_toji_pagoda', 'kyoto1946_heian_shrine_eaves', 'temple_kyoto1946_honganji_roofs'],
 'bell_tower3': ['temple_kyoto1946_honganji_roofs', 'nikko1959_toshogu_buildings', 'miyajima1946_torii_pagoda'],
 'foundry_pour': ['foundry_ford1921_pour_flasks', 'foundry_rouge1918_mould_pour'], 'foundry_pour2': ['foundry_ford1921_floor_moulds_pour', 'steel_japan1950s_molten_rolling'],
 'foundry_pour3': ['foundry_ford1921_tall_mould_overflow', 'foundry_ford1921_ladle_stream'],
 'molten': ['foundry_ford1921_molten_glow', 'gold_1940_molten_pour_bead'], 'molten2': ['iron_hopewell_furnace_molten_pour', 'foundry_ford1921_ladle_stream'],
 'foundry_finish': ['pottery_1919_turning_bowl', 'factory_japan1950s_welding_sparks', 'foundry_rouge1918_moulding_flasks'], 'foundry_finish2': ['factory_japan1950s_welding_sparks', 'pottery_1919_turning_bowl'],
 'foundry_hoist': ['shipyard_japan1950s_cranes_hull', 'carillon_arlington_bell_hoist'],
 'town_view': ['kochi1945_city_from_castle', 'kyoto1946_rooftops'], 'town_view2': ['nagano1955_basin_town'], 'town_night': ['newyear_shrine1957_lantern_hall_crowd'],
 'temple_old': ['temple_nara1959_todaiji', 'nara_nara1959_kasuga_torii_stone_lanterns', 'kyoto1946_honganji_roofs'],
 'kyoto_temple': ['temple_kyoto1959_kinkakuji'], 'kyoto_temple2': ['garden_kyoto1946_pond_walk'],
 'sea_voyage': ['sea_inlandsea1946_boats'], 'nara_temple': ['todaiji_nara1959_daibutsuden'], 'monks': ['monks_kyoto1946_chionin_procession'],
 'monks2': ['monks_kyoto1946_bridge_procession'],
 'newyear_temple': ['temple_sensoji1930s_crowd_prayer', 'newyear_meiji1957_torii_crowd', 'newyear_shrine1957_crowd_to_gate'], 'newyear_temple2': ['newyear_heian1957_torii_approach'],
 'radio': ['radio_tokyo1930s_joak_tower_studio'], 'radio2': ['family_japan1957_radio_low_table'], 'newyear_crowd': ['newyear_tokyo1957_palace_plaza_crowd'],
 'clay_hands': ['adobe1936_laying_mud_wall', 'foundry_rouge1918_moulding_flasks', 'pottery_kyoto1946_wheel_throwing'], 'clay_hands2': ['pottery_china1940_wheel_throwing'],
 'clay_hands3': ['pottery_kyoto1946_wheel_throwing', 'adobe1936_laying_mud_wall'],
 'foundry_mold': ['foundry_rouge1918_moulding_flasks', 'pottery_1919_factory_casting'], 'foundry_mold2': ['pottery_1919_factory_casting'],
 'furnace': ['furnace_japan1946_firebox_row'], 'furnace2': ['foundry_ford1921_overflow_fire'], 'sparks': ['smith_us1939_forge_anvil_sparks'],
 'foundry_dark': ['foundry_ford1921_molten_glow', 'steel_japan1950s_molten_rolling'], 'woodwork': ['craft_planing_wood'], 'strings': ['koto_kyoto1946_strings'],
 'factory_line': ['pottery_1919_factory_casting'], 'factory_machine': ['mill_us1940_woodworking_mill_machines'],
 'foundry_hands': ['foundry_rouge1918_moulding_flasks', 'factory_japan1950s_welding_sparks', 'pottery_1919_painting_cup_rim', 'shipyard_japan1950s_deck_work'],
 'foundry_hands2': ['shipyard_japan1950s_deck_work', 'pottery_1919_handling_bowls'], 'foundry_break': ['foundry_ford1921_overflow_fire'],
 'foundry_work': ['shipyard_japan1950s_deck_work', 'steel_japan1950s_molten_rolling'], 'foundry_summer': ['foundry_rouge1918_mould_pour'],
 'lab': ['lab_us1952_microscope', 'lab_newyork1941_water_testing'], 'oscilloscope': ['oscilloscope_navy1944_sine_wave', 'oscilloscope_navy1944_two_traces'],
 'vibration': ['oscilloscope_navy1944_two_traces'], 'oscilloscope2': ['oscilloscope_navy1944_two_traces'], 'computer': ['oscilloscope_navy1944_two_traces', 'lab_us1952_microscope'],
 'temple_grounds': ['nikko1959_cedar_approach_crowds'], 'temple_grounds2': ['newyear_shrine1957_pond_visitors'],
 'mountain_view': ['forest_nikko1959_valley_cedar_avenue'], 'temple_gate': ['nara_nara1959_todaiji_nandaimon_daibutsuden'], 'bell_hoist': ['carillon_arlington_bell_hoist'],
 'townspeople': ['street_kyoto1946_townspeople', 'newyear_shrine1957_charm_stall_crowd'], 'townspeople2': ['newyear_tokyo1957_nakamise'],
 'travel_road': ['forest_nikko1959_valley_cedar_avenue'], 'crowd_temple': ['newyear_shrine1957_crowd_to_gate'], 'crowd_temple2': ['temple_sensoji1930s_crowd_prayer'],
 'kyoto_street': ['street_kyoto1946_old_machiya'], 'scrap_drive': ['metal_japan1930s_scrap_collection'], 'scrap_melt': ['scrap_us1943_home_sorting'],
 'drum': ['temple_japan1930s_drum_struck'], 'postwar_city': ['rebuild_japan_postwar_rubble_clearing'], 'hiroshima': ['harbor_hiroshima1946_boats'],
 'bell_old': ['daibutsu_kamakura1957_great_buddha'], 'temple_day': ['newyear_heian1957_torii_approach'],
 'newyear_street': ['newyear_tokyo1957_kimono_girls'], 'family_home': ['family_japan1930s_home_meal'], 'family_home2': ['house_kyoto1946_family_meal_tatami'],
}
R.update({k: ['clip_' + x for x in v] for k, v in C.items()})
STAMP.update({'clip_' + k: '参考映像' for k in ('carillon_arlington_keyboard_bells', 'carillon_arlington2019_bell_lowered', 'carillon_arlington_bell_hoist', 'shrine_kyoto1946_suzu_rope_prayer',
   'kyoto1946_shrine_bell_prayer', 'snow_vallescaldera_forest_snowfall', 'snow_yellowstone_falling_branch', 'snow_glacier1930_buried_cabin', 'daibutsu_kamakura1957_bronze_tilt',
   'foundry_ford1921_pour_flasks', 'foundry_rouge1918_mould_pour', 'foundry_ford1921_floor_moulds_pour', 'foundry_ford1921_tall_mould_overflow', 'foundry_ford1921_ladle_stream',
   'foundry_ford1921_molten_glow', 'gold_1940_molten_pour_bead', 'iron_hopewell_furnace_molten_pour', 'pottery_1919_turning_bowl', 'foundry_rouge1918_moulding_flasks',
   'adobe1936_laying_mud_wall', 'pottery_china1940_wheel_throwing', 'pottery_1919_factory_casting', 'foundry_ford1921_overflow_fire', 'smith_us1939_forge_anvil_sparks',
   'pottery_1919_painting_cup_rim', 'pottery_1919_handling_bowls', 'lab_us1952_microscope', 'lab_newyork1941_water_testing', 'oscilloscope_navy1944_sine_wave',
   'oscilloscope_navy1944_two_traces', 'mill_us1940_woodworking_mill_machines', 'scrap_us1943_home_sorting', 'craft_planing_wood', 'temple_nara1959_todaiji',
   'kyoto1946_chionin_procession', 'nara_nara1959_todaiji_nandaimon_daibutsuden', 'temple_kyoto1946_toji_pagoda', 'kyoto1946_heian_shrine_eaves', 'temple_kyoto1946_honganji_roofs',
   'nikko1959_toshogu_buildings', 'miyajima1946_torii_pagoda', 'shipyard_japan1950s_cranes_hull', 'shipyard_japan1950s_deck_work', 'steel_japan1950s_molten_rolling',
   'factory_japan1950s_welding_sparks', 'pottery_kyoto1946_wheel_throwing', 'furnace_japan1946_firebox_row')})
CHBG.update({k: 'clip_' + v for k, v in {'01': 'newyear_shrine1957_lantern_hall_crowd', '02': 'temple_nara1959_todaiji', '03': 'foundry_ford1921_molten_glow',
     '04': 'oscilloscope_navy1944_sine_wave', '05': 'temple_kyoto1946_toji_pagoda', '06': 'kyoto1946_roofscape_pan', '07': 'street_kyoto1946_townspeople',
     '08': 'snow_vallescaldera_forest_snowfall', '09': 'rebuild_japan_postwar_rubble_clearing'}.items()})
POOL = [['newyear_shrine1957_night_crowd', 'snow_vallescaldera_forest_snowfall'], ['newyear_shrine1957_lanterns_crowd', 'temple_kyoto1946_honganji_roofs'],
        ['temple_nara1959_todaiji', 'monks_kyoto1946_chionin_procession'], ['foundry_ford1921_molten_glow', 'foundry_rouge1918_moulding_flasks'],
        ['oscilloscope_navy1944_two_traces', 'nikko1959_cedar_approach_crowds'], ['temple_kyoto1946_toji_pagoda', 'kyoto1946_roofscape_pan'],
        ['kyoto1946_roofscape_pan', 'foundry_rouge1918_moulding_flasks'], ['street_kyoto1946_townspeople', 'newyear_shrine1957_pond_visitors'],
        ['snow_vallescaldera_forest_snowfall', 'newyear_shrine1957_night_crowd'], ['newyear_shrine1957_night_crowd', 'snow_yellowstone_falling_branch']]
_ch, _j = 0, 0
for _n, _s in enumerate(S, 1):
    if _s.get('layout') == 'chapter': _ch += 1; _j = 0; continue
    if _s.get('layout') in ('card', 'bars') and not _s.get('bg'):
        _p = POOL[_ch]; BGCLIP[_n] = 'clip_' + _p[(_j // 2) % len(_p)]; _j += 1
