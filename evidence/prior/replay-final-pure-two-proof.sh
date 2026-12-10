#!/usr/bin/env bash
# Independent replay: no SciPy, NumPy, optimizer, or external network needed.
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
bounded() (ulimit -v 524288; ulimit -t 25; "$@")
bounded g++ -O3 -fno-fast-math -Wall -Wextra verify-pure-two-coefficient-corridors.cpp -o .pure-corridors
for B in '4 25' '26 31' '32 36' '37 41' '42 46' '47 50' '51 54' '55 57' '58 60'; do
  S=$(printf '%s' "$B" | tr ' ' '-')
  read -r lo hi <<<"$B"
  bounded ./.pure-corridors "$lo" "$hi" export \
    > ".pure-corridors-m$S.log" 2> ".pure-corridors-m$S.txt"
  tail -n 1 ".pure-corridors-m$S.log"
done
cmp PURE-TWO-BUNDLE-INTERVALS.txt .pure-corridors-m4-25.txt
bounded python verify-pure-two-bundle-corridors.py check PURE-TWO-BUNDLE-WITNESSES.jsonl.gz ignored
bounded python verify-pure-two-partition-audit.py
bounded python verify-pure-two-physical-bundles.py
bounded python verify-inward-local-gain-seven-redteam.py
for B in '7 4 25' '7 26 45' '7 46 60'; do
  read -r k lo hi <<<"$B"
  bounded python verify-pure-two-long-seven.py "$k" "$lo" "$hi"
done
rm .pure-corridors
