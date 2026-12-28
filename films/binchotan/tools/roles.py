# roles → pictures and film actually found (public domain / CC0; SOURCES.jsonl, SOURCES_clips.jsonl) — exec'd by make_scenes.py
R.update({
 'hero': 'ndl_seitan_1929_kilns_smoke_forest', 'smith': 'loc_japanese_blacksmith_1905', 'kishu': 'aic_hiroshige_kii_wakanoura', 'paris2': 'loc_paris_restaurant_grand_veneur_1930',
 'hero2': 'met_mori_kansai_charcoal_kiln_snow', 'charcoal1': 'ndl_meibutsu_zue_ikeda_zumi_shop', 'tea': 'met_kettle_brazier_furo', 'forest1': 'loc_woodcutter_forest_1904',
 'eel': 'met_toshikata_eel_master', 'food_stall': 'met_hiroshige_restaurant_kawachiro', 'history1': 'si_freer_shokunin_caster_forge', 'makura': 'aic_kiyonaga_sei_shonagon',
 'makura2': 'aic_hokusai_reading_pillow_book', 'merchant': 'ndl_meibutsu_zue_ikeda_zumi_bundling', 'scholar': 'ndl_kii_meisho_zue_bay_view', 'merchant2': 'loc_hibachi_five_men_1772',
 'ubame': 'ndl_kii_meisho_zue_rocky_coast_hill', 'coast1': 'aic_hiroshige2_kumano_iwatake', 'sorting': 'ndl_nishimuro_1923_charcoal_tools', 'sorting2': 'ndl_meibutsu_zue_ikeda_zumi_bundling',
 'hooke': 'ia_hooke_micrographia_cork_cells', 'coast2': 'ndl_kii_meisho_zue_coastal_hills', 'oak1': 'ndl_seitan_1929_kiln_logs_smoke', 'trunk': 'met_goshun_woodcutters',
 'ubame2': 'met_pfleger_oak_study', 'oak2': 'met_pfleger_oak_study', 'smith2': 'ndl_shokunin_utaawase_kaji_1657', 'kiln_other': 'ndl_kochi_1922_charcoal_kiln_smoke',
 'kukai': 'aic_kobo_daishi_portrait', 'koyasan': 'ndl_kii_meisho_zue_koyasan_panorama', 'temple_winter': 'ndl_kii_meisho_zue_koyasan_temples', 'mountain1': 'aic_hiroshige_kii_koya_tamagawa',
 'kishu2': 'aic_hiroshige2_kishu_kata_bay', 'carrier': 'aic_taito_ohara_horse', 'temple2': 'cma_hiroshige_kiso_triptych', 'carrier2': 'met_toyokuni_ohara_woodseller',
 'edo': 'aic_hiroshige_nihonbashi_tokaido', 'edo_food': 'met_hiroshige_restaurant_yaozen', 'edo_food2': 'met_hiroshige_restaurant_kawachiya', 'nihonbashi': 'met_hokusai_edo_nihonbashi',
 'nihonbashi2': 'met_eisen_nihonbashi_seiran', 'boat': 'aic_hiroshige_nihonbashi_snow_kura', 'eel2': 'met_shuko_eels', 'ruin': 'met_chikuun_charcoal_kiln_snow',
 'ceramics': 'cma_seifu_brazier_coins', 'henro': 'loc_japanese_pilgrims_1904', 'oak3': 'aic_hiroshige2_kumano_iwatake', 'forest2': 'ndl_seitan_1929_kilns_smoke_forest',
 'home_old': 'loc_japanese_lady_home_1905', 'hibachi_print': 'loc_hibachi_print_1794', 'eel3': 'met_hiroshige_restaurant_musashiya', 'restaurant': 'met_hiroshige_restaurant_kawachiya',
 'end1': 'met_kiyonaga_girls_hibachi', 'end2': 'ndl_kochi_1922_charcoal_kiln_smoke', 'end3': 'met_hiroshige_snow_sumida', 'kitchen': 'loc_japanese_kitchen_1900', 'packed': 'ndl_nishimuro_1923_kiln_packed_wood', 'hooke2': 'ia_hooke_micrographia_charcoal_pores',
})
STAMP.update({k: '参考' for k in ('loc_paris_restaurant_grand_veneur_1930', 'loc_woodcutter_forest_1904', 'met_goshun_woodcutters', 'met_pfleger_oak_study', 'aic_taito_ohara_horse',
   'met_toyokuni_ohara_woodseller', 'cma_hiroshige_kiso_triptych', 'si_freer_shokunin_caster_forge', 'loc_japanese_blacksmith_1905', 'ndl_shokunin_utaawase_kaji_1657', 'loc_japanese_pilgrims_1904',
   'met_mori_kansai_charcoal_kiln_snow', 'met_chikuun_charcoal_kiln_snow', 'ndl_kochi_1922_charcoal_kiln_smoke', 'ndl_seitan_1929_kilns_smoke_forest', 'ndl_seitan_1929_kiln_logs_smoke',
   'ia_hooke_micrographia_cork_cells', 'ndl_kii_meisho_zue_rocky_coast_hill', 'ndl_kii_meisho_zue_coastal_hills', 'aic_hiroshige2_kumano_iwatake', 'loc_hibachi_five_men_1772',
   'ndl_kii_meisho_zue_bay_view', 'met_hiroshige_miidera_bell', 'met_inro_man_blowing_brazier', 'met_rock_harmonicon', 'commons_hiroshige_rokuju_tosa')})
