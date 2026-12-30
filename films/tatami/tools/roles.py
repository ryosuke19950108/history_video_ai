# roles → pictures and film actually found (public domain / CC0; SOURCES.jsonl, SOURCES_clips.jsonl) — exec'd by make_scenes.py
# A list means: each new run of that role takes the next item (the film moves on instead of repeating).
# No public-domain film of tatami being made, rush (igusa) or makomo being cut, or the Shosoin itself was found: those lines use nearby work
# (straw, bamboo and basket weaving, rice planting in water, rope making), 1940s-60s Japanese rooms, and the diagrams, stamped 参考映像 where a stand-in.
R.update({
 'shosoin': ['ndl_nanto_saikyo_shosoin_building', 'ndl_nanto_saikyo_shosoin_building'], 'shosoin_bed': ['ndl_zuroku_shosoin_bed_side', 'ndl_zuroku_shosoin_bed_top', 'ndl_zuroku_shosoin_bed_side', 'ndl_zuroku_shosoin_bed_top'],
 'shosoin_mat': 'ndl_zuroku_brocade_stripe', 'kojiki': 'ndl_kojiki_watatsumi_tatami', 'ototachibana': ['ndl_zenken_ototachibana_waves', 'ndl_kojiki_ototachibana_tatami'],
 'igusa_plant': 'ndl_honzozufu_igusa', 'makomo_plant': 'ndl_honzozufu_makomo', 'andon': 'aic_harunobu_andon_lamp',
 'mokuroku': ['aic_shinsai_empress_komyo', 'ndl_shukojisshu_shomu_portrait'], 'heian_court': ['cma_kanemori_poet_on_tatami', 'aic_hiroshige_genji_hahakigi_tatami'],
 'mokkan': ['ndl_engishiki_kamonryo_igusa_field'], 'shoku_nihongi': 'ndl_shokunihongi_hata_tora', 'engishiki': 'ndl_engishiki_kamon_mat_labor',
 'kyosoku': 'ndl_zuroku_armrest_brocade', 'manyoshu': ['cma_36poets_screen', 'aic_genji_screen_17c'], 'asia_mats': 'aic_harunobu_tatami_room_reading',
 'asia_mats2': 'aic_harunobu_tatami_room_floss', 'karuta': 'aic_hokusai_komachi_on_tatami', 'nagaya': 'aic_shuncho_kotatsu_room',
 'tatamiya': ['ndl_shokunin_tatami_maker', 'aic_utamaro_susuharai_tatami_lifted'],
})
STAMP.update({'ndl_zuroku_brocade_stripe': '参考', 'ndl_engishiki_kamonryo_igusa_field': '参考', 'cma_36poets_screen': '参考', 'aic_genji_screen_17c': '参考',
   'aic_harunobu_tatami_room_reading': '参考', 'aic_harunobu_tatami_room_floss': '参考', 'aic_shuncho_kotatsu_room': '参考'})
