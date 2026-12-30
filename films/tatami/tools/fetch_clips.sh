#!/bin/bash
# 正倉院の畳：新規映像クリップの取得と切り出し（archive.org のパブリックドメイン／CC0 原本から）
# 原本は curl で work/ に落とし（この環境の ffmpeg は https を直接読めないため）、ffmpeg -ss で切り出す。
# 使い方: bash tools/fetch_clips.sh [key ...]   （引数なしで全部）。CLEAN=1 で終了後に原本を消す。
export PATH=/home/user/history_video_ai/.tools/ffmpeg:$PATH
R=/home/user/tatami_work/raw; W=/home/user/tatami_work/work; mkdir -p $R $W
A=https://archive.org/download
# 映像フィルタ
V169='scale=1280:720,setsar=1'
V43='scale=640:480,setsar=1'
NIIGATA='hue=s=0.45,eq=contrast=1.05:gamma=0.95,scale=1280:720,setsar=1'      # 退色した青緑を抑える
IMPR='crop=1440:1080:240:0,eq=brightness=0.05:gamma=1.3,scale=640:480,setsar=1' # 左右の黒帯を切り、暗部を持ち上げる
FLOODPA='crop=568:426:62:27,scale=640:480,setsar=1'                            # 左端のフィルム縁（柱のような黒い帯）を切る
TYPHOON='crop=1024:576:128:0,scale=1280:720,setsar=1'                          # 下端の焼き込みタイムコードを切る
# key | 原本URL | 開始秒 | 長さ秒 | フィルタ名
# （.mpeg の開始秒は MPEG 原本の時刻。archive.org の 512kb 版より約 10 秒進んでいる）
JOBS=$(cat <<'J'
judo_kyoto1946_throws_tatami_court|USAF-1064/342-USAF-11064%20Arts%20Crafts%20Kyoto%2005-19-1946%20-%2005-30-1946.mov|629.5|32|V169
judo_kyoto1946_grips_closeup|USAF-1064/342-USAF-11064%20Arts%20Crafts%20Kyoto%2005-19-1946%20-%2005-30-1946.mov|662|19|V169
quake_niigata1964_flooded_street_wading|USAF-37333/USAF-37333.mov|156|16|NIIGATA
quake_niigata1964_water_ration_line|USAF-37333/USAF-37333.mov|198|38|NIIGATA
quake_niigata1964_trucks_flooded_road|USAF-37333/USAF-37333.mov|258|30|NIIGATA
quake_niigata1964_wading_shop_street|USAF-37333/USAF-37333.mov|293|23|NIIGATA
quake_niigata1964_debris_belongings|USAF-37333/USAF-37333.mov|322|40|NIIGATA
quake_niigata1964_damaged_street|USAF-37333/USAF-37333.mov|521|22|NIIGATA
quake_niigata1964_broken_pavement_repair|USAF-37333/USAF-37333.mov|545|22|NIIGATA
quake_niigata1964_collapsed_bridge|USAF-37333/USAF-37333.mov|571|30|NIIGATA
tatami_japan1955_hall_seated_meeting|306-5458/306-5458-r1.mp4|265|40|IMPR
tatami_japan1955_dancer_kneeling|306-5458/306-5458-r1.mp4|372|37|IMPR
tatami_japan1955_dancer_fan|306-5458/306-5458-r1.mp4|409|38|IMPR
tatami_japan1955_woman_low_table_shoji|306-5458/306-5458-r1.mp4|469|40|IMPR
genkan_japan1940_children_shoes|Children1941/Children1941.mp4|60|17|V43
meal_japan1940_grandmother_boy_low_table|Children1941/Children1941.mp4|79|17|V43
tatami_japan1940_mother_sewing_altar|Children1941/Children1941.mp4|271|25|V43
meal_japan1940_family_dinner_floor|Children1941/Children1941.mp4|510|26|V43
futon_japan1940_bedtime_family|Children1941/Children1941.mp4|587|31|V43
flood_newengland1938_rain_river|ShockTro1938/ShockTro1938.mp4|222|30|V43
flood_newengland1938_flooded_town_boat|ShockTro1938/ShockTro1938.mp4|252|40|V43
cleanup_newengland1938_storm_debris|ShockTro1938/ShockTro1938.mp4|480|28|V43
flood_pennsylvania1936_flooded_streets|FloodSpecialPennsylvania1936/69.1FloodSpecial-Pennsylvania.mp4|512|35|FLOODPA
flood_pennsylvania1936_raging_river|FloodSpecialPennsylvania1936/69.1FloodSpecial-Pennsylvania.mp4|558.5|21.5|FLOODPA
typhoon_pacific1944_storm_waves|NPC-7014/NPC-7014.mov|46|24|TYPHOON
family_japan1960_hearth_grandmother_child|gov.archives.arc.1719752/gov.archives.arc.1719752.mp4|943|42|V43
house_japan1960_genkan_shoes_tatami_guest|gov.archives.arc.1719752/gov.archives.arc.1719752.mp4|985|40|V43
tea_japan1960_bow_temae|gov.archives.arc.1719752/gov.archives.arc.1719752.mp4|1061.5|38|V43
tea_japan1960_whisk_serve|gov.archives.arc.1719752/gov.archives.arc.1719752.mp4|1100|36|V43
tea_japan1960_guests_drink_bow|gov.archives.arc.1719752/gov.archives.arc.1719752.mp4|1136|39|V43
field_japan1959_hillside_terrace_plots|gov.archives.arc.1692903/gov.archives.arc.1692903.mp4|489|26|V43
inn_japan1957_sukiyaki_tatami_dinner|gov.archives.111-tv-354/gov.archives.111-tv-354.mpeg|669|40|V43
inn_japan1957_shoes_off_entrance|gov.archives.111-tv-354/gov.archives.111-tv-354.mpeg|791|12|V43
room_japan1957_kimono_women_shoji|gov.archives.111-tv-354/gov.archives.111-tv-354.mpeg|1168|18.5|V43
weaving_japan1946_bamboo_strips_kneeling|USAF11022/342-USAF-11022%20Japanese%20Industrial%20Life%2002-19-1946%20-%2004-04-1946.mov|393.8|15.6|V169
J
)
echo "$JOBS" | while IFS='|' read key src ss dur vfn; do
  [ -z "$key" ] && continue
  if [ $# -gt 0 ] && [[ ! " $* " =~ " $key " ]]; then continue; fi
  out="$R/clip_$key.mp4"; m="$W/$(basename "$src" | python3 -c 'import sys,urllib.parse;print(urllib.parse.unquote(sys.stdin.read().strip()))')"
  if [[ "$src" == *.mpeg ]]; then
    # MPEG-2 PS の大きな原本は、必要な時間の前後 30 秒ぶんだけバイト範囲で取る（PS は途中から読める）
    size=$(curl -sIL "$A/$src" | tr -d '\r' | awk 'tolower($1)=="content-length:"{v=$2} END{print v}')
    total=$(python3 -c "import json,urllib.request,sys;d=json.load(urllib.request.urlopen('https://archive.org/metadata/'+sys.argv[1]));print([f['length'] for f in d['files'] if f['name']==sys.argv[2]][0])" "${src%%/*}" "$(basename "$src")")
    read b0 b1 < <(python3 -c "s=$size;T=$total;a=max(0,$ss-30);b=$ss+$dur+30;print(int(s*a/T),int(s*b/T))")
    m="$W/$key.part.mpeg"; curl -sSL --retry 5 -r $b0-$b1 -o "$m" "$A/$src"
    st=$(ffprobe -v error -show_entries format=start_time -of csv=p=0 "$m")
    rel=$(python3 -c "print(max(0,$ss-$st))")
    ffmpeg -nostdin -y -loglevel error -ss "$rel" -i "$m" -t "$dur" -an -vf "${!vfn}" \
      -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart "$out"
    rm -f "$m"
  else
    if [ ! -s "$m" ]; then
      for i in 1 2 3 4 5; do curl -sSL -C - --retry 5 -o "$m.part" "$A/$src" && mv "$m.part" "$m" && break; sleep 5; done
    fi
    ffmpeg -nostdin -y -loglevel error -ss "$ss" -i "$m" -t "$dur" -an -vf "${!vfn}" \
      -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart "$out"
  fi
  echo "clip_$key $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")"
done
[ "$CLEAN" = 1 ] && rm -f "$W"/*.mov "$W"/*.mp4 "$W"/*.mpeg "$W"/*.part
echo ALLDONE
