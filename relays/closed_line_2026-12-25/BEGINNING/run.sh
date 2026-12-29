#!/bin/sh
# All programs of this folder, about a minute on four cores. The pieces are made by chance for so many seconds, so another run has others.
cd "$(dirname "$0")" || exit 1; S=$(mktemp -d); export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1; gcc -O2 -o "$S/pieces" pieces.c && gcc -O2 -o "$S/gems" gems.c -lm || exit 1
python3 -B plain_beginning.py > plain_beginning_out.txt & "$S/pieces" 3 5 1 2>/dev/null | head -9000 > "$S/no_points_3" & "$S/gems" 14 10 3 2>/dev/null | head -9000 > "$S/four_or_more_14" & "$S/gems" 20 10 3 2>/dev/null | head -9000 > "$S/four_or_more_20" & wait
"$S/gems" 10 6 5 -2 2>/dev/null | head -9000 > "$S/two_10" & "$S/gems" 20 6 5 -2 2>/dev/null | head -9000 > "$S/two_20" & "$S/gems" 22 12 11 -6 2>/dev/null | head -2500 > "$S/six_22" & wait
for f in no_points_3 four_or_more_14 four_or_more_20; do python3 -B pieces.py "$S/$f" 3000 > "$S/o_$f" & done; wait; for f in two_10 two_20; do python3 -B pieces.py "$S/$f" 3000 > "$S/o_$f" & done; python3 -B pieces.py "$S/six_22" 700 > "$S/o_six_22" & wait
{ for f in no_points_3 two_10 two_20 four_or_more_14 four_or_more_20 six_22; do cat "$S/o_$f"; done; echo "one point forgotten (has to break):"; python3 -B pieces.py "$S/four_or_more_14" 800 planted | tail -1; } > pieces_out.txt
{ python3 -B one_piece.py "$S/two_10" 1500 2>/dev/null; python3 -B one_piece.py "$S/two_20" 1500 2>/dev/null; } > one_piece_out.txt; python3 -B axis.py > axis_out.txt; rm -r "$S"
