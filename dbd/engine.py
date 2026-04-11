from collections import Counter
from dataclasses import dataclass, field

from .models import Perk


@dataclass
class SynergyGroup:
    perks: list[str]
    tag: str


@dataclass
class Conflict:
    description: str
    perks: list[str]


@dataclass
class AnalysisResult:
    perks: list[Perk]
    build_condition_tags: list[str]
    exhaustion_perks: list[str]
    synergies: list[SynergyGroup]
    coverage: dict[str, int]
    conflicts: list[Conflict]


COVERAGE_CATEGORIES = [
    "chase",
    "stealth",
    "repair",
    "information",
    "healing",
    "altruism",
    "endgame",
    "anti-tunnel",
    "anti-slug",
]

# Perk pairs with mechanical synergy that condition tags alone don't capture.
# Each entry: (frozenset of perk names, label)
EXPLICIT_SYNERGIES: list[tuple[frozenset[str], str]] = [
    (frozenset({"Decisive Strike", "Unbreakable"}), "killer-dilemma"),
    (frozenset({"Flip-Flop", "Power Struggle"}), "slug-escape-chain"),
]

# Perk pairs that are redundant rather than synergistic.
# Each entry: (frozenset of perk names, reason)
REDUNDANCY_RULES: list[tuple[frozenset[str], str]] = [
    (frozenset({"Self-Care", "Boon: Circle of Healing"}), "both provide self-healing"),
]


def analyze(perks: list[Perk]) -> AnalysisResult:
    # --- synergy groups from shared condition tags ---
    # For each condition tag, collect all perks that have it.
    # Any 2+ perks sharing a tag form a synergy group.
    tag_to_perks: dict[str, list[str]] = {}
    for p in perks:
        for tag in p.condition_tags:
            tag_to_perks.setdefault(tag, []).append(p.name)

    synergies: list[SynergyGroup] = []
    for tag in sorted(tag_to_perks):
        members = tag_to_perks[tag]
        if len(members) >= 2:
            synergies.append(SynergyGroup(perks=members, tag=tag))

    # --- explicit synergy rules (always pairs) ---
    perk_names = {p.name for p in perks}
    for pair, label in EXPLICIT_SYNERGIES:
        if pair.issubset(perk_names):
            synergies.append(SynergyGroup(perks=sorted(pair), tag=label))

    # --- coverage ---
    coverage: dict[str, int] = {}
    for cat in COVERAGE_CATEGORIES:
        coverage[cat] = sum(1 for p in perks if cat in p.coverage_tags)

    # --- exhaustion ---
    exhaustion_perks = [p.name for p in perks if p.exhaustion]

    # --- conflicts ---
    conflicts: list[Conflict] = []

    if len(exhaustion_perks) > 1:
        conflicts.append(
            Conflict(
                description="Multiple exhaustion perks — only one can activate at a time",
                perks=exhaustion_perks,
            )
        )

    broken_perks = [p for p in perks if p.causes_broken]
    healing_perks = [p for p in perks if "healing" in p.coverage_tags]
    if broken_perks and healing_perks:
        conflicts.append(
            Conflict(
                description="Broken status disables healing",
                perks=[p.name for p in broken_perks + healing_perks],
            )
        )

    for pair, reason in REDUNDANCY_RULES:
        if pair.issubset(perk_names):
            conflicts.append(
                Conflict(
                    description=f"Redundancy: {reason}",
                    perks=sorted(pair),
                )
            )

    # --- build condition tags (sorted by frequency) ---
    tag_counts: Counter[str] = Counter()
    for p in perks:
        tag_counts.update(p.condition_tags)
    build_condition_tags = [tag for tag, _ in tag_counts.most_common()]

    return AnalysisResult(
        perks=perks,
        build_condition_tags=build_condition_tags,
        exhaustion_perks=exhaustion_perks,
        synergies=synergies,
        coverage=coverage,
        conflicts=conflicts,
    )
