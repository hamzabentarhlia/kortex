#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
base="${BASE:-http://localhost:8765}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
only="${1:-all}"
want() { [ "$only" = all ] || [ "$only" = "$1" ]; }
if want ambient; then
  for th in dark light; do
    name=ambient-stone$([ $th = light ] && echo -light || true)
    node scripts/media/record.mjs "$base/scripts/media/ambient.html?theme=$th" "$tmp/f" 1920 1080 8 24 "$th" >/dev/null
    scripts/encode-media.sh "$tmp/f" "$name" 24 "1080 720"
  done
fi
if want dashboard; then
  for lang in en fr; do
    for th in dark light; do
      name=dashboard-$lang$([ $th = light ] && echo -light || true)
      DSF=1.5 node scripts/media/record.mjs "$base/scripts/media/dashboard.html?lang=$lang&theme=$th" "$tmp/f" 1280 720 12 30 >/dev/null
      scripts/encode-media.sh "$tmp/f" "$name" 30 "1080 720" 6.4
    done
  done
fi
if want asset; then
  for k in article faq comparison post; do
    for th in dark light; do
      name=asset-$k$([ $th = light ] && echo -light || true)
      DSF=1.5 node scripts/media/record.mjs "$base/scripts/media/asset.html?k=$k&theme=$th" "$tmp/f" 720 480 6 30 >/dev/null
      scripts/encode-media.sh "$tmp/f" "$name" 30 "720 480" 4.2
    done
  done
fi
for lang in en fr; do
  for th in dark light; do
    sfx=$([ $th = light ] && echo -light || true)
    if want pipeline; then
      DSF=1.5 node scripts/media/record.mjs "$base/scripts/media/pipeline.html?lang=$lang&theme=$th" "$tmp/f" 1280 720 8 30 >/dev/null
      GOP=6 scripts/encode-media.sh "$tmp/f" "pipeline-$lang$sfx" 30 "1080 720" 7.6
    fi
    if want deal; then
      DSF=1.5 node scripts/media/record.mjs "$base/scripts/media/deal.html?lang=$lang&theme=$th" "$tmp/f" 1280 720 8 30 >/dev/null
      scripts/encode-media.sh "$tmp/f" "deal-$lang$sfx" 30 "1080 720" 4.5
    fi
    for sc in echo glossary report; do
      if want "$sc"; then
        node scripts/media/capture.mjs "$sc" "$base" "$tmp/f" "$lang" "$th" 30 >/dev/null
        poster=$(case $sc in echo) echo 6;; glossary) echo 2.6;; report) echo 0.4;; esac)
        scripts/encode-media.sh "$tmp/f" "$sc-$lang$sfx" 30 "1080 720" "$poster"
      fi
    done
  done
done
