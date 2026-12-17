#!/usr/bin/env python3
"""Validate a learning document against the learn-new-tech template.

Usage:
    python check_learning_doc.py <path-to-document> [--strict]

Checks:
- required H2 sections and order
- 整体架构 / 子特性描述 under 技术总览
- problem table columns in 技术总览
- each feature has 设计原理 and 实现原理
- internal [[#heading]] links resolve
- code fences balanced
- references section is not empty
- optional warnings for missing applicability / code-learning subsections

Exit code 1 on errors; with --strict, warnings also fail.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_H2 = ["背景", "技术总览", "常见误区", "代码学习", "参考链接"]
REQUIRED_H3 = ["整体架构", "子特性描述"]
TABLE_REQUIRED = ["问题", "具体表现", "传统做法", "特性", "章节"]
SKIP_FEATURE_WORDS = ["汇总", "边界", "与相邻"]


def normalize_heading(text: str) -> str:
    """Remove leading numbering such as '1. ' or '2.3 '."""
    return re.sub(r"^\d+(?:\.\d+)*[.、]\s*", "", text).strip()


def parse_headings(lines: list[str]) -> tuple[list[tuple[int, int, str]], bool]:
    """Return (line_no, level, text) and whether code fences are balanced."""
    headings: list[tuple[int, int, str]] = []
    in_fence = False
    fence_count = 0
    for line_no, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            fence_count += 1
            continue
        if in_fence:
            continue
        match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if match:
            headings.append((line_no, len(match.group(1)), match.group(2).strip()))
    return headings, fence_count % 2 == 0


def find_heading(
    headings: list[tuple[int, int, str]], level: int, name: str
) -> tuple[int, int, str] | None:
    for heading in headings:
        if heading[1] == level and normalize_heading(heading[2]) == name:
            return heading
    return None


def section_bounds(
    headings: list[tuple[int, int, str]], index: int, total_lines: int
) -> tuple[int, int]:
    """Return [start_line, end_line) for the heading at headings[index]."""
    start = headings[index][0]
    level = headings[index][1]
    end = total_lines + 1
    for line_no, other_level, _ in headings[index + 1 :]:
        if other_level <= level:
            end = line_no
            break
    return start, end


def section_text(lines: list[str], start: int, end: int) -> str:
    """1-indexed start/end, end exclusive."""
    return "\n".join(lines[start - 1 : end - 1])


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a learning document.")
    parser.add_argument("path", help="Markdown file to validate")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    parser.add_argument("--quiet", action="store_true", help="Only print problems")
    args = parser.parse_args()

    path = Path(args.path)
    if not path.is_file():
        print(f"ERROR: file not found: {path}")
        return 1

    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    headings, fences_balanced = parse_headings(lines)

    errors: list[str] = []
    warnings: list[str] = []

    # 1. Required H2 sections and order.
    h2_positions: dict[str, int] = {}
    for name in REQUIRED_H2:
        found = find_heading(headings, 2, name)
        if found is None:
            errors.append(f"missing H2 section: ## {name}")
        else:
            h2_positions[name] = found[0]

    ordered = [h2_positions[name] for name in REQUIRED_H2 if name in h2_positions]
    if ordered != sorted(ordered):
        errors.append("H2 sections are not in template order: " + " -> ".join(REQUIRED_H2))

    # 2. 整体架构 / 子特性描述 under 技术总览.
    overview = find_heading(headings, 2, "技术总览")
    if overview is not None:
        overview_index = headings.index(overview)
        start, end = section_bounds(headings, overview_index, len(lines))
        for name in REQUIRED_H3:
            found = None
            for heading in headings:
                if start <= heading[0] < end and heading[1] == 3:
                    if normalize_heading(heading[2]) == name:
                        found = heading
                        break
            if found is None:
                errors.append(f"missing H3 under 技术总览: ### {name}")

    # 3. Problem table columns in 技术总览.
    if overview is not None:
        overview_index = headings.index(overview)
        start, end = section_bounds(headings, overview_index, len(lines))
        table_header = None
        for line_no in range(start, end):
            line = lines[line_no - 1].strip()
            if line.startswith("|") and "问题" in line and "具体表现" in line:
                table_header = line
                break
        if table_header is None:
            errors.append("no problem table found in 技术总览 (need header with 问题 and 具体表现)")
        else:
            cells = [cell.strip() for cell in table_header.strip("|").split("|")]
            joined = " | ".join(cells)
            for required in TABLE_REQUIRED:
                if required not in joined:
                    errors.append(f"problem table missing column containing: {required}")

        overview_text = section_text(lines, start, end)
        if "适用" not in overview_text and "适合" not in overview_text:
            warnings.append("技术总览 does not mention 适用/适合场景")
        if (
            "不适用" not in overview_text
            and "不适合" not in overview_text
            and "局限" not in overview_text
        ):
            warnings.append("技术总览 does not mention 不适用/局限场景")

    # 4. Each H4 under 子特性描述 needs 设计原理 and 实现原理.
    features = find_heading(headings, 3, "子特性描述")
    if features is not None:
        features_index = headings.index(features)
        start, end = section_bounds(headings, features_index, len(lines))
        feature_headings = [
            heading for heading in headings if start <= heading[0] < end and heading[1] == 4
        ]
        if not feature_headings:
            errors.append("子特性描述 has no level-4 feature sections")
        for heading in feature_headings:
            line_no, _, title = heading
            if any(word in title for word in SKIP_FEATURE_WORDS):
                continue
            feature_index = headings.index(heading)
            f_start, f_end = section_bounds(headings, feature_index, len(lines))
            body = section_text(lines, f_start, f_end)
            if "设计原理" not in body:
                errors.append(f"feature lacks 设计原理: {title} (line {line_no})")
            if "实现原理" not in body:
                errors.append(f"feature lacks 实现原理: {title} (line {line_no})")

    # 5. Internal wikilinks resolve to headings.
    heading_texts = {heading[2] for heading in headings}
    for line_no, line in enumerate(lines, 1):
        for match in re.finditer(r"\[\[#([^\]]+?)\]\]", line):
            raw = match.group(1)
            target = raw.split("|")[0].strip().rstrip("\\").strip()
            if target not in heading_texts:
                errors.append(f"broken internal link at line {line_no}: [[#{raw}]]")

    # 6. Code fences.
    if not fences_balanced:
        errors.append("unbalanced code fences (``` count is odd)")

    # 7. References section not empty.
    refs = find_heading(headings, 2, "参考链接")
    if refs is not None:
        refs_index = headings.index(refs)
        start, end = section_bounds(headings, refs_index, len(lines))
        body = section_text(lines, start, end)
        if not re.search(r"https?://|\[\[|\[[^\]]+\]\(", body):
            errors.append("参考链接 section has no links")

    # 8. Code-learning subsections (warnings only).
    code = find_heading(headings, 2, "代码学习")
    if code is not None:
        code_index = headings.index(code)
        start, end = section_bounds(headings, code_index, len(lines))
        subheads = {
            normalize_heading(heading[2])
            for heading in headings
            if start <= heading[0] < end and heading[1] == 3
        }
        for required in ["参数与代码入口", "观测", "调试"]:
            if not any(required in subhead for subhead in subheads):
                warnings.append(f"代码学习 missing subsection: {required}")

    # 9. Unfinished placeholders.
    for line_no, line in enumerate(lines, 1):
        if re.search(r"\bTODO\b|待补充|\[TODO", line):
            warnings.append(f"unfinished placeholder at line {line_no}: {line.strip()[:80]}")

    # Report.
    problems = errors + (warnings if args.strict else [])
    if not args.quiet or problems:
        print(f"checked: {path}")
        print(f"headings: {len(headings)}")
        for error in errors:
            print(f"ERROR: {error}")
        for warning in warnings:
            print(f"WARN:  {warning}")
        if not errors and not warnings:
            print("OK: structure, table, feature principles, links, fences, references")
        elif not errors:
            print(f"OK with {len(warnings)} warning(s)")

    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
