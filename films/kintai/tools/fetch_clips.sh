#!/bin/bash
# 錦帯橋：新規映像クリップの取得と切り出し（archive.org のパブリックドメイン／CC0 原本から）
# .tools の ffmpeg 7（静的ビルド）はこの環境では https を読めない（segfault）ため、
# 原本 URL の読み込みと切り出しは https 対応のシステム ffmpeg（/usr/bin/ffmpeg 6.1）で行い、
# -ss を URL に直接かけて必要な範囲だけ取る（原本全体は落とさない）。
# 使い方: bash tools/fetch_clips.sh [key ...]   （引数なしで全部）
FF=/usr/bin/ffmpeg; FP=/usr/bin/ffprobe
R=/home/user/kintai_work/raw; W=/home/user/kintai_work/work; mkdir -p $R $W
A=https://archive.org/download
# 映像フィルタ
V169='scale=1280:720,setsar=1'
V43='scale=640:480,setsar=1'
OLD43='crop=608:456:16:12,scale=640:480,setsar=1'        # 640x480 の古いフィルム：四隅の丸い縁を少し切る
FORD='crop=680:456:20:12,scale=640:480,setsar=1'         # 720x480（非正方画素）のフォード映画：縁を切って 4:3 に
JT59='crop=624:468:8:6,scale=640:480,setsar=1'         # Japan Today（1959）の 640x480 mp4：縁を少し切る
BP57='crop=600:450:20:15,scale=640:480,setsar=1'         # Big Picture 1957 の MPEG 原本：縁を切る
# key | 原本（archive.org/download/ 以下） | 開始秒 | 長さ秒 | フィルタ名
JOBS=$(cat <<'J'
station_iwakuni1946_repatriates_platform|USAF-11069/USAF-11069.mov|5|25|V169
bridge_yura1946_log_trestle|USAF-11069/USAF-11069.mov|39.5|23.5|V169
bridge_yura1946_cart_truck_crossing|USAF-11069/USAF-11069.mov|63.5|11.5|V169
river_yura1946_wide_river_hills|USAF-11069/USAF-11069.mov|81.5|19|V169
bridge_yura1946_washed_out_remains|USAF-11069/USAF-11069.mov|101|16|V169
bridge_kyoto1946_willow_brook_footbridge|USAF-11059/USAF-11059.mov|1233.5|13.5|V169
bridge_kyoto1946_pedestrians_railing|USAF-11059/USAF-11059.mov|1278.8|8.5|V169
bridge_tokyo1957_palace_moat_stone_arch|gov.archives.111-tv-354/gov.archives.111-tv-354.mpeg|1273|23.5|BP57
flood_ohio1937_river_overflow_fields|0042_Man_Against_the_River_18_10_26_26-0014/0042_Man_Against_the_River_18_10_26_26-0014.mp4|27.5|29|OLD43
flood_ohio1937_aerial_submerged_town|0042_Man_Against_the_River_18_10_26_26-0014/0042_Man_Against_the_River_18_10_26_26-0014.mp4|57|20|OLD43
flood_ohio1937_houses_wreckage|0042_Man_Against_the_River_18_10_26_26-0014/0042_Man_Against_the_River_18_10_26_26-0014.mp4|78|38|OLD43
boat_ohio1937_rowboat_rescue|0042_Man_Against_the_River_18_10_26_26-0014/0042_Man_Against_the_River_18_10_26_26-0014.mp4|118|40|OLD43
flood_ohio1937_sandbag_levee|0042_Man_Against_the_River_18_10_26_26-0014/0042_Man_Against_the_River_18_10_26_26-0014.mp4|344|22|OLD43
flood_ohio1937_aftermath_debris_clearing|0042_Man_Against_the_River_18_10_26_26-0014/0042_Man_Against_the_River_18_10_26_26-0014.mp4|488|28|OLD43
flood_stfrancis1928_torrent_closeup|0968_Destruction_of_a_Dam_18_00_04_06/0968_Destruction_of_a_Dam_18_00_04_06.mp4|93|17|OLD43
flood_stfrancis1928_wave_down_valley|0968_Destruction_of_a_Dam_18_00_04_06/0968_Destruction_of_a_Dam_18_00_04_06.mp4|124|20.5|OLD43
flood_stfrancis1928_scoured_valley|0968_Destruction_of_a_Dam_18_00_04_06/0968_Destruction_of_a_Dam_18_00_04_06.mp4|245|35.5|OLD43
flood_stfrancis1928_rescuers_wading|0968_Destruction_of_a_Dam_18_00_04_06/0968_Destruction_of_a_Dam_18_00_04_06.mp4|292|28|OLD43
flood_stfrancis1928_wrecked_houses|0968_Destruction_of_a_Dam_18_00_04_06/0968_Destruction_of_a_Dam_18_00_04_06.mp4|340|36|OLD43
bridge_stfrancis1928_wrecked_bridge|0968_Destruction_of_a_Dam_18_00_04_06/0968_Destruction_of_a_Dam_18_00_04_06.mp4|418|15|OLD43
forest_us1946_pine_forest_vista|Forestry1946/Forestry1946.mp4|13.5|20|OLD43
forest_us1946_mountain_conifers|Forestry1946/Forestry1946.mp4|87|31|OLD43
logging_us1946_felling_big_tree|Forestry1946/Forestry1946.mp4|361|20|OLD43
logs_us1946_log_pond_rafts|Forestry1946/Forestry1946.mp4|397|16|OLD43
lumber_us1946_drying_yard_stacks|Forestry1946/Forestry1946.mp4|453|30|OLD43
festival_japan1920_street_crowd|fc-fc-2477/fc-fc-2477.mp4|102|28|FORD
tourists_nikko1959_school_group_families|gov.archives.arc.1692903/gov.archives.arc.1692903.mp4|266|25|JT59
students_kamakura1959_school_trip_street_crowd|gov.archives.arc.1692903/gov.archives.arc.1692903.mp4|563|9.5|JT59
garden_kyoto1959_wisteria_pond_visitors|gov.archives.arc.1692903/gov.archives.arc.1692903.mp4|581|40|JT59
students_kyoto1959_kinkakuji_school_crowd|gov.archives.arc.1692903/gov.archives.arc.1692903.mp4|850|18|JT59
cherry_tokyo1959_blossoms_temple_crowd|gov.archives.arc.1692903/gov.archives.arc.1692903.mp4|1579|24|JT59
students_kamakura1959_school_trip_daibutsu|gov.archives.arc.1692903/gov.archives.arc.1692903.mp4|2020|32|JT59
aqueduct_mexico1921_guadalupe_old_arches|fc-fc-2415/fc-fc-2415.mp4|323.6|12|FORD
canal_xochimilco1921_boats_footbridge|fc-fc-2415/fc-fc-2415.mp4|377|35|FORD
J
)
echo "$JOBS" | while IFS='|' read key src ss dur vfn; do
  [ -z "$key" ] && continue
  if [ $# -gt 0 ] && [[ ! " $* " =~ " $key " ]]; then continue; fi
  out="$R/clip_$key.mp4"
  url="$A/$src"; [[ "$src" == http* ]] && url="$src"
  for i in 1 2 3; do
    $FF -nostdin -y -loglevel error -ss "$ss" -i "$url" -t "$dur" -an -vf "${!vfn}" \
      -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart "$out" && break
    sleep 5
  done
  echo "clip_$key $($FP -v error -show_entries format=duration -of csv=p=0 "$out")"
  sleep 1
done
echo ALLDONE
