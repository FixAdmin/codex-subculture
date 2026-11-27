#!/usr/bin/env python3
"""Read-only mechanical handoff checks; no model calls or command execution.

Usage:
  python scripts/lint_contract.py handoff.md --transport bridge
  python scripts/lint_contract.py handoff.md --transport thread --ui --requires-plan
  python scripts/lint_contract.py handoff.md --transport bridge --review-record review.json
  python scripts/lint_contract.py historical.md --transport bridge --legacy

Review record (optional):
  {"worker_checks": [{"command": "npm test", "exit_code": 0}],
   "curator_checks": [{"command": "npm test", "rerun_reason": "STALE",
                       "explanation": "Changed the parser after the worker's run"}]}

Metadata is supplied evidence, not proof. This tool cannot establish checked-state identity,
semantic scope, UI quality or whether a reason is truthful. Legacy mode reports missing v2 fields
as warnings; historical data was not written under v2. It is not a quality score.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

KINDS = {"INITIAL", "PHASE", "REWORK", "ANSWER", "AMENDMENT"}
LEGACY_REASON_LABELS = {"MISSING", "STALE", "CONTRADICTORY", "ENVIRONMENT_SPECIFIC", "MATERIAL_RISK_PROBE"}
FINDINGS = {"IMPLEMENTATION_DEFECT", "ORIGINAL_CONTRACT_GAP", "SCOPE_EXPANSION", "BASELINE_BLOCKER"}


def fields(text: str, key: str) -> list[str]:
    pattern = rf"(?im)^[ \t]*(?:[-*][ \t]+)?(?:\*\*)?{re.escape(key)}(?:\*\*)?[ \t]*:[ \t]*(?:\*\*)?([^\r\n]*?)[ \t]*$"
    return [m.group(1).strip().removesuffix("**").strip() for m in re.finditer(pattern, text)]


def first(text: str, key: str) -> str:
    return next(iter(fields(text, key)), "")


def finding_content(text: str, key: str) -> str:
    """Allow prose/list values without consuming the next field or Markdown section.

    Scalar identity fields still use first(); only finding descriptions allow blocks.
    """
    lines = text.splitlines()
    marker = re.compile(
        rf"(?i)^[ \t]*(?:[-*][ \t]+)?(?:\*\*)?{re.escape(key)}(?:\*\*)?[ \t]*:[ \t]*(?:\*\*)?(.*)$"
    )
    boundary = re.compile(
        r"^[ \t]*(?:#{1,6}[ \t]+|(?:[-*][ \t]+)?(?:\*\*)?[A-Z][A-Z0-9_ /-]*(?:\*\*)?[ \t]*:)"
    )
    for index, line in enumerate(lines):
        match = marker.match(line)
        if not match:
            continue
        inline = match.group(1).strip().removesuffix("**").strip()
        if inline:
            return inline
        content = []
        for following in lines[index + 1:]:
            if boundary.match(following):
                break
            content.append(following)
        return "\n".join(content).strip()
    return ""


def placeholder(value: str) -> bool:
    return not value or bool(re.fullmatch(r"<[^>]+>|TBD|TODO|\.\.\.", value, re.I))


def normalized_command(command: str) -> str:
    # Preserve case and internal quoted whitespace; false equality would mislabel commands.
    return command.strip().replace("\r\n", "\n")


def lint(text: str, transport: str, *, legacy: bool = False, ui: bool = False,
         requires_plan: bool = False, review: dict[str, Any] | None = None) -> dict[str, Any]:
    issues: list[dict[str, str]] = []

    def issue(code: str, message: str, *, warning: bool = False, v2: bool = False) -> None:
        issues.append({"severity": "warning" if warning or (legacy and v2) else "error",
                       "code": code, "message": message})

    body = text
    if transport == "bridge":
        lines = text.strip().splitlines()
        opening = re.fullmatch(r"(?P<fence>`{3,}|~{3,})(?P<lang>[A-Za-z0-9_-]*)", lines[0]) if lines else None
        if not opening or len(lines) < 3:
            issue("relay_fence", "Bridge handoff must be one outer fenced block.")
        else:
            fence = opening.group("fence")
            if lines[-1].strip() != fence:
                issue("relay_end", "Outer closing fence must end the handoff.")
            body = "\n".join(lines[1:-1])
            if not lines[1].strip() == "COPY TO EXTERNAL WORKER":
                issue("relay_marker", "First internal line must be COPY TO EXTERNAL WORKER.")
            header = [line.strip() for line in lines[2:-1] if line.strip()]
            if not header or not re.match(r"^#\s+\S", header[0]):
                issue("relay_binding", "Put a task heading immediately after the COPY marker.", v2=True)
            else:
                position = 1
                for labels, optional in (
                    (("Workspace", "Рабочая папка", "Папка", "Работать в"), False),
                    (("Branch", "Ветка"), True),
                    (("Recipient", "Получатель"), False),
                ):
                    value = next((first(header[position], key) for key in labels
                                  if position < len(header) and fields(header[position], key)), None)
                    if value is None:
                        if not optional:
                            issue("relay_binding", f"Put {labels[0]} in the top binding header.", v2=True)
                    else:
                        if placeholder(value):
                            issue("relay_binding", f"Supply a real {labels[0]} in the binding header.", v2=True)
                        position += 1
            for line in lines[1:-1]:
                run = re.match(r"^\s*([`~]{3,})", line)
                if run and len(run.group(1)) >= len(fence):
                    issue("relay_nested_fence", "Outer fence must be longer than every nested fence.")
                    break

    kind = first(body, "CONTRACT_KIND")
    for key in ("CONTRACT_KIND", "PROTOCOL_VERSION", "MISSION_ID", "PHASE_ID", "CONTEXT_MODE"):
        value = first(body, key)
        if placeholder(value):
            issue("missing_" + key.lower(), f"Supply a real {key}.", v2=True)
    if kind and kind not in KINDS:
        issue("contract_kind", "CONTRACT_KIND must be INITIAL, PHASE, REWORK, ANSWER or AMENDMENT.", v2=True)
    if first(body, "PROTOCOL_VERSION") not in ("", "2"):
        issue("protocol_version", "Expected protocol version 2.", v2=True)
    mode = first(body, "CONTEXT_MODE")
    if mode and mode not in {"FRESH", "CONTINUING"}:
        issue("context_mode", "CONTEXT_MODE must be FRESH or CONTINUING.", v2=True)
    if transport == "bridge" and placeholder(first(body, "HANDOFF_ID")):
        issue("handoff_identity", "Supply the outgoing HANDOFF_ID.", v2=True)
    if kind == "ANSWER" and placeholder(first(body, "SOURCE_HANDOFF_ID")):
        issue("answer_identity", "Name the outstanding handoff this decision answers.", v2=True)
    if kind == "AMENDMENT" and transport == "bridge":
        source = first(body, "SOURCE_HANDOFF_ID") or first(body, "PARENT_HANDOFF_ID")
        if placeholder(source):
            issue("amendment_identity", "Name the active handoff this amendment extends.", v2=True)

    if kind == "REWORK":
        finding_values = fields(body, "FINDING_TYPE")
        if not finding_values:
            issue("finding_type", "Classify the material finding.", v2=True)
        for value in finding_values:
            if value not in FINDINGS:
                issue("finding_type", f"Unknown finding classification: {value}.", v2=True)
            if value == "SCOPE_EXPANSION":
                issue("scope_expansion",
                      "Confirm separate authorization and distinguish added scope from defects; "
                      "an authorized addition may share this handoff.", warning=True)
        # Validate linkage per finding, not just one AC somewhere in the handoff.
        chunks = re.split(r"(?im)^\s*(?:[-*]\s+)?(?:\*\*)?FINDING_TYPE(?:\*\*)?\s*:", body)[1:]
        for index, chunk in enumerate(chunks, 1):
            for key in ("LINKED_AC", "EVIDENCE", "CORRECTION"):
                if placeholder(finding_content(chunk, key)):
                    issue("finding_linkage", f"Finding {index} needs {key}.", v2=True)
        round_value = first(body, "REWORK_ROUND")
        if not round_value.isdigit() or int(round_value) < 1:
            issue("rework_round", "Supply a positive REWORK_ROUND.", v2=True)

    if mode == "FRESH":
        if transport == "thread" and placeholder(first(body, "Main/curator thread")):
            issue("curator_destination", "Fresh task needs a real Main/curator thread destination.", v2=True)
        if transport == "thread" and "send_message_to_thread" not in body:
            issue("terminal_delivery", "Fresh worker needs explicit direct terminal-delivery instructions.", v2=True)
        if transport == "bridge" and ("Manual relay:" not in body or "USER RELAY ACTION:" not in body):
            issue("manual_relay", "Fresh external worker needs manual relay and terminal report instructions.", v2=True)
    if ui and not re.search(r"(?im)^\s*(?:#{1,6}\s+)?UI_DESIGN(?:\s*:|\s*$)", body):
        issue("ui_design", "UI handoff needs a considered UI_DESIGN section.", v2=True)
    if requires_plan and placeholder(first(body, "MASTER_PLAN")):
        issue("mission_state", "This long/multi-phase handoff needs a MASTER_PLAN reference or inline state.", v2=True)

    if re.search(r"(?i)\b(?:re-?read|read again)\b[^\n]{0,80}AGENTS\.md", body):
        issue("instruction_reread", "Check whether repeated AGENTS reading is necessary or already injected.", warning=True)
    if re.search(r"(?i)\b(?:require|must|perform)\b[^\n]{0,60}\b(?:manual UI|visual inspection|screenshot review)\b", body):
        issue("visual_gate_candidate", "Inspect this possible manual/visual gate; negation and quotations need human judgment.", warning=True)

    if review is not None:
        for key in ("worker_checks", "curator_checks"):
            if not isinstance(review.get(key), list):
                issue("review_schema", f"{key} must be a list.")
                return {"ok": False, "issues": issues}
        prior: set[str] = set()
        for check in review["worker_checks"]:
            if not isinstance(check, dict) or not isinstance(check.get("command"), str):
                issue("review_schema", "Worker check needs a command string.")
                continue
            if type(check.get("exit_code")) is not int:
                issue("review_schema", "Worker check needs an integer exit_code.")
            elif check["exit_code"] == 0:
                prior.add(normalized_command(check["command"]))
        for check in review["curator_checks"]:
            if not isinstance(check, dict) or not isinstance(check.get("command"), str):
                issue("review_schema", "Curator check needs a command string.")
                continue
            if normalized_command(check["command"]) in prior:
                explanation = check.get("explanation")
                reason = check.get("rerun_reason")
                has_explanation = isinstance(explanation, str) and not placeholder(explanation)
                has_prose_reason = (isinstance(reason, str) and not placeholder(reason)
                                    and reason not in LEGACY_REASON_LABELS)
                if not (has_explanation or has_prose_reason):
                    issue("unexplained_rerun", "An exact repeated green command needs a concrete explanation.")
    return {"ok": not any(i["severity"] == "error" for i in issues), "issues": issues}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("contract", type=Path)
    parser.add_argument("--transport", choices=("bridge", "thread"), required=True)
    parser.add_argument("--legacy", action="store_true")
    parser.add_argument("--ui", action="store_true", help="Caller identifies UI work; no filename heuristic.")
    parser.add_argument("--requires-plan", action="store_true", help="Caller identifies a long/multi-phase mission.")
    parser.add_argument("--review-record", type=Path)
    args = parser.parse_args()
    try:
        review = json.loads(args.review_record.read_text(encoding="utf-8")) if args.review_record else None
        if review is not None and not isinstance(review, dict):
            raise ValueError("Review record must be a JSON object")
        result = lint(args.contract.read_text(encoding="utf-8"), args.transport, legacy=args.legacy,
                      ui=args.ui, requires_plan=args.requires_plan, review=review)
    except (OSError, ValueError) as exc:
        print(json.dumps({"ok": False, "issues": [{"severity": "error", "code": "input", "message": str(exc)}]}))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
