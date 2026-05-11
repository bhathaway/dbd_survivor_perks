from collections import Counter
from dataclasses import dataclass, field

from .models import Perk
from .enums import Coverage, Effect, Precondition
from .coverage import COMPOUND_EFFECTS, expand_effects


@dataclass
class SynergyGroup:
    perks: list[str]
    tag: str
    kind: str  # "precondition", "effect", "interaction", "explicit"


@dataclass
class Conflict:
    description: str
    perks: list[str]


@dataclass
class AnalysisResult:
    perks: list[Perk]
    build_tags: list[str]
    synergies: list[SynergyGroup]
    coverage: dict[Coverage, int]
    conflicts: list[Conflict]


COVERAGE_CATEGORIES = list(Coverage)

# Perk pairs with mechanical synergy that structural tags don't capture.
EXPLICIT_SYNERGIES: list[tuple[frozenset[str], str]] = [
    (frozenset({"Decisive Strike", "Unbreakable"}), "killer-dilemma"),
    (frozenset({"Flip-Flop", "Power Struggle"}), "slug-escape-chain"),
]

# Perk pairs that are redundant rather than synergistic.
REDUNDANCY_RULES: list[tuple[frozenset[str], str]] = [
    (frozenset({"Self-Care", "Boon: Circle of Healing"}), "both provide self-healing"),
]



def _find_shared_tag_groups(
    perks: list[Perk],
    accessor,
    kind: str,
) -> list[SynergyGroup]:
    """Find groups of 2+ perks sharing a tag from the given accessor."""
    tag_to_perks: dict[str, list[str]] = {}
    for p in perks:
        for tag in accessor(p):
            tag_to_perks.setdefault(tag, []).append(p.name)
    groups = []
    for tag in sorted(tag_to_perks):
        members = tag_to_perks[tag]
        if len(members) >= 2:
            groups.append(SynergyGroup(perks=members, tag=tag, kind=kind))
    return groups


def analyze(perks: list[Perk]) -> AnalysisResult:
    synergies: list[SynergyGroup] = []

    # --- shared preconditions (alignment synergy) ---
    synergies += _find_shared_tag_groups(
        perks, lambda p: p.preconditions, "precondition"
    )

    # --- shared effects (stacking synergy) ---
    # Expand compound effects so e.g. action-speed and heal-speed connect.
    synergies += _find_shared_tag_groups(
        perks, lambda p: expand_effects(p.effects), "effect"
    )

    # --- shared interactions (mechanical synergy) ---
    synergies += _find_shared_tag_groups(
        perks, lambda p: p.interactions, "interaction"
    )

    # --- explicit synergy rules ---
    perk_names = {p.name for p in perks}
    for pair, label in EXPLICIT_SYNERGIES:
        if pair.issubset(perk_names):
            synergies.append(
                SynergyGroup(perks=sorted(pair), tag=label, kind="explicit")
            )

    # --- coverage ---
    coverage: dict[Coverage, int] = {}
    for cat in COVERAGE_CATEGORIES:
        coverage[cat] = sum(1 for p in perks if cat in p.coverage_tags)

    # --- conflicts ---
    conflicts: list[Conflict] = []

    # Exhaustion: perks that require not-exhausted and produce exhausted
    exhaustion_perks = [
        p.name for p in perks
        if Precondition.NOT_EXHAUSTED in p.preconditions and Effect.EXHAUSTED in p.effects
    ]
    if len(exhaustion_perks) > 1:
        conflicts.append(
            Conflict(
                description="Multiple exhaustion perks — only one can activate at a time",
                perks=exhaustion_perks,
            )
        )

    # Effect blocks precondition: one perk produces a state that another
    # requires the absence of (indicated by "not-X" preconditions).
    # Skip pairs already covered by the exhaustion conflict above.
    exhaustion_set = set(exhaustion_perks)
    for producer in perks:
        expanded = expand_effects(producer.effects)
        for consumer in perks:
            if consumer is producer:
                continue
            for pre in consumer.preconditions:
                if pre.startswith("not-") and pre[4:] in expanded:
                    # Don't duplicate exhaustion conflicts
                    if (
                        pre == Precondition.NOT_EXHAUSTED
                        and producer.name in exhaustion_set
                        and consumer.name in exhaustion_set
                    ):
                        continue
                    conflicts.append(
                        Conflict(
                            description=(
                                f"{producer.name} produces '{pre[4:]}' which "
                                f"blocks {consumer.name} (requires '{pre}')"
                            ),
                            perks=[producer.name, consumer.name],
                        )
                    )

    # Diminishing returns: 3+ perks sharing the same stackable effect.
    # Exclude debuffs/state flags that don't benefit from stacking.
    DR_EXCLUDE = {
        Effect.EXHAUSTED, Effect.BROKEN, Effect.INJURED,
        Effect.INCREASED_OBSESSION_CHANCE, Effect.REDUCED_OBSESSION_CHANCE,
    }
    effect_to_perks: dict[str, list[str]] = {}
    for p in perks:
        for effect in p.effects:
            if effect not in DR_EXCLUDE:
                effect_to_perks.setdefault(effect, []).append(p.name)
    for effect, members in effect_to_perks.items():
        if len(members) >= 3:
            conflicts.append(
                Conflict(
                    description=f"Diminishing returns on '{effect}' — 3+ perks share this effect",
                    perks=members,
                )
            )

    # Redundancy rules
    for pair, reason in REDUNDANCY_RULES:
        if pair.issubset(perk_names):
            conflicts.append(
                Conflict(
                    description=f"Redundancy: {reason}",
                    perks=sorted(pair),
                )
            )

    # --- build tags (most frequent preconditions + effects + interactions) ---
    tag_counts: Counter[str] = Counter()
    for p in perks:
        tag_counts.update(p.preconditions)
        tag_counts.update(p.effects)
        tag_counts.update(p.interactions)
    build_tags = [tag for tag, _ in tag_counts.most_common()]

    return AnalysisResult(
        perks=perks,
        build_tags=build_tags,
        synergies=synergies,
        coverage=coverage,
        conflicts=conflicts,
    )
