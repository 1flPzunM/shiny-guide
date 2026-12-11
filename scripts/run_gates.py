"""Execute cumulative registered gates; stop on first failure."""
import json
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
gates = json.loads((root / "ci/gates.json").read_text())["gates"]
for gate in gates:
    print("GATE", gate["id"], flush=True)
    for cmd in gate["commands"]:
        print("RUN", repr(cmd), flush=True)
        subprocess.run(cmd, cwd=root, check=True)
    print("PASS", gate["id"], flush=True)
