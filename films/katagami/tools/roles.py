# roles → pictures and film actually found (public domain / CC0; SOURCES.jsonl, SOURCES_clips.jsonl) — exec'd by make_scenes.py
# A list means: each new run of that role takes the next item (the film moves on instead of repeating).
# No public-domain film of katagami being cut, of stencil dyeing, of kakishibu or smoking rooms, of Shiroko or of the Koyasu Kannon cherry was found:
# those lines use nearby work (Kyoto 1946 crafts: engraving, fan painting, woodblock printing; US textile mills and hand printing; Chinese persimmon
# orchards 1928; paper layers from a 1946 Navy film), 1900-1959 Japanese streets and kimono, and the diagrams — stamped 参考映像 where a stand-in.
R.update({
 'katagami_open': 'met_grasses_fine', 'katagami': 'met_komon_dots', 'katagami2': ['met_waves_lotus', 'met_plum_tree', 'met_flowers', 'met_bamboo'],
 'katagami3': ['met_komon_dense', 'met_maze', 'si_komon_rect'], 'katagami4': ['si_grass_network', 'met_chrysanthemum_fence', 'aic_mallows_stencil'],
 'katagami5': ['met_peony_grid', 'si_maple_stripes', 'met_flower_lattice'], 'katagami6': ['met_lotus_asanoha', 'met_autumn_grasses', 'si_water_ripples', 'met_iris_stripes', 'si_chrysanthemum_ripples'],
 'katagami_light': ['met_grasses_fine', 'si_grasses_cranes', 'met_kasumi_stripes', 'met_shima_diamond'], 'katagami_worn': 'met_komon_lattice',
 'japonisme': ['ia_bing_title', 'ia_bing_stripes_flowers'], 'art_nouveau': ['aic_silver_fleurs', 'aic_beauclair_panel'],
 'komon': ['met_komon_tebikae', 'met_komoncho'], 'komon2': ['met_katazome_mihoncho', 'met_plaid'], 'kamishimo': ['met_kamishimo_child', 'met_kamishimo_actor'],
 'peddler': 'met_meiji_peddler', 'edo_town': ['met_yokkaichi', 'met_yokkaichi_sanchokawa'], 'persimmon_pic': 'aic_persimmons_hiroshige',
 'nara_textile': 'met_nara_textile', 'nara_textile2': 'met_nara_textile', 'flower_pattern': 'met_plum_dogu', 'onin': 'clip_temple_kyoto1946_toji_pagoda',
 'chidori': 'met_waves_komon', 'kishu': 'aic_wakanoura_kii', 'tegata': 'met_ishiyakushi', 'sekisho': 'met_kameyama_snow', 'haori': 'met_kosode_cherry', 'old_document': 'met_komoncho',
 'dyers': ['cma_hokusai_dyers', 'met_kunichika_dyehouse', 'met_kunichika_sarasa_shop', 'aic_hokusai_stretching_cloth', 'met_toyokuni_tamagawa'],
 'sizing': 'aic_utamaro_sizing', 'persimmon_pick': 'aic_picking_persimmons', 'cherry_pic': 'aic_swallows_cherry', 'ise': ['aic_hinaga_ise_road', 'aic_futami_ise', 'aic_kuniyoshi_yokkaichi'],
 'yukata': ['met_utamaro_yukata', 'met_kiyonaga_sumida'], 'itoire': 'si_itoire_checker', 'dogu': 'si_punch_carving', 'bing': ['ia_bing_waves_stripes', 'ia_bing_lotus', 'ia_bing_lattice', 'ia_bing_checker'],
 'vienna': 'aic_stencil_roses_austria',
})
STAMP.update({'met_komoncho': '参考', 'aic_utamaro_sizing': '参考', 'aic_swallows_cherry': '参考', 'aic_wakanoura_kii': '参考', 'met_ishiyakushi': '参考', 'met_kameyama_snow': '参考',
   'met_waves_komon': '参考', 'met_kosode_cherry': '参考', 'met_nara_textile': '参考'})
