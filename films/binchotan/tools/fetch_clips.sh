#!/usr/bin/env bash
# Reproduce the public-domain footage clips for 「紀州備長炭」.
# 1) Copies clips already cut for earlier films (same key, same source line in SOURCES_clips.jsonl).
# 2) Downloads new masters from archive.org into $W and cuts silent H.264 clips into $R.
set -euo pipefail
FF=/home/user/history_video_ai/.tools/ffmpeg/ffmpeg
W=/home/user/binchotan_work/work
R=/home/user/binchotan_work/raw
mkdir -p "$W" "$R"
V43='scale=640:480,setsar=1'
V169='scale=1280:720,setsar=1'
V43I='yadif=deint=1,scale=640:480,setsar=1'                  # 111-TV-354 MPEG-2 is interlaced 720x480 (4:3)
VCAP='crop=1632:918:144:0,scale=1280:720,setsar=1'           # Hopewell park film: crop off the burned-in captions
V43P='crop=720:540:280:90,scale=640:480,setsar=1'            # Saugus nail video: vertical phone video pillarboxed in 1280x720

# ---- 1. reused clips (cut earlier for other films; copied unchanged) ----
while read -r work key; do
  [ -z "${work:-}" ] && continue
  [ -s "$R/clip_$key.mp4" ] && continue
  echo "copy $key (from ${work})"
  cp -p "/home/user/${work}/raw/clip_$key.mp4" "$R/"
done <<'REUSE'
kanna_work smith_us1939_forge_anvil_sparks
kanna_work forest_japan1946_hillside_sawing_tree
kanna_work forest_japan1946_hillside_pines_logcart
himeji_work todaiji_nara1959_daibutsuden
kintsugi_work gold_1940_molten_pour_bead
narazumi_work lab_us1952_microscope_particles
narazumi_work fire_japan1941_bath_stove_flames
himeji_work furnace_japan1946_firebox_row
kintsugi_work pottery_1919_kiln_saggers
himeji_work coast_japan1945_sea_cliffs
narazumi_work monks_kyoto1946_chionin_procession
kintsugi_work forest_nikko1959_valley_cedar_avenue
shime_work mountain_nikko1959_snow_lake
himeji_work kochi1945_city_from_castle
shime_work sea_inlandsea1946_boats
katsuo_work market_asakusa_1959
narazumi_work shop_kyoto1959_street_shops_lanterns
katsuo_work kitchen_stove_pot
kanna_work drawknife_us1941_shaving_horse_froe
kanna_work house_kyoto1946_family_meal_tatami
REUSE

# ---- 2. new masters ----
# local master name -> "archive identifier|file name on archive.org"
declare -A M=(
  [USAF-11069.mov]='USAF-11069|USAF-11069.mov'
  [tv354.mpeg]='gov.archives.111-tv-354|gov.archives.111-tv-354.mpeg'
  [nps/hofu.mp4]='nps-video-hofu-hopewell-furnace-a-place-of-opportunity|624d34e0-e0ca-49f9-809a-0b9abd6a36601080p.mp4'
  [nps/sair_nail.mp4]='nps-video-sair-how-to-make-a-nail|sair-HowtoMakeaNail_1280x720.mp4'
  [nps/yule.mp4]='nps-video-vafo-valley-forge-yule-log|fef1b01c-3943-466e-b2c9-65708a91eb171080p.mp4'
  [pre/CityWate1941.mp4]='CityWate1941|CityWate1941.mp4'
  [loc/paris_champs.mp4]='loc-film-00694173-champs-elysees|00064354.mp4'
  [loc/ny_broadway.mp4]='loc-film-94500023-broadway-union-square-new-york|00179355.mp4'
)
# (During the original work the 1.1 GB Yule Log was fetched as a sparse file: the first 125 MB
#  plus the last 150 MB via HTTP Range. Downloading it whole gives the same frames.)

for local in "${!M[@]}"; do
  id=${M[$local]%%|*}; fn=${M[$local]#*|}
  out="$W/$local"
  [ -s "$out" ] && continue
  mkdir -p "$(dirname "$out")"
  url="https://archive.org/download/$id/$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$fn")"
  echo "download $id"
  curl -sSL -C - --retry 5 -o "$out.part" "$url" && mv "$out.part" "$out"
done

# master  ss  dur  output  filter
while read -r master ss dur name vf; do
  [ -z "${master:-}" ] && continue
  case "$vf" in V43) f=$V43;; V169) f=$V169;; V43I) f=$V43I;; VCAP) f=$VCAP;; V43P) f=$V43P;; esac
  echo "cut $name"
  "$FF" -nostdin -y -loglevel error -ss "$ss" -i "$W/$master" -t "$dur" -an -vf "$f" \
    -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart "$R/$name"
done <<'JOBS'
USAF-11069.mov 156 24 clip_bales_kobe1946_tawara_unloading.mp4 V169
nps/hofu.mp4 170.5 32 clip_charcoal_hopewell_collier_hearth_smoke.mp4 VCAP
nps/hofu.mp4 61 16 clip_iron_hopewell_furnace_molten_pour.mp4 VCAP
nps/sair_nail.mp4 40 18 clip_forge_saugus_charcoal_glowing_flames.mp4 V43P
nps/yule.mp4 1520 40 clip_embers_valleyforge_hearth_glow.mp4 V169
pre/CityWate1941.mp4 343 30 clip_lab_newyork1941_water_testing.mp4 V43
pre/CityWate1941.mp4 487 28 clip_water_newyork1941_filter_plant_aerators.mp4 V43
loc/paris_champs.mp4 16 36 clip_street_paris1900_champs_elysees.mp4 V43
loc/ny_broadway.mp4 13 21 clip_street_newyork1903_broadway_union_square.mp4 V43
tv354.mpeg 535 16 clip_daibutsu_kamakura1957_great_buddha.mp4 V43I
JOBS
