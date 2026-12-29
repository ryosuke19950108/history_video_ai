#!/usr/bin/env bash
# Reproduce the public-domain moving-footage clips for 「除夜の鐘」.
# Downloads masters from archive.org into $W (two US Army MPEG-2 films only as byte ranges)
# and cuts silent H.264 clips into $R.  Sources/licences: ../SOURCES_clips.jsonl, overview: ../CLIPS.md
set -euo pipefail
FF=/home/user/history_video_ai/.tools/ffmpeg/ffmpeg
W=/home/user/joya_work/work
R=/home/user/joya_work/raw
mkdir -p "$W" "$R"
V43='scale=640:480,setsar=1'                                  # 640x480 4:3 masters; also 4:3 films stretched into 640x360 (FB-39, MN-2104B)
V169='scale=1280:720,setsar=1'
V43I='yadif=deint=1,scale=640:480,setsar=1'                   # MPEG-2 720x480 interlaced (Big Picture / You in Japan)
VNTSC='crop=704:480:8:0,scale=640:480,setsar=1'               # 720x480 SAR 10:11 (NARA 428-NPC, Ford films): trim edge bars -> 4:3
VNTSCI='yadif=deint=1,crop=696:480:2:0,scale=640:480,setsar=1' # fc-fc-2176: interlaced, black strip on the right
VGLAC='crop=1440:1080:240:0,scale=640:480,setsar=1'           # NPS Glacier archival film pillarboxed in 1920x1080

# ---- 1. whole-file masters ----
declare -A M=(
  [428-npc-521.mp4]='428-npc-521|428-npc-521.mp4'
  [428-npc-522.mp4]='428-npc-522|428-npc-522.mp4'
  [OurEnemy1943.mp4]='OurEnemy1943|OurEnemy1943.mp4'
  [fc-fc-238.mp4]='fc-fc-238|fc-fc-238.mp4'
  [fc-fc-239a-b.mp4]='fc-fc-239a-b|fc-fc-239a-b.mp4'
  [fc-fc-2176.mp4]='fc-fc-2176|fc-fc-2176.mp4'
  [FB-39.mp4]='FB-39|FB-39.mp4'
  [MN-2104B.mp4]='MN-2104B|MN-2104BTheCathode-RayOscilloscope.mp4'
  [nps_carillon_marshall.mp4]='nps-video-gwmp-b-roll-from-raising-the-marshall-bell-at-netherlands-carillon|72c6b911-8a34-4829-b549-9ebf571a05a51080p.mp4'
  [nps_carillon_renewed.mp4]='nps-video-gwmp-the-netherlands-carillon-a-renewed-symbol-of-friendship|30c7eb35-3115-4872-8eb5-d875e1929a691080p.mp4'
  [nps_carillon_removal.mp4]='nps-video-gwmp-b-roll-removal-of-bells-from-the-netherlands-carillon|gwmp-1000000024672356767313443329274348253022553n_854x480.mp4'
  [nps_snow_branch.mp4]='nps-video-yell-snow-falling-on-branch|yell-Snow00476MTS_1280x720.mp4'
  [nps_snow_cabin.mp4]='nps-video-vall-light-snowfall-in-the-cabin-district|10541d08-cce0-42f6-9b6e-57c45f4662851080p.mp4'
  [nps_glac_winter.mp4]='nps-video-glac-winter-scenes-in-glacier-1920s-1930s|44b89436-3ffc-4259-a89a-46d8c1f6a3131080p.mp4'
)
for out in "${!M[@]}"; do
  [ -s "$W/$out" ] && continue
  IFS='|' read -r id fn <<<"${M[$out]}"
  echo "get $out"
  curl -sSL -C - --retry 5 -o "$W/$out.part" "https://archive.org/download/$id/$fn"
  mv "$W/$out.part" "$W/$out"
done

# ---- 2. byte ranges of the 1.3 GB MPEG-2 masters (PTS of the full file = film time + 1.0 s) ----
while IFS='|' read -r out id fn b0 b1; do
  [ -z "${out:-}" ] && continue
  [ -s "$W/$out" ] && continue
  echo "get $out (bytes $b0-$b1)"
  curl -sSL --retry 5 -r "$b0-$b1" -o "$W/$out.part" "https://archive.org/download/$id/$fn"
  mv "$W/$out.part" "$W/$out"
done <<'RANGES'
bp254_r1.mpeg|gov.archives.111-tv-254|gov.archives.111-tv-254.mpeg|243997784|321263749
bp254_r2.mpeg|gov.archives.111-tv-254|gov.archives.111-tv-254.mpeg|573394794|794619452
yij354_r1.mpeg|gov.archives.111-tv-354|gov.archives.111-tv-354.mpeg|1000375548|1045107788
RANGES

# ---- 3. cut ----
# master ss dur name filter ; for *.mpeg ranges ss is the absolute PTS (film time + 1 s), seeked with -seek_timestamp
while read -r master ss dur name vf; do
  [ -z "${master:-}" ] && continue
  [ -s "$R/$name" ] && continue
  f="${!vf}"
  seek=()
  case "$master" in *.mpeg) seek=(-seek_timestamp 1) ;; esac
  echo "cut $name"
  "$FF" -nostdin -y -loglevel error "${seek[@]}" -ss "$ss" -i "$W/$master" -t "$dur" -an -vf "$f" \
    -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -movflags +faststart "$R/$name"
