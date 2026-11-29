# history_video_ai

歴史・古代文明・考古学・歴史ミステリーの解説動画（約 20 分）を Claude Code 中心で自動制作する仕組み。
描画は [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) の公式レンダラー（MIT）、ナレーションは VOICEVOX。有料 API は使わない。

## 構成

| パス | 中身 |
|---|---|
| `config/style.json` | 作風の数値・条件の唯一の置き場所（パレット、グレード、動き、音量、条件） |
| `config/style_measurements.json` | お手本の実測値（`tools/measure_style.py`、`docs/style_measurements.md`） |
| `config/voicevox_dict.json` | 歴史用語の読み（VOICEVOX ユーザー辞書） |
| `my-styles/lamplit-archive/` | 自分のスタイル「灯下の資料室」（Lemo-Opuscar MY-STYLES、白紙から・技術の土台 Visual Investigation）の草案 |
| `tools/` | 台本分割、VOICEVOX、タイムライン、フォント、作風チェック |
| `films/<name>/` | 1 本ごとのプロジェクト（`script.txt` と `scenes.json` を書き、`sh build.sh`） |

## 1 本の作り方

1. `films/<name>/script.txt` に台本（1 行 1 文、30〜70 字）
2. `scenes.json` に各文の画面の型と素材（Claude Code が割り当てる）
3. `sh films/<name>/build.sh` — 読み上げ → 読み取りチェック → タイムライン → 作風チェック → 書き出し → −14 LUFS

前提：`~/lemo-opuscar`（`setup.sh deps voice`）、`.tools/ffmpeg`（ffmpeg 7 静的ビルド）、VOICEVOX Engine
（`docker run -d --rm --name voicevox -p 127.0.0.1:50021:50021 voicevox/voicevox_engine:cpu-latest`）。
動画ファイルと中間生成物は Git に入れない（`.gitignore`）。

## 納品

- 動画は 1080p 版（`<name>_1080p.mp4`、400 MiB 以下）だけをチャットで送る。720p の確認用は頼まれたときだけ作る。
- 字幕（`.srt`）・サムネイル候補（`poster.jpg`）・チャプター（`CHAPTERS.txt`、1 行目は「◼︎目次」）は Google ドライブのマイドライブ「history_video_ai」に置く。
- 目次は 10 項目前後にまとめる（章と大きな話題の切れ目だけ。細かく分けすぎない）。

## 次の動画からの修正（2026-11-28 の依頼）

出雲大社の回への指摘。次の動画から反映する。

1. **画面を明るくする**：出雲大社の回は平均輝度 33（`config/style.json` の条件は 30〜45）で、全体が暗かった。
   - 条件の平均輝度を上げる。
   - カードや図の背景写真を薄く敷く割合（今は 0.24 前後）を上げる。
   - 周辺減光を弱める。
   - 2026-11-28 に出雲大社の回の静止画で 3 段階を見比べ、中間の案に決めて `config/style.json` に記録した（写真の明るさ 0.62→0.8、周辺減光 0.85→0.65、全体の露出 1.3→1.35、カードの背景写真 0.24→0.38。平均輝度の条件は 45〜75）。落とし穴の回では図・カードの場面が暗かった（平均輝度 34）ため、背景色を #0D0C0B→#2B2926、ランプの明かりを 0.12→0.2 に上げた（平均 58）。
2. **内容に合う描写にする**：文字だけのカードが多かった（247 場面中 94）。
   - 地名には地図・空中写真、物には写真、数字には図を当てる。
   - 話題と関係のない写真（本殿の写真の使い回しなど）を背景にしない。
3. **写真や動画を増やす**：
   - 写真は PD / CC0 を、ウィキメディア・コモンズに加えて次からも探す。
     - 国立国会図書館
     - ColBase
     - 各地の自治体のオープンデータ
     - メトロポリタン美術館・シカゴ美術館のオープンアクセス（CC0。浮世絵や縄文土器など。API で取得：`films/kaiwa/tools/met_fetch.py`・`aic_fetch.py`）
   - 2026-11-28〜29 はこの環境からコモンズと Openverse のダウンロードが制限されていた（HTTP 429）。そのときは上の美術館と国土地理院の空中写真で組む。
   - 動画は PD / CC0 の実写素材（コモンズなど）を短く使う。
   - ダウンロードの制限で止まらないよう、素材集めは台本を受け取った直後に始める。
