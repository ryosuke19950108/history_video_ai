#!/usr/bin/env bash
# Reproduce the public-domain footage clips for 「しめ縄はなぜ逆にねじるのか」.
# Downloads masters from archive.org into $W and cuts silent H.264 clips into $R.
set -euo pipefail
FF=/home/user/history_video_ai/.tools/ffmpeg/ffmpeg
W=/home/user/shime_work/work
R=/home/user/shime_work/raw
mkdir -p "$W" "$R"
V43='scale=640:480,setsar=1'
V169='scale=1280:720,setsar=1'

# local master name -> "archive identifier|file name on archive.org"
declare -A M=(
  [USAF-11070.mp4]='USAF-11070|342-USAF-11070 Japanese Religious Customs 05-26-1946 - 05-30-1946.mp4'
  [USAF-11079.mp4]='USAF-11079|USAF-11079.mp4'
  [USAF-11050.mp4]='USAF-11050|USAF-11050.mp4'
  [OurEnemy1943.mp4]='OurEnemy1943|OurEnemy1943.mp4'
  [gov.archives.arc.1692903.mp4]='gov.archives.arc.1692903|gov.archives.arc.1692903.mp4'
  [gov.archives.arc.2569711_512kb.mp4]='gov.archives.arc.2569711|gov.archives.arc.2569711_512kb.mp4'
  [hemp1942.mp4]='16-p-673r-1-2|16-p-673r1-2.mp4'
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
  case "$vf" in V43) f=$V43;; V169) f=$V169;; esac
  echo "cut $name"
  "$FF" -nostdin -y -loglevel error -ss "$ss" -i "$W/$master" -t "$dur" -an -vf "$f" \
    -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -movflags +faststart "$R/$name"
done <<'JOBS'
USAF-11070.mp4 600 28 clip_shrine_kyoto1946_women_fence.mp4 V169
USAF-11070.mp4 628 38 clip_shrine_kyoto1946_suzu_rope_prayer.mp4 V169
USAF-11070.mp4 315 43 clip_shrine_heian1946_wedding.mp4 V169
USAF-11070.mp4 444 28 clip_torii_heian1946_great_torii.mp4 V169
USAF-11070.mp4 481 44 clip_shrine_heian1946_halls.mp4 V169
USAF-11070.mp4 555 40 clip_festival_kyoto1946_lion_rickshaw.mp4 V169
USAF-11079.mp4 540 43 clip_torii_miyajima1946_sea_torii.mp4 V169
USAF-11079.mp4 583 47 clip_shrine_miyajima1946_itsukushima.mp4 V169
USAF-11079.mp4 636 32 clip_sea_inlandsea1946_boats.mp4 V169
USAF-11050.mp4 2 17 clip_straw_japan1946_ricks.mp4 V169
USAF-11050.mp4 26 38 clip_rice_japan1946_terraces_straw.mp4 V169
USAF-11050.mp4 130 19 clip_farm_japan1946_farmhouse_kura.mp4 V169
USAF-11050.mp4 308 30 clip_rice_japan1946_sunset_fields.mp4 V169
USAF-11050.mp4 372 44 clip_rice_japan1946_family_planting.mp4 V169
USAF-11050.mp4 420 50 clip_rice_japan1946_group_planting.mp4 V169
USAF-11050.mp4 548 50 clip_rice_japan1946_threshing.mp4 V169
OurEnemy1943.mp4 456.5 43 clip_village_japan1943_thatching.mp4 V43
OurEnemy1943.mp4 500 32 clip_farm_japan1943_thatched_houses.mp4 V43
gov.archives.arc.1692903.mp4 303.5 38 clip_torii_nikko1959_chuzenji.mp4 V43
gov.archives.arc.1692903.mp4 382.5 47 clip_shrine_nikko1959_miko_priest.mp4 V43
gov.archives.arc.1692903.mp4 432 38 clip_mountain_nikko1959_snow_lake.mp4 V43
gov.archives.arc.1692903.mp4 1050 28 clip_torii_nara1959_kasuga_lanterns.mp4 V43
gov.archives.arc.1692903.mp4 1660 50 clip_rice_japan1959_ox_plow_planting.mp4 V43
gov.archives.arc.1692903.mp4 1722.2 47.5 clip_straw_japan1959_sheaves_drying.mp4 V43
gov.archives.arc.1692903.mp4 1838 42 clip_sea_iseshima1959_ama_ropes.mp4 V43
gov.archives.arc.2569711_512kb.mp4 1390 48 clip_village_korea1950s_paddy_thatch.mp4 V43
hemp1942.mp4 474 30 clip_rope_usa1942_hand_twisting_fiber.mp4 V43
hemp1942.mp4 712 46 clip_rope_usa1942_ropewalk.mp4 V43
JOBS
echo done
