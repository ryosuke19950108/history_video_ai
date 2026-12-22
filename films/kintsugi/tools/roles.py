# roles for 金継ぎ — exec'd by make_scenes.py (S, R, STAMP, EXTRA, BGCLIP, CHBG in scope)
# picture role → asset key (photos: assets/<key>.jpg; film clips: clip:<key>); every picture is public domain / CC0 (SOURCES.jsonl, SOURCES_clips.jsonl)
R.update({
 'k_hero': 'si_satsuma_teabowl', 'k1': 'rk_teabowl_cream', 'freer': 'loc_freer_gallery_habs', 'rivet1': 'rk_riveted_scallop_bowl', 'k2': 'si_ohi_bowl',
 'tearoom': 'rk_tea_ceremony_hand_coloured', 'k3': 'met_raku_red_teabowl', 'k4': 'si_raku_black_bowl', 'lacquer1': 'rk_sake_cup', 'urushi_leaf': 'loc_zato_urushikaki',
 'rivet2': 'rk_riveted_dish_pine', 'rivet3': 'rk_riveted_dish_1839', 'k5': 'si_karatsu_shallow_bowl_top', 'k6': 'si_agano_bowl_top', 'k7': 'si_kyoto_sedgehat_bowl',
 'k8': 'rk_brown_teabowl', 'silver': 'met_karatsu_sakecup_silver',
 'jomon1': 'met_jomon_flame_pot', 'jomon2': 'cma_jomon_deep_vessel', 'jomon3': 'met_jomon_deep_pot', 'jomon4': 'cma_jomon_cooking_vessel', 'jomon5': 'met_jomon_fukabachi',
 'jomon6': 'cma_jomon_flame_vessel', 'jomon7': 'cma_jomon_pedestal_dish', 'jomon8': 'cma_jomon_flame_vessel', 'jomon9': 'met_jomon_deep_pot', 'jomon10': 'cma_jomon_cooking_vessel',
 'jomon11': 'met_jomon_fukabachi', 'jomon12': 'cma_jomon_pedestal_dish', 'jomon13': 'met_jomon_flame_pot', 'jomon14': 'cma_jomon_deep_vessel', 'jomon15': 'met_jomon_dogu_head',
 'daibutsu': 'rk_nara_daibutsu', 'k9': 'si_agano_bowl', 'k10': 'si_raku_black_detail',
 'tea1': 'loc_tea_ceremony_1800', 'bowl1': 'met_black_seto_tettsui', 'bowl2': 'met_black_raku_17c', 'landscape': 'si_mountain_retreat_bowl', 'bowl3': 'met_raku_ichinyu_sekiyo',
 'teahouse': 'rk_ginkakuji_garden', 'bowl4': 'met_shigaraki_teajar', 'k11': 'si_karatsu_teabowl', 'k12': 'si_karatsu_shallow_base', 'koetsu': 'aic_koetsu_shinkokinshu',
 'snow': 'aic_raku_fuji_bowl', 'tea2': 'loc_nodate_dogu', 'tea3': 'met_chaire_shiratsuyu', 'rikyu': 'met_rikyu_portrait',
 'celadon1': 'met_longquan_teabowl', 'karamono': 'cma_jian_gongyu_bowl', 'celadon2': 'cma_longquan_large_bowl', 'locust': 'rk_riveted_scallop_bowl_detail',
 'yoshimasa': 'wc_ashikaga_yoshimasa', 'celadon3': 'met_longquan_bowl', 'kyoto': 'rk_kyoto_from_maruyama', 'celadon4': 'met_longquan_bottle', 'sengoku': 'aic_nobunaga_kiyosu',
 'nobunaga': 'wc_oda_nobunaga', 'chaire': 'met_seto_chaire',
 'makie1': 'met_koami_suzuribako_1628', 'makie2': 'met_tebako_16c', 'makie3': 'met_igarashi_suzuribako', 'makie4': 'met_sutra_box_makie',
 'craftsman1': 'loc_hayashi_gold_lacquer_workshop', 'craftsman2': 'loc_lacquer_school_shizuoka', 'kyoto2': 'rk_lantern_makers', 'k13': 'rk_teabowl_green_red_lines',
 'k14': 'rk_jar_1300s', 'craftsman3': 'loc_lacquer_brushes_1878', 'tea4': 'met_rikyu_kogo_clamps', 'k15': 'rk_teabowl_flowers_lines', 'k16': 'si_takatori_teabowl',
 'freer2': 'loc_freer_gallery_habs', 'temple': 'rk_todaiji_daibutsuden', 'temple2': 'met_kodaiji_box', 'cups': 'si_rouge_cup', 'teacup': 'si_striped_cup',
 'k17': 'si_rakuzan_irabo_bowl', 'k18': 'met_karatsu_jar', 'k19': 'met_jian_harefur_bowl', 'k20': 'rk_kraak_klapmuts_bowl',
})
STAMP.update({k: '参考' for k in ('rk_tea_ceremony_hand_coloured', 'rk_lantern_makers', 'cma_longquan_large_bowl', 'rk_riveted_scallop_bowl_detail', 'aic_nobunaga_kiyosu',
                                  'loc_tea_ceremony_1800', 'loc_nodate_dogu', 'met_kodaiji_box', 'cma_jian_gongyu_bowl')})
