#!/usr/bin/env python3
import argparse
import sys

from dbd.models import load_perks
from dbd.engine import analyze
from dbd.display import format_analysis


def _all_tags(perk):
    return perk.preconditions | perk.effects | perk.interactions | perk.categories


def cmd_analyze(args, perk_db):
    if len(args.perks) != 4:
        print(f"Error: a build needs exactly 4 perks (got {len(args.perks)})")
        sys.exit(1)

    perks = []
    for name in args.perks:
        key = name.lower()
        if key not in perk_db:
            print(f"Unknown perk: '{name}'")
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
        print(f"  {perk.name}")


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
        "--tag", help="Filter by tag (precondition, effect, interaction, or category)"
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