C = {
 'tatami_open': ['tatami_japan1955_hall_seated_meeting'], 'tatami_room': ['tatami_japan1955_woman_low_table_shoji', 'room_japan1957_kimono_women_shoji', 'house_kyoto1946_futon_tatami_room', 'tatami_japan1955_hall_seated_meeting'],
 'tatami_room2': ['house_kyoto1946_futon_tatami_room', 'tatami_japan1955_dancer_kneeling', 'tatami_japan1955_woman_low_table_shoji'],
 'tatami_room3': ['tatami_japan1955_dancer_kneeling', 'tatami_japan1955_dancer_fan', 'room_japan1957_kimono_women_shoji'],
 'tatami_new': ['tatami_japan1955_dancer_fan', 'tatami_japan1940_mother_sewing_altar', 'house_japan1960_genkan_shoes_tatami_guest', 'tatami_japan1955_dancer_kneeling'],
 'tatami_old': ['family_japan1960_hearth_grandmother_child'],
 'nara_temple': ['todaiji_nara1959_daibutsuden', 'nara_nara1959_todaiji_nandaimon_daibutsuden', 'temple_nara1959_todaiji'], 'nara_temple2': ['nara_nara1959_kasuga_torii_stone_lanterns'],
 'nara_temple3': ['nara_nara1959_deer_park_feeding'], 'nara_temple4': ['temple_nara1959_todaiji', 'nara1959_kasuga_torii_lanterns'],
 'sea_voyage': ['sea_inlandsea1946_boats'], 'reeds_wetland': ['rice_japan1946_group_planting', 'rice_japan1959_ox_plow_planting', 'rice_japan1946_sunset_fields'],
 'reeds_wetland2': ['rice_japan1946_terraces_straw'], 'reeds_wetland3': ['rice_japan1959_ox_plow_planting'], 'reeds_wetland4': ['rice_japan1946_sunset_fields'],
 'museum': ['lab_us1952_microscope', 'lab_newyork1941_water_testing'], 'museum2': ['lab_newyork1941_water_testing'],
 'weaving_loom': ['weaving_japan1946_bamboo_strips_kneeling', 'craft_kyoto1946_basket_weaver_floor', 'weaving_japan1946_bamboo_strips_kneeling'],
 'weaving_loom2': ['craft_kyoto1946_basket_weaver_floor', 'homecraft_japan1943_nori_frames'], 'weaving_loom3': ['craft_kyoto1946_bamboo_fan_ribs'],
 'weaving_loom4': ['craft_kyoto1946_bamboo_splitting_hands', 'japan1943_wood_bamboo_crafts'],
 'house_interior': ['house_japan1960_genkan_shoes_tatami_guest'], 'house_interior2': ['farm_japan1946_farmhouse_kura'], 'house_interior3': ['tatami_japan1940_mother_sewing_altar'],
 'house_interior4': ['tatami_japan1955_hall_seated_meeting'], 'house_interior5': ['family_japan1960_hearth_grandmother_child'],
 'tatami_maker': ['craft_kyoto1946_woodblock_printer_kneeling', 'craft_kyoto1946_painter_floor', 'craft_kyoto1946_basket_weaver_floor', 'weaving_japan1946_bamboo_strips_kneeling'],
 'tatami_maker2': ['craft_kyoto1946_basket_weaver_floor', 'craft_kyoto1946_bamboo_splitting_floor', 'craft_kyoto1946_bamboo_fan_ribs'],
 'tatami_maker3': ['craft_kyoto1946_bamboo_splitting_floor', 'village_japan1943_thatching'], 'tatami_maker4': ['village_japan1943_thatching'], 'tatami_maker5': ['craft_kyoto1946_painter_floor'],
 'mat_weave': ['straw_japan1959_sheaves_drying', 'dry_grain_mats', 'rope_usa1942_hand_twisting_fiber', 'village_japan1943_thatching'], 'mat_weave2': ['dry_grain_mats'],
 'mat_weave3': ['weaving_japan1946_bamboo_strips_kneeling'], 'mat_weave4': ['homecraft_japan1943_nori_frames'], 'mat_weave5': ['craft_kyoto1946_basket_weaver_floor'],
 'straw_rope': ['rope_usa1942_hand_twisting_fiber', 'rope_usa1942_ropewalk'], 'rice_field': ['rice_japan1946_family_planting'], 'straw': ['straw_japan1946_ricks'],
 'lamp_flame': ['embers_valleyforge_hearth_glow'], 'judo': ['judo_kyoto1946_throws_tatami_court', 'judo_kyoto1946_grips_closeup'],
 'futon_sleep': ['futon_japan1940_bedtime_family', 'house_kyoto1946_futon_tatami_room', 'futon_japan1940_bedtime_family'], 'futon_sleep2': ['house_kyoto1946_futon_tatami_room'],
 'family_meal': ['meal_japan1940_family_dinner_floor', 'food_family_meal', 'inn_japan1957_sukiyaki_tatami_dinner'], 'family_meal2': ['meal_japan1940_grandmother_boy_low_table'],
 'daibutsu': ['todaiji_nara1959_daibutsuden', 'daibutsu_kamakura1957_great_buddha', 'nara_nara1959_todaiji_nandaimon_daibutsuden'], 'storehouse': ['farm_japan1946_farmhouse_kura'],
 'storehouse2': ['kyoto1946_heian_shrine_halls'], 'court_hall': ['kyoto1946_heian_shrine_halls'], 'court_hall2': ['kyoto1946_heian_shrine_eaves'],
 'court_hall3': ['tatami_japan1955_hall_seated_meeting', 'shrine_heian1946_halls'], 'reed_cut': ['rice_japan1946_threshing', 'straw_japan1959_sheaves_drying'],
 'reed_cut2': ['straw_japan1959_sheaves_drying'], 'reed_cut3': ['rice_japan1946_family_planting'],
 'sewing': ['tatami_japan1940_mother_sewing_altar'], 'sewing2': ['craft_kyoto1946_fan_folding'], 'sewing3': ['tatami_japan1940_mother_sewing_altar'],
 'craftsman': ['craft_kyoto1946_woodblock_printer_kneeling', 'craft_kyoto1946_bamboo_splitting_hands'], 'craftsman2': ['craft_kyoto1946_bamboo_fan_ribs'],
 'microscope': ['lab_us1952_microscope'], 'microscope2': ['lab_microbes', 'lab_us1952_microscope_particles'], 'xray': ['lab_us1952_microscope_particles', 'oscilloscope_navy1944_sine_wave'],
 'blade': ['plane_us1940_bench_hand_plane', 'drawknife_us1941_shaving_horse_froe'], 'lab': ['lab_newyork1941_water_testing', 'lab_cultures'],
 'children': ['rice_japan1946_family_planting'], 'children2': ['genkan_japan1940_children_shoes', 'futon_japan1940_bedtime_family'], 'children3': ['meal_japan1940_grandmother_boy_low_table'],
 'factory': ['mill_us1940_woodworking_mill_machines', 'shipyard_japan1950s_deck_work'], 'rain': ['flood_newengland1938_rain_river', 'flood_pennsylvania1936_raging_river'],
 'rain2': ['street_kyoto1946_old_machiya'], 'rain3': ['flood_pennsylvania1936_raging_river'], 'village': ['japan1943_thatched_village_timber'],
 'asia_mats': ['village_korea1950s_paddy_thatch', 'tropics_canal_market'], 'castle': ['castle_nagoya1945_white_keep'], 'tea': ['tea_japan1960_bow_temae', 'tea_japan1960_whisk_serve', 'tea_japan1960_guests_drink_bow'],
 'procession': ['procession_kyoto1946_priests'], 'town_street': ['street_kyoto1946_townspeople'], 'town_street2': ['street_kyoto1946_old_machiya'],
 'shoes_off': ['inn_japan1957_shoes_off_entrance', 'house_japan1960_genkan_shoes_tatami_guest'], 'village2': ['farm_japan1943_thatched_houses', 'village_japan1943_thatch_work'],
 'winter': ['snow_glacier1930_buried_cabin'], 'cold_paddy': ['rice_japan1959_ox_plow_planting'], 'mud_dip': ['rice_japan1946_group_planting'],
 'farm': ['field_japan1959_hillside_terrace_plots', 'rice_japan1946_terraces_straw'], 'farm2': ['quake_niigata1964_water_ration_line'],
 'flood': ['quake_niigata1964_flooded_street_wading', 'flood_pennsylvania1936_flooded_streets'], 'flood2': ['quake_niigata1964_trucks_flooded_road'],
 'quake': ['quake_niigata1964_debris_belongings', 'quake_niigata1964_collapsed_bridge'], 'carpentry': ['carpenters1955_raising_frame'],
 'temple_building': ['kyoto1946_heian_shrine_eaves'], 'summer': ['garden_kyoto1946_pond_walk'], 'mat_beating': ['dry_grain_sun', 'cleanup_newengland1938_storm_debris'],
 'newspaper': ['tatami_japan1955_woman_low_table_shoji'],
}
R.update({k: ['clip_' + x for x in v] for k, v in C.items()})
STAMP.update({'clip_' + k: '参考映像' for k in ('rice_japan1946_group_planting', 'rice_japan1959_ox_plow_planting', 'rice_japan1946_sunset_fields', 'rice_japan1946_terraces_straw', 'rice_japan1946_family_planting',
   'lab_us1952_microscope', 'lab_newyork1941_water_testing', 'lab_microbes', 'lab_us1952_microscope_particles', 'lab_cultures', 'oscilloscope_navy1944_sine_wave',
   'weaving_japan1946_bamboo_strips_kneeling', 'craft_kyoto1946_basket_weaver_floor', 'homecraft_japan1943_nori_frames', 'craft_kyoto1946_bamboo_fan_ribs', 'craft_kyoto1946_bamboo_splitting_hands',
   'japan1943_wood_bamboo_crafts', 'craft_kyoto1946_woodblock_printer_kneeling', 'craft_kyoto1946_painter_floor', 'craft_kyoto1946_bamboo_splitting_floor', 'village_japan1943_thatching',
   'straw_japan1959_sheaves_drying', 'dry_grain_mats', 'rope_usa1942_hand_twisting_fiber', 'rope_usa1942_ropewalk', 'straw_japan1946_ricks', 'embers_valleyforge_hearth_glow', 'farm_japan1946_farmhouse_kura',
   'kyoto1946_heian_shrine_halls', 'kyoto1946_heian_shrine_eaves', 'shrine_heian1946_halls', 'rice_japan1946_threshing', 'craft_kyoto1946_fan_folding', 'plane_us1940_bench_hand_plane',
   'drawknife_us1941_shaving_horse_froe', 'mill_us1940_woodworking_mill_machines', 'shipyard_japan1950s_deck_work', 'flood_newengland1938_rain_river', 'typhoon_pacific1944_storm_waves',
   'village_korea1950s_paddy_thatch', 'tropics_canal_market', 'snow_glacier1930_buried_cabin', 'field_japan1959_hillside_terrace_plots', 'quake_niigata1964_water_ration_line',
   'quake_niigata1964_flooded_street_wading', 'flood_pennsylvania1936_flooded_streets', 'quake_niigata1964_trucks_flooded_road', 'quake_niigata1964_debris_belongings', 'quake_niigata1964_collapsed_bridge',
   'carpenters1955_raising_frame', 'dry_grain_sun', 'cleanup_newengland1938_storm_debris', 'daibutsu_kamakura1957_great_buddha', 'tatami_japan1955_hall_seated_meeting', 'procession_kyoto1946_priests', 'oscilloscope_navy1944_sine_wave')})
