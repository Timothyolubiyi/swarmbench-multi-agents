# swarmbench-multi-agents
SwarmBench evaluates whether multi-agent AI systems outperform a single AI agent on tasks that are too broad, too long, or too coordination-heavy for one agent to solve reliably.


COMMAND FOR TEST

PYTHONPATH=src uv run harbor run   -p "C:/Users/TIMOTHY/Desktop/ALL-DEVOPS-PROJECTS/swarmbench-multi-agents/your-task"   -a oracle   -k 1   -n 1


OR

uv run harbor run \
  -p "C:/Users/TIMOTHY/Desktop/ALL-DEVOPS-PROJECTS/swarmbench-multi-agents/your-task" \
  -a oracle \
  -k 1 \
  -n 1 \
  --job-name "oracle" \
  --jobs-dir "C:/Users/TIMOTHY/Desktop/ALL-DEVOPS-PROJECTS/swarmbench-multi-agents/your-task/execution_logs" \
  --quiet