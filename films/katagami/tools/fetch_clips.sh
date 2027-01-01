#!/usr/bin/env bash
# Reproduce the public-domain footage clips for 「伊勢型紙」.
# 1) Copies clips already cut for earlier films (same key; same source line in SOURCES_clips.jsonl).
# 2) Downloads new masters from archive.org into $W and cuts silent H.264 clips into $R.
#    (During the original work USAF-11059.mov was fetched as a sparse file: its moov header plus
#     HTTP Range byte windows around the excerpts. Downloading it whole gives the same frames.)
set -euo pipefail
FF=/home/user/history_video_ai/.tools/ffmpeg/ffmpeg
W=/home/user/katagami_work/work
R=/home/user/katagami_work/raw
mkdir -p "$W" "$R"

# ---- 1. reused clips (cut earlier for other films; copied unchanged) ----
while read -r work key; do
  [ -z "${work:-}" ] && continue
  [ -s "$R/clip_$key.mp4" ] && continue
  echo "copy $key (from $work)"
  cp -p "/home/user/$work/raw/clip_$key.mp4" "$R/"
done <<'REUSE'
narazumi_work craft_kyoto1946_engraving_deer_design
kintsugi_work craft_kyoto1946_fan_painting_fine_brush
kintsugi_work craft_kyoto1946_brush_painting_hands
mizuhiki_work craft_kyoto1946_fan_folding
mizuhiki_work craft_kyoto1946_bamboo_fan_ribs
kanna_work craft_kyoto1946_basket_weaver_floor
narazumi_work print_kyoto1946_woodblock_printer
kintsugi_work craft_kyoto1946_enamel_box_brush
kintsugi_work garden_kyoto1946_veranda_painter
mizuhiki_work shop_kyoto1946_women_choosing
mizuhiki_work street_kyoto1946_kimono_obi
mizuhiki_work maiko_kyoto1946_nihongami
mizuhiki_work wedding_heian1946_bride_hair
joya_work street_kyoto1946_old_machiya
kanna_work street_kyoto1946_townspeople
joya_work kyoto1946_rooftops
mizuhiki_work newyear_tokyo1957_kimono_girls
tatami_work room_japan1957_kimono_women_shoji
tatami_work tatami_japan1940_mother_sewing_altar
tatami_work tatami_japan1955_dancer_fan
tatami_work tatami_japan1955_woman_low_table_shoji
shime_work festival_kyoto1946_lion_rickshaw
joya_work newyear_shrine1957_night_crowd
joya_work newyear_shrine1957_lanterns_crowd
himeji_work coast_japan1945_sea_cliffs
himeji_work harbor_beppu1946_boats
joya_work sea_inlandsea1946_boats
katsuo_work port_moored_boats
katsuo_work nets_mending_drying
shime_work sea_iseshima1959_ama_ropes
katsuo_work smoke_incense_sensoji
narazumi_work pine_japan1946_hillside_pines_smoke
katsuo_work dry_grain_mats
tatami_work lab_us1952_microscope_particles
binchotan_work street_paris1900_champs_elysees
joya_work nara_nara1959_todaiji_nandaimon_daibutsuden
shime_work torii_nara1959_kasuga_lanterns
tatami_work nara_nara1959_deer_park_feeding
joya_work temple_kyoto1959_kinkakuji
kanna_work temple_kyoto1946_toji_pagoda
joya_work monks_kyoto1946_chionin_procession
narazumi_work shuji_japan1941_school_calligraphy_class
narazumi_work print_us1947_hand_typesetting
mizuhiki_work homecraft_japan1943_nori_frames
joya_work forest_nikko1959_valley_cedar_avenue
joya_work nikko1959_cedar_approach_crowds
shime_work mountain_nikko1959_snow_lake
hiwada_work hozu1900_boat_rapids
narazumi_work shop_kyoto1959_street_shops_lanterns
joya_work rebuild_japan_postwar_rubble_clearing
tatami_work japan1943_wood_bamboo_crafts
mizuhiki_work shrine_tokyo1940_family_offering
tatami_work weaving_japan1946_bamboo_strips_kneeling
joya_work fuji_japan1957_over_sea
mizuhiki_work newyear_tokyo1957_nakamise
shime_work torii_miyajima1946_sea_torii
tatami_work rice_japan1946_sunset_fields
REUSE

