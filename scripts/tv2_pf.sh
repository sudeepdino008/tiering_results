#!/bin/bash
# Stage 17.1 short prefetch run: 6mo/M=64 at W, cold dir on /sbackup, chaintip LEN blocks, stats + report, then delete the run datadir.
# usage: tv2_pf.sh <tag> [VAR=value ...]   (VARs go into erigon's environment; BAL_BATCH_PREFETCH=false unless given, e.g. BAL_BATCH_PREFETCH=true WARMBAL_STATS=true)
# env LEN (blocks, default 2000), M (commitment hot merge steps, default 64), W (25400000 or W2 26130000), EXTRA (more erigon flags), KEEP=1 keeps the datadir, SRC=<datadir> mirrors a kept run datadir instead of a template (stage 17.2 replays),
#   PFCACHE=<W2 cold-file cache dir>, PFBIN=<dir with erigon+integration> (default stage17.1/bin, the latest head), PPROF=<port>: pprof server; from block W+300 one 300 s CPU profile, then a 10 s execution trace, into $LOGS/prof
{
set -uo pipefail
TAG=$1; shift
LEN=${LEN:-2000}; M=${M:-64}; W=${W:-25400000}; STOP=$((W + LEN))
SFX=; BASE=/erigon-data/tv2_1s_base; COLDCACHE=/sbackup/tv2_pfcache_6mo_h64
[ "$W" = 26130000 ] && { SFX=_w2; BASE=/erigon-data/tv2_1s_base_w2; COLDCACHE=${PFCACHE:-/sbackup/tv2_pfcache_6mo_w2}; }
S=/erigon-data/tv2_scripts; BIN=${PFBIN:-/erigon-data/tv2_logs/stage17.1/bin}
NAME=tv2_pf_6mo_m${M}${SFX}_$TAG; DD=/erigon-data/$NAME; COLD=/sbackup/$NAME
DAY=$(date -u +%F); RUN=pf_6mo_m${M}${SFX}_${TAG}_${LEN}b_w${W}_$DAY
RES=/home/moskud/tiering_results/main_merge_check/$DAY; OUT=$RES/$TAG; LOGS=/erigon-data/tv2_logs/stage17.1/$TAG
NOTES=/home/moskud/worktrees/tiering_v2/ralph_notes.md
log() { echo "$(date -u +%FT%TZ) $*"; }
mkdir -p $OUT $LOGS

if [ ! -e $DD ] && [ -n "${SRC:-}" ]; then
  log "mirror $SRC -> $NAME"
  bash /home/moskud/worktrees/tiering_v2/cmd/scripts/mirror-datadir.sh $SRC $DD > $LOGS/prepare.log 2>&1 || { log "mirror failed"; exit 1; }
  rm -rf $DD/logs; mkdir -p $DD/logs $COLD/domain
  for l in $(find $DD/snapshots/domain -maxdepth 1 -type l); do ln $(readlink $l) $COLD/domain/ && ln -sfn $COLD/domain/$(basename $l) $l || { log "relink failed $l"; exit 1; }; done
  sed -i "s#--tiering.cold-dir=[^ ]*#--tiering.cold-dir=$COLD/domain#" $DD/TV2_README.md
  log "mirror done: $(ls $COLD/domain | wc -l) cold files"
fi
if [ ! -e $DD ]; then
  log "prepare $NAME"
  W=$W BASE=$BASE TAG=$SFX COLDCACHE=$COLDCACHE COLDROOT=/sbackup ERIGON=/erigon-data/tv2_logs/stage16/bin/erigon INTEGRATION=/erigon-data/tv2_logs/stage16/bin/integration \
    bash $S/tv2_prepare.sh --lookback-blocks 6mo --hot-merge-steps $M --name $NAME > $LOGS/prepare.log 2>&1 || { log "prepare failed: $LOGS/prepare.log"; exit 1; }
  mkdir -p $COLDCACHE; for f in $COLD/domain/*commitment*; do [ -e $COLDCACHE/$(basename $f) ] || ln $f $COLDCACHE/; done
fi
files() { find $DD/snapshots -type f -printf "%P %i %s %T@\n" | LC_ALL=C sort; }
files > $LOGS/files_before.txt

log "run $RUN env: $*"
if [ -n "${PPROF:-}" ]; then
  EXTRA="${EXTRA:-} --pprof --pprof.port=$PPROF"
  mkdir -p $LOGS/prof
  ( until grep -aq "parallel executed .*blk=$((W + 300)) " $DD/logs/run.out 2>/dev/null; do sleep 2; done
    U=http://127.0.0.1:$PPROF/debug/pprof
    echo "cpu start $(date -u +%FT%TZ)"; curl -sf "$U/profile?seconds=300" -o $LOGS/prof/cpu.pb.gz
    echo "trace start $(date -u +%FT%TZ)"; curl -sf "$U/trace?seconds=10" -o $LOGS/prof/trace.out; echo "done $(date -u +%FT%TZ)" ) > $LOGS/prof/capture.log 2>&1 &
fi
env BAL_BATCH_PREFETCH=false "$@" MODE=chaintip STOP=$STOP BALFROM=$((W + 1)) BIN=$BIN STAGE=17.1 EXTRA="--tiering.cold-io-max-mbps=50 ${EXTRA:-}" \
  bash $S/tv2_demote_run.sh $DD $RUN > $LOGS/run_driver.log 2>&1
rc=$(sed -nE 's/^done rc=([0-9]+)$/\1/p' $LOGS/run_driver.log); rc=${rc:-1}

files > $LOGS/files_after.txt
# shared (hardlinked) files must keep inode, size and mtime: changed = rewritten in place or replaced
LC_ALL=C join <(cut -d' ' -f1- $LOGS/files_before.txt) <(cut -d' ' -f1- $LOGS/files_after.txt) | awk '$2!=$5||$3!=$6||$4!=$7' > $LOGS/files_changed.txt
LC_ALL=C comm -23 <(cut -d' ' -f1 $LOGS/files_before.txt) <(cut -d' ' -f1 $LOGS/files_after.txt) > $LOGS/files_removed.txt
python3 $S/precheck.py --layout tiered --cold-dir $COLD/domain $DD > $LOGS/precheck_after.txt 2>&1 && pc=OK || pc=FAIL
cp $DD/logs/run.out $DD/logs/memcg.txt $DD/logs/demote.csv $DD/logs/precheck_*.txt $LOGS/ 2>/dev/null
oom=$(tail -1 $DD/logs/memcg.txt | grep -oE 'oom_kill [0-9]+' | cut -d' ' -f2)
mmax=$(grep -c '^cgroup .*memory.max 68719476736' $DD/logs/memcg.txt)
roots=$(grep -aci 'wrong trie root\|state root mismatch\|invalid block' $DD/logs/run.out)
iou=$(grep -ac 'needs io_uring' $DD/logs/run.out)
nstat=$(grep -ac '\[warmBAL\] prefetch stats' $DD/logs/run.out)
[ "$nstat" -gt 0 ] && $S/.venv/bin/python $S/warmbal_stats.py $DD/logs/run.out $OUT > $LOGS/warmbal_stats.out 2>&1
python3 $S/tv2_report.py $RUN --out $RES --name $TAG > $LOGS/report.out 2>&1 || log "tv2_report failed: $LOGS/report.out"
tail -300 $DD/logs/run.out > $OUT/run_tail.out
cp $LOGS/files_changed.txt $LOGS/files_removed.txt $LOGS/precheck_after.txt $LOGS/memcg.txt $OUT/ 2>/dev/null
S1="rc=$rc root_errors=$roots oom_kill=${oom:-?} memmax64g=$mmax precheck_after=$pc io_uring_disabled_lines=$iou stats_lines=$nstat files_changed=$(wc -l < $LOGS/files_changed.txt) files_removed=$(wc -l < $LOGS/files_removed.txt) $(grep 'last block' $LOGS/run_driver.log)"
echo "$S1" > $OUT/summary.txt
log "$S1"
if [ "${KEEP:-0}" != 1 ]; then
  rm -rf $DD $COLD && echo "- $(date -u +%FT%TZ) stage 17.1 tv2_pf.sh deleted $DD $COLD" >> $NOTES
fi
exit
}
