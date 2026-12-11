import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
tasks = json.loads((root / "tasks/QUEUE.json").read_text())["tasks"]
assert [t["id"] for t in tasks] == [f"TASK-{i:03d}" for i in range(1, 6)]
done = set()
candidate = 0
for task in tasks:
    assert (root / task["file"]).is_file()
    assert task["status"] in {"pending", "candidate", "done"}
    if task["status"] != "pending":
        assert set(task["depends_on"]) <= done
    if task["status"] == "done":
        assert all(task["evidence"].get(k) for k in ("commit", "command", "result", "source"))
        done.add(task["id"])
    elif task["status"] == "candidate":
        candidate += 1
assert candidate <= 1
print(f"State valid: {len(done)} done, {candidate} candidate, {len(tasks)-len(done)-candidate} pending")
