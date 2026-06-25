#!/usr/bin/env python3
"""Unit tests for the fixed visual-direction response renderer."""

from __future__ import annotations

import unittest
from pathlib import Path

from render_visual_directions import render
from test_validator import valid_artifact


class RendererTests(unittest.TestCase):
    def test_exact_section_order(self) -> None:
        output = render(valid_artifact(), Path("validated.json"))
        headings = [
            line for line in output.splitlines()
            if line.startswith("## ")
        ]
        self.assertEqual(
            headings,
            ["## Direction A", "## Direction B", "## Selection"],
        )
        self.assertIn("VISUAL_DIRECTIONS_PASS", output)


if __name__ == "__main__":
    unittest.main()
