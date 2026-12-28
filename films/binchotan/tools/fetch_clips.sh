#!/usr/bin/env bash
# Reproduce the public-domain footage clips for 「姫路城」(白い漆喰と海藻糊).
# Downloads masters from archive.org into $W and cuts silent H.264 clips into $R.
set -euo pipefail
FF=/home/user/history_video_ai/.tools/ffmpeg/ffmpeg
W=/home/user/binchotan_work/work
R=/home/user/binchotan_work/raw
mkdir -p "$W" "$R"
V43='scale=640:480,setsar=1'
V169='scale=1280:720,setsar=1'
V43C='crop=1440:1080:240:0,scale=640:480,setsar=1'   # 306-5458 is 4:3 film pillarboxed in a 1920x1080 frame
V43A='crop=1404:1080:228:0,scale=640:480,setsar=1'   # armat-140i (1900) is pillarboxed in a 1920x1080 frame

# local master name -> "archive identifier|file name on archive.org"
# USAF items: the 1280x720 .mov masters (same timing as the 640x360 .mp4 derivatives)
declare -A M=(
  [USAF-11060.mov]='USAF-11060|USAF-11060.mov'
  [USAF-11059.mov]='USAF-11059|USAF-11059.mov'
  [USAF-11068.mov]='USAF-11068|USAF-11068.mov'
  [USAF-11079.mov]='USAF-11079|USAF-11079.mov'
  [USAF-11050.mov]='USAF-11050|USAF-11050.mov'
  [USAF-11022.mov]='USAF11022|342-USAF-11022 Japanese Industrial Life 02-19-1946 - 04-04-1946.mov'
  [MISC-1057.mp4]='MISC-1057|MISC-1057 Geography Of The Japanese Empire.mp4'
  [gov.archives.arc.1692903.mp4]='gov.archives.arc.1692903|gov.archives.arc.1692903.mp4'
  [gov.archives.arc.36072_512kb.mp4]='gov.archives.arc.36072|gov.archives.arc.36072_512kb.mp4'
  [OurEnemy1943.mp4]='OurEnemy1943|OurEnemy1943.mp4'
  [306-5458-r2.mp4]='306-5458|306-5458-r2.mp4'
  [armat-armat-140i.mp4]='armat-armat-140i|armat-armat-140i.mp4'
  [69-59.mp4]='69-59|69-59.mp4'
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
  case "$vf" in V43) f=$V43;; V169) f=$V169;; V43C) f=$V43C;; V43A) f=$V43A;; esac
  echo "cut $name"
  "$FF" -nostdin -y -loglevel error -ss "$ss" -i "$W/$master" -t "$dur" -an -vf "$f" \
    -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -movflags +faststart "$R/$name"
done <<'JOBS'
USAF-11060.mov 31 40 clip_roofs_kyoto1946_white_walls.mp4 V169
USAF-11060.mov 112 40 clip_firebreak_kyoto1946_town_edge.mp4 V169
USAF-11060.mov 240 18 clip_temple_kyoto1946_honganji_roofs.mp4 V169
USAF-11060.mov 397 36 clip_street_kyoto1946_old_machiya.mp4 V169
USAF-11059.mov 414 42 clip_firemen_kyoto1946_pump_drill.mp4 V169
USAF-11059.mov 552 29 clip_firemen_kyoto1946_hose_wall.mp4 V169
USAF-11079.mov 486 50 clip_fire_hiroshima1946_burning_hall.mp4 V169
USAF-11068.mov 339 45 clip_cement_tsuruga1946_limestone_hill.mp4 V169
USAF-11068.mov 447 34 clip_frame_japan1946_lath_shed.mp4 V169
USAF-11050.mov 132 18 clip_farmhouse_japan1946_plaster_walls.mp4 V169
USAF-11022.mov 816 45 clip_vats_japan1946_charging_pot.mp4 V169
USAF-11022.mov 906 32 clip_furnace_japan1946_firebox_row.mp4 V169
USAF-11022.mov 1081 50 clip_saltpans_japan1946_boiling_seawater.mp4 V169
USAF-11022.mov 1131 18 clip_saltpans_japan1946_scooping_salt.mp4 V169
USAF-11022.mov 1150 15 clip_harbor_beppu1946_boats.mp4 V169
MISC-1057.mp4 398 30 clip_coast_japan1945_rocky_islets.mp4 V43
MISC-1057.mp4 428 38 clip_coast_japan1945_sea_cliffs.mp4 V43
MISC-1057.mp4 542 28 clip_kochi1945_city_from_castle.mp4 V43
MISC-1057.mp4 816 43 clip_castle_nagoya1945_white_keep.mp4 V43
MISC-1057.mp4 936 34 clip_north_sea1945_seabird_rocks.mp4 V43
gov.archives.arc.1692903.mp4 1859 45 clip_ama_japan1959_tubs_diving.mp4 V43
gov.archives.arc.1692903.mp4 1931 28 clip_ama_japan1959_return_tubs.mp4 V43
gov.archives.arc.1692903.mp4 971 34.5 clip_todaiji_nara1959_daibutsuden.mp4 V43
gov.archives.arc.1692903.mp4 793 21 clip_kinkakuji_kyoto1959_pond.mp4 V43
gov.archives.arc.1692903.mp4 868 30 clip_street_kyoto1959_shops.mp4 V43
OurEnemy1943.mp4 456 28 clip_village_japan1943_thatch_work.mp4 V43
306-5458-r2.mp4 163 24 clip_carpenters1955_raising_frame.mp4 V43C
armat-armat-140i.mp4 18 36 clip_rome1900_colosseum_interior.mp4 V43A
armat-armat-140i.mp4 56 34 clip_rome1900_arch_colosseum.mp4 V43A
69-59.mp4 136 31 clip_adobe1936_laying_mud_wall.mp4 V43
gov.archives.arc.36072_512kb.mp4 939 21 clip_greatwall1944_map_aerial.mp4 V43
JOBS
echo done
