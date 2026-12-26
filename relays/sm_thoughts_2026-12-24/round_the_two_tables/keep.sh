#!/bin/bash
# all waves of one history at the places, eight small jobs, four at a time
run=$1; nq=$2; nr=$3; export OMP_NUM_THREADS=1; mkdir -p F_$run
for c in $4; do for p in p m 1 2; do echo "$c $p"; done; done | xargs -P 3 -L 1 bash -c 'python3 waves_at.py '$run' $0 '$nq' '$nr' $1'
