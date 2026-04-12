#!/usr/bin/env python3
import argparse
import sys

from dbd.models import load_perks
from dbd.engine import analyze
from dbd.display import format_analysis


def _all_tags(perk):
    return perk.preconditions | perk.effects | perk.interactions | perk.coverage_tags


def cmd_analyze(args, perk_db):
    names = args.perks
    if len(names) != 4:
        print(f"Error: a build needs exactly 4 perks (got {len(names)})")
        sys.exit(1)

    perks = []
    for name in names:
        key = name.lower()
        if key not in perk_db:
            print(f"Unknown perk: '{name}'")
            words = name.lower().split()
            suggestions = [
                p.name for k, p in perk_db.items()
                if any(w in k for w in words)
            ]
            if suggestions:
                print(f"  Did you mean: {', '.join(suggestions)}")
            sys.exit(1)
        perks.append(perk_db[key])

    result = analyze(perks)
    print(format_analysis(result))


def cmd_list(args, perk_db):
    perks = sorted(perk_db.values(), key=lambda p: p.name)

    if args.tag:
        tag = args.tag.lower()
        perks = [p for p in perks if tag in _all_tags(p)]
        if not perks:
            print(f"No perks found with tag '{args.tag}'")
            return

    for perk in perks:
        tags = sorted(_all_tags(perk))
        tag_str = ", ".join(tags) if tags else ""
        print(f"  {perk.name:<30} [{tag_str}]")


def main():
    parser = argparse.ArgumentParser(
        description="DBD Survivor Perk Analyzer"
    )
    sub = parser.add_subparsers(dest="command")

    p_analyze = sub.add_parser(
        "analyze", help="Analyze a 4-perk build"
    )
    p_analyze.add_argument(
        "perks", nargs="+",
        help='Perk names (quote multi-word names, e.g. "Dead Hard")',
    )

    p_list = sub.add_parser("list", help="List available perks")
    p_list.add_argument(
        "--tag", help="Filter by tag (precondition, effect, interaction, or coverage)"
    )

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(0)

    perk_db = load_perks()

    if args.command == "analyze":
        cmd_analyze(args, perk_db)
    elif args.command == "list":
        cmd_list(args, perk_db)


if __name__ == "__main__":
    main()
