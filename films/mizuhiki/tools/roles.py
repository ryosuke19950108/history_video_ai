# roles → pictures actually found (public domain / CC0; SOURCES.jsonl) — exec'd by make_scenes.py
R.update({
 'hero': 'met_present_envelope_whetstone', 'newyear': 'aic_utamaro_new_year_gifts_snow', 'gift': 'met_noshi_tray_hokkei', 'ribbon_west': 'met_homer_santa_presents_1858',
 'iida': 'aic_eisen_ina_river_nojiri', 'hero2': 'ndl_orikata_mizuhiki_photo_plate', 'washi': 'ndl_kamisuki_sheet_forming', 'koyori_old': 'met_origata_tehon_1697',
 'birth': 'aic_gensen_new_year_gift', 'ochugen': 'aic_hokusai_autumn_gift', 'wedding': 'met_marriage_ceremony_harunobu', 'shop': 'met_echigoya_new_year_kiyonaga',
 'ship_old': 'met_chinese_junk_yoshitora', 'court': 'met_shotoku_taishi_eden', 'asuka': 'met_asuka_tile_buddha_triad', 'dye': 'aic_utamaro_tying_thread',
 'samurai': 'rijks_samurai_topknot_1860s', 'town_people': 'aic_hiroshige_nihonbashi_shops', 'meiji': 'rijks_shop_goods_1890s', 'taisho': 'ndl_kamisuki_drying_boards',
 'craft': 'met_crane_turtle_fans_hokuba', 'kozo': 'ndl_echizen_kozo_branch', 'straw_rope': 'rijks_farmer_straw_coat', 'papermaking': 'ndl_echizen_vat_sheet_forming',
 'court2': 'met_new_year_wine_shunman', 'asuka2': 'rijks_todaiji_daibutsuden', 'court3': 'met_present_envelope_whetstone', 'merchant': 'met_mitsui_shop_hokusai',
 'foreign': 'met_ming_presentation_box', 'harvest': 'aic_kiyomasu_rice_harvest', 'offering': 'met_shunman_shrine_pine', 'samurai_gift': 'met_danjuro_new_year_gifts_kunisada',
 'tsutsumi': 'ndl_hoketsu_origata_plate_1931', 'heian_hair': 'aic_utamaro_hair_comb', 'mage': 'rijks_family_1860s', 'hairdresser': 'met_kamiyui_utamaro',
 'kiso': 'rijks_hiroshige_kiso_triptych', 'porter': 'aic_hiroshige_agematsu', 'edo_shop': 'aic_hokusai_motoyui_making', 'edo_shop2': 'met_motoyui_bako',
 'danpatsu': 'rijks_naval_man_short_hair', 'workshop': 'rijks_lantern_makers_workshop', 'iida2': 'ndl_orikata_mizuhiki_knot_d', 'iida3': 'aic_hiroshige_miyanokoshi',
 'elder': 'rijks_women_at_work_painting', 'kabuki': 'met_danjuro_vii_shibaraku', 'newyear2': 'met_new_year_greeting_card_1828', 'home_old': 'met_marriage_set_box',
 'wedding2': 'aic_kiyonaga_bride', 'children': 'met_toyokuni_new_year_mansion', 'end': 'aic_fukusa_gift_cover_crest', 'end2': 'aic_hiroshige_sarashina_moon',
})
STAMP.update({k: '参考' for k in ('met_chinese_junk_yoshitora', 'aic_utamaro_tying_thread', 'ndl_kamisuki_drying_boards', 'rijks_todaiji_daibutsuden', 'rijks_farmer_straw_coat',
   'aic_utamaro_hair_comb', 'rijks_lantern_makers_workshop', 'aic_hiroshige_miyanokoshi', 'rijks_women_at_work_painting', 'rijks_shop_goods_1890s')})
# film (SOURCES_clips.jsonl)
C = {'mountain_town': 'nagano1955_basin_town', 'paper': 'calligraphy_tokyo1940_brush', 'market': 'shop_kyoto1946_women_choosing', 'snow_mountain': 'nagano1955_basin_town',
     'snow_town': 'shops_tokyo1959_asakusa_stalls', 'work_day': 'craft_kyoto1946_bamboo_fan_ribs', 'machine': 'craft_kyoto1946_woodblock_print', 'handwork': 'craft_kyoto1946_cloisonne_wire',
     'weather': 'nagano1955_apple_orchard', 'weather2': 'homecraft_japan1943_nori_frames', 'hands': 'craft_kyoto1946_cloisonne_wire', 'hands2': 'craft_kyoto1946_brush_painting',
     'paper2': 'craft_kyoto1946_fan_painting', 'sea': 'harbor_hiroshima1946_boats', 'sea2': 'harbor_hiroshima1946_boats', 'port': 'market_hiroshima1946_stalls',
     'harbor': 'harbor_hiroshima1946_junks', 'harbor2': 'harbor_hiroshima1946_junks', 'autumn_village': 'shrine_tokyo1940_family_offering', 'rice_sheaf': 'offering_kyoto1946_sanbo',
     'farm_world': 'nagano1955_apple_orchard', 'mountain_road': 'nagano1955_basin_town', 'factory': 'craft_kyoto1946_woodblock_print', 'naishoku': 'homecraft_japan1943_nori_frames',
     'sumo': 'sumo_tokyo1959_kokugikan', 'sumo2': 'sumo_japan1946_bout', 'koto': 'koto_kyoto1946_strings', 'nihongami': 'maiko_kyoto1946_nihongami', 'daibutsu': 'todaiji_nara1959_daibutsuden',
     'officials': 'procession_kyoto1946_bridge', 'officials2': 'procession_kyoto1946_priests', 'wedding2': 'wedding_heian1946_bride_hair', 'children': 'newyear_tokyo1957_kimono_girls'}
