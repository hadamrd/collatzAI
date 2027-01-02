#!/usr/bin/env bash
# Prop D certificates and wrong variants (exact branch and bound). Output -> bnb_exact.log
# usage: cd experiments/e554_ray_radius && ../run_capped.sh --mem=3 --rss=3 --cores=1 --timeout=3000 bash <this>
B="$(cd "$(dirname "$0")" && pwd)"
for args in "2 3 0.905 40 43 0.862 0.905" "3 4 0.9305 30 10 0.9255 0.9305" "1 4 0.9302 60 21 0.926 0.9302" \
            "1 6 0.917 40 14 0.9135 0.917" "5 6 0.9025 40 5 0.902 0.9025" \
            "2 3 0.9087 40 1 0.9086 0.9087" "1 4 0.9307 60 1 0.9306 0.9307"; do
  echo "== bnb_exact.py $args"
  python3 $B/bnb_exact.py $args
done
