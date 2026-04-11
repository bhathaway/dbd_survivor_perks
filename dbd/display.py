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


def format_analysis(result: AnalysisResult) -> str:
    lines: list[str] = []

    # header
    perk_names = ", ".join(p.name for p in result.perks)
    lines.append(f"Build: {perk_names}")
    lines.append("")

    # condition tags
    if result.build_condition_tags:
        lines.append(f"Tags: {', '.join(result.build_condition_tags)}")
    else:
        lines.append("Tags: (none)")

    # exhaustion summary
    if result.exhaustion_perks:
        count = len(result.exhaustion_perks)
        names = ", ".join(result.exhaustion_perks)
        note = "no conflict" if count == 1 else "CONFLICT"
        lines.append(f"Exhaustion: {names} ({count} — {note})")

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
            formatted.append((label, s.tag))
        max_label_len = max(len(label) for label, _ in formatted)
        for label, tag in formatted:
            lines.append(f"{label:<{max_label_len}}  [{tag}]")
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
