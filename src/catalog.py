"""Floor 1 input for H0 (CAG): the raw call catalogue rendered as text.

Decision 1A (2026-09-25): raw cell values, both competitive sheets, no parsing.
Change 2026-11-26 (D10): a date the sheet shows only to the month (display format
`mmm-yy`) is written as year-month, e.g. "2027-12", so the model knows the day is unknown.
"""
from datetime import datetime
from pathlib import Path

import openpyxl

SHEETS = ["Aktualne_konkurencyjne", "NOWE_konkurencyjne"]
MONTH_ONLY_FORMAT = "mmm-yy"


def _cell(cell) -> str:
    value = cell.value
    if value is None:
        return ""
    if isinstance(value, datetime):
        if cell.number_format == MONTH_ONLY_FORMAT:
            return value.strftime("%Y-%m")
        return value.date().isoformat()
    return str(value).replace("\n", " ").strip()


def load_catalogue(path: Path) -> str:
    workbook = openpyxl.load_workbook(path, data_only=True)
    parts = []
    for name in SHEETS:
        rows = list(workbook[name].iter_rows())
        width = max(i for i, c in enumerate(rows[0]) if c.value is not None) + 1   # drop empty trailing columns
        header = " | ".join(_cell(c) for c in rows[0][:width])
        lines = [
            f"row {number} | " + " | ".join(_cell(c) for c in row[:width])
            for number, row in enumerate(rows[1:], start=2)
            if any(c.value is not None for c in row)
        ]
        parts.append(f'<sheet name="{name}">\nheader | {header}\n' + "\n".join(lines) + "\n</sheet>")
    return "\n".join(parts)
