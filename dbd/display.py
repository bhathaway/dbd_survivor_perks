from .engine import AnalysisResult, COVERAGE_CATEGORIES

BAR_WIDTH = 8
FILLED = "\u2588"
EMPTY = "\u2591"

COVERAGE_LABELS = {
    0: "none",
    1: "light",
    2: "moderate",
    3: "strong",
    4: "full",
}

KIND_LABELS = {
    "precondition": "pre",
    "effect": "eff",
    "interaction": "obj",
    "explicit": "rule",
}


def format_analysis(result: AnalysisResult) -> str:
    lines: list[str] = []

    # header
    perk_names = ", ".join(p.name for p in result.perks)
    lines.append(f"Build: {perk_names}")
    lines.append("")

    # build tags
    if result.build_tags:
        lines.append(f"Tags: {', '.join(result.build_tags)}")
    else:
        lines.append("Tags: (none)")

    lines.append("")

    # synergies
    if result.synergies:
        lines.append("Synergies:")
        formatted = []
        for s in result.synergies:
            if len(s.perks) == 2:
                label = f"  {s.perks[0]} <-> {s.perks[1]}"
            else:
                label = "  " + " + ".join(s.perks)
            kind = KIND_LABELS.get(s.kind, s.kind)
            formatted.append((label, s.tag, kind))
        max_label_len = max(len(label) for label, _, _ in formatted)
        for label, tag, kind in formatted:
            lines.append(f"{label:<{max_label_len}}  [{tag}] ({kind})")
    else:
        lines.append("Synergies: none detected")

    lines.append("")

    # coverage
    lines.append("Coverage:")
    max_cat_len = max(len(cat) for cat in COVERAGE_CATEGORIES)
    for cat in COVERAGE_CATEGORIES:
        count = result.coverage.get(cat, 0)
        filled = min(count * 2, BAR_WIDTH)
        bar = FILLED * filled + EMPTY * (BAR_WIDTH - filled)
        label = COVERAGE_LABELS.get(count, "full")
        lines.append(f"  {cat:<{max_cat_len}}  {bar}  {label}")

    lines.append("")

    # conflicts
    if result.conflicts:
        lines.append("Conflicts:")
        for c in result.conflicts:
            lines.append(f"  ! {c.description}")
            lines.append(f"    Perks: {', '.join(c.perks)}")
    else:
        lines.append("Conflicts: none")

    return "\n".join(lines)
