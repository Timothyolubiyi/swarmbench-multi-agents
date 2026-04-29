# Gap Strategy

## Task Structure
This task requires:
- Planning across multiple independent projects
- Respecting task dependencies
- Managing shared resource constraints
- Producing a globally consistent execution schedule

## Why Single-Agent Struggles
A single agent must:
- Track multiple project timelines simultaneously
- Handle dependency chains across tasks
- Detect and resolve resource conflicts globally
- Maintain consistency in a long reasoning chain

This creates cognitive overload and increases the likelihood of:
- Overlapping resource allocations
- Dependency violations
- Incomplete or inconsistent schedules

## Why Multi-Agent Succeeds
The multi-agent system decomposes the task into:
- Independent project planning agents
- A conflict resolution agent
- A final scheduling agent

Each agent operates on a smaller, focused problem, improving:
- Accuracy
- Parallelism
- Reliability

## Expected Gap
- Oracle score: 1.0 (verified)
- Multi-agent expected: near 1.0
- Single-agent expected: ≤ 0.6

## Oracle Run
The oracle solution was executed using:
    bash tests/test.sh

Result:
    PASS

This confirms a score of 1.0.