R.update({k: 'clip_' + v for k, v in C.items()})
STAMP.update({'clip_' + k: '参考映像' for k in ('nagano1955_basin_town', 'nagano1955_apple_orchard', 'shops_tokyo1959_asakusa_stalls', 'craft_kyoto1946_bamboo_fan_ribs', 'craft_kyoto1946_woodblock_print',
   'craft_kyoto1946_cloisonne_wire', 'craft_kyoto1946_brush_painting', 'craft_kyoto1946_fan_painting', 'homecraft_japan1943_nori_frames', 'harbor_hiroshima1946_boats', 'harbor_hiroshima1946_junks',
   'market_hiroshima1946_stalls', 'procession_kyoto1946_bridge', 'procession_kyoto1946_priests', 'calligraphy_tokyo1940_brush', 'pagoda_kyoto1946_toji')})
STAMP.update({k: '参考' for k in ('ndl_kamisuki_beating_fiber', 'ndl_kamisuki_bark_washing', 'met_ming_box_peonies', 'cma_ko_sukoku_autumn_farming', 'aic_beauty_wedding_decoration', 'aic_utamaro_hairdresser')})
EXTRA.update({56: 'ndl_orikata_mizuhiki_knot_c', 115: 'aic_hokusai_creating_surimono', 140: 'ndl_kamisuki_beating_fiber', 145: 'ndl_kamisuki_bark_washing', 178: 'met_ming_box_peonies',
              206: 'aic_fukusa_gift_cover_pine', 211: 'cma_ko_sukoku_autumn_farming', 214: 'aic_beauty_wedding_decoration', 242: 'aic_utamaro_hairdresser', 297: 'met_kosode_noshi'})
XTEXT = {56: ('紐の性質そのものに', '贈る人の願いが重なる'), 115: ('その地味な正確さが', '水引の値打ちを支えてきた'), 140: ('水引は、思いつきでできた', '飾りではない'), 145: ('この組み合わせも', '面白い'),
         178: ('異国のものを', '暮らしに根付かせてきた'), 206: ('結び目は飾りである前に', '心の置き場所'), 211: ('誰かに見せる', 'わけではない'), 214: ('縁を結び、約束を結び', '実を結ぶ'),
         242: ('紙は切れず', '折れもしない'), 297: ('輪ゴムもテープもある時代に', 'なぜか捨てられない')}
CHBG.update({k: 'clip_' + v for k, v in {'01': 'craft_kyoto1946_fan_folding', '02': 'pagoda_kyoto1946_toji', '03': 'craft_kyoto1946_cloisonne_wire', '04': 'craft_kyoto1946_woodblock_print',
     '05': 'harbor_hiroshima1946_junks', '06': 'offering_kyoto1946_sanbo', '07': 'maiko_kyoto1946_nihongami', '08': 'street_kyoto1946_kimono_obi', '09': 'newyear_tokyo1957_nakamise'}.items()})
POOL = [['newyear_tokyo1957_nakamise', 'newyear_tokyo1957_kimono_girls', 'shop_kyoto1946_women_choosing'],
        ['craft_kyoto1946_fan_folding', 'newyear_tokyo1957_charm_stall', 'wedding_heian1946_bride_hair', 'calligraphy_tokyo1940_brush'],
        ['pagoda_kyoto1946_toji', 'procession_kyoto1946_priests', 'calligraphy_tokyo1940_brush', 'todaiji_nara1959_daibutsuden'],
        ['craft_kyoto1946_cloisonne_wire', 'craft_kyoto1946_bamboo_fan_ribs', 'craft_kyoto1946_fan_painting'],
        ['craft_kyoto1946_woodblock_print', 'harbor_hiroshima1946_boats', 'procession_kyoto1946_bridge'],
        ['harbor_hiroshima1946_junks', 'market_hiroshima1946_stalls', 'shop_yokosuka1956_storefront'],
        ['offering_kyoto1946_sanbo', 'shrine_tokyo1940_family_offering', 'street_kyoto1946_kimono_obi'],
        ['maiko_kyoto1946_nihongami', 'geisha1955_nihongami_dance', 'sumo_japan1946_crowd'],
        ['street_kyoto1946_kimono_obi', 'koto_kyoto1946_strings', 'craft_kyoto1946_cloisonne_wire'],
        ['newyear_tokyo1957_nakamise', 'market_yokosuka1956_shopping', 'sumo_japan1946_crowd', 'newyear_tokyo1957_kimono_girls']]
_ch, _j = 0, 0
for _n, _s in enumerate(S, 1):
    if _s.get('layout') == 'chapter': _ch += 1; _j = 0; continue
    if _n in EXTRA: continue
    if _s.get('layout') in ('card', 'bars') and not _s.get('bg'):
        _p = POOL[_ch]; BGCLIP[_n] = 'clip_' + _p[(_j // 2) % len(_p)]; _j += 1