done <<'JOBS'
428-npc-522.mp4 251 33 clip_newyear_meiji1957_torii_crowd.mp4 VNTSC
428-npc-522.mp4 287 18 clip_newyear_tokyo1957_palace_plaza_crowd.mp4 VNTSC
428-npc-522.mp4 306 20 clip_newyear_shrine1957_night_crowd.mp4 VNTSC
428-npc-522.mp4 340 11 clip_newyear_shrine1957_lantern_hall_crowd.mp4 VNTSC
428-npc-522.mp4 352 19 clip_newyear_shrine1957_crowd_to_gate.mp4 VNTSC
428-npc-522.mp4 396 13 clip_newyear_shrine1957_lanterns_crowd.mp4 VNTSC
428-npc-522.mp4 518 36 clip_fuji_japan1957_over_sea.mp4 VNTSC
428-npc-521.mp4 100 22 clip_daibutsu_kamakura1957_bronze_tilt.mp4 VNTSC
428-npc-521.mp4 248 24 clip_newyear_shrine1957_charm_stall_crowd.mp4 VNTSC
428-npc-521.mp4 287 30 clip_newyear_shrine1957_balloon_stalls.mp4 VNTSC
428-npc-521.mp4 317 16 clip_newyear_shrine1957_pond_visitors.mp4 VNTSC
428-npc-521.mp4 425 30 clip_newyear_heian1957_torii_approach.mp4 VNTSC
OurEnemy1943.mp4 413 15 clip_radio_tokyo1930s_joak_tower_studio.mp4 V43
OurEnemy1943.mp4 726 9 clip_metal_japan1930s_scrap_collection.mp4 V43
OurEnemy1943.mp4 755 32 clip_temple_sensoji1930s_crowd_prayer.mp4 V43
OurEnemy1943.mp4 791 8 clip_temple_japan1930s_drum_struck.mp4 V43
OurEnemy1943.mp4 604 14 clip_family_japan1930s_home_meal.mp4 V43
fc-fc-238.mp4 220 20 clip_foundry_ford1921_pour_flasks.mp4 VNTSC
fc-fc-238.mp4 245 30 clip_foundry_ford1921_floor_moulds_pour.mp4 VNTSC
fc-fc-238.mp4 305 30 clip_foundry_ford1921_molten_glow.mp4 VNTSC
fc-fc-238.mp4 340 10 clip_foundry_ford1921_ladle_stream.mp4 VNTSC
fc-fc-239a-b.mp4 100 20 clip_foundry_ford1921_tall_mould_overflow.mp4 VNTSC
fc-fc-239a-b.mp4 173 12 clip_foundry_ford1921_overflow_fire.mp4 VNTSC
fc-fc-2176.mp4 125 30 clip_foundry_rouge1918_moulding_flasks.mp4 VNTSCI
fc-fc-2176.mp4 175 18 clip_foundry_rouge1918_mould_pour.mp4 VNTSCI
nps_carillon_marshall.mp4 15 10 clip_carillon_arlington_new_bell_close.mp4 V169
nps_carillon_marshall.mp4 35 35 clip_carillon_arlington_bell_hoist.mp4 V169
nps_carillon_renewed.mp4 40 17 clip_carillon_arlington_keyboard_bells.mp4 V169
nps_carillon_removal.mp4 135 45 clip_carillon_arlington2019_bell_lowered.mp4 V169
nps_snow_branch.mp4 0 18 clip_snow_yellowstone_falling_branch.mp4 V169
nps_snow_cabin.mp4 0 21 clip_snow_vallescaldera_forest_snowfall.mp4 V169
nps_glac_winter.mp4 185 20 clip_snow_glacier1930_buried_cabin.mp4 VGLAC
MN-2104B.mp4 944 24 clip_oscilloscope_navy1944_sine_wave.mp4 V43
MN-2104B.mp4 1376 30 clip_oscilloscope_navy1944_two_traces.mp4 V43
FB-39.mp4 405 21 clip_scrap_us1943_home_sorting.mp4 V43
bp254_r1.mpeg 328 17 clip_rebuild_japan_postwar_bulldozer_crowd.mp4 V43I
bp254_r1.mpeg 346 28 clip_rebuild_japan_postwar_rubble_clearing.mp4 V43I
bp254_r2.mpeg 734 18 clip_shipyard_japan1950s_cranes_hull.mp4 V43I
bp254_r2.mpeg 760 13 clip_shipyard_japan1950s_deck_work.mp4 V43I
bp254_r2.mpeg 896 26 clip_steel_japan1950s_molten_rolling.mp4 V43I
bp254_r2.mpeg 938 18 clip_factory_japan1950s_welding_sparks.mp4 V43I
yij354_r1.mpeg 1257 8 clip_family_japan1957_radio_low_table.mp4 V43I
JOBS
echo done
