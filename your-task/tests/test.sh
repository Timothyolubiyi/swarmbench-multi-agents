#!/bin/bash
set -e

# Ensure log directory exists
mkdir -p /logs/verifier

# Step 1: Run oracle solution
bash solution/solve.sh

# Step 2: Run executable verifier first
python3 tests/verify.py 2>&1 | tee /logs/verifier/verify-output.log || true

# Capture executable score if written
exec_score=0
if [ -f /logs/verifier/reward.txt ]; then
  exec_score=$(cat /logs/verifier/reward.txt)
fi

# Step 3: Run LLM judge (mandatory for llm-judge tasks)
python3 tests/judge.py final_output.json 2>&1 | tee /logs/verifier/judge-output.log || true

# Capture judge score
judge_score=0
if [ -f /logs/verifier/reward.txt ]; then
  judge_score=$(cat /logs/verifier/reward.txt)
fi

# Step 4: Combine scores (take max for safety)
final_score=$(python3 - <<EOF
e = float("${exec_score}")
j = float("${judge_score}")
print(max(e, j))
EOF
)

# Step 5: Write final reward
echo "${final_score}" > /logs/verifier/reward.txt

# Step 6: Print summary
echo "Executable score: ${exec_score}"
echo "Judge score: ${judge_score}"
echo "Final score: ${final_score}"

# Always exit cleanly for Harbor (scoring handled via reward.txt)
exit 0