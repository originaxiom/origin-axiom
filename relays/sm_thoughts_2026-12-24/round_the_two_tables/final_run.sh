#!/bin/bash
# RUN CHI nq nr top: both tables, all times, in parallel
cd "$(dirname "$0")"; export PYTHONPATH=..; export OMP_NUM_THREADS=2; TT=0.06,0.075,0.09,0.105,0.125,0.15,0.18,0.22,0.27,0.33,0.41,0.52,0.68,0.9,1.3,2,3.5,7
for k in d e; do timeout 1500 python3 drive_t.py $1 $2 $3 $4 $5 $TT $k > T_$1/final_$2_$3$4_$5_$k.txt 2>&1 & done; wait; cat T_$1/final_$2_$3$4_$5_*.txt