# film (SOURCES_clips.jsonl)
C = {'kiln_clip': 'charcoal_hopewell_collier_hearth_smoke', 'kiln_clip2': 'furnace_japan1946_firebox_row', 'mountain_clip': 'forest_japan1946_hillside_pines_logcart',
     'mountain_clip2': 'forest_nikko1959_valley_cedar_avenue', 'mountain_clip3': 'forest_japan1946_hillside_sawing_tree', 'ember_clip': 'embers_valleyforge_hearth_glow',
     'ember_clip2': 'fire_japan1941_bath_stove_flames', 'ember_clip3': 'embers_valleyforge_hearth_glow', 'smith_clip': 'smith_us1939_forge_anvil_sparks',
     'smith_clip2': 'iron_hopewell_furnace_molten_pour', 'smith_clip3': 'smith_us1939_forge_anvil_sparks', 'daibutsu_clip': 'todaiji_nara1959_daibutsuden',
     'axe_clip': 'drawknife_us1941_shaving_horse_froe', 'axe_clip2': 'forest_japan1946_hillside_sawing_tree', 'smoke_clip': 'charcoal_hopewell_collier_hearth_smoke',
     'smoke_clip2': 'forest_japan1946_hillside_pines_logcart', 'night_clip': 'furnace_japan1946_firebox_row', 'night_clip2': 'embers_valleyforge_hearth_glow',
     'fire_clip': 'iron_hopewell_furnace_molten_pour', 'dawn_clip': 'gold_1940_molten_pour_bead', 'coast_clip': 'coast_japan1945_sea_cliffs', 'woodcut_clip': 'forest_japan1946_hillside_sawing_tree',
     'forest_clip': 'forest_nikko1959_valley_cedar_avenue', 'snow_clip': 'mountain_nikko1959_snow_lake', 'craft_clip': 'pottery_1919_kiln_saggers', 'craft_clip2': 'drawknife_us1941_shaving_horse_froe',
     'city_clip': 'shop_kyoto1959_street_shops_lanterns',
     # picture roles filled by moving film (owner's note: real footage throughout)
     'paris': 'street_paris1900_champs_elysees', 'newyork': 'street_newyork1903_broadway_union_square', 'lab': 'lab_us1952_microscope_particles',
     'hibachi_old': 'house_kyoto1946_family_meal_tatami', 'kashi': 'bales_kobe1946_tawara_unloading', 'ship': 'sea_inlandsea1946_boats', 'kukai2': 'monks_kyoto1946_chionin_procession',
     'edo': 'market_asakusa_1959'}
R.update({k: 'clip_' + v for k, v in C.items()})
STAMP.update({'clip_' + k: '参考映像' for k in ('charcoal_hopewell_collier_hearth_smoke', 'furnace_japan1946_firebox_row', 'forest_japan1946_hillside_pines_logcart', 'forest_nikko1959_valley_cedar_avenue',
   'forest_japan1946_hillside_sawing_tree', 'embers_valleyforge_hearth_glow', 'fire_japan1941_bath_stove_flames', 'smith_us1939_forge_anvil_sparks', 'iron_hopewell_furnace_molten_pour',
   'drawknife_us1941_shaving_horse_froe', 'gold_1940_molten_pour_bead', 'coast_japan1945_sea_cliffs', 'mountain_nikko1959_snow_lake', 'pottery_1919_kiln_saggers', 'shop_kyoto1959_street_shops_lanterns',
   'street_paris1900_champs_elysees', 'street_newyork1903_broadway_union_square', 'lab_us1952_microscope_particles', 'water_newyork1941_filter_plant_aerators', 'house_kyoto1946_family_meal_tatami',
   'bales_kobe1946_tawara_unloading', 'sea_inlandsea1946_boats', 'monks_kyoto1946_chionin_procession', 'market_asakusa_1959', 'lab_newyork1941_water_testing', 'kitchen_stove_pot')})