# ---- 2. new masters: local name -> "archive identifier|file name on archive.org" ----
declare -A M=(
  [111-adc-9990.mp4]='111-adc-9990|111-adc-9990.mp4'
  [33-335.mp4]='33-335|33-335.mp4'
  [428-npc-522.mp4]='428-npc-522|428-npc-522.mp4'
  [USAF-11059.mov]='USAF-11059|USAF-11059.mov'
  [armat-armat-140a.mp4]='armat-armat-140a|armat-armat-140a.mp4'
  [armat-armat-140c.mp4]='armat-armat-140c|armat-armat-140c.mp4'
  [fc-fc-1694.mp4]='fc-fc-1694|fc-fc-1694.mp4'
  [fc-fc-244.mp4]='fc-fc-244|fc-fc-244.mp4'
  [fc-fc-2967.mp4]='fc-fc-2967|fc-fc-2967.mp4'
  [gov.archives.arc.1692903.mp4]='gov.archives.arc.1692903|gov.archives.arc.1692903.mp4'
  [loc-film-00694272-panorama-of-the-paris-exposition-from-the-seine.mp4]='loc-film-00694272-panorama-of-the-paris-exposition-from-the-seine|00047181.mp4'
)
for local in "${!M[@]}"; do
  id=${M[$local]%%|*}; fn=${M[$local]#*|}
  out="$W/$local"
  [ -s "$out" ] && continue
  url="https://archive.org/download/$id/$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$fn")"
  echo "download $id"
  curl -sSL -C - --retry 5 -o "$out.part" "$url" && mv "$out.part" "$out"
  sleep 2
done

# master  ss  dur  output  video-filter
while read -r master ss dur name vf; do
  [ -z "${master:-}" ] && continue
  echo "cut $name"
  "$FF" -nostdin -y -loglevel error -ss "$ss" -i "$W/$master" -t "$dur" -an -vf "$vf"     -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart "$R/$name"
