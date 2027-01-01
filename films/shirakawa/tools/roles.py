# roles → pictures and film actually found (public domain / CC0; SOURCES.jsonl, SOURCES_clips.jsonl) — exec'd by make_scenes.py
# No public-domain film of Shirakawa-go or of gassho houses was found. Its own pictures are the 1930 photographs of 民家図集 (NDL);
# film lines use Japanese thatched villages and farm work 1934-1960, thatching 1943, silkworms 1934, log-raising, snow country and
# farm scenes from elsewhere — stamped 参考映像 where a stand-in.
R.update({
 'gassho': 'ndl_minka_ogimachi_house1', 'gassho2': ['ndl_minka_house_gable', 'ndl_minka_house_field'], 'gassho3': ['ndl_minka_village_view', 'ndl_minka_house_hill'],
 'ledger': ['ndl_hida_map', 'ndl_hida_snow_table', 'ndl_hida_map'], 'silk_print': ['aic_utamaro_silk1', 'aic_utamaro_silk3'], 'silk_print2': ['aic_utamaro_silk4', 'aic_shunsho_cocoons'],
 'susuki_plant': 'met_hiroshige_otsuki_susuki', 'swiss': ['loc_chalet_oberland', 'loc_chalet_davos'], 'wada': 'ndl_minka_house_side', 'family_photo': 'ndl_minka_irori_room', 'gassho_tallp': ['ndl_minka_house_tall', 'ndl_minka_house_long'], 'gassho_pair': 'ndl_minka_house_pair',
 'attic': 'ndl_minka_attic', 'valley': 'ndl_minka_valley',
})
STAMP.update({'ndl_hida_map': '参考', 'ndl_hida_snow_table': '参考', 'ndl_minka_house_side': '参考', 'ndl_minka_irori_room': '参考'})
C = {
 'gassho_rain': ['flood_newengland1938_rain_river'], 'gassho_village': ['japan1943_thatched_village_timber', 'farm_japan1943_thatched_houses', 'thatch_japan1934_farmhouse_family', 'nagano1955_basin_town'],
 'gassho_village2': ['farm_japan1946_farmhouse_kura', 'rice_japan1934_sowing_thatched_barn', 'field_japan1959_hillside_terrace_plots'], 'gassho_tall': ['farm_japan1943_thatched_houses', 'thatch_japan1934_farmhouse_family'],
 'susuki': ['grass_ohio_tall_grass_wind'], 'tile_roof': ['nagano1955_basin_town'], 'thatch_close': ['village_japan1943_thatching', 'straw_japan1959_sheaves_drying', 'straw_japan1946_ricks'],
 'snow_village': ['snow_glacier1930_clearing_roofs_roads', 'mountain_nikko1959_snow_lake'], 'snow_village2': ['snow_glacier1930_chalet_buried_roof', 'snow_glacier1930_buried_cabin'],
 'snow_deep': ['snow_alaska1950_wading_deep_snow', 'snow_alaska1950_drifts_forest_march'], 'rain_roof': ['flood_newengland1938_rain_river', 'snow_rainier_branch_drips'], 'rain_roof2': ['snow_rainier_branch_drips', 'snow_rockcreek_snowy_stream'],
 'irori': ['family_japan1960_hearth_grandmother_child', 'embers_valleyforge_hearth_glow'], 'irori2': ['embers_valleyforge_hearth_glow', 'hearth_colonial_kitchen_fire', 'family_japan1960_hearth_grandmother_child'],
 'thatch_work': ['village_japan1943_thatching', 'harvest_england1908_pitching_sheaves_cart'], 'thatch_world': ['thatch_pacific1945_palm_thatch_huts'], 'thatch_uk': ['harvest_england1908_carts_thatched_barn', 'harvest_england1908_rick_threshing'],
 'thatch_asia': ['thatch_pacific1945_palm_thatch_huts'], 'thatch_work2': ['straw_japan1959_sheaves_drying', 'village_japan1943_thatching', 'rice_japan1946_threshing'],
 'thatch_work3': ['village_japan1943_thatching', 'rope_usa1942_hand_twisting_fiber', 'log_alaska_roof_frame'], 'thatch_work4': ['log_alaska_roof_frame', 'straw_japan1946_ricks', 'village_japan1943_thatching'],
 'farmhouse': ['thatch_japan1934_farmhouse_family', 'farm_japan1946_farmhouse_kura'], 'farmhouse2': ['farm_japan1943_thatched_houses', 'rice_japan1934_sowing_thatched_barn'], 'farmhouse3': ['farm_japan1946_farmhouse_kura'],
 'grass_cut': ['harvest_england1908_binder_sheaves', 'grass_ohio_tall_grass_wind', 'rice_japan1946_terraces_straw'], 'grass_bundle': ['rice_japan1934_seedlings_bundling', 'straw_japan1959_sheaves_drying', 'harvest_england1908_pitching_sheaves_cart'],
 'grass_dry': ['dry_grain_sun', 'straw_japan1946_ricks'], 'autumn_mountain': ['forest_nikko1959_valley_cedar_avenue'],
 'ruins': ['snow_rainier_avalanche_slopes'], 'sake': ['food_family_meal'], 'rope_make': ['rope_usa1942_hand_twisting_fiber', 'rope_usa1942_ropewalk'], 'village_empty': ['field_japan1959_hillside_terrace_plots'],
 'carpenter': ['carpenters1955_raising_frame', 'carp_japan1943_logs_timber_work'], 'carpenter2': ['frame_us1940_house_framing', 'log_us1941_log_wall_notching'],
 'roof_frame': ['log_alaska_raising_wall', 'log_alaska_carrying_logs'], 'roof_frame2': ['log_alaska_roof_frame', 'frame_us1940_house_framing'], 'branches': ['forest_natchez_trail_woods'],
 'rope_tie': ['rope_usa1942_hand_twisting_fiber', 'log_us1941_log_wall_notching'], 'forest': ['hiroshima1946_tree_felling_saw', 'forest_natchez_trail_woods'],
 'thatch_crowd': ['log_alaska_raising_wall', 'rice_japan1946_group_planting', 'village_japan1943_thatching', 'log_alaska_carrying_logs'], 'village_meal': ['meal_japan1940_family_dinner_floor', 'kitchen_stove_pot'],
 'sky_clouds': ['snow_grandcanyon_storm_moves_in'], 'researcher': ['snow_rainier_branch_drips'], 'lab_water': ['flood_newengland1938_rain_river'], 'glass': ['snow_rainier_branch_drips'],
 'snow_roof': ['snow_glacier1930_chalet_buried_roof', 'snow_glacier1930_clearing_roofs_roads'], 'snow_night': ['snow_rainier_plow_night', 'snow_yellowstone_trees_snowfall', 'snow_grandcanyon_snowy_trees', 'snow_vallescaldera_forest_snowfall'],
 'snow_fall_roof': ['snow_yellowstone_falling_branch', 'snow_yellowstone_wind_drift'],
 'mountain_valley': ['hozu1900_boat_rapids', 'field_japan1959_hillside_terrace_plots'], 'mulberry': ['silk_japan1934_mulberry_picking'], 'silk_cocoon': ['silk_china1937_cocoons_rack', 'silk_china1937_spinning_cocoons'],
 'silk_reel': ['silk_china1937_cocoon_steaming_reeling', 'silk_china1937_reeling_room'], 'silkworm': ['silk_japan1934_leaves_basket_trays', 'silk_japan1934_silkworms_feeding_trays', 'silk_china1937_silkworm_closeup'],
 'silkworm2': ['silk_japan1934_silkworms_feeding_trays', 'silk_japan1934_worms_spinning_straw', 'silk_china1937_spinning_cocoons'],
 'pack_horse': ['rice_japan1934_ox_harrow_paddy'], 'mountain_pass': ['snow_alaska1950_drifts_forest_march', 'forest_nikko1959_valley_cedar_avenue'],
 'family': ['family_japan1960_hearth_grandmother_child', 'family_japan1930s_home_meal'], 'family2': ['rice_japan1946_family_planting', 'futon_japan1940_bedtime_family'],
 'rice_mountain': ['rice_japan1946_terraces_straw', 'rice_japan1959_ox_plow_planting'], 'family_meal': ['meal_japan1940_family_dinner_floor', 'food_family_meal', 'meal_japan1940_grandmother_boy_low_table'],
 'family_meal2': ['meal_japan1940_grandmother_boy_low_table'], 'beams': ['carp_japan1943_logs_timber_work', 'kitchen_stove_pot'],
 'train': ['nagano1955_basin_town'], 'modern_town': ['nagano1955_basin_town'], 'fire': ['fire_japan1941_bath_stove_flames', 'fire_chopping_wood'], 'water_cannon': ['firemen_kyoto1946_pump_drill'],
 'patrol': ['firemen_kyoto1946_hose_wall'], 'doma': ['kitchen_stove_pot'], 'summer_house': ['rice_japan1946_sunset_fields'], 'rain_eaves': ['snow_rainier_branch_drips', 'flood_newengland1938_rain_river'],
 'comment_bg': ['family_japan1960_hearth_grandmother_child'], 'saltpetre': ['saltpans_japan1946_boiling_seawater', 'vats_japan1946_charging_pot'],
}
R.update({k: ['clip_' + x for x in v] for k, v in C.items()})
_JP = ('thatch_japan1934_farmhouse_family', 'farm_japan1943_thatched_houses', 'japan1943_thatched_village_timber', 'village_japan1943_thatching', 'farm_japan1946_farmhouse_kura',
       'rice_japan1934_sowing_thatched_barn', 'family_japan1960_hearth_grandmother_child', 'silk_japan1934_mulberry_picking', 'silk_japan1934_leaves_basket_trays',
       'silk_japan1934_silkworms_feeding_trays', 'silk_japan1934_worms_spinning_straw', 'rice_japan1946_terraces_straw', 'rice_japan1959_ox_plow_planting', 'rice_japan1946_family_planting',
       'rice_japan1946_group_planting', 'family_japan1930s_home_meal', 'meal_japan1940_family_dinner_floor', 'meal_japan1940_grandmother_boy_low_table', 'futon_japan1940_bedtime_family',
       'straw_japan1959_sheaves_drying', 'straw_japan1946_ricks', 'rice_japan1934_seedlings_bundling')
