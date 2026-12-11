"""CLI entry point for KDP Metadata Optimizer."""

import json
import sys
import argparse
from .validator import validate_all
from .optimizer import compare_scenarios, generate_report
from .reporter import export_to_csv, export_to_json, format_summary


def main():
    parser = argparse.ArgumentParser(
        description="Validate and optimize KDP book metadata with territory-aware scenario comparisons"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # validate command
    validate_parser = subparsers.add_parser("validate", help="Validate KDP book metadata")
    validate_parser.add_argument("--title", required=True, help="Book title")
    validate_parser.add_argument("--keywords", required=True, help="Comma-separated backend keywords")
    validate_parser.add_argument("--categories", required=True, help="Category path (e.g., 'Books > Science Fiction')")
    validate_parser.add_argument("--description", required=True, help="Book description text")

    # compare command
    compare_parser = subparsers.add_parser("compare", help="Compare current vs proposed metadata scenarios")
    compare_parser.add_argument("--current-keywords", required=True, help="Current comma-separated backend keywords")
    compare_parser.add_argument("--proposed-keywords", required=True, help="Proposed comma-separated backend keywords")
    compare_parser.add_argument("--current-categories", required=True, help="Current category path")
    compare_parser.add_argument("--proposed-categories", required=True, help="Proposed category path")
    compare_parser.add_argument("--current-desc-words", required=True, type=int, help="Current description word count")
    compare_parser.add_argument("--proposed-desc-words", required=True, type=int, help="Proposed description word count")
    compare_parser.add_argument("--territories", nargs="+", default=["US"], help="Territories to compare (e.g., US UK DE JP)")

    # report command
    report_parser = subparsers.add_parser("report", help="Generate exportable report")
    report_parser.add_argument("--input", required=True, help="Input JSON report file path")
    report_parser.add_argument("--output", required=True, help="Output file path (CSV or JSON)")

    args = parser.parse_args()

    if args.command == "validate":
        result = validate_all(args.title, args.keywords, args.categories, args.description)
        print(format_summary(result))

    elif args.command == "compare":
        comparison = compare_scenarios(
            current_keywords=args.current_keywords,
            proposed_keywords=args.proposed_keywords,
            current_categories=args.current_categories,
            proposed_categories=args.proposed_categories,
            current_description_words=args.current_desc_words,
            proposed_description_words=args.proposed_desc_words,
            territories=args.territories,
        )
        report = generate_report({}, comparison)
        print(format_summary({}, comparison))

    elif args.command == "report":
        # Read input JSON
        try:
            with open(args.input, "r", encoding="utf-8") as f:
                report_data = json.load(f)
            fmt = args.output.rsplit(".", 1)[-1].lower()
            if fmt == "csv":
                export_to_csv(report_data, args.output)
                print(f"Report exported to CSV: {args.output}")
            elif fmt == "json":
                export_to_json(report_data, args.output)
                print(f"Report exported to JSON: {args.output}")
            else:
                print(f"Unsupported format: {fmt}. Use CSV or JSON.")
                sys.exit(1)
        except FileNotFoundError:
            print(f"Error: Input file not found: {args.input}")
            sys.exit(1)
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON in input file: {e}")
            sys.exit(1)

    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()