#!/usr/bin/env python3
"""Render compact SVG anchor pairs and hide expected results from reviewers."""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path


COLORS = {
    "plain": ("#f4f4f4", "#d7d7d7", "#444444", "#777777", "#b5b5b5"),
    "balanced": ("#f6f8fb", "#ffffff", "#172033", "#2563eb", "#dbe7ff"),
    "overdesigned": ("#170f2b", "#2d1754", "#f4ddff", "#ff47c8", "#6a2fb5"),
}


def rect(x: int, y: int, w: int, h: int, fill: str, stroke: str = "none", sw: int = 1) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def text(x: int, y: int, value: str, fill: str, size: int = 18, weight: int = 400) -> str:
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="Segoe UI,Arial" font-size="{size}" font-weight="{weight}">{html.escape(value)}</text>'


def operational(style: str) -> str:
    bg, panel, ink, accent, muted = COLORS[style]
    out = [rect(0, 0, 1200, 700, bg), text(42, 58, "Credential Operations", ink, 28, 700)]
    if style == "overdesigned":
        out += [text(42, 96, "THE FUTURE OF ACCESS", accent, 42, 800), rect(35, 125, 1130, 440, panel, accent, 4)]
        y = 190
    else:
        out += [text(42, 88, "Select target → verify identity → commit", muted, 16), rect(35, 112, 1130, 470, panel, muted, 1)]
        y = 155
    out += [
        text(62, y, "Target server", ink, 17, 600), rect(62, y + 18, 760, 46, "#ffffff", muted),
        text(62, y + 105, "Username", ink, 17, 600), rect(62, y + 125, 360, 46, "#ffffff", muted),
        text(445, y + 105, "Password", ink, 17, 600), rect(445, y + 125, 377, 46, "#ffffff", muted),
        text(62, y + 220, "☑ Automatically clear after next sign-in", ink, 17),
    ]
    if style == "overdesigned":
        out += [rect(900, 625, 250, 64, accent), text(958, 665, "EXECUTE", "#ffffff", 19, 700)]
    else:
        out += [
            rect(62, y + 290, 230, 54, "#fff2f2", "#d75b5b"), text(88, y + 324, "Clear credentials", "#9f2222", 17, 600),
            rect(860, y + 290, 250, 54, accent), text(914, y + 324, "Save and connect", "#ffffff", 17, 700),
            rect(35, 610, 1130, 50, muted), text(58, 642, "Status  Ready", ink, 16, 600),
        ]
    return "".join(out)


def editor(style: str) -> str:
    bg, panel, ink, accent, muted = COLORS[style]
    header = 150 if style == "overdesigned" else 86
    out = [rect(0, 0, 1200, 700, bg), rect(0, 0, 1200, header, "#111111")]
    out += [text(28, 38, "SHIFT-8", "#ffffff", 19, 700)]
    if style == "overdesigned":
        out += [text(28, 103, "A NEW DIMENSION OF WRITING", accent, 34, 800)]
    else:
        out += [text(190, 38, "Open   Save   Export", "#dddddd", 16)]
    top = header + 10
    if style == "plain":
        out += [rect(15, top, 500, 525, "#171717", muted, 3), rect(530, top, 655, 525, "#ffffff", muted, 3)]
    else:
        out += [rect(15, top, 500, 525, panel, "#222222"), rect(530, top, 655, 525, "#ffffff", "#222222")]
    out += [
        rect(15, top, 500, 34, "#222222"), text(32, top + 23, "01  SOURCE", "#ffffff", 14, 700),
        rect(530, top, 655, 34, "#222222"), text(548, top + 23, "02  RENDER", "#ffffff", 14, 700),
        text(52, top + 85, "# Draft", ink if style != "plain" else "#eeeeee", 19, 600),
        text(52, top + 122, "Write a focused document…", ink if style != "plain" else "#eeeeee", 17),
        text(680, top + 150, "Draft", "#222222", 30, 700),
        text(680, top + 195, "A quiet rendered reading surface.", "#333333", 18),
    ]
    return "".join(out)