done <<'JOBS'
111-adc-9990.mp4 165.6 23.5 clip_washi_navy1946_balloon_paper_layers_hands.mp4 crop=704:480:8:0,scale=640:480,setsar=1
33-335.mp4 200.9 21.8 clip_persimmon_china1928_orchard_branches.mp4 crop=690:470:4:5,scale=640:480,setsar=1
33-335.mp4 242.1 24 clip_persimmon_china1928_picking_fruit_pole.mp4 crop=690:470:4:5,scale=640:480,setsar=1
33-335.mp4 272.8 17.3 clip_persimmon_china1928_fruit_piles_orchard.mp4 crop=690:470:4:5,scale=640:480,setsar=1
33-335.mp4 320.9 23.3 clip_persimmon_china1928_baskets_donkey_load.mp4 crop=692:470:4:5,scale=640:480,setsar=1
428-npc-522.mp4 152 20 clip_kimono_tokyo1957_shrine_crowd_women.mp4 crop=704:480:8:0,scale=640:480,setsar=1
428-npc-522.mp4 229 21 clip_kimono_tokyo1957_furisode_girls_patterns.mp4 crop=704:480:8:0,scale=640:480,setsar=1
428-npc-522.mp4 454 28 clip_kimono_kamakura1957_furisode_hachimangu.mp4 crop=704:480:8:0,scale=640:480,setsar=1
428-npc-522.mp4 499 19 clip_street_kamakura1957_station_kimono_crowd.mp4 crop=704:480:8:0,scale=640:480,setsar=1
armat-armat-140a.mp4 6.6 12.8 clip_market_japan1900_potted_plants_stall.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
armat-armat-140a.mp4 139.6 19.2 clip_canal_japan1900_riverside_houses.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
armat-armat-140a.mp4 159.3 24.7 clip_boats_japan1900_canal_sampans.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
armat-armat-140a.mp4 184.5 31.8 clip_craft_japan1900_paper_parasol_maker.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
armat-armat-140a.mp4 217 38 clip_procession_japan1900_street_banners.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
armat-armat-140a.mp4 258 39 clip_street_japan1900_festival_crowd.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
fc-fc-244.mp4 367.1 14.8 clip_wallpaper_us1918_hand_printing_long_table.mp4 crop=640:480:40:0,scale=640:480,setsar=1
fc-fc-1694.mp4 5.2 14.8 clip_textile_us1926_yarn_drying_rack.mp4 crop=704:480:8:0,scale=640:480,setsar=1
fc-fc-1694.mp4 20.3 29.8 clip_textile_us1926_cloth_rolling_off_loom.mp4 crop=704:480:8:0,scale=640:480,setsar=1
fc-fc-1694.mp4 96 30 clip_textile_us1926_looms_running_closeup.mp4 crop=704:480:8:0,scale=640:480,setsar=1
fc-fc-1694.mp4 146.5 18.5 clip_textile_us1926_wool_into_vat.mp4 crop=704:480:8:0,scale=640:480,setsar=1
USAF-11059.mov 120.1 9.1 clip_water_kyoto1946_stone_trough_washing.mp4 crop=1280:720:0:0,scale=1280:720,setsar=1
USAF-11059.mov 229.5 33.2 clip_street_kyoto1946_old_shopfronts_lattice.mp4 crop=1280:720:0:0,scale=1280:720,setsar=1
USAF-11059.mov 1232.6 14.8 clip_river_kyoto1946_willows_bank.mp4 crop=1280:720:0:0,scale=1280:720,setsar=1
USAF-11059.mov 272.5 32.8 clip_market_kyoto1946_wooden_trays_crowd.mp4 crop=1280:720:0:0,scale=1280:720,setsar=1
gov.archives.arc.1692903.mp4 635.6 18 clip_kimono_japan1959_unfolding_patterned_cloth.mp4 crop=640:480:0:0,scale=640:480,setsar=1
gov.archives.arc.1692903.mp4 1443.6 23.5 clip_stalls_asakusa1959_kimono_shoppers_toys.mp4 crop=640:480:0:0,scale=640:480,setsar=1
gov.archives.arc.1692903.mp4 1467.5 16 clip_street_asakusa1959_kimono_women_nakamise.mp4 crop=640:480:0:0,scale=640:480,setsar=1
gov.archives.arc.1692903.mp4 517.8 27.4 clip_students_japan1959_train_windows_waving.mp4 crop=640:480:0:0,scale=640:480,setsar=1
fc-fc-2967.mp4 302.7 25.2 clip_textile_us1926_cloth_feeding_rollers.mp4 crop=640:480:40:0,scale=640:480,setsar=1
fc-fc-2967.mp4 276.9 10.6 clip_textile_us1926_weaver_tending_looms.mp4 crop=640:480:40:0,scale=640:480,setsar=1
loc-film-00694272-panorama-of-the-paris-exposition-from-the-seine.mp4 19 32 clip_paris1900_exposition_seine_boats_pavilions.mp4 crop=1440:1080:0:0,scale=640:480,setsar=1
loc-film-00694272-panorama-of-the-paris-exposition-from-the-seine.mp4 157 36 clip_paris1900_exposition_seine_national_pavilions.mp4 crop=1440:1080:0:0,scale=640:480,setsar=1
loc-film-00694272-panorama-of-the-paris-exposition-from-the-seine.mp4 298.5 24 clip_paris1900_exposition_pont_alexandre_grand_palais.mp4 crop=1440:1080:0:0,scale=640:480,setsar=1
armat-armat-140c.mp4 84 29.5 clip_school_japan1900_children_kimono_crowd.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
armat-armat-140c.mp4 115 31 clip_school_japan1900_pupils_drill_rows.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
armat-armat-140c.mp4 165.5 34.5 clip_carriages_japan1900_dignitaries_arrival.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
armat-armat-140c.mp4 201 38.5 clip_cherry_japan1900_blossom_trees_crowd.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
armat-armat-140c.mp4 249.5 13 clip_dance_japan1900_women_balcony_kimono.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
armat-armat-140c.mp4 289.3 27 clip_kimono_japan1900_women_seated_playing.mp4 crop=1440:1072:240:4,scale=640:480,setsar=1
JOBS
echo "done. Masters in $W can be deleted."
