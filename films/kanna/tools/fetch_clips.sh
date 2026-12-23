#!/bin/bash
# Reproduces the kanna film clip set: downloads public-domain masters from archive.org and cuts silent H.264 clips.
export PATH=/home/user/history_video_ai/.tools/ffmpeg:$PATH
W=/home/user/kanna_work/work; R=/home/user/kanna_work/raw
mkdir -p $W $R; cd $W
declare -A M=(
 [Woodwork1940]=Woodwork1940.mp4
 [kentucky_pioneers]=kentucky_pioneers.mp4
 [RedwoodS1940]=RedwoodS1940.mp4
 [TheCity_201505]="The City.mp4"
 [atom_and_biological_science]=atom_and_biological_science.mp4
 [OurEnemy1943]=OurEnemy1943.mp4
 [gov.archives.arc.1692903]=gov.archives.arc.1692903.mp4
 [USAF-11070]="342-USAF-11070 Japanese Religious Customs 05-26-1946 - 05-30-1946.mov"
 [USAF-11059]=USAF-11059.mov
 [USAF-1064]="342-USAF-11064 Arts Crafts Kyoto 05-19-1946 - 05-30-1946.mov"
 [USAF-11050]=USAF-11050.mov
)
V43='scale=640:480,setsar=1'
V169='scale=1280:720,setsar=1'
cat > jobs.txt <<JOBS
pre Woodwork1940 230 24 clip_plane_us1940_bench_hand_plane.mp4 $V43
pre Woodwork1940 260 30 clip_mill_us1940_woodworking_mill_machines.mp4 $V43
pre Woodwork1940 603 31 clip_saw_us1940_handsaw_bench.mp4 $V43
pre Woodwork1940 130 38 clip_frame_us1940_house_framing.mp4 $V43
pre kentucky_pioneers 285 38 clip_drawknife_us1941_shaving_horse_froe.mp4 $V43
pre kentucky_pioneers 505 34 clip_log_us1941_log_wall_notching.mp4 $V43
pre TheCity_201505 382 18 clip_smith_us1939_forge_anvil_sparks.mp4 $V43
pre RedwoodS1940 136 45 clip_logging_us1940_redwood_felling_saw.mp4 $V43
pre RedwoodS1940 474 50 clip_lumber_us1940_sawmill_boards_stacks.mp4 $V43
pre atom_and_biological_science 126 48 clip_lab_us1952_microscope.mp4 $V43
pre OurEnemy1943 531 25 clip_carp_japan1943_logs_timber_work.mp4 $V43
pre OurEnemy1943 556 41 clip_carp_japan1943_workshop_boards_floor.mp4 $V43
pre gov.archives.arc.1692903 148 50 clip_temple_nikko1959_toshogu_carvings.mp4 $V43
pre gov.archives.arc.1692903 971.5 33 clip_temple_nara1959_todaiji.mp4 $V43
pre USAF-11070 412 34 clip_temple_kyoto1946_toji_pagoda.mp4 $V169
pre USAF-11059 2 44 clip_street_kyoto1946_townspeople.mp4 $V169
pre USAF-11059 590 40 clip_house_kyoto1946_family_meal_tatami.mp4 $V169
pre USAF-11059 857 48 clip_house_kyoto1946_futon_tatami_room.mp4 $V169
pre USAF-1064 20 40 clip_craft_kyoto1946_painter_floor.mp4 $V169
pre USAF-1064 480 23 clip_craft_kyoto1946_basket_weaver_floor.mp4 $V169
pre USAF-1064 836 52 clip_craft_kyoto1946_woodblock_printer_kneeling.mp4 $V169
pre USAF-1064 922 36 clip_craft_kyoto1946_bamboo_splitting_floor.mp4 $V169
pre USAF-11050 152 36 clip_forest_japan1946_hillside_pines_logcart.mp4 $V169
pre USAF-11050 245 19 clip_forest_japan1946_hillside_sawing_tree.mp4 $V169
JOBS
for id in "${!M[@]}"; do out="$id.master"
  if [ ! -s "$out" ]; then
    fn=$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "${M[$id]}")
    for i in 1 2 3 4 5 6 7 8; do curl -sSL -C - --retry 5 -o "$out.part" "https://archive.org/download/$id/$fn" && mv "$out.part" "$out" && break; sleep 5; done
  fi
  echo "got $id $(stat -c %s "$out")"; done
while read mode id ss dur name vf; do
  if [ "$mode" = post ]; then ffmpeg -nostdin -y -loglevel error -i "$id.master" -ss $ss -t $dur -an -vf "$vf" -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p "$R/$name" && echo "clip $name"
  else ffmpeg -nostdin -y -loglevel error -ss $ss -i "$id.master" -t $dur -an -vf "$vf" -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p "$R/$name" && echo "clip $name"; fi
done < jobs.txt
echo ALLDONE
