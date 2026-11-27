"""Command-line interface for building and verifying the MIDI files."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .builder import build_all, duration_seconds, load_arrangement
from .verify import verify_all

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ARRANGEMENT = REPO_ROOT / "songs/half-moon-run/full-circle/transcription/arrangement.yaml"
DEFAULT_OUTPUT = REPO_ROOT / "songs/half-moon-run/full-circle/midi"


def _display_path(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def _add_common(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--arrangement",
        type=Path,
        default=DEFAULT_ARRANGEMENT,
        help=f"arrangement YAML (default: {DEFAULT_ARRANGEMENT})",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"MIDI output directory (default: {DEFAULT_OUTPUT})",
    )
    parser.add_argument(
        "--variant",
        action="append",
        default=None,
        help="build/verify only this variant (repeatable)",
    )


def _selected_variants(arrangement, requested: list[str] | None) -> list[str] | None:
    if not requested:
        return None
    unknown = sorted(set(requested) - set(arrangement.variants))
    if unknown:
        print(f"error: unknown variant(s): {', '.join(unknown)}", file=sys.stderr)
        print(f"available: {', '.join(arrangement.variants)}", file=sys.stderr)
        raise SystemExit(2)
    return requested


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="webfishing-midi",
        description="Build and verify Webfishing guitar MIDI files.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    build_parser = subparsers.add_parser("build", help="generate .mid files")
    _add_common(build_parser)
    verify_parser = subparsers.add_parser("verify", help="verify generated .mid files")
    _add_common(verify_parser)

    args = parser.parse_args(argv)
    try:
        arrangement = load_arrangement(args.arrangement)
    except Exception as exc:  # noqa: BLE001 - show a useful CLI error
        print(f"error: {exc}", file=sys.stderr)
        return 2

    variants = _selected_variants(arrangement, args.variant)

    if args.command == "build":
        try:
            built = build_all(arrangement, args.output, variants)
        except Exception as exc:  # noqa: BLE001
            print(f"error: {exc}", file=sys.stderr)
            return 2
        for path, expanded in built:
            print(
                f"built {_display_path(path)}: "
                f"{expanded.total_bars} bars, {len(expanded.notes)} notes, "
                f"{duration_seconds(expanded):.1f}s, {len(expanded.markers)} markers"
            )
        return 0

    results = verify_all(arrangement, args.output, variants)
    failures = 0
    for result in results:
        status = "OK" if result.ok else "FAIL"
        print(
            f"[{status}] {_display_path(result.path)}: "
            f"{result.bars} bars, {result.notes} notes, "
            f"{result.duration:.1f}s, {result.markers} markers, "
            f"max polyphony {result.max_polyphony}"
        )
        for warning in result.warnings:
            print(f"  warning: {warning}")
        for error in result.errors:
            print(f"  error: {error}")
        if not result.ok:
            failures += 1
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
