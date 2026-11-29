#!/bin/bash
# Full faithfulness eval against the local Qwen3.6-35B (llama.cpp), for the conductor queue on the TUF:
#   python conductor/cq.py submit --machine tuf --gpu --ram 28G --project jarvis-chess --night-ok \
#     --cwd ~/projects/jarvis-chess -- bash scripts/eval_with_local_llm.sh
# Reuses a server already on 18434 (hermes); otherwise starts one with a 32k context and always stops it.
# Resumes the newest unfinished *.partial.jsonl, so a killed job loses one call at most.
# Writes evals/results/STATUS: running | done <results.json> | failed <reason>.
set -u
cd "$(dirname "$0")/.."
HERMES="$LOCALAPPDATA/hermes"
EXE="$HERMES/tools/llamacpp-vulkan-11370-win32-x64/llama-server.exe"
MODEL="$HERMES/models/Qwen3.6-35B-A3B-UD-Q4_K_M.gguf"
KEY=$(tr -d '\r\n' < "$HERMES/runtimes/llamacpp/.api_key")
STATUS=evals/results/STATUS
mkdir -p evals/results
echo "running $(date -Iseconds)" > "$STATUS"

up() { [ "$(curl -s -o /dev/null -w '%{http_code}' -m 3 http://127.0.0.1:18434/health)" = 200 ]; }
WINPID=""
# /T: $! is a launcher whose child is the real server; killing only the parent left 33 GB running
stop_server() { [ -n "$WINPID" ] && taskkill //F //T //PID "$WINPID" > /dev/null 2>&1; WINPID=""; }
trap stop_server EXIT

if up; then
  echo "using the server already on 18434"
else
  "$EXE" -m "$MODEL" --port 18434 --host 127.0.0.1 --api-key "$KEY" -c 32768 -fa on -ctk q8_0 -ctv q8_0 \
    --top-k 20 --top-p 0.95 --temp 1 --alias Qwen3.6-35B-A3B-UD-Q4_K_M > evals/results/llama-server.log 2>&1 &
  WINPID=$(cat /proc/$!/winpid)
  for _ in $(seq 1 120); do up && break; sleep 5; done
  up || { echo "failed llama-server did not come up" > "$STATUS"; exit 1; }
  echo "started llama-server (windows pid $WINPID)"
fi

RESUME=()
[ -n "${LIMIT:-}" ] && RESUME=(--limit "$LIMIT")   # LIMIT=1: dry run of the whole job
last=$(ls -t evals/results/faithfulness-*.partial.jsonl 2>/dev/null | head -1)
if [ -z "${LIMIT:-}" ] && [ -n "$last" ] && [ ! -f "${last%.partial.jsonl}.json" ]; then RESUME=(--resume "$last"); fi

.venv/Scripts/python -u evals/faithfulness.py run --conditions grounded,grounded_current,ungrounded "${RESUME[@]}"
rc=$?
if [ $rc -eq 0 ]; then
  echo "done $(ls -t evals/results/faithfulness-*[0-9].json | head -1)" > "$STATUS"
else
  echo "failed eval exit $rc" > "$STATUS"
fi
exit $rc
