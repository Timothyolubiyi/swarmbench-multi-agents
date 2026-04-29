import json
from pathlib import Path

def verify(output_dir: str):
    output_dir = Path(output_dir)

    score = 0.0
    checks = []

    def add_check(name, passed, weight):
        nonlocal score
        checks.append((name, passed, weight))
        if passed:
            score += weight

    # Load agent output
    output_path = output_dir / "final_output.json"

    if not output_path.exists():
        add_check("output_file_exists", False, 1.0)
    else:
        try:
            data = json.loads(output_path.read_text())
        except Exception:
            data = {}
            add_check("valid_json_format", False, 0.2)

        # --- CHECK 1 ---
        has_schedule = isinstance(data.get("schedule"), list)
        add_check("valid_structure_schedule_present", has_schedule, 0.2)

        schedule = data.get("schedule", []) if has_schedule else []

        # --- CHECK 2 ---
        expected_tasks = {"A1", "A2", "B1", "B2", "C1", "C2"}
        actual_tasks = {t.get("task") for t in schedule if isinstance(t, dict)}

        add_check("all_tasks_present", expected_tasks.issubset(actual_tasks), 0.2)

        # --- CHECK 3 ---
        try:
            task_map = {t["task"]: t for t in schedule}
            dep_ok = (
                task_map["A2"]["start"] >= task_map["A1"]["end"] and
                task_map["B2"]["start"] >= task_map["B1"]["end"] and
                task_map["C2"]["start"] >= task_map["C1"]["end"]
            )
        except Exception:
            dep_ok = False

        add_check("dependencies_respected", dep_ok, 0.2)

        # --- CHECK 4 ---
        conflict_free = True
        try:
            for i in range(len(schedule)):
                for j in range(i + 1, len(schedule)):
                    a = schedule[i]
                    b = schedule[j]

                    if a.get("resource") == b.get("resource"):
                        overlap = not (
                            a.get("end", 0) <= b.get("start", 0) or
                            b.get("end", 0) <= a.get("start", 0)
                        )
                        if overlap:
                            conflict_free = False
                            break
        except Exception:
            conflict_free = False

        add_check("no_resource_conflicts", conflict_free, 0.2)

        # --- CHECK 5 ---
        valid_times = True
        try:
            for t in schedule:
                if t["start"] < 0 or t["end"] <= t["start"]:
                    valid_times = False
                    break
        except Exception:
            valid_times = False

        add_check("valid_time_ranges", valid_times, 0.2)

    #  Write REQUIRED Harbor format
    reward = {"score": round(score, 4)}
    (output_dir / "reward.json").write_text(json.dumps(reward))

    # Optional debug logs
    for name, passed, weight in checks:
        print(f"{name}: {'PASS' if passed else 'FAIL'} ({weight})")

    print(f"\nFinal Score: {round(score, 4)}")