# film clips (SOURCES_clips.jsonl)
R.update({
 'sun': 'clip_garden_kyoto1959_stepping_stones_pond', 'clay': 'clip_pottery_1919_turning_bowl', 'clay2': 'clip_pottery_kyoto1946_wheel_throwing', 'knife': 'clip_pottery_1919_turning_bowl',
 'polish': 'clip_pottery_1919_handling_bowls', 'brush': 'clip_craft_kyoto1946_brush_painting_hands', 'brush2': 'clip_pottery_1919_painting_cup_rim',
 'factory': 'clip_pottery_1919_factory_casting', 'factory2': 'clip_pottery_1919_kiln_saggers', 'shop': 'clip_pottery_kyoto1946_glaze_dipping',
 'lab': 'clip_archaeology_1978_trowel_scraping', 'tea': 'clip_garden_kyoto1946_pond_walk', 'fire': 'clip_archaeology_1978_excavated_pithouse', 'fire2': 'clip_archaeology_1978_pit_dig',
 'craft': 'clip_craft_kyoto1946_lacquer_boxes_trays', 'workshop': 'clip_craft_kyoto1946_fan_painting_fine_brush', 'forest': 'clip_forest_nikko1959_valley_cedar_avenue',
 'meal': 'clip_meal_kyoto1946_table_dishes', 'cupboard': 'clip_kitchen_kyoto1946_sink_washing', 'miso': 'clip_pottery_1919_handling_bowls',
 'gold_pan': 'clip_gold_1920_panning_stream', 'gold_melt': 'clip_gold_1940_molten_pour_bead',
})
STAMP.update({k: '参考映像' for k in ('clip_garden_kyoto1959_stepping_stones_pond', 'clip_pottery_1919_turning_bowl', 'clip_pottery_kyoto1946_wheel_throwing', 'clip_pottery_1919_handling_bowls',
   'clip_craft_kyoto1946_brush_painting_hands', 'clip_pottery_1919_painting_cup_rim', 'clip_pottery_1919_factory_casting', 'clip_pottery_1919_kiln_saggers', 'clip_pottery_kyoto1946_glaze_dipping',
   'clip_archaeology_1978_trowel_scraping', 'clip_garden_kyoto1946_pond_walk', 'clip_archaeology_1978_excavated_pithouse', 'clip_archaeology_1978_pit_dig', 'clip_craft_kyoto1946_lacquer_boxes_trays',
   'clip_craft_kyoto1946_fan_painting_fine_brush', 'clip_forest_nikko1959_valley_cedar_avenue', 'clip_meal_kyoto1946_table_dishes', 'clip_kitchen_kyoto1946_sink_washing',
   'clip_gold_1920_panning_stream', 'clip_gold_1940_molten_pour_bead')})
# cards that become pictures (line number → role; XTEXT gives the short kicker/title)
EXTRA.update({16: 'rk_teabowl_orange_red', 32: 'met_tebako_15c', 52: 'si_yatsushiro_vase', 64: 'rk_sherds_deep_plate', 75: 'cma_goryeo_bottle_chrysanthemum', 110: 'si_tanuki_incense_box',
              133: 'rk_dish_1500s', 139: 'si_kyoto_servingbowl_base', 148: 'si_takatori_waterjar', 196: 'cma_jian_teabowl', 226: 'met_koetsu_basket_makie', 239: 'met_longquan_kiln_waster',
              242: 'rk_sherds_witte_leeuw_bowls', 245: 'cma_goryeo_melon_ewer', 258: 'cma_sake_pourers_bellflower', 279: 'rk_incense_burner_teadust', 283: 'rk_bottle_vase_medallions',
              286: 'si_mino_bowl_yellow', 290: 'met_longquan_bowl_detail', 26: 'gold_melt'})
XTEXT = {16: ('傷が増えたのに', 'かえって値打ちが上がる'), 32: ('一度固まると', '溶かすのは難しい'), 52: ('漆で直すという発想は', 'いつ生まれたのか'), 64: ('壊れ方によって', '直し方を変えていた'),
         75: ('始まりの時期にさえ', 'まだ幅がある'), 110: ('1つの器を仕上げるのに', '1か月から2か月'), 133: ('高価で華やかな品を', 'ただ並べるのではない'), 139: ('傷とは見ず', '新しい眺めとして'),
         148: ('割れたことが', '器の話の始まりに'), 196: ('土地の代わりに', '茶碗をもらう'), 226: ('技があったのなら', 'なぜ早く広まらなかったのか'), 239: ('それでも', 'わからないことは多い'),
         242: ('最初の1つにたどり着く', '手がかりはまだない'), 245: ('器そのものが', '自分の歴史を上書きする'), 258: ('2020年', '自宅でできる金継ぎが人気に'), 279: ('割れたからといって', 'その時間まで消えるのか'),
         283: ('すごいと声高に', '言う必要はない'), 286: (None, 'それだけを覚えておきたい'), 290: ('「繕う」には', 'うわべを整えるという意味も'), 26: ('だが', '金そのものに接着の力はない')}
STAMP.update({'rk_sherds_deep_plate': '参考', 'rk_dish_1500s': '参考', 'met_koetsu_basket_makie': '参考', 'met_longquan_kiln_waster': '参考', 'rk_sherds_witte_leeuw_bowls': '参考', 'cma_jian_teabowl': '参考', 'met_tebako_15c': '参考'})
CHBG.update({'01': 'clip_craft_kyoto1946_cloisonne_wire_lines', '02': 'clip_archaeology_1978_pit_dig', '03': 'clip_craft_kyoto1946_enamel_box_brush', '04': 'clip_garden_kyoto1959_stepping_stones_pond',
             '05': 'clip_archaeology_1978_excavated_pithouse', '06': 'clip_pottery_china1940_wheel_throwing', '07': 'clip_gold_nikko1959_toshogu_gilded_carvings', '08': 'clip_temple_kyoto1959_kinkakuji',
             '09': 'clip_pottery_kyoto1946_wheel_throwing'})
# every remaining plain card (and bars) gets moving film behind it, from its chapter's pool; two cards in a row share one clip
POOL = [['clip_pottery_1919_painting_cup_rim', 'clip_garden_kyoto1946_veranda_painter', 'clip_pottery_1919_handling_bowls'],
        ['clip_craft_kyoto1946_cloisonne_wire_lines', 'clip_craft_kyoto1946_lacquer_boxes_trays', 'clip_gold_1940_molten_pour_bead', 'clip_craft_kyoto1946_enamel_box_brush'],
        ['clip_archaeology_1978_trowel_scraping', 'clip_archaeology_1978_pit_dig', 'clip_gold_1920_panning_stream'],
        ['clip_craft_kyoto1946_enamel_box_brush', 'clip_pottery_kyoto1946_painting_vase', 'clip_craft_kyoto1946_brush_painting_hands', 'clip_pottery_1919_turning_bowl'],
        ['clip_garden_nikko1959_pond_azaleas', 'clip_tea_japan1959_plantation_picking', 'clip_garden_kyoto1946_pond_walk', 'clip_temple_kyoto1959_kinkakuji'],
        ['clip_archaeology_1978_excavated_pithouse', 'clip_forest_nikko1959_valley_cedar_avenue', 'clip_archaeology_1978_trowel_scraping'],
        ['clip_pottery_china1940_wheel_throwing', 'clip_temple_kyoto1959_kinkakuji', 'clip_gold_nikko1959_toshogu_gilded_carvings'],
        ['clip_craft_kyoto1946_fan_painting_fine_brush', 'clip_gold_nikko1959_toshogu_gilded_carvings', 'clip_craft_kyoto1946_lacquer_boxes_trays'],
        ['clip_garden_kyoto1959_stepping_stones_pond', 'clip_craft_kyoto1946_cloisonne_wire_lines', 'clip_pottery_1919_painting_cup_rim'],
        ['clip_pottery_kyoto1946_glaze_dipping', 'clip_meal_kyoto1946_table_dishes', 'clip_forest_nikko1959_valley_cedar_avenue', 'clip_garden_nikko1959_pond_azaleas', 'clip_kitchen_kyoto1946_sink_washing']]
_ch, _j = 0, 0
for _n, _s in enumerate(S, 1):
    if _s.get('layout') == 'chapter': _ch += 1; _j = 0; continue
    if _n in EXTRA: continue
    if _s.get('layout') in ('card', 'bars') and not _s.get('bg'):
        _p = POOL[_ch]; BGCLIP[_n] = _p[(_j // 2) % len(_p)]; _j += 1
STAMP.update({k: '参考映像' for p in POOL for k in p})
STAMP.update({k: '参考映像' for k in CHBG.values()})