C = {
 'dye_rinse': ['water_kyoto1946_stone_trough_washing', 'river_kyoto1946_willows_bank'],
 'stencil_dye': ['wallpaper_us1918_hand_printing_long_table', 'print_kyoto1946_woodblock_printer', 'textile_us1926_cloth_feeding_rollers', 'print_kyoto1946_woodblock_printer'],
 'europe': ['paris1900_exposition_seine_boats_pavilions'], 'museum': ['paris1900_exposition_seine_national_pavilions'], 'museum2': ['paris1900_exposition_pont_alexandre_grand_palais', 'street_paris1900_champs_elysees'],
 'seaside': ['sea_iseshima1959_ama_ropes', 'coast_japan1945_sea_cliffs', 'sea_iseshima1959_ama_ropes'], 'seaside2': ['harbor_beppu1946_boats', 'port_moored_boats', 'sea_inlandsea1946_boats'],
 'craft_hands': ['craft_kyoto1946_engraving_deer_design', 'craft_kyoto1946_brush_painting_hands', 'craft_kyoto1946_engraving_deer_design'],
 'craft_hands2': ['craft_kyoto1946_fan_painting_fine_brush', 'garden_kyoto1946_veranda_painter', 'craft_kyoto1946_fan_painting_fine_brush'],
 'craft_hands3': ['craft_kyoto1946_enamel_box_brush', 'craft_kyoto1946_engraving_deer_design', 'craft_kyoto1946_enamel_box_brush'],
 'craft_hands4': ['craft_kyoto1946_bamboo_fan_ribs', 'craft_kyoto1946_fan_folding', 'craft_kyoto1946_basket_weaver_floor'],
 'kimono': ['kimono_japan1959_unfolding_patterned_cloth', 'kimono_tokyo1957_furisode_girls_patterns'],
 'kimono2': ['kimono_tokyo1957_shrine_crowd_women', 'kimono_kamakura1957_furisode_hachimangu', 'street_kyoto1946_kimono_obi', 'maiko_kyoto1946_nihongami'],
 'kimono3': ['street_asakusa1959_kimono_women_nakamise', 'newyear_tokyo1957_kimono_girls', 'kimono_japan1900_women_seated_playing', 'wedding_heian1946_bride_hair'],
 'loom': ['textile_us1926_looms_running_closeup', 'textile_us1926_weaver_tending_looms'], 'edo_people': ['street_japan1900_festival_crowd', 'procession_japan1900_street_banners'],
 'ship': ['sea_inlandsea1946_boats'], 'village': ['canal_japan1900_riverside_houses', 'street_kyoto1946_old_machiya'], 'village2': ['boats_japan1900_canal_sampans'],
 'edo_road': ['nikko1959_cedar_approach_crowds', 'forest_nikko1959_valley_cedar_avenue'], 'edo_road2': ['carriages_japan1900_dignitaries_arrival', 'hozu1900_boat_rapids'],
 'mountain_road': ['forest_nikko1959_valley_cedar_avenue'], 'shop': ['shop_kyoto1946_women_choosing', 'market_kyoto1946_wooden_trays_crowd'],
 'shop2': ['shop_kyoto1959_street_shops_lanterns', 'stalls_asakusa1959_kimono_shoppers_toys'], 'alley': ['street_kyoto1946_old_shopfronts_lattice', 'street_kyoto1946_townspeople'],
 'family_craft': ['tatami_japan1940_mother_sewing_altar', 'weaving_japan1946_bamboo_strips_kneeling'],
 'papermaking': ['washi_navy1946_balloon_paper_layers_hands', 'craft_japan1900_paper_parasol_maker', 'craft_japan1900_paper_parasol_maker'],
 'papermaking2': ['homecraft_japan1943_nori_frames', 'craft_japan1900_paper_parasol_maker', 'washi_navy1946_balloon_paper_layers_hands'],
 'persimmon': ['persimmon_china1928_orchard_branches', 'persimmon_china1928_picking_fruit_pole', 'persimmon_china1928_fruit_piles_orchard', 'persimmon_china1928_baskets_donkey_load'],
 'fishing_net': ['nets_mending_drying'], 'drying_boards': ['dry_grain_mats', 'textile_us1926_yarn_drying_rack'], 'smoke': ['smoke_incense_sensoji', 'pine_japan1946_hillside_pines_smoke', 'smoke_incense_sensoji', 'pine_japan1946_hillside_pines_smoke'],
 'blacksmith': ['japan1943_wood_bamboo_crafts', 'print_us1947_hand_typesetting'], 'tea': ['room_japan1957_kimono_women_shoji'], 'lab': ['lab_us1952_microscope_particles', 'textile_us1926_wool_into_vat'],
 'temple': ['torii_nara1959_kasuga_lanterns', 'shrine_tokyo1940_family_offering'], 'temple2': ['monks_kyoto1946_chionin_procession', 'temple_kyoto1946_toji_pagoda'],
 'cherry': ['cherry_japan1900_blossom_trees_crowd'], 'cherry2': ['market_japan1900_potted_plants_stall'], 'leaves': ['cherry_japan1900_blossom_trees_crowd', 'garden_kyoto1946_veranda_painter', 'forest_nikko1959_valley_cedar_avenue'],
 'sunlight': ['pine_japan1946_hillside_pines_smoke'], 'nara': ['nara_nara1959_todaiji_nandaimon_daibutsuden'], 'nara2': ['nara_nara1959_deer_park_feeding'],
 'fire': ['kyoto1946_rooftops'], 'port': ['harbor_beppu1946_boats'], 'boat': ['boats_japan1900_canal_sampans', 'sea_inlandsea1946_boats'], 'beach_dusk': ['rice_japan1946_sunset_fields', 'fuji_japan1957_over_sea'],
 'children': ['school_japan1900_children_kimono_crowd'], 'castle': ['carriages_japan1900_dignitaries_arrival'], 'snow_road': ['mountain_nikko1959_snow_lake'],
 'war': ['rebuild_japan_postwar_rubble_clearing'], 'war2': ['kyoto1946_rooftops'], 'postwar': ['newyear_tokyo1957_nakamise', 'newyear_shrine1957_lanterns_crowd'],
 'modern_street': ['street_kamakura1957_station_kimono_crowd', 'students_japan1959_train_windows_waving'], 'apprentice': ['shuji_japan1941_school_calligraphy_class', 'school_japan1900_pupils_drill_rows'],
 'lantern': ['newyear_shrine1957_night_crowd', 'shop_kyoto1959_street_shops_lanterns'], 'shoji': ['room_japan1957_kimono_women_shoji', 'tatami_japan1955_woman_low_table_shoji'],
 'festival': ['festival_kyoto1946_lion_rickshaw', 'dance_japan1900_women_balcony_kimono', 'tatami_japan1955_dancer_fan'], 'comment_bg': ['kimono_japan1959_unfolding_patterned_cloth'],
 'seaside3': ['torii_miyajima1946_sea_torii'], 'kyoto': ['temple_kyoto1959_kinkakuji', 'kyoto1946_rooftops'],
}
R.update({k: ['clip_' + x for x in v] for k, v in C.items()})
STAMP.update({'clip_' + k: '参考映像' for k in ('wallpaper_us1918_hand_printing_long_table', 'textile_us1926_cloth_feeding_rollers', 'textile_us1926_looms_running_closeup', 'textile_us1926_weaver_tending_looms',
   'textile_us1926_yarn_drying_rack', 'textile_us1926_wool_into_vat', 'persimmon_china1928_orchard_branches', 'persimmon_china1928_picking_fruit_pole', 'persimmon_china1928_fruit_piles_orchard',
   'persimmon_china1928_baskets_donkey_load', 'washi_navy1946_balloon_paper_layers_hands', 'homecraft_japan1943_nori_frames', 'craft_japan1900_paper_parasol_maker',
   'craft_kyoto1946_engraving_deer_design', 'craft_kyoto1946_brush_painting_hands', 'craft_kyoto1946_fan_painting_fine_brush', 'garden_kyoto1946_veranda_painter', 'craft_kyoto1946_enamel_box_brush',
   'craft_kyoto1946_bamboo_fan_ribs', 'craft_kyoto1946_fan_folding', 'craft_kyoto1946_basket_weaver_floor', 'print_kyoto1946_woodblock_printer', 'print_us1947_hand_typesetting', 'japan1943_wood_bamboo_crafts',
   'sea_iseshima1959_ama_ropes', 'coast_japan1945_sea_cliffs', 'harbor_beppu1946_boats', 'port_moored_boats', 'sea_inlandsea1946_boats', 'canal_japan1900_riverside_houses', 'boats_japan1900_canal_sampans',
   'nikko1959_cedar_approach_crowds', 'forest_nikko1959_valley_cedar_avenue', 'hozu1900_boat_rapids', 'carriages_japan1900_dignitaries_arrival', 'mountain_nikko1959_snow_lake', 'dry_grain_mats', 'nets_mending_drying',
   'smoke_incense_sensoji', 'pine_japan1946_hillside_pines_smoke', 'lab_us1952_microscope_particles', 'torii_nara1959_kasuga_lanterns', 'shrine_tokyo1940_family_offering', 'monks_kyoto1946_chionin_procession',
   'temple_kyoto1946_toji_pagoda', 'cherry_japan1900_blossom_trees_crowd', 'market_japan1900_potted_plants_stall', 'kyoto1946_rooftops', 'rice_japan1946_sunset_fields', 'fuji_japan1957_over_sea',
   'tatami_japan1940_mother_sewing_altar', 'weaving_japan1946_bamboo_strips_kneeling', 'water_kyoto1946_stone_trough_washing', 'river_kyoto1946_willows_bank', 'nara_nara1959_todaiji_nandaimon_daibutsuden',
   'nara_nara1959_deer_park_feeding', 'shuji_japan1941_school_calligraphy_class', 'school_japan1900_pupils_drill_rows', 'street_kyoto1946_old_machiya', 'street_kyoto1946_old_shopfronts_lattice',
   'street_kyoto1946_townspeople', 'shop_kyoto1946_women_choosing', 'market_kyoto1946_wooden_trays_crowd', 'school_japan1900_children_kimono_crowd', 'rebuild_japan_postwar_rubble_clearing')})