CHBG.update({k: 'clip_' + v for k, v in {'01': 'straw_japan1959_sheaves_drying', '02': 'todaiji_nara1959_daibutsuden', '03': 'craft_kyoto1946_basket_weaver_floor',
     '04': 'rice_japan1946_group_planting', '05': 'flood_newengland1938_rain_river', '06': 'kyoto1946_heian_shrine_halls', '07': 'house_japan1960_genkan_shoes_tatami_guest',
     '08': 'tatami_japan1955_woman_low_table_shoji', '09': 'rice_japan1959_ox_plow_planting'}.items()})
POOL = [['tatami_japan1955_woman_low_table_shoji', 'room_japan1957_kimono_women_shoji'], ['straw_japan1959_sheaves_drying', 'rice_japan1946_terraces_straw'],
        ['nara_nara1959_deer_park_feeding', 'todaiji_nara1959_daibutsuden'], ['craft_kyoto1946_basket_weaver_floor', 'weaving_japan1946_bamboo_strips_kneeling'],
        ['rice_japan1946_sunset_fields', 'tatami_japan1940_mother_sewing_altar'], ['flood_newengland1938_rain_river', 'street_kyoto1946_old_machiya'],
        ['kyoto1946_heian_shrine_eaves', 'tea_japan1960_bow_temae'], ['family_japan1960_hearth_grandmother_child', 'meal_japan1940_family_dinner_floor'],
        ['tatami_japan1955_woman_low_table_shoji', 'street_kyoto1946_old_machiya'], ['rice_japan1959_ox_plow_planting', 'house_kyoto1946_futon_tatami_room']]
_ch, _j = 0, 0
for _n, _s in enumerate(S, 1):
    if _s.get('layout') == 'chapter': _ch += 1; _j = 0; continue
    if _s.get('layout') in ('card', 'bars') and not _s.get('bg'):
        _p = POOL[_ch]; BGCLIP[_n] = 'clip_' + _p[(_j // 2) % len(_p)]; _j += 1
