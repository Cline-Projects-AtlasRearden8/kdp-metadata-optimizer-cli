"""Report generation and export for KDP Metadata Optimizer."""

import csv
import json
import io
from typing import Dict, Any


def export_to_csv(report: Dict[str, Any], filepath: str) -> None:
    """Export a report dict to a CSV file."""
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        # Write header
        headers = sorted(report.keys())
        writer.writerow(headers)
        # Write values
        row = [str(report.get(h, "")) for h in headers]
        writer.writerow(row)


def export_to_json(report: Dict[str, Any], filepath: str) -> None:
    """Export a report dict to a JSON file."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)


def format_summary(validation_result: dict, comparison_result: dict = None) -> str:
    """Format a human-readable summary of validation and comparison results."""
    lines = []
    lines.append("=" * 60)
    lines.append("KDP METADATA OPTIMIZER - SUMMARY")
    lines.append("=" * 60)

    # Validation section
    lines.append("")
    lines.append("VALIDATION")
    lines.append("-" * 40)
    lines.append(f"Overall valid: {validation_result.get('overall_valid', False)}")

    kw_valid = validation_result.get("keywords_valid", False)
    lines.append(f"Keywords valid: {kw_valid}")
    if kw_valid:
        lines.append(f"Keywords: {'; '.join(validation_result.get('keywords', []))}")
    else:
        lines.append(f"Keywords error: {validation_result.get('keywords_error', '')}")

    cat_valid = validation_result.get("categories_valid", False)
    lines.append(f"Categories valid: {cat_valid}")
    if cat_valid is False:
        lines.append(f"Categories error: {validation_result.get('categories_error', '')}")

    desc_valid = validation_result.get("description_valid", False)
    lines.append(f"Description valid: {desc_valid}")
    if desc_valid is False:
        lines.append(f"Description error: {validation_result.get('description_error', '')}")

    # Comparison section
    if comparison_result:
        lines.append("")
        lines.append("TERRITORY SCENARIO COMPARISON")
        lines.append("-" * 40)

        scenarios = comparison_result.get("scenarios", {})
        for terr in sorted(scenarios.keys()):
            data = scenarios[terr]
            lines.append(f"")
            lines.append(f"Territory: {terr}")
            lines.append(f"  Current score: {data['current']['score']}")
            lines.append(f"  Proposed score: {data['proposed']['score']}")
            lines.append(f"  Improvement: {data['improvement']} ({data['improvement_pct']}%)")

        overall = comparison_result.get("overall_improvement", 0)
        lines.append(f"")
        lines.append(f"Overall average improvement: {round(overall, 3)}")

    lines.append("")
    lines.append("=" * 60)
    return "\n".join(lines)