CHBG.update({k: 'clip_' + v for k, v in {'01': 'kimono_japan1959_unfolding_patterned_cloth', '02': 'sea_iseshima1959_ama_ropes', '03': 'craft_kyoto1946_engraving_deer_design', '04': 'cherry_japan1900_blossom_trees_crowd',
     '05': 'nara_nara1959_todaiji_nandaimon_daibutsuden', '06': 'kyoto1946_rooftops', '07': 'nikko1959_cedar_approach_crowds', '08': 'street_asakusa1959_kimono_women_nakamise', '09': 'shuji_japan1941_school_calligraphy_class'}.items()})
POOL = [['kimono_japan1959_unfolding_patterned_cloth', 'street_kyoto1946_kimono_obi'], ['print_kyoto1946_woodblock_printer', 'kimono_tokyo1957_furisode_girls_patterns'],
        ['canal_japan1900_riverside_houses', 'street_kyoto1946_old_shopfronts_lattice'], ['craft_kyoto1946_engraving_deer_design', 'smoke_incense_sensoji'],
        ['cherry_japan1900_blossom_trees_crowd', 'torii_nara1959_kasuga_lanterns'], ['nara_nara1959_deer_park_feeding', 'craft_kyoto1946_fan_painting_fine_brush'],
        ['kyoto1946_rooftops', 'harbor_beppu1946_boats'], ['forest_nikko1959_valley_cedar_avenue', 'shop_kyoto1946_women_choosing'],
        ['street_asakusa1959_kimono_women_nakamise', 'craft_kyoto1946_enamel_box_brush'], ['shuji_japan1941_school_calligraphy_class', 'kimono_tokyo1957_shrine_crowd_women']]
# more moving film: these text cards become full-screen clips carrying the same words (footage share ≥ 40 %)
CONV = {5: 'kimono', 315: 'nara2', 162: 'kimono3', 100: 'craft_hands4', 260: 'nara', 13: 'papermaking', 119: 'craft_hands3', 140: 'family_craft', 36: 'stencil_dye', 41: 'stencil_dye', 43: 'dye_rinse', 55: 'kimono', 66: 'temple2', 75: 'edo_road', 87: 'craft_hands', 123: 'blacksmith',
        129: 'craft_hands2', 136: 'craft_hands3', 145: 'craft_hands4', 156: 'smoke', 157: 'drying_boards', 158: 'papermaking2', 167: 'temple', 186: 'cherry', 189: 'village',
        194: 'seaside', 200: 'nara', 210: 'seaside2', 211: 'nara2', 229: 'craft_hands', 235: 'castle', 241: 'edo_road2', 245: 'shop', 256: 'edo_people', 280: 'apprentice',
        282: 'modern_street', 290: 'craft_hands2', 312: 'craft_hands3'}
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
