#!/usr/bin/env python3
"""Build Editroom's Simplified Chinese Localizable.strings.

`zh-Hans.json` is the source of truth: keys are the English strings the app
looks up, values are their Simplified Chinese translations. Edit the JSON, then
run this script to regenerate both `Editroom/zh-Hans.lproj/Localizable.strings`
and the identity English table in `Editroom/en.lproj/Localizable.strings`.

    python3 scripts/localization/build_strings.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SOURCE = HERE / "zh-Hans.json"
OUT_STRINGS = ROOT / "Editroom" / "zh-Hans.lproj" / "Localizable.strings"
OUT_EN_STRINGS = ROOT / "Editroom" / "en.lproj" / "Localizable.strings"


def load(path: Path) -> dict[str, str]:
    with path.open(encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise SystemExit(f"{path}: expected an object of string pairs")
    for key, value in data.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise SystemExit(f"{path}: non-string entry {key!r}: {value!r}")
    return data


def escape(s: str) -> str:
    return (
        s.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", "\\n")
        .replace("\r", "\\r")
        .replace("\t", "\\t")
    )


def main() -> int:
    mapping = load(SOURCE)

    # A key's {0}-style placeholders must survive translation, and explicit
    # line breaks must not be lost. Brand names and units may stay English.
    problems = []
    for key, value in mapping.items():
        if sorted(re.findall(r"\{\d+\}", key)) != sorted(re.findall(r"\{\d+\}", value)):
            problems.append(f"placeholders differ: {key!r} -> {value!r}")
        if key.count("\n") != value.count("\n"):
            problems.append(f"newlines differ: {key!r} -> {value!r}")
    if problems:
        print("WARNING: translation placeholders/newlines need review:", file=sys.stderr)
        for problem in problems:
            print("  " + problem, file=sys.stderr)

    lines = [
        "/* Editroom 简体中文（zh-Hans）",
        " *",
        " * 由 scripts/localization/build_strings.py 从 zh-Hans.json 生成。",
        " * 英文键是源码中的原始字符串；占位符 {0}、{1} 等由 L() 替换。",
        " */",
        "",
    ]
    for key in sorted(mapping):
        lines.append(f'"{escape(key)}" = "{escape(mapping[key])}";')
    lines.append("")
    OUT_STRINGS.parent.mkdir(parents=True, exist_ok=True)
    OUT_STRINGS.write_text("\n".join(lines), encoding="utf-8")

    en_lines = [
        "/* English is the development language; these entries keep the bundled",
        " * localization complete when the system language is English. */",
        "",
    ]
    for key in sorted(mapping):
        en_lines.append(f'"{escape(key)}" = "{escape(key)}";')
    en_lines.append("")
    OUT_EN_STRINGS.parent.mkdir(parents=True, exist_ok=True)
    OUT_EN_STRINGS.write_text("\n".join(en_lines), encoding="utf-8")

    print(f"wrote {OUT_STRINGS} ({len(mapping)} entries)")
    print(f"wrote {OUT_EN_STRINGS} ({len(mapping)} entries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
