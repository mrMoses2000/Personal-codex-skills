#!/usr/bin/env python3
"""Rank candidate texts with llm-verifier or estimate tournament cost."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any


DEFAULT_SOURCE = Path("/Users/mosesvasilenko/llm-as-a-verifier")
DEFAULT_CRITERIA = {
    "Task success": (
        "Does the candidate correctly and completely solve the stated task?"
    ),
    "Empirical support": (
        "Is the claimed result supported by raw observed evidence rather than "
        "the candidate's self-assessment?"
    ),
    "Constraints and compatibility": (
        "Does the candidate preserve explicit constraints, existing contracts, "
        "and relevant compatibility requirements?"
    ),
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Select the strongest candidate with llm-verifier."
    )
    parser.add_argument("input", help="JSON payload path, or - for stdin")
    parser.add_argument("--output", help="Write result JSON to this path")
    parser.add_argument(
        "--source",
        help="Path to an llm-as-a-verifier checkout if the package is not installed",
    )
    parser.add_argument(
        "--estimate",
        action="store_true",
        help="Estimate directed comparisons and verifier calls without an API request",
    )
    return parser.parse_args()


def read_payload(path: str) -> dict[str, Any]:
    try:
        raw = sys.stdin.read() if path == "-" else Path(path).read_text()
        payload = json.loads(raw)
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Cannot read JSON payload: {exc}") from exc
    if not isinstance(payload, dict):
        raise SystemExit("Payload must be a JSON object")
    return payload


def validate_payload(payload: dict[str, Any]) -> tuple[str, list[str], Any, int, int, int]:
    problem = payload.get("problem")
    candidates = payload.get("candidates")
    if not isinstance(problem, str) or not problem.strip():
        raise SystemExit("'problem' must be a non-empty string")
    if not isinstance(candidates, list) or len(candidates) < 2:
        raise SystemExit("'candidates' must contain at least two strings")
    if not all(isinstance(item, str) and item.strip() for item in candidates):
        raise SystemExit("Every candidate must be a non-empty string")

    criteria = payload.get("criteria", DEFAULT_CRITERIA)
    if not isinstance(criteria, (str, dict, list)):
        raise SystemExit("'criteria' must be a path/name, object, or list")

    n_evaluations = payload.get("n_evaluations", 1)
    pivots = payload.get("pivots", min(2, len(candidates)))
    seed = payload.get("seed", 0)
    for name, value, minimum in (
        ("n_evaluations", n_evaluations, 1),
        ("pivots", pivots, 1),
        ("seed", seed, 0),
    ):
        if not isinstance(value, int) or isinstance(value, bool) or value < minimum:
            raise SystemExit(f"'{name}' must be an integer >= {minimum}")
    return problem, candidates, criteria, n_evaluations, pivots, seed


def criterion_count(criteria: Any) -> int | None:
    if isinstance(criteria, dict):
        return len(criteria)
    if isinstance(criteria, list):
        return len(criteria)
    return None


def estimate(candidates: list[str], criteria: Any, n_evaluations: int, pivots: int) -> dict[str, Any]:
    n = len(candidates)
    k = min(pivots, n)
    directed = n + k * (n - k) + (k * (k - 1)) // 2
    count = criterion_count(criteria)
    return {
        "n_candidates": n,
        "pivots": k,
        "directed_comparisons": directed,
        "criteria_count": count,
        "n_evaluations": n_evaluations,
        "estimated_verifier_calls": (
            directed * count * n_evaluations if count is not None else None
        ),
    }


def import_verifier(source_arg: str | None):
    try:
        import llm_verifier  # type: ignore

        return llm_verifier
    except ModuleNotFoundError as first_error:
        configured = source_arg or os.environ.get("LLM_VERIFIER_SOURCE")
        source = Path(configured).expanduser() if configured else DEFAULT_SOURCE
        if not (source / "llm_verifier" / "__init__.py").is_file():
            raise SystemExit(
                "llm_verifier is not installed and no source checkout was found. "
                "Install it or pass --source /path/to/llm-as-a-verifier."
            ) from first_error
        sys.path.insert(0, str(source))
        try:
            import llm_verifier  # type: ignore

            return llm_verifier
        except ModuleNotFoundError as exc:
            raise SystemExit(
                f"Could not import llm_verifier from {source}: missing dependency {exc.name!r}. "
                f"Run: python3 -m pip install -e {source}"
            ) from exc


def write_result(result: dict[str, Any], output: str | None) -> None:
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if output:
        Path(output).write_text(text)
    else:
        sys.stdout.write(text)


def main() -> None:
    args = parse_args()
    payload = read_payload(args.input)
    problem, candidates, criteria, n_evaluations, pivots, seed = validate_payload(payload)

    cost = estimate(candidates, criteria, n_evaluations, pivots)
    if args.estimate:
        write_result(cost, args.output)
        return

    llm_verifier = import_verifier(args.source)
    kwargs: dict[str, Any] = {
        "problem": problem,
        "candidates": candidates,
        "criteria": criteria,
        "ground_truth_note": payload.get(
            "ground_truth_note",
            "Trust raw observed evidence over a candidate's self-assessment.",
        ),
        "n_evaluations": n_evaluations,
        "pivots": pivots,
        "seed": seed,
        "progress": False,
        "on_error": payload.get("on_error", "raise"),
    }
    for key in ("model", "cache", "max_workers"):
        if key in payload:
            kwargs[key] = payload[key]

    selection = llm_verifier.select(**kwargs)
    output = {
        "index": selection.index,
        "best": selection.best,
        "ranking": selection.ranking,
        "scores": selection.scores,
        "n_comparisons": selection.n_comparisons,
        "criteria": selection.criteria,
        "token_usage": llm_verifier.token_usage(),
        "estimate": cost,
    }
    write_result(output, args.output)


if __name__ == "__main__":
    main()
