#!/bin/sh
# Run a command and kill it if its memory footprint exceeds a limit (G3.7).
# Usage: memcap.sh LIMIT_MB command [args...]
# The footprint is read from `top` (the value macOS reports in hang reports: it includes compressed and
# swapped memory), about once a second. macOS ignores ulimit -v and RLIMIT_AS/DATA/RSS, hence this watchdog.
# Only the started process is watched, not its children. Exit status: the command's, or 137 if killed.
set -u
[ $# -ge 2 ] || { echo "usage: $0 LIMIT_MB command [args...]" >&2; exit 2; }
lim=$1; shift
"$@" &
pid=$!
trap 'kill -TERM $pid 2>/dev/null' INT TERM
while kill -0 $pid 2>/dev/null; do
  m=$(top -l 1 -pid $pid -stats mem 2>/dev/null | tail -n 1 | tr -d ' +-')
  mb=$(echo "$m" | awk '/G$/{print int($0*1024);next} /M$/{print int($0);next} /K$/{print int($0/1024);next} {print 0}')
  if [ "$mb" -gt "$lim" ]; then
    echo "memcap: footprint ${mb} MB > ${lim} MB, killing $pid ($1)" >&2
    kill -TERM $pid; sleep 2; kill -KILL $pid 2>/dev/null
    wait $pid 2>/dev/null
    exit 137
  fi
  sleep 1
done
wait $pid
