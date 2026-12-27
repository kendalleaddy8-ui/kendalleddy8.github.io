#!/bin/bash
# build.sh <outdir> <first worker> [worlds] [sims]: two workers per simulator
. /tmp/claude-0/s/635137505604/scratchpad/sun/env.sh; cd /home/user/kendalleddy8.github.io/dfs/engine; R=/tmp/claude-0/s/635137505604/scratchpad/sun; w=$2
for m in old old game game; do timeout 1500 python3 robust.py build ../2026-wk16 $R/$1 $w --worlds ${3:-9} --sims ${4:-9000} --scripts 1 --model $m --sigma .13 > $R/b_$1_$w.log 2>&1 & w=$((w+1)); done; wait; tail -qn1 $R/b_$1_*.log
