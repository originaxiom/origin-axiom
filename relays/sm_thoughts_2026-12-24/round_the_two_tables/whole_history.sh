#!/bin/bash
# everything for one history, one after the other: whole_history.sh RUN "00 11 01" ; at most three programs at a time
cd "$(dirname "$0")"; export PYTHONPATH=..; run=$1; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; mkdir -p T_$run F_$run; echo "$run start $(date -u +%H:%M:%S)"
for s in $2; do for np in "1 0" "2 0" "0 1" "0 -1"; do echo "$np ${s:0:1} ${s:1:1}"; done; done | sort | xargs -P 3 -L 1 sh -c 'python3 tones2.py '$run' $0 $1 $2 $3 7.5 T_'$run'/t_$0_$1_$2$3.npz > T_'$run'/t_$0_$1_$2$3.txt 2>&1'
echo "$run tones $(date -u +%H:%M:%S)"; python3 stand.py $run "$2"
for s in $2; do for np in 1_0 2_0 0_1 0_-1; do echo "${np}_$s"; done; done | xargs -P 3 -I{} python3 clean.py $run T_$run/t_{}.npz T_$run/clean_{}.npz
python3 win.py $run 4.8 "$2"; ./keep.sh $run 3 6 "$2"; echo "$run waves $(date -u +%H:%M:%S)"; export OMP_NUM_THREADS=2
for s in $2; do [ $s = 00 ] || ./final_run.sh $run $s 3 6 7.4; done; echo "$run done $(date -u +%H:%M:%S)"
