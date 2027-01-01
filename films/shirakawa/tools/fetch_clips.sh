#!/bin/bash
# 白川郷：新規映像クリップの取得と切り出し（archive.org のパブリックドメイン／CC0 原本から）
# 原本は curl で work/dl に落とし（この環境の ffmpeg は https を直接読めないため）、ffmpeg -ss で切り出す。
# crop は黒枠・フィルム縁・ロゴ（Harvest 1908 左上の Cineteca Bologna）を除く値。
# 使い方: bash tools/fetch_clips.sh [key ...]   （引数なしで全部）。CLEAN=1 で終了後に原本を消す。
export PATH=/home/user/history_video_ai/.tools/ffmpeg:$PATH
R=/home/user/shirakawa_work/raw; W=/home/user/shirakawa_work/work/dl; mkdir -p $R $W
A=https://archive.org/download
# key | 原本パス | 開始秒 | 長さ秒 | 映像フィルタ
JOBS=$(cat <<'J'
silk_japan1934_mulberry_picking|h-hf-215/h-hf-215.mp4|418.0|27.0|crop=602:452:71:14,scale=640:480
silk_japan1934_leaves_basket_trays|h-hf-215/h-hf-215.mp4|445.5|31.5|crop=602:452:70:14,scale=640:480
silk_japan1934_silkworms_feeding_trays|h-hf-215/h-hf-215.mp4|488.3|21.1|crop=602:452:69:14,scale=640:480
silk_japan1934_worms_spinning_straw|h-hf-215/h-hf-215.mp4|523.2|18.0|crop=602:452:69:14,scale=640:480
rice_japan1934_ox_harrow_paddy|h-hf-215/h-hf-215.mp4|584.0|35.2|crop=602:452:72:14,scale=640:480
rice_japan1934_seedlings_bundling|h-hf-215/h-hf-215.mp4|936.9|31.0|crop=602:452:64:14,scale=640:480
rice_japan1934_sowing_thatched_barn|h-hf-215/h-hf-215.mp4|225.5|12.7|crop=602:452:73:14,scale=640:480
thatch_japan1934_farmhouse_family|h-hf-215/h-hf-215.mp4|1199.2|13.0|crop=602:452:63:14,scale=640:480
silk_china1937_silkworm_closeup|h-hf-208/h-hf-208.mp4|160.0|13.5|crop=548:412:93:13,scale=640:480
silk_china1937_spinning_cocoons|h-hf-208/h-hf-208.mp4|198.0|21.1|crop=584:438:79:13,scale=640:480
silk_china1937_cocoons_rack|h-hf-208/h-hf-208.mp4|227.5|12.0|crop=584:438:79:13,scale=640:480
silk_china1937_cocoon_steaming_reeling|h-hf-208/h-hf-208.mp4|514.0|30.6|crop=584:438:78:13,scale=640:480
silk_china1937_reeling_room|h-hf-208/h-hf-208.mp4|568.3|21.5|crop=596:446:73:16,scale=640:480
harvest_england1908_binder_sheaves|1908-kinemacolor-the-harvest/1908%20Harvest%20Kinemacolor.mp4|87.2|19.3|crop=496:372:140:16,scale=640:480
harvest_england1908_pitching_sheaves_cart|1908-kinemacolor-the-harvest/1908%20Harvest%20Kinemacolor.mp4|143.5|28.5|crop=496:372:140:16,scale=640:480
harvest_england1908_carts_thatched_barn|1908-kinemacolor-the-harvest/1908%20Harvest%20Kinemacolor.mp4|191.0|28.0|crop=496:372:140:16,scale=640:480
harvest_england1908_rick_threshing|1908-kinemacolor-the-harvest/1908%20Harvest%20Kinemacolor.mp4|262.0|32.0|crop=496:372:140:16,scale=640:480
thatch_pacific1945_palm_thatch_huts|NPC-11401/NPC-11401.mp4|58.2|17.3|crop=614:346:13:7,scale=1280:720
log_alaska_carrying_logs|nps-video-klgo-building-a-log-cabin/klgo-TCBuildsaCabin_1280x720.mp4|15.0|18.7|crop=1280:720:0:0,scale=1280:720
log_alaska_raising_wall|nps-video-klgo-building-a-log-cabin/klgo-TCBuildsaCabin_1280x720.mp4|33.9|17.2|crop=1280:720:0:0,scale=1280:720
log_alaska_roof_frame|nps-video-klgo-building-a-log-cabin/klgo-TCBuildsaCabin_1280x720.mp4|64.3|19.9|crop=1280:720:0:0,scale=1280:720
hearth_colonial_kitchen_fire|nps-video-gewa-the-colonial-kitchen/gewa-TheColonialKitchen_854x480.mp4|19.0|27.5|crop=640:360:106:60,scale=1280:720
snow_glacier1930_chalet_buried_roof|nps-video-glac-winter-scenes-in-glacier-1920s-1930s/44b89436-3ffc-4259-a89a-46d8c1f6a3131080p.mp4|108.9|9.8|crop=1412:1060:254:10,scale=640:480
snow_glacier1930_clearing_roofs_roads|nps-video-glac-winter-scenes-in-glacier-1920s-1930s/44b89436-3ffc-4259-a89a-46d8c1f6a3131080p.mp4|150.4|26.3|crop=1412:1060:254:10,scale=640:480
snow_rainier_plow_night|nps-video-mora-the-road-to-paradise-winter-access/mora-WinterAccessFINAL_1280x720.mp4|39.5|10.9|crop=1280:720:0:0,scale=1280:720
snow_rainier_storm_forest|nps-video-mora-the-road-to-paradise-winter-access/mora-WinterAccessFINAL_1280x720.mp4|118.45|8.15|crop=1280:720:0:0,scale=1280:720
snow_rainier_branch_drips|nps-video-mora-the-road-to-paradise-winter-access/mora-WinterAccessFINAL_1280x720.mp4|126.8|11.7|crop=1280:720:0:0,scale=1280:720
snow_rainier_avalanche_slopes|nps-video-mora-the-road-to-paradise-winter-access/mora-WinterAccessFINAL_1280x720.mp4|179.0|14.6|crop=1280:720:0:0,scale=1280:720
snow_grandcanyon_storm_moves_in|nps-video-grca-winter-storm-rolls-in/456bc1b9-c5b7-4913-8b0b-4df89ecd4d431080p.mp4|26.0|40.0|crop=1920:1080:0:0,scale=1280:720
snow_grandcanyon_snowy_trees|nps-video-grca-winter-forest-scene/1dc3f4e4-c65f-4431-a52c-a7ddadc7dc101080p.mp4|0.2|25.6|crop=1920:1080:0:0,scale=1280:720
grass_ohio_tall_grass_wind|nps-video-hocu-tall-flowing-grass-at-mound-city-group/f96b97cf-4367-4160-bb7f-a34c9eeb5f3c1080p.mp4|5.4|22.0|crop=1920:1080:0:0,scale=1280:720
snow_rockcreek_snowy_stream|nps-video-rocr-rock-creek-park-snow-video/88190122-680c-4825-887f-185acc22ce9b1080p.mp4|3.6|9.0|crop=1344:756:290:154,scale=1280:720
snow_yellowstone_wind_drift|nps-video-yell-snow-blowing/yell-Winter00284MTS_1280x720.mp4|0.0|19.9|crop=1280:720:0:0,scale=1280:720
snow_yellowstone_trees_snowfall|nps-video-yell-snow-falling/yell-Snow00472MTS_1280x720.mp4|0.0|16.9|crop=1280:720:0:0,scale=1280:720
forest_natchez_trail_woods|nps-video-natr-rain-on-the-old-trace/natr-AV-0048NATRVirtual3HDWEBMASTER_1280x720.mp4|8.3|13.2|crop=1200:676:40:22,scale=1280:720
snow_alaska1950_wading_deep_snow|gov.dod.dimoc.29648/gov.dod.dimoc.29648.mp4|240.5|15.7|crop=600:450:23:9,scale=640:480
snow_alaska1950_drifts_forest_march|gov.dod.dimoc.29648/gov.dod.dimoc.29648.mp4|362.2|30.7|crop=602:452:23:9,scale=640:480
J
)
echo "$JOBS" | while IFS='|' read key src ss dur vf; do
  [ -z "$key" ] && continue
  if [ $# -gt 0 ] && [[ ! " $* " =~ " $key " ]]; then continue; fi
  out="$R/clip_$key.mp4"; m="$W/$(basename "$src" | python3 -c 'import sys,urllib.parse;print(urllib.parse.unquote(sys.stdin.read().strip()))')"
  if [ ! -s "$m" ]; then
    for i in 1 2 3 4 5; do curl -sSL -C - --retry 5 -o "$m.part" "$A/$src" && mv "$m.part" "$m" && break; sleep 5; done
    sleep 2   # archive.org に優しく
  fi
  ffmpeg -nostdin -y -loglevel error -ss "$ss" -t "$dur" -i "$m" -an -vf "$vf,setsar=1,format=yuv420p" \
    -c:v libx264 -crf 20 -preset medium -movflags +faststart "$out"
  echo "clip_$key $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")"
done
[ "$CLEAN" = 1 ] && rm -f "$W"/*.mp4 "$W"/*.part
echo ALLDONE
