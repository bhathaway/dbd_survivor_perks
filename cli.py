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


def cmd_suggest(args, perk_db):
    key = args.perk.lower()
    if key not in perk_db:
        print(f"Unknown perk: '{args.perk}'")
        sys.exit(1)
    perk = perk_db[key]
    all_perks = sorted(perk_db.values(), key=lambda p: p.name)

    for label, tags in [
        ("preconditions", perk.preconditions),
        ("effects", perk.effects),
        ("interactions", perk.interactions),
    ]:
        matches = {}
        for tag in sorted(tags):
            others = [
                p.name for p in all_perks
                if p.name != perk.name and tag in getattr(p, label)
            ]
            if others:
                matches[tag] = others
        if matches:
            print(f"Shared {label}:")
            for tag, names in matches.items():
                print(f"  {tag}: {', '.join(names)}")
            print()


def cmd_random(args, perk_db):
    import random

    all_perks = list(perk_db.values())

    seed = []
    if args.with_perk:
        key = args.with_perk.lower()
        if key not in perk_db:
            print(f"Unknown perk: '{args.with_perk}'")
            sys.exit(1)
        seed.append(perk_db[key])

    if args.category:
        cat = args.category.lower()
        required = [p for p in all_perks if cat in p.categories and p not in seed]
        if not required and not any(cat in p.categories for p in seed):
            print(f"No perks found with category '{args.category}'")
            sys.exit(1)
        if required and not any(cat in p.categories for p in seed):
            seed.append(random.choice(required))

    for _ in range(100):
        pool = [p for p in all_perks if p not in seed]
        picks = seed + random.sample(pool, 4 - len(seed))
        result = analyze(picks)
        if not result.conflicts:
            print(format_analysis(result))
            return

    print("Could not find a conflict-free build after 100 attempts.")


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

    p_suggest = sub.add_parser(
        "suggest", help="Find perks that synergize with a given perk"
    )
    p_suggest.add_argument("perk", help="Perk name to find synergies for")

    p_random = sub.add_parser("random", help="Generate a random build")
    p_random.add_argument("--with", dest="with_perk", help="Include this perk in the build")
    p_random.add_argument("--category", help="Ensure at least one perk covers this category")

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
    elif args.command == "suggest":
        cmd_suggest(args, perk_db)
    elif args.command == "random":
        cmd_random(args, perk_db)
    elif args.command == "list":
        cmd_list(args, perk_db)


if __name__ == "__main__":
    main()
