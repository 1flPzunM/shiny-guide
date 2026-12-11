import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from check_state import read, validate, validate_contracts, render, ROOT

class ProtocolTests(unittest.TestCase):
    def setUp(self):
        self.tasks = read("tasks/QUEUE.json")["tasks"]
        self.gates = read("ci/gates.json")["gates"]

    def test_real_state_and_contracts(self):
        validate(self.tasks, self.gates, lambda p: (ROOT / p).is_file())
        validate_contracts()
        self.assertEqual(render(self.tasks), (ROOT/"PROJECT_STATE.md").read_text())

    def test_unverified_dependency_rejected(self):
        tasks = copy.deepcopy(self.tasks)
        for t in tasks:
            t.update(status="pending", evidence=None, note="")
        tasks[1].update(status="candidate", note="invalid progression")
        with self.assertRaisesRegex(ValueError, "unfinished dependency"):
            validate(tasks, self.gates, lambda p: True)

    def test_fake_evidence_rejected(self):
        tasks = copy.deepcopy(self.tasks)
        tasks[0].update(status="done", evidence={"commit":"fake"})
        with self.assertRaisesRegex(ValueError, "bad evidence SHA"):
            validate(tasks, self.gates, lambda p: True)

    def test_empty_gate_rejected(self):
        gates = copy.deepcopy(self.gates)
        gates.append({"id":"empty", "commands":[]})
        with self.assertRaisesRegex(ValueError, "empty gate"):
            validate(self.tasks, gates, lambda p: True)
