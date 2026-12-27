#!/bin/bash
# F F F F F L: a way as short as 0.431 carries the sign, so the tones are wanted up to 10.8. The lists from 7.0 on (tones4.py: search and exact placing in one), joined to the lower ones, counted against the closed ways; then the waves at the places and both tables by time.
# Run in this folder, after whole_history.sh has made the lower lists T_FFFFFL/low/clean_*.npz (tones2.py, clean.py). About two hours on four cores.
export OMP_NUM_THREADS=1; mkdir -p up_FFFFFL
for s in "0 0" "1 1"; do for np in "2 0" "1 0" "0 1" "0 -1"; do echo "$np $s"; done; done | sort -r | xargs -P 3 -L 1 sh -c 'python3 tones4.py FFFFFL $0 $1 $2 $3 7.0 10.95 up_FFFFFL/t_$0_$1_$2$3.npz'
for nm in 0_1_00 0_-1_00 0_1_11 0_-1_11 1_0_00 1_0_11 2_0_00 2_0_11; do python3 join2.py FFFFFL $nm up_FFFFFL 7.2; done
OMP_NUM_THREADS=3 python3 win.py FFFFFL 5.0 "00 11" 6 11
for c in 00 11; do for p in 1 2 p m; do echo "$c $p"; done; done | sort -k2 | xargs -P 3 -L 1 sh -c 'python3 waves_up.py FFFFFL $0 3 8 $1 10.8'
export OMP_NUM_THREADS=2; TT=0.028,0.034,0.042,0.05,0.06,0.075,0.09,0.105,0.125,0.15,0.18,0.22,0.27,0.33,0.41,0.52,0.68,0.9,1.3,2,3.5,7
for k in d e; do python3 drive_t.py FFFFFL 11 3 8 10.8 $TT $k & done; wait
python3 final.py T_FFFFFL/time_11_38_10.8_d.pkl T_FFFFFL/time_11_38_10.8_e.pkl .8626 .4313 .06
