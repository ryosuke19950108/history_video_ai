#!/usr/bin/env bash
# Reproduce the public-domain footage clips for 「水引」.
# Downloads masters from archive.org into $W and cuts silent H.264 clips into $R.
set -euo pipefail
FF=/home/user/history_video_ai/.tools/ffmpeg/ffmpeg
W=/home/user/mizuhiki_work/work
R=/home/user/mizuhiki_work/raw
mkdir -p "$W" "$R"
V43='scale=640:480,setsar=1'
V169='scale=1280:720,setsar=1'
V43C='crop=1440:1080:240:0,scale=640:480,setsar=1'   # 306-5458 is 4:3 film pillarboxed in a 1920x1080 frame

# local master name -> "archive identifier|file name on archive.org"
declare -A M=(
  [USAF-1064.mp4]='USAF-1064|342-USAF-11064 Arts Crafts Kyoto 05-19-1946 - 05-30-1946.mp4'
  [USAF-11059.mp4]='USAF-11059|USAF-11059.mp4'
  [USAF-11068.mp4]='USAF-11068|USAF-11068.mp4'
  [USAF-11070.mp4]='USAF-11070|342-USAF-11070 Japanese Religious Customs 05-26-1946 - 05-30-1946.mp4'
  [USAF-11079.mp4]='USAF-11079|USAF-11079.mp4'
  [428-npc-522.mp4]='428-npc-522|428-npc-522.mp4'
  [428-npc-95.mp4]='428-npc-95|428-npc-95.mp4'
  [306-5458-r1.mp4]='306-5458|306-5458-r1.mp4'
  [306-5458-r2.mp4]='306-5458|306-5458-r2.mp4'
  [Children1941.mp4]='Children1941|Children1941.mp4'
  [gov.archives.arc.1692903.mp4]='gov.archives.arc.1692903|gov.archives.arc.1692903.mp4'
  [OurEnemy1943.mp4]='OurEnemy1943|OurEnemy1943.mp4'
)

for local in "${!M[@]}"; do
  id=${M[$local]%%|*}; fn=${M[$local]#*|}
  out="$W/$local"
  [ -s "$out" ] && continue
  url="https://archive.org/download/$id/$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$fn")"
  echo "download $id"
  curl -sSL -C - --retry 5 -o "$out.part" "$url" && mv "$out.part" "$out"
done

# master  ss  dur  output  filter
while read -r master ss dur name vf; do
  [ -z "${master:-}" ] && continue
  case "$vf" in V43) f=$V43;; V169) f=$V169;; V43C) f=$V43C;; esac
  echo "cut $name"
  "$FF" -nostdin -y -loglevel error -ss "$ss" -i "$W/$master" -t "$dur" -an -vf "$f" \
    -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -movflags +faststart "$R/$name"
done <<'JOBS'
USAF-1064.mp4 42 45 clip_craft_kyoto1946_brush_painting.mp4 V169
USAF-1064.mp4 193 45 clip_craft_kyoto1946_fan_painting.mp4 V169
USAF-1064.mp4 248 15 clip_craft_kyoto1946_fan_folding.mp4 V169
USAF-1064.mp4 320 41 clip_craft_kyoto1946_cloisonne_wire.mp4 V169
USAF-1064.mp4 835 43.5 clip_craft_kyoto1946_woodblock_print.mp4 V169
USAF-1064.mp4 910 50 clip_craft_kyoto1946_bamboo_fan_ribs.mp4 V169
USAF-11059.mp4 168 24 clip_shop_kyoto1946_women_choosing.mp4 V169
USAF-11059.mp4 1250 30 clip_street_kyoto1946_kimono_obi.mp4 V169
USAF-11059.mp4 920 48 clip_koto_kyoto1946_strings.mp4 V169
USAF-11059.mp4 1154.2 48.5 clip_maiko_kyoto1946_nihongami.mp4 V169
USAF-11068.mp4 628 42 clip_sumo_japan1946_bout.mp4 V169
USAF-11068.mp4 679.9 28 clip_sumo_japan1946_crowd.mp4 V169
USAF-11070.mp4 5 48 clip_procession_kyoto1946_priests.mp4 V169
USAF-11070.mp4 60 45 clip_procession_kyoto1946_bridge.mp4 V169
USAF-11070.mp4 270 23 clip_offering_kyoto1946_sanbo.mp4 V169
USAF-11070.mp4 369.2 38.5 clip_wedding_heian1946_bride_hair.mp4 V169
USAF-11070.mp4 414 25 clip_pagoda_kyoto1946_toji.mp4 V169
USAF-11079.mp4 60 50 clip_harbor_hiroshima1946_boats.mp4 V169
USAF-11079.mp4 120 45 clip_harbor_hiroshima1946_junks.mp4 V169
USAF-11079.mp4 424 39.3 clip_market_hiroshima1946_stalls.mp4 V169
428-npc-522.mp4 6.6 37 clip_newyear_tokyo1957_nakamise.mp4 V43
428-npc-522.mp4 60 45 clip_newyear_tokyo1957_kimono_girls.mp4 V43
428-npc-522.mp4 108 37 clip_newyear_tokyo1957_charm_stall.mp4 V43
428-npc-95.mp4 280 50 clip_shop_yokosuka1956_storefront.mp4 V43
428-npc-95.mp4 573 40 clip_market_yokosuka1956_shopping.mp4 V43
306-5458-r2.mp4 244.5 20.5 clip_nagano1955_basin_town.mp4 V43C
306-5458-r2.mp4 67 33 clip_nagano1955_apple_orchard.mp4 V43C
306-5458-r1.mp4 360 45 clip_geisha1955_nihongami_dance.mp4 V43C
Children1941.mp4 420 38 clip_shrine_tokyo1940_family_offering.mp4 V43
Children1941.mp4 315 43 clip_calligraphy_tokyo1940_brush.mp4 V43
gov.archives.arc.1692903.mp4 971 34.5 clip_todaiji_nara1959_daibutsuden.mp4 V43
gov.archives.arc.1692903.mp4 2174 44 clip_sumo_tokyo1959_kokugikan.mp4 V43
gov.archives.arc.1692903.mp4 1384 50 clip_shops_tokyo1959_asakusa_stalls.mp4 V43
OurEnemy1943.mp4 551 42 clip_homecraft_japan1943_nori_frames.mp4 V43
JOBS
echo done
