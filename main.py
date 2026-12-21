"""Locale match checks for locale identifiers (python, single file, no dependencies)"""
import argparse
import json
import sys


def norm(tag):
    return tag.strip().replace("_", "-").lower()


def match(requested, available):
    """Return (kind, chosen) where kind is exact, language or none."""
    wanted = norm(requested)
    table = {norm(t): t.strip() for t in available}
    if wanted in table:
        return "exact", table[wanted]
    language = wanted.split("-")[0]
    for key in sorted(table):
        if key.split("-")[0] == language:
            return "language", table[key]
    return "none", None


def check(lines):
    """Each line reads `requested: available1, available2, ...`."""
    findings = []
    for number, line in enumerate(lines, 1):
        if ":" not in line:
            continue
        requested, _, rest = line.partition(":")
        available = [t for t in rest.split(",") if t.strip()]
        kind, chosen = match(requested, available)
        if kind == "exact":
            continue
        message = (f"{requested.strip()} falls back to {chosen}" if kind == "language"
                   else f"{requested.strip()} has no match among {len(available)} available locales")
        findings.append({"line": number, "requested": requested.strip(), "match": kind, "fallback": chosen, "message": message})
    return findings


def run(args: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="quzok", description="Match requested locales against available ones.")
    parser.add_argument("path")
    try:
        opts = parser.parse_args(args)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else 2
    try:
        with open(opts.path, encoding="utf-8") as handle:
            lines = handle.read().splitlines()
    except (OSError, UnicodeDecodeError) as exc:
        print(f"quzok: cannot read {opts.path}: {exc}", file=sys.stderr)
        return 2
    findings = check(lines)
    for item in findings:
        print(f"line {item['line']}: {item['message']}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
