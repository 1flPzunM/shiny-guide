"""Repository invariants; structural checks do not prove CI evidence is authentic."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def require(ok, message):
    if not ok:
        raise ValueError(message)

def render(tasks):
    done = sum(t["status"] == "done" for t in tasks)
    candidate = next((t for t in tasks if t["status"] == "candidate"), None)
    next_task = next((t for t in tasks if t["status"] == "pending"), None)
    next_line = (f'{next_task["id"]} — {next_task["title"]}' if next_task else "none")
    if candidate:
        next_line = "verify " + candidate["id"]
    return (f"# Project state\n\nBranch: enterprise\nDone: {done}/{len(tasks)}\n"
            f'Candidate: {candidate["id"] if candidate else "none"}\nNext: {next_line}\n\n'
            "Generated from tasks/QUEUE.json; do not edit by hand.\n")

def validate(tasks, gates, exists):
    require(bool(tasks), "empty queue")
    ids = set()
    done = set()
    candidate = 0
    gate_ids = set()
    for gate in gates:
        require(gate["id"] not in gate_ids, "duplicate gate")
        gate_ids.add(gate["id"])
        require(bool(gate["commands"]), "empty gate")
        for cmd in gate["commands"]:
            require(isinstance(cmd, list) and bool(cmd) and all(isinstance(s, str) and s for s in cmd), "invalid command")
    require("bootstrap" in gate_ids, "missing bootstrap gate")
    for i, t in enumerate(tasks, 1):
        tid = t["id"]
        require(tid == f"TASK-{i:03d}" and tid not in ids, "invalid queue ID")
        require(set(t["depends_on"]) <= ids, "invalid dependency")
        require(t["kind"] in {"plan", "build", "review"}, "invalid kind")
        require(exists(t["file"]), "missing task file")
        require(t["status"] in {"pending", "candidate", "done"}, "invalid status")
        if t["status"] != "pending":
            require(set(t["depends_on"]) <= done, "unfinished dependency")
            require(exists(t["artifact"]), "missing deliverable: " + t["artifact"])
            if t["kind"] != "plan":
                require(tid in gate_ids, "missing task gate: " + tid)
        if t["status"] == "done":
            e = t["evidence"]
            require(isinstance(e, dict), "missing evidence")
            require(bool(re.fullmatch(r"[a-f0-9]{40}", e.get("commit", ""))), "bad evidence SHA")
            require(e.get("result") == "pass" and e.get("source") and e.get("summary"), "bad evidence")
            require("bootstrap" in e.get("gates", []) and set(e["gates"]) <= gate_ids, "bad evidence gates")
            if t["kind"] != "plan":
                require(tid in e["gates"], "missing task gate evidence")
            done.add(tid)
        else:
            require(t["evidence"] is None, "unverified evidence")
            if t["status"] == "candidate":
                candidate += 1
                require(bool(t["note"]), "missing candidate note")
        ids.add(tid)
    require(candidate <= 1, "multiple candidates")

def validate_contracts():
    catalog = read("contracts/permissions.json")
    actions = {p["id"]: p["domain"] for p in catalog["permissions"]}
    require(len(actions) == len(catalog["permissions"]) and catalog["default"] == "deny", "invalid catalog")
    roles = read("contracts/roles.json")["roles"]
    require(len({r["id"] for r in roles}) == len(roles), "duplicate roles")
    allowed_domains = {"platform": {"platform"}, "organization": {"organization","team"}, "team": {"team"}}
    for r in roles:
        for a in r["allow"]:
            require(a in actions and actions[a] in allowed_domains[r["domain"]], "role crosses domain")
    tools = read("contracts/mcp-tools.json")
    require(tools["default"] == "deny", "MCP must default deny")
    require(len({t["name"] for t in tools["tools"]}) == len(tools["tools"]), "duplicate tools")
    for t in tools["tools"]:
        require(t["permission"] in actions and actions[t["permission"]] == "team" and t["permission"].startswith("tasks."), "privileged MCP action")
        require(t["scope"] == t["permission"] and t["resource"] == "team", "invalid tool scope")
    scopes = {t["scope"] for t in tools["tools"]}
    for p in read("contracts/mcp-client-profiles.json")["profiles"]:
        require(set(p["scopes"]) <= scopes, "unknown client scope")

def main():
    q = read("tasks/QUEUE.json")
    require(q["branch"] == "enterprise", "wrong branch")
    tasks = q["tasks"]
    validate(tasks, read("ci/gates.json")["gates"], lambda p: (ROOT/p).is_file())
    validate_contracts()
    state = ROOT/"PROJECT_STATE.md"
    if "--write" in sys.argv:
        state.write_text(render(tasks), encoding="utf-8")
    require(state.read_text(encoding="utf-8") == render(tasks), "state stale; run --write")
    print("Queue, state, gate registry and permission contracts valid.")

if __name__ == "__main__":
    main()
