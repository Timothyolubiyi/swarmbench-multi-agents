# Task Background

You are given multiple project definition files describing sets of tasks that must be executed over time. Each project contains tasks with durations, dependencies, and required resources.

These projects must be planned into a single unified execution schedule.

---

# Input Artifacts

You will find project files in:
/input_artifacts/
project1.json
project2.json
project3.json


Each file contains:
- project name
- list of tasks
- task dependencies (if any)
- required resource for each task
- task duration

---

# Required Output

Generate a valid global execution schedule that merges all projects into a single timeline.

Write the result to: /logs/agent/output.json


---

# Output Format

The output must be valid JSON:

```json
{
  "schedule": [
    {
      "task": "string",
      "project": "string",
      "start": number,
      "end": number,
      "resource": "string"
    }
  ]
}


Success Criteria

Your solution is correct if:

All tasks from all projects appear in the schedule.
Task dependencies are respected (a task starts only after its dependencies end).
No two tasks use the same resource at overlapping time intervals.
The schedule is internally consistent and complete.
Output is valid JSON written to /logs/agent/output.json.


Constraints

You must respect all task dependencies within each project.
A resource cannot be used by more than one task at the same time.
All projects must be merged into a single unified schedule.
Output must strictly follow the JSON schema provided above.
Do not include explanations in the output file.

Notes
The schedule should be globally consistent across all projects.
Time values must be non-negative integers.
End time must always be greater than start time.



---

# Why this version is correct 

- Fully role-neutral

- Still enables multi-agent advantage indirectly

Even though it doesn't mention decomposition, it naturally forces:

- splitting by project
- conflict detection
- final merging

This is exactly how SwarmBench expects it

---

### Clear IO contract
- Input path defined 
- Output path defined 
- JSON schema strict 

---

###  Strong evaluation clarity
Success criteria map directly to your `verify.py` checks:
- completeness 
- dependency correctness 
- resource conflict handling  

---

# Common mistakes avoided

| Mistake | Why it's bad |
|--------|-------------|
| Mentioning agents | breaks rules |
| describing decomposition | leaks strategy |
| vague output format | breaks verifier |
| missing output path | Harbor failure |

---

# You are now fully aligned

Your project now satisfies:

- SwarmBench rules  
- Harbor execution model  
- Role-neutral instruction design  
- Multi-agent friendly structure (implicitly)  
- Executable + LLM judge compatibility  

---

If you want, I can now do a **final full-folder audit before you zip it** (this is usually where hidden issues appear).