#!/usr/bin/env python3
"""Check a QA report's structure and local artifact integrity, not its truth.

Read-only, dependency-free Python 3.10+. See schemas/run.schema.json for v1.
Exit codes: 0 PASS, 1 FAIL, 2 INCOMPLETE/FAIL_WITH_GAPS, 3 INVALID.
An unknown build warns about attribution; it does not erase observed behavior.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
from typing import Any
from strict_json import load as load_json, identifier, terminal
from strict_json import unique_object as _unique_object, reject_constant as _reject_constant


_NO_PLAN = object()
STATUSES = {"PASS", "FAIL", "BLOCKED", "INCONCLUSIVE", "NOT_RUN"}
CLEANUP = {"not_needed", "verified", "pending", "failed"}
EXIT_CODES = {"PASS": 0, "FAIL": 1, "INCOMPLETE": 2, "FAIL_WITH_GAPS": 2, "INVALID": 3}
ASSURANCE = (
    "Checks structure, reference consistency and local SHA-256 integrity only. "
    "It does not independently verify product behavior, expectations or authorship."
)


def _nonblank(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _object(value: Any, name: str, required: set[str], optional: set[str], issues: list[str]) -> bool:
    if not isinstance(value, dict):
        issues.append(f"{name}: expected an object")
        return False
    for key in sorted(required - value.keys()):
        issues.append(f"{name}.{key}: required")
    for key in sorted(value.keys() - required - optional):
        issues.append(f"{name}.{key}: unknown field")
    return True


def _text_fields(value: dict[str, Any], name: str, keys: set[str], issues: list[str]) -> None:
    for key in sorted(keys):
        if key in value and not _nonblank(value[key]):
            issues.append(f"{name}.{key}: expected a nonblank string")


def _string_list(value: Any, name: str, issues: list[str], *, unique: bool = False) -> bool:
    if not isinstance(value, list) or any(not _nonblank(x) for x in value):
        issues.append(f"{name}: expected an array of nonblank strings")
        return False
    if unique and len(set(value)) != len(value):
        issues.append(f"{name}: duplicate entries")
        return False
    return True


def _required_ids(value: Any, name: str, issues: list[str]) -> list[str]:
    if not _string_list(value, name, issues, unique=True):
        return []
    if not value or any(not identifier(item) for item in value):
        issues.append(f"{name}: expected nonempty, control-free identifiers")
        return []
    return value


def _plan_contract(plan: Any, report: dict[str, Any], issues: list[str]) -> tuple[list[str], dict[str, dict]]:
    """Bind the independently supplied inventory and optional criteria to this run."""
    fields = {"version", "run_id", "target", "required_check_ids"}
    if not _object(plan, "plan", fields, {"criteria"}, issues):
        return [], {}
    if type(plan.get("version")) is not int or plan["version"] != 1:
        issues.append("plan.version: expected integer 1")
    if not identifier(plan.get("run_id")):
        issues.append("plan.run_id: invalid identifier")
    elif plan["run_id"] != report.get("run_id"):
        issues.append("plan.run_id: does not match report")
    target = plan.get("target")
    if _object(target, "plan.target", {"environment", "build", "actor"}, set(), issues):
        _text_fields(target, "plan.target", {"environment", "actor"}, issues)
        if target.get("build") is not None and not _nonblank(target["build"]):
            issues.append("plan.target.build: expected a nonblank string or null")
        actual = report.get("target")
        if isinstance(actual, dict):
            for field in ("environment", "build", "actor"):
                if target.get(field) != actual.get(field):
                    issues.append(f"plan.target.{field}: does not match report")
    ids = _required_ids(plan.get("required_check_ids"), "plan.required_check_ids", issues)
    if "criteria" not in plan:
        return ids, {}
    criteria = plan["criteria"]
    if not _object(criteria, "plan.criteria", set(ids), set(), issues):
        return ids, {}
    rules = {}
    for cid, rule in criteria.items():
        name = f"plan.criteria[{cid!r}]"
        if _object(rule, name, {"expectation", "basis"}, set(), issues):
            _text_fields(rule, name, {"expectation", "basis"}, issues)
            rules[cid] = rule
    return ids, rules


def _artifact_parts(path: Any) -> list[str]:
    if not _nonblank(path):
        raise ValueError("path must be a nonblank relative POSIX-style path")
    parts = path.split("/")
    if "\\" in path or ":" in path or any(p in {"", ".", ".."} for p in parts):
        raise ValueError("path must be relative, with no empty, dot, parent, drive or backslash segments")
    return parts


def _digest_artifact(base: Path, parts: list[str]) -> str:
    """Reject symlinks and non-files. POSIX traversal is anchored with dir fds.

    Elsewhere, preflight every component and compare the opened file identity
    before reading. Artifact hashes detect changes, not malicious authorship.
    """
    current = base
    info = None
    for index, part in enumerate(parts):
        current = current / part
        info = current.lstat()
        reparse = getattr(info, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
        if stat.S_ISLNK(info.st_mode) or reparse:
            raise ValueError("symlinks and reparse points are not accepted")
        if index < len(parts) - 1 and not stat.S_ISDIR(info.st_mode):
            raise ValueError("intermediate path is not a directory")
    if info is None or not stat.S_ISREG(info.st_mode):
        raise ValueError("artifact must be a regular file")

    fd = None
    directory_fd = None
    try:
        anchored = os.open in os.supports_dir_fd and hasattr(os, "O_NOFOLLOW") and hasattr(os, "O_DIRECTORY")
        if anchored:
            directory_fd = os.open(base, os.O_RDONLY | os.O_DIRECTORY)
            for part in parts[:-1]:
                next_fd = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=directory_fd)
                os.close(directory_fd)
                directory_fd = next_fd
            fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | getattr(os, "O_NONBLOCK", 0), dir_fd=directory_fd)
        else:
            fd = os.open(current, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
        opened = os.fstat(fd)
        if not stat.S_ISREG(opened.st_mode) or (opened.st_dev, opened.st_ino) != (info.st_dev, info.st_ino):
            raise ValueError("artifact changed during inspection")
        digest = hashlib.sha256()
        with os.fdopen(fd, "rb") as stream:
            fd = None
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        return digest.hexdigest()
    finally:
        if fd is not None:
            os.close(fd)
        if directory_fd is not None:
            os.close(directory_fd)


def validate_report(data: Any, base_dir: Path, *, plan: Any = _NO_PLAN) -> dict[str, Any]:
    """Return a conservative summary. No files are created or changed."""
    issues: list[str] = []
    warnings: list[str] = []
    gaps: list[str] = []
    failures: list[str] = []
    counts = {status: 0 for status in sorted(STATUSES)}
    run_id = data.get("run_id") if isinstance(data, dict) and _nonblank(data.get("run_id")) else None

    def finish() -> dict[str, Any]:
        if issues:
            verdict = "INVALID"
        elif failures and gaps:
            verdict = "FAIL_WITH_GAPS"
        elif failures:
            verdict = "FAIL"
        elif gaps:
            verdict = "INCOMPLETE"
        else:
            verdict = "PASS"
        return {
            "run_id": run_id,
            "verdict": verdict,
            "exit_code": EXIT_CODES[verdict],
            "counts": counts,
            "product_failures": failures,
            "gaps": gaps,
            "issues": issues,
            "warnings": warnings,
            "assurance": ASSURANCE,
        }

    if not _object(data, "report", {"version", "run_id", "target", "scope", "checks", "artifacts", "cleanup"}, {"superseded_by"}, issues):
        return finish()
    if type(data.get("version")) is not int or data["version"] != 1:
        issues.append("report.version: expected integer 1")
    _text_fields(data, "report", {"run_id", "superseded_by"}, issues)
    if not identifier(data.get("run_id")):
        issues.append("report.run_id: expected a nonblank identifier without control characters")
    if "superseded_by" in data and _nonblank(data["superseded_by"]):
        gaps.append("Report is superseded; use the replacement evidence before a current-state conclusion")

    target = data.get("target")
    if _object(target, "target", {"environment", "build", "actor"}, set(), issues):
        _text_fields(target, "target", {"environment", "actor"}, issues)
        if "build" in target:
            if target["build"] is None:
                warnings.append("Build attribution is unverified; do not claim that a particular deployed fix or version was verified")
            elif not _nonblank(target["build"]):
                issues.append("target.build: expected a nonblank string or null")
    scope = data.get("scope")
    required_ids = []
    if _object(scope, "scope", {"goal", "basis", "exclusions"}, {"required_check_ids"}, issues):
        _text_fields(scope, "scope", {"goal", "basis"}, issues)
        _string_list(scope.get("exclusions"), "scope.exclusions", issues)
        if "required_check_ids" in scope:
            required_ids = _required_ids(scope["required_check_ids"], "scope.required_check_ids", issues)
        elif plan is _NO_PLAN:
            warnings.append("No required-check inventory supplied; completeness covers declared checks only, not all requirements")
    frozen_criteria = {}
    if plan is not _NO_PLAN:
        planned_ids, frozen_criteria = _plan_contract(plan, data, issues)
        required_ids = [*required_ids, *planned_ids]

    artifacts = data.get("artifacts")
    artifact_ids: set[str] = set()
    if not isinstance(artifacts, list):
        issues.append("artifacts: expected an array")
        artifacts = []
    for index, artifact in enumerate(artifacts):
        name = f"artifacts[{index}]"
        if not _object(artifact, name, {"id", "path", "sha256"}, set(), issues):
            continue
        _text_fields(artifact, name, {"id"}, issues)
        aid = artifact.get("id")
        if not identifier(aid):
            issues.append(f"{name}.id: invalid identifier")
        if _nonblank(aid):
            if aid in artifact_ids:
                issues.append(f"{name}.id: duplicate artifact ID")
            artifact_ids.add(aid)
        digest = artifact.get("sha256")
        if not isinstance(digest, str) or not re.fullmatch(r"[a-fA-F0-9]{64}", digest):
            issues.append(f"{name}.sha256: expected 64 hexadecimal characters")
            continue
        try:
            parts = _artifact_parts(artifact.get("path"))
            observed = _digest_artifact(Path(base_dir).resolve(strict=True), parts)
            if observed != digest.lower():
                issues.append(f"{name}: SHA-256 mismatch")
        except (OSError, ValueError, RuntimeError) as error:
            # Avoid leaking OS exception paths or file contents in shareable output.
            message = str(error) if isinstance(error, ValueError) else type(error).__name__
            issues.append(f"{name}: artifact unavailable or unsafe ({message})")

    checks = data.get("checks")
    if not isinstance(checks, list) or not checks:
        issues.append("checks: expected a nonempty array; zero checks cannot establish PASS")
        checks = []
    check_ids: set[str] = set()
    for index, check in enumerate(checks):
        name = f"checks[{index}]"
        if not _object(check, name, {"id", "expectation", "basis", "status", "evidence_refs"}, {"observation", "reason", "reproducibility"}, issues):
            continue
        _text_fields(check, name, {"id", "expectation", "basis", "observation", "reason"}, issues)
        cid = check.get("id")
        if not identifier(cid):
            issues.append(f"{name}.id: invalid identifier")
        label = cid if _nonblank(cid) else name
        if _nonblank(cid):
            if cid in check_ids:
                issues.append(f"{name}.id: duplicate check ID")
            check_ids.add(cid)
            if cid in frozen_criteria:
                for field in ("expectation", "basis"):
                    if check.get(field) != frozen_criteria[cid].get(field):
                        issues.append(f"Check {cid!r}: {field} does not match the frozen plan")
        status_value = check.get("status")
        if not isinstance(status_value, str) or status_value not in STATUSES:
            issues.append(f"{name}.status: invalid status")
        else:
            counts[status_value] += 1
            if status_value == "FAIL":
                failures.append(label)
            if status_value in {"BLOCKED", "INCONCLUSIVE", "NOT_RUN"}:
                gaps.append(f"{label}: {status_value}")
                if not _nonblank(check.get("reason")):
                    issues.append(f"{name}.reason: required for an incomplete check")
            elif not _nonblank(check.get("observation")):
                issues.append(f"{name}.observation: required for PASS/FAIL")
        refs = check.get("evidence_refs")
        if _string_list(refs, f"{name}.evidence_refs", issues, unique=True):
            if status_value in ("PASS", "FAIL") and not refs:
                issues.append(f"{name}.evidence_refs: PASS/FAIL requires evidence")
            for ref in refs:
                if ref not in artifact_ids:
                    issues.append(f"{name}.evidence_refs: unknown artifact ID {ref!r}")
        if "reproducibility" in check:
            value = check["reproducibility"]
            if not isinstance(value, str) or value not in {"single_observation", "replayed", "not_applicable"}:
                issues.append(f"{name}.reproducibility: invalid value")

    for cid in dict.fromkeys(required_ids):
        if cid not in check_ids:
            gaps.append(f"Required check {cid}: missing from report")

    cleanup = data.get("cleanup")
    if _object(cleanup, "cleanup", {"status", "notes"}, set(), issues):
        _text_fields(cleanup, "cleanup", {"notes"}, issues)
        status_value = cleanup.get("status")
        if not isinstance(status_value, str) or status_value not in CLEANUP:
            issues.append("cleanup.status: invalid status")
        elif status_value in {"pending", "failed"}:
            gaps.append(f"Cleanup {status_value}; no complete-run PASS")
    return finish()


def _compare_snapshot(previous: dict, current: dict, result: dict) -> None:
    """Compare two independently validated snapshots of the same ongoing run."""
    issues = result["issues"]
    if previous["run_id"] != current["run_id"] or previous["target"] != current["target"]:
        issues.append("Previous snapshot: different run or target; do not merge attempts")
        return
    if "superseded_by" in previous:
        issues.append("Previous snapshot: superseded; use a current snapshot of this run")
        return

    if previous["cleanup"]["status"] != "not_needed" and current["cleanup"]["status"] == "not_needed":
        issues.append("Cleanup obligation removed; retain its status or verify restoration")

    prior = {c["id"]: c for c in previous["checks"]}
    latest = {c["id"]: c for c in current["checks"]}
    before = {a["id"]: a["sha256"].lower() for a in previous["artifacts"]}
    after = {a["id"]: a["sha256"].lower() for a in current["artifacts"]}
    required = previous["scope"].get("required_check_ids", [])
    for cid in dict.fromkeys([*prior, *required]):
        old, new = prior.get(cid), latest.get(cid)
        if new is None:
            # Carry the obligation in the report itself, not just this CLI invocation.
            if old:
                issues.append(f"{cid}: prior {old['status']} check missing from current report")
            elif cid not in current["scope"].get("required_check_ids", []):
                issues.append(f"{cid}: prior required ID removed without a result")
            continue
        if not old:
            continue
        if any(old[key] != new[key] for key in ("expectation", "basis")):
            issues.append(f"{cid}: criterion changed since the previous snapshot")
        if old["status"] == "FAIL":
            if new["status"] != "FAIL":
                issues.append(f"{cid}: prior FAIL replaced; record the retry separately")
            if not {before[r] for r in old["evidence_refs"]} <= {after[r] for r in new["evidence_refs"]}:
                issues.append(f"{cid}: prior failure evidence no longer attached")


def check_file(path: Path, *, plan_path: Path | None = None,
               previous_path: Path | None = None) -> dict[str, Any]:
    try:
        data = load_json(path)
    except (OSError, ValueError, UnicodeError, RecursionError) as error:
        result = validate_report(None, path.parent)
        result["issues"] = [f"Report could not be read as strict UTF-8 JSON ({type(error).__name__})"]
        return result
    plan = _NO_PLAN
    if plan_path is not None:
        try:
            plan = load_json(plan_path)
        except (OSError, ValueError, UnicodeError, RecursionError) as error:
            result = validate_report(data, path.parent, plan=None)
            result["issues"].append(f"Plan could not be read as strict UTF-8 JSON ({type(error).__name__})")
            return result
    result = validate_report(data, path.parent, plan=plan)
    if previous_path is None or result["issues"]:
        return result
    try:
        if path.samefile(previous_path):
            raise ValueError("Comparison requires a separate snapshot")
        previous = load_json(previous_path)
        earlier = validate_report(previous, previous_path.parent)
        if earlier["issues"]:
            result["issues"].extend("Previous snapshot: " + issue for issue in earlier["issues"])
        else:
            _compare_snapshot(previous, data, result)
    except (OSError, ValueError, UnicodeError, RecursionError) as error:
        result["issues"].append(f"Need a distinct readable previous snapshot ({type(error).__name__})")
    if result["issues"]:
        result["verdict"] = "INVALID"
        result["exit_code"] = EXIT_CODES["INVALID"]
    return result


class _Parser(argparse.ArgumentParser):
    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        self.exit(3, f"{self.prog}: error: {message}\n")


def main(argv: list[str] | None = None) -> int:
    # Keep human-readable results portable across Windows console/code-page settings.
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', newline='\n')
    parser = _Parser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True, parser_class=_Parser)
    check = commands.add_parser("check", help="Read-only validation of a v1 report and its referenced artifacts")
    check.add_argument("path", type=Path)
    check.add_argument("--plan", type=Path, help="Compare this run with a separate pre-run v1 check inventory")
    check.add_argument("--previous", type=Path, help="Require continuity with a separate earlier snapshot of this run")
    check.add_argument("--format", choices=("json", "text"), default="text")
    args = parser.parse_args(argv)
    result = check_file(args.path, plan_path=args.plan, previous_path=args.previous)
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=True, indent=2))
    else:
        print(f"{result['verdict']} — {terminal(result['run_id'] or 'unreadable run')}")
        print("Checks: " + ", ".join(f"{key}={value}" for key, value in result["counts"].items()))
        for category in ("product_failures", "gaps", "issues", "warnings"):
            for item in result[category]:
                print(f"{category}: {terminal(item)}")
        print(result["assurance"])
    return result["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