# cards that become pictures (line → key), with their text
EXTRA.update({17: 'met_hiroshige_miidera_bell', 50: 'met_inro_man_blowing_brazier', 52: 'aic_harunobu_maple_fire_sake', 76: 'met_hokkei_lobster_charcoal', 105: 'ndl_nishimuro_1923_kiln_nerashi_vents',
              126: 'ndl_nishimuro_1923_kiln_plan', 166: 'met_charcoal_basket', 170: 'met_sencha_charcoal_basket', 193: 'met_mori_kansai_charcoal_kiln_snow',
              206: 'ndl_kii_meisho_zue_bay_view', 230: 'met_charcoal_basket_2', 270: 'met_kiyomitsu_dojoji_bell', 279: 'clip_kochi1945_city_from_castle', 283: 'clip_kitchen_stove_pot',
              308: 'cma_seifu_lit_charcoal_ash_containers', 35: 'met_harunobu_kotatsu', 128: 'clip_lab_newyork1941_water_testing', 247: 'loc_tea_ceremony_print', 21: 'loc_nodate_no_dogu_1819'})
XTEXT = {17: (None, 'だが、わからないことがある'), 50: (None, '火のつき方も違う'), 52: ('せっかちな人には', '向かない炭'), 76: ('人の名前が', '炭の名になった'), 105: ('急げば', '炭が割れてしまう'),
         126: ('失敗に気づくのは', '10日後に窯を開けたとき'), 166: ('木の違いは', '昔から大切な目印'), 170: ('良い木は', '大きな助けになる'),
         193: ('ねらしは', '備長炭だけの技ではない'), 206: ('窯を造る材料にも', '恵まれていた'), 230: ('質が悪ければ', '売れない'), 270: ('技を完成させた人の名は', 'どこにも残っていない'),
         279: ('技は山を越えて', '伝わりもした'), 283: ('しかし', '行く手は平らではない'), 308: ('すごいと声高に', '言う必要はないのかもしれない'), 35: ('昔の家の', '火鉢やこたつにも'),
         128: ('現代の科学は', '窯の中で起きていることを'), 247: ('難しい炭を焼き続けるには', '値打ちをわかる人が必要'), 21: (None, '少し長い話になる')}
STAMP.update({'met_harunobu_kotatsu': None})
CHBG.update({k: 'clip_' + v for k, v in {'01': 'embers_valleyforge_hearth_glow', '02': 'todaiji_nara1959_daibutsuden', '03': 'charcoal_hopewell_collier_hearth_smoke', '04': 'coast_japan1945_sea_cliffs',
     '05': 'iron_hopewell_furnace_molten_pour', '06': 'monks_kyoto1946_chionin_procession', '07': 'sea_inlandsea1946_boats', '08': 'forest_japan1946_hillside_pines_logcart', '09': 'forest_nikko1959_valley_cedar_avenue'}.items()})
POOL = [['embers_valleyforge_hearth_glow', 'charcoal_hopewell_collier_hearth_smoke', 'forest_japan1946_hillside_pines_logcart'],
        ['embers_valleyforge_hearth_glow', 'fire_japan1941_bath_stove_flames', 'kitchen_stove_pot', 'house_kyoto1946_family_meal_tatami'],
        ['todaiji_nara1959_daibutsuden', 'smith_us1939_forge_anvil_sparks', 'shop_kyoto1959_street_shops_lanterns'],
        ['charcoal_hopewell_collier_hearth_smoke', 'furnace_japan1946_firebox_row', 'forest_japan1946_hillside_sawing_tree', 'embers_valleyforge_hearth_glow'],
        ['coast_japan1945_sea_cliffs', 'forest_japan1946_hillside_pines_logcart', 'forest_nikko1959_valley_cedar_avenue'],
        ['iron_hopewell_furnace_molten_pour', 'embers_valleyforge_hearth_glow', 'gold_1940_molten_pour_bead'],
        ['monks_kyoto1946_chionin_procession', 'mountain_nikko1959_snow_lake', 'forest_nikko1959_valley_cedar_avenue'],
        ['sea_inlandsea1946_boats', 'market_asakusa_1959', 'bales_kobe1946_tawara_unloading', 'shop_kyoto1959_street_shops_lanterns'],
        ['forest_japan1946_hillside_pines_logcart', 'charcoal_hopewell_collier_hearth_smoke', 'embers_valleyforge_hearth_glow'],
        ['forest_nikko1959_valley_cedar_avenue', 'forest_japan1946_hillside_sawing_tree', 'house_kyoto1946_family_meal_tatami', 'embers_valleyforge_hearth_glow']]
_ch, _j = 0, 0
for _n, _s in enumerate(S, 1):
    if _s.get('layout') == 'chapter': _ch += 1; _j = 0; continue
    if _n in EXTRA: continue
    if _s.get('layout') in ('card', 'bars') and not _s.get('bg'):
        _p = POOL[_ch]; BGCLIP[_n] = 'clip_' + _p[(_j // 2) % len(_p)]; _j += 1