STAMP.update({'clip_' + k: '参考映像' for k in set(x for v in C.values() for x in v)})
CHBG.update({k: 'clip_' + v for k, v in {'01': 'harvest_england1908_binder_sheaves', '02': 'farm_japan1943_thatched_houses', '03': 'log_alaska_raising_wall', '04': 'snow_rainier_branch_drips',
     '05': 'snow_grandcanyon_storm_moves_in', '06': 'silk_japan1934_leaves_basket_trays', '07': 'embers_valleyforge_hearth_glow', '08': 'family_japan1960_hearth_grandmother_child', '09': 'village_japan1943_thatching'}.items()})
POOL = [['thatch_japan1934_farmhouse_family', 'snow_yellowstone_trees_snowfall'], ['grass_ohio_tall_grass_wind', 'straw_japan1959_sheaves_drying'],
        ['farm_japan1943_thatched_houses', 'rice_japan1946_terraces_straw'], ['log_alaska_roof_frame', 'village_japan1943_thatching'],
        ['snow_rainier_branch_drips', 'flood_newengland1938_rain_river'], ['snow_grandcanyon_snowy_trees', 'snow_rockcreek_snowy_stream'],
        ['silk_japan1934_silkworms_feeding_trays', 'silk_china1937_cocoons_rack'], ['embers_valleyforge_hearth_glow', 'saltpans_japan1946_boiling_seawater'],
        ['family_japan1930s_home_meal', 'rice_japan1946_family_planting'], ['village_japan1943_thatching', 'nagano1955_basin_town']]
# more moving film where diagrams and timelines run long (no stretch over 20 s without film)
CONV = {54: 'gassho_village2', 61: 'gassho_village', 91: 'carpenter2', 102: 'thatch_work', 138: 'rain_roof2', 187: 'silkworm', 210: 'saltpetre', 251: 'silkworm2', 270: 'gassho_village2'}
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
