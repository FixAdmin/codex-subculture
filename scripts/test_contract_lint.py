from __future__ import annotations
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "skills/subculture/scripts/lint_contract.py"
spec = importlib.util.spec_from_file_location("contract_lint", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

INITIAL = """CONTRACT_KIND: INITIAL
PROTOCOL_VERSION: 2
MISSION_ID: editor-resume
PHASE_ID: implementation
HANDOFF_ID: editor-resume-initial-01
CONTEXT_MODE: FRESH
Main/curator thread: 01-example-curator
Send the terminal report using send_message_to_thread.
Manual relay: User copies the terminal report.
USER RELAY ACTION: Copy the report to the curator.
Mission: Preserve interrupted editor work.
AC-1: Resume uses the last fully completed tool boundary.
"""
REWORK = """CONTRACT_KIND: REWORK
PROTOCOL_VERSION: 2
MISSION_ID: editor-resume
PHASE_ID: implementation
HANDOFF_ID: editor-resume-rework-01
CONTEXT_MODE: CONTINUING
REWORK_ROUND: 1
FINDING_TYPE: IMPLEMENTATION_DEFECT
LINKED_AC: AC-1 preserves completed progress across Resume.
EVIDENCE: A cancelled old run deletes the newer run checkpoint.
CORRECTION: Fence writes and deletes by current run ownership.
"""


def wrap(text: str, width: int = 4) -> str:
    fence = chr(96) * width
    return (fence + "text\nCOPY TO EXTERNAL WORKER\n"
            "# Editor — Resume — implementation\n"
            "Workspace: C:/work/editor\nBranch: codex/resume\nRecipient: Resume worker\n"
            + text + "\n" + fence)


def codes(result):
    return {item["code"] for item in result["issues"] if item["severity"] == "error"}


class HandoffBehavior(unittest.TestCase):
    def test_accept_fresh_thread_and_bridge(self):
        self.assertTrue(module.lint(INITIAL, "thread")["ok"])
        self.assertTrue(module.lint(wrap(INITIAL), "bridge")["ok"])

    def test_no_length_or_file_count_limit(self):
        large = INITIAL + "\n".join(f"Relevant symbol: src/module_{i}.ts" for i in range(1000))
        self.assertTrue(module.lint(large, "thread")["ok"])

    def test_bridge_rejects_surrounding_chatter_and_early_fence(self):
        self.assertFalse(module.lint("Here you go\n" + wrap(INITIAL), "bridge")["ok"])
        self.assertFalse(module.lint(wrap(INITIAL) + "\nThanks", "bridge")["ok"])
        self.assertIn("relay_nested_fence", codes(module.lint(wrap(INITIAL + "\n" + chr(96)*4), "bridge")))
        self.assertTrue(module.lint(wrap(INITIAL + "\n" + chr(96)*3 + "\ncode\n" + chr(96)*3), "bridge")["ok"])

    def test_fresh_worker_cannot_have_placeholder_destination(self):
        text = INITIAL.replace("01-example-curator", "<main-thread>")
        self.assertIn("curator_destination", codes(module.lint(text, "thread")))

    def test_continuing_rework_does_not_need_repeated_transport(self):
        self.assertTrue(module.lint(REWORK, "thread")["ok"])
        self.assertTrue(module.lint(wrap(REWORK), "bridge")["ok"])

    def test_each_finding_needs_its_own_linkage(self):
        text = REWORK + "\nFINDING_TYPE: IMPLEMENTATION_DEFECT\nEVIDENCE: Another defect\nCORRECTION: Fix it"
        self.assertIn("finding_linkage", codes(module.lint(text, "thread")))

    def test_empty_field_cannot_consume_the_next_line(self):
        text = REWORK.replace("LINKED_AC: AC-1 preserves completed progress across Resume.", "LINKED_AC:")
        self.assertIn("finding_linkage", codes(module.lint(text, "thread")))
        self.assertEqual(module.first("A:\nB: value", "A"), "")

    def test_scope_addition_warns_without_rejecting_an_authorized_mixed_handoff(self):
        text = REWORK.replace("FINDING_TYPE: IMPLEMENTATION_DEFECT", "FINDING_TYPE: SCOPE_EXPANSION")
        result = module.lint(text, "thread")
        self.assertTrue(result["ok"])
        self.assertTrue(any(item["code"] == "scope_expansion" and item["severity"] == "warning"
                            for item in result["issues"]))

    def test_finding_lists_are_valid_evidence_not_missing_fields(self):
        text = REWORK.replace(
            "LINKED_AC: AC-1 preserves completed progress across Resume.",
            "LINKED_AC:\n- AC-1 preserves completed progress across Resume.",
        ).replace(
            "EVIDENCE: A cancelled old run deletes the newer run checkpoint.",
            "EVIDENCE:\n- A cancelled old run deletes the newer run checkpoint.",
        ).replace(
            "CORRECTION: Fence writes and deletes by current run ownership.",
            "CORRECTION:\n1. Fence writes by current run ownership.\n2. Fence deletes too.",
        )
        self.assertTrue(module.lint(wrap(text), "bridge")["ok"])

    def test_empty_finding_cannot_borrow_content_from_heading(self):
        text = REWORK.replace(
            "CORRECTION: Fence writes and deletes by current run ownership.",
            "CORRECTION:\n\n## Checks\nRun the existing suite.",
        )
        self.assertIn("finding_linkage", codes(module.lint(text, "thread")))

    def test_empty_finding_cannot_borrow_content_from_next_finding(self):
        text = REWORK.replace("CORRECTION: Fence writes and deletes by current run ownership.", "CORRECTION:")
        text += "\nFINDING_TYPE: IMPLEMENTATION_DEFECT\nLINKED_AC: AC-2\nEVIDENCE: Another failure\nCORRECTION: Fix it"
        self.assertIn("finding_linkage", codes(module.lint(text, "thread")))

    def test_multiline_placeholder_is_still_missing(self):
        text = REWORK.replace("CORRECTION: Fence writes and deletes by current run ownership.", "CORRECTION:\nTODO")
        self.assertIn("finding_linkage", codes(module.lint(text, "thread")))

    def test_contract_gap_can_be_reported_honestly(self):
        text = REWORK.replace("IMPLEMENTATION_DEFECT", "ORIGINAL_CONTRACT_GAP")
        self.assertTrue(module.lint(text, "thread")["ok"])

    def test_third_round_does_not_require_invented_strategy_change(self):
        text = REWORK.replace("REWORK_ROUND: 1", "REWORK_ROUND: 3")
        self.assertTrue(module.lint(text, "thread")["ok"])

    def test_bridge_binding_must_precede_protocol_metadata(self):
        text = wrap(INITIAL)
        for old, new in (("# Editor — Resume — implementation", "CONTRACT_KIND: INITIAL"),
                         ("Workspace: C:/work/editor", "Workspace: TODO"),
                         ("Recipient: Resume worker", "Recipient: <worker>")):
            self.assertIn("relay_binding", codes(module.lint(text.replace(old, new), "bridge")))
        self.assertIn("handoff_identity", codes(module.lint(
            text.replace("HANDOFF_ID: editor-resume-initial-01", ""), "bridge")))

    def test_localized_binding_and_non_git_assignment(self):
        text = wrap(INITIAL).replace("Workspace:", "Рабочая папка:").replace(
            "Branch: codex/resume\n", "").replace("Recipient:", "Получатель:")
        self.assertTrue(module.lint(text, "bridge")["ok"])

    def test_blocker_answer_keeps_binding_and_source_identity(self):
        text = ("CONTRACT_KIND: ANSWER\nPROTOCOL_VERSION: 2\nMISSION_ID: editor-resume\n"
                "PHASE_ID: implementation\nHANDOFF_ID: editor-resume-answer-01\n"
                "CONTEXT_MODE: CONTINUING\nSOURCE_HANDOFF_ID: editor-resume-initial-01\n"
                "Decision: Use the existing checkpoint table.\n")
        self.assertTrue(module.lint(wrap(text), "bridge")["ok"])
        self.assertIn("answer_identity", codes(module.lint(wrap(text.replace(
            "SOURCE_HANDOFF_ID: editor-resume-initial-01", "")), "bridge")))

    def test_active_assignment_amendment_needs_no_rework_round_or_new_phase(self):
        text = ("CONTRACT_KIND: AMENDMENT\nPROTOCOL_VERSION: 2\nMISSION_ID: editor-resume\n"
                "PHASE_ID: implementation\nHANDOFF_ID: editor-resume-amendment-01\n"
                "CONTEXT_MODE: CONTINUING\nSOURCE_HANDOFF_ID: editor-resume-initial-01\n"
                "User-authorized addition: include the saved operation outcome.\n"
                "Keep the existing scope and ownership; no implementation restart.\n")
        self.assertTrue(module.lint(wrap(text), "bridge")["ok"])
        self.assertTrue(module.lint(wrap(text.replace("SOURCE_HANDOFF_ID", "PARENT_HANDOFF_ID")), "bridge")["ok"])
        without_source = text.replace("SOURCE_HANDOFF_ID: editor-resume-initial-01", "")
        self.assertIn("amendment_identity", codes(module.lint(wrap(without_source), "bridge")))
        self.assertTrue(module.lint(without_source, "thread")["ok"])

    def test_ui_and_plan_are_explicit_caller_decisions(self):
        self.assertTrue(module.lint(INITIAL, "thread")["ok"])
        self.assertIn("ui_design", codes(module.lint(INITIAL, "thread", ui=True)))
        self.assertIn("mission_state", codes(module.lint(INITIAL, "thread", requires_plan=True)))
        complete = INITIAL + "\nUI_DESIGN: Reuse editor disclosure; keep Send primary.\nMASTER_PLAN: docs/editor-plan.md phase implementation"
        self.assertTrue(module.lint(complete, "thread", ui=True, requires_plan=True)["ok"])

    def test_repeat_requires_concrete_reason(self):
        record = {"worker_checks": [{"command": "npm test", "exit_code": 0}],
                  "curator_checks": [{"command": "npm test"}]}
        self.assertIn("unexplained_rerun", codes(module.lint(INITIAL, "thread", review=record)))
        record["curator_checks"][0].update(rerun_reason="STALE", explanation="Changed the parser after the worker run")
        self.assertTrue(module.lint(INITIAL, "thread", review=record)["ok"])

    def test_repeat_accepts_prose_without_reason_category(self):
        record = {"worker_checks": [{"command": "npm test", "exit_code": 0}],
                  "curator_checks": [{"command": "npm test", "explanation": "Fixed the parser after the prior run"}]}
        self.assertTrue(module.lint(INITIAL, "thread", review=record)["ok"])
        record["curator_checks"][0] = {"command": "npm test", "rerun_reason": "STALE"}
        self.assertIn("unexplained_rerun", codes(module.lint(INITIAL, "thread", review=record)))

    def test_failed_checks_and_distinct_commands_are_not_green_repeats(self):
        record = {"worker_checks": [{"command": "npm test", "exit_code": 1}],
                  "curator_checks": [{"command": "npm test"}]}
        self.assertTrue(module.lint(INITIAL, "thread", review=record)["ok"])
        self.assertNotEqual(module.normalized_command("test 'a  b'"), module.normalized_command("test 'a b'"))
        self.assertNotEqual(module.normalized_command("test A"), module.normalized_command("test a"))

    def test_bad_review_schema_is_reported(self):
        result = module.lint(INITIAL, "thread", review={"worker_checks": [], "curator_checks": "npm test"})
        self.assertIn("review_schema", codes(result))

    def test_legacy_has_no_retroactive_v2_failures(self):
        result = module.lint(wrap("Historical brief"), "bridge", legacy=True)
        self.assertTrue(result["ok"])
        self.assertTrue(result["issues"])

    def test_cli_reads_inputs_and_returns_json_exit_status(self):
        with tempfile.TemporaryDirectory() as directory:
            contract = Path(directory) / "handoff.md"
            contract.write_text(INITIAL, encoding="utf-8")
            call = subprocess.run([sys.executable, str(MODULE_PATH), str(contract),
                                   "--transport", "thread"], capture_output=True, text=True)
            self.assertEqual(call.returncode, 0, call.stderr)
            self.assertTrue(json.loads(call.stdout)["ok"])
            record = Path(directory) / "review.json"
            record.write_text("[]", encoding="utf-8")
            call = subprocess.run([sys.executable, str(MODULE_PATH), str(contract),
                                   "--transport", "thread", "--review-record", str(record)],
                                  capture_output=True, text=True)
            self.assertEqual(call.returncode, 2)
            self.assertEqual(json.loads(call.stdout)["issues"][0]["code"], "input")


if __name__ == "__main__":
    unittest.main()