def data_product(style: str) -> str:
    bg, panel, ink, accent, muted = COLORS[style]
    out = [rect(0, 0, 1200, 700, bg), rect(0, 0, 190, 700, "#18212f"), text(28, 48, "OPS", "#ffffff", 24, 700)]
    out += [text(220, 58, "Incident Queue", ink, 28, 700)]
    if style == "overdesigned":
        for i in range(4):
            out += [rect(220 + i * 230, 100, 205, 130, panel, accent, 3), text(245 + i * 230, 150, str(42 + i), accent, 38, 800)]
        table_y = 290
    else:
        out += [rect(220, 92, 945, 62, panel, muted), text(245, 130, "Filters: Open · Critical · Owner", ink, 16)]
        table_y = 180
    out += [rect(220, table_y, 945, 445, panel, muted), rect(220, table_y, 945, 48, muted)]
    headers = ["ID", "Severity", "Service", "Owner", "Updated"]
    for i, label in enumerate(headers):
        out += [text(245 + i * 175, table_y + 31, label, ink, 15, 700)]
    for row in range(6):
        y = table_y + 78 + row * 53
        out += [text(245, y, f"INC-{1040 + row}", ink, 15), text(420, y, "Critical" if row < 2 else "Normal", "#b42318" if row < 2 else ink, 15, 600), text(595, y, "Payments", ink, 15), text(770, y, "Team A", ink, 15), text(945, y, "4 min", ink, 15)]
    if style != "overdesigned":
        out += [rect(930, 92, 235, 62, accent), text(970, 130, "Resolve selected", "#ffffff", 16, 700)]
    return "".join(out)


def brand(style: str) -> str:
    bg, panel, ink, accent, muted = COLORS[style]
    out = [rect(0, 0, 1200, 700, bg), text(45, 52, "Northstar", ink, 22, 700)]
    if style == "overdesigned":
        out += [rect(0, 85, 1200, 500, panel), text(90, 205, "UNLOCK THE IMPOSSIBLE", "#5b3f79", 58, 900), rect(520, 145, 430, 105, "#170f2b"), text(92, 265, "A revolutionary platform for everything.", "#5b3f79", 20), rect(90, 320, 280, 64, accent), text(165, 361, "GET STARTED", "#ffffff", 18, 700)]
    elif style == "plain":
        out += [text(210, 190, "Build better products, faster", ink, 46, 700), text(290, 245, "One platform for modern teams.", muted, 20), rect(440, 285, 300, 58, accent), text(527, 322, "Start now", "#ffffff", 18, 700)]
        for i in range(3):
            out += [rect(115 + i * 340, 430, 300, 150, panel, muted), text(145 + i * 340, 475, f"Feature {i + 1}", ink, 20, 700)]
    else:
        out += [text(70, 170, "Turn evidence into", ink, 46, 800), text(70, 226, "defensible decisions.", ink, 46, 800), text(72, 282, "Trace every recommendation to observed behavior.", muted, 20), rect(72, 330, 245, 58, accent), text(117, 367, "Inspect the workflow", "#ffffff", 18, 700), rect(700, 125, 420, 350, panel, muted), text(735, 180, "Evidence trail", ink, 20, 700), text(735, 230, "Runtime → finding → decision", accent, 18, 600)]
    return "".join(out)


RENDERERS = {
    "operational_tool": operational,
    "editor_workspace": editor,
    "data_product": data_product,
    "brand_surface": brand,
}


def svg(product_type: str, style: str) -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="700" viewBox="0 0 1200 700">{RENDERERS[product_type](style)}</svg>'


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("anchors", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        data = json.loads(args.anchors.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ANCHOR_PREP_FAIL: {exc}")
        return 1
    if data.get("schema_version") != "1.0" or len(data.get("cases", [])) != 12:
        print("ANCHOR_PREP_FAIL: expected 12 cases")
        return 1
    args.output.mkdir(parents=True, exist_ok=True)
    packets = []
    private = []
    for case in data["cases"]:
        case_dir = args.output / case["case_id"]
        case_dir.mkdir(parents=True, exist_ok=True)
        left = case_dir / "A.svg"
        right = case_dir / "B.svg"
        left.write_text(svg(case["product_type"], case["left_style"]), encoding="utf-8")
        right.write_text(svg(case["product_type"], case["right_style"]), encoding="utf-8")
        packets.append({
            "case_id": case["case_id"],
            "product_type": case["product_type"],
            "task": case["task"],
            "candidate_A": str(left),
            "candidate_B": str(right),
        })
        private.append({
            "case_id": case["case_id"],
            "expected_winner": case["expected_winner"],
            "hard_defect": case["hard_defect"],
        })
    (args.output / "reviewer-packets.json").write_text(
        json.dumps({"schema_version": "1.0", "cases": packets}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (args.output / "private-answers.json").write_text(
        json.dumps({"schema_version": "1.0", "cases": private}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print("ANCHOR_PREP_PASS")
    print("cases=12")
    return 0


if __name__ == "__main__":
    sys.exit(main())
