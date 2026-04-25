"""Derive coverage tags from a perk's structural tags (preconditions, effects, interactions)."""

from __future__ import annotations

# Status effects that decompose into sub-effects.
# Used by the synergy engine, NOT by coverage derivation.
COMPOUND_EFFECTS: dict[str, set[str]] = {
    "elusive": {
        "scratch-mark-suppress",
        "blood-suppress",
        "grunt-suppress",
        "aura-block",
    },
    "endurance-self": {"survive-one-hit", "deep-wound"},
    "endurance-other": {"survive-one-hit", "deep-wound"},
    "action-speed": {
        "repair-speed",
        "heal-speed",
        "vault-speed",
        "cleanse-speed",
        "unlock-speed",
    },
}


def _expand_effects(effects: set[str]) -> set[str]:
    """Expand compound effects into their sub-effects."""
    expanded = set(effects)
    for compound, subs in COMPOUND_EFFECTS.items():
        if compound in expanded:
            expanded |= subs
    return expanded


# ---- Flat effect -> coverage mapping ----
# Maps effects DIRECTLY to coverage. Compound effects are mapped as-is,
# NOT expanded — expansion is for synergy detection, not coverage.

EFFECT_COVERAGE: dict[str, set[str]] = {
    # Chase
    "haste": {"chase"},
    "endurance-self": {"chase"},
    "vault-speed": {"chase"},
    "killer-blind": {"chase"},
    "killer-hindered": {"chase"},
    "killer-stun": {"chase"},
    "exhaustion-recovery": {"chase"},
    "aura-read-pallet": {"chase", "information"},
    "aura-read-window": {"chase", "information"},

    # Stealth
    "scratch-mark-suppress": {"stealth"},
    "blood-suppress": {"stealth"},
    "grunt-suppress": {"stealth"},
    "noise-suppress": {"stealth"},
    "aura-block": {"stealth"},
    "elusive": {"stealth"},
    "scream-suppress": {"stealth"},
    "killer-distract": {"stealth"},

    # Repair
    "repair-speed": {"repair"},
    "skill-check-bonus": {"repair"},
    "great-skill-check": {"repair"},
    "action-speed": {"repair"},

    # Information
    "aura-read-killer": {"information"},
    "aura-read-survivor": {"information"},
    "aura-read-generator": {"information"},
    "aura-read-chest": {"information"},
    "aura-read-totem": {"information"},
    "aura-read-hook": {"information"},
    "aura-read-exit-gate": {"information"},
    "aura-read-hatch": {"information"},
    "aura-show-survivor": {"information"},
    "aura-range-extend": {"information"},

    # Healing
    "heal-speed": {"healing"},
    "heal-one-state": {"healing"},
    "heal-self": {"healing"},

    # Anti-slug
    "self-recover-dying": {"anti-slug"},
    "recovery-speed": {"anti-slug"},
    "wiggle-progress": {"anti-slug"},
    "crawl-speed": {"anti-slug"},

    # Altruism
    "endurance-other": {"altruism"},
}


# ---- Interaction/precondition fallbacks (for perks with no effect-based coverage) ----

INTERACTION_FALLBACK: dict[str, set[str]] = {
    "pallet": {"chase"},
    "window": {"chase"},
    "generator": {"repair"},
    "hook": {"altruism"},
}

PRECONDITION_FALLBACK: dict[str, set[str]] = {
    "dying": {"anti-slug"},
    "carry-self": {"anti-slug"},
}


# ---- Conditional rules ----
# Each rule is (predicate, coverage_to_add, effects_to_suppress).
# Evaluated before the flat mapping. A rule can add coverage and optionally
# suppress the default mapping for specific effects.

_CONDITIONAL_RULES: list[tuple] = []


def _rule(pred, coverage, suppress=frozenset()):
    _CONDITIONAL_RULES.append((pred, coverage, suppress))


# --- Anti-tunnel ---

# unhook-self precondition (without exhaustion perk signals or heal-other)
_rule(
    lambda p: "unhook-self" in p.preconditions
    and "not-exhausted" not in p.preconditions
    and "heal-other" not in p.preconditions,
    {"anti-tunnel"},
)

# hook-self precondition
_rule(lambda p: "hook-self" in p.preconditions, {"anti-tunnel"})

# hook+survivor interactions with no effects (Reassurance, Camaraderie)
_rule(
    lambda p: {"hook", "survivor"} <= p.interactions
    and not p.effects
    and "hook-self" not in p.preconditions,
    {"anti-tunnel"},
)

# hook+survivor with endurance-other (Borrowed Time)
_rule(
    lambda p: {"hook", "survivor"} <= p.interactions
    and "endurance-other" in p.effects,
    {"anti-tunnel"},
)

# hook+survivor with stealth effects for the unhooked (Babysitter, Come and Get Me!)
_rule(
    lambda p: {"hook", "survivor"} <= p.interactions
    and ("scratch-mark-suppress" in p.effects or "blood-suppress" in p.effects)
    and "hook-self" not in p.preconditions,
    {"anti-tunnel", "stealth"},
    suppress=frozenset({"haste", "aura-read-killer"}),
)

# self-unhook + hook interaction (Deliverance, Wicked)
_rule(
    lambda p: "self-unhook" in p.effects and "hook" in p.interactions,
    {"anti-tunnel"},
)

# Resurgence pattern — unhook-self + heal-speed
_rule(
    lambda p: "unhook-self" in p.preconditions and "heal-speed" in p.effects,
    {"anti-tunnel"},
)

# --- Endgame ---

_rule(lambda p: "endgame" in p.preconditions, {"endgame"})
_rule(lambda p: "aura-read-hatch" in p.effects, {"endgame"})

# Sole Survivor special case
_rule(
    lambda p: {"aura-block", "action-speed", "increased-obsession-chance"} <= p.effects,
    {"endgame", "repair", "stealth"},
    suppress=frozenset({"action-speed"}),
)

# --- Altruism ---

_rule(lambda p: "carry-other" in p.preconditions, {"altruism"})

# hook+survivor with protective effects (not self-hook, not self-unhook, not heal)
_rule(
    lambda p: {"hook", "survivor"} <= p.interactions
    and p.effects
    and "hook-self" not in p.preconditions
    and "unhook-self" not in p.preconditions
    and "heal-other" not in p.preconditions,
    {"altruism"},
)

# survivor-proximity + buff effects aimed at others (Leader, Bardic, One-Two-Three-Four!)
_rule(
    lambda p: "survivor-proximity" in p.preconditions
    and "survivor" in p.interactions
    and ("skill-check-bonus" in p.effects or "action-speed" in p.effects)
    and "repair-speed" not in p.effects,
    {"altruism"},
    suppress=frozenset({"skill-check-bonus", "action-speed"}),
)

# Saboteur — aura-read-hook + hook interaction
_rule(
    lambda p: "aura-read-hook" in p.effects and "hook" in p.interactions,
    {"altruism"},
    suppress=frozenset({"aura-read-hook"}),
)

# heal-other + heal-speed/heal-one-state (healing others = altruism)
_rule(
    lambda p: "heal-other" in p.preconditions
    and ("heal-speed" in p.effects or "heal-one-state" in p.effects or "action-speed" in p.effects),
    {"altruism"},
)

# Mettle of Man — endurance-self + survivor interaction (protection hits)
_rule(
    lambda p: "endurance-self" in p.effects and "survivor" in p.interactions,
    {"altruism"},
)

# For the People — healthy + heal-one-state + survivor (healing another at cost to self)
_rule(
    lambda p: "healthy" in p.preconditions
    and "heal-one-state" in p.effects
    and "survivor" in p.interactions,
    {"altruism"},
)

# Kindred — hook interaction providing team information
_rule(
    lambda p: "hook" in p.interactions
    and "aura-read-survivor" in p.effects
    and "aura-read-killer" in p.effects,
    {"altruism"},
)

# Shoulder the Burden — hook+survivor, no effects
_rule(
    lambda p: {"hook", "survivor"} <= p.interactions and not p.effects,
    {"altruism"},
)

# Duty of Care — healthy + haste + survivor interaction
_rule(
    lambda p: "healthy" in p.preconditions
    and "haste" in p.effects
    and "survivor" in p.interactions,
    {"altruism"},
    suppress=frozenset({"haste"}),
)

# --- Chase ---

# pallet/window interaction (but not anti-slug perks)
_rule(
    lambda p: ("pallet" in p.interactions or "window" in p.interactions)
    and "dying" not in p.preconditions
    and "carry-self" not in p.preconditions,
    {"chase"},
)

# chase precondition
_rule(lambda p: "chase" in p.preconditions, {"chase"})

# Deception — locker + scratch-mark-suppress (evasion during chase)
_rule(
    lambda p: "locker" in p.interactions and "scratch-mark-suppress" in p.effects,
    {"chase"},
)

# Stealth effects that also help in chase (Iron Will, Lucky Break, Parental Guidance)
# grunt-suppress while injured = harder to track in chase
_rule(
    lambda p: "injured" in p.preconditions and "grunt-suppress" in p.effects,
    {"chase"},
)
# blood/scratch suppress while injured = mid-chase evasion
_rule(
    lambda p: "injured" in p.preconditions
    and ("blood-suppress" in p.effects or "scratch-mark-suppress" in p.effects),
    {"chase"},
)
# Parental Guidance — stealth effects triggered by killer-stun
_rule(
    lambda p: "killer-stun" in p.preconditions
    and ("scratch-mark-suppress" in p.effects or "grunt-suppress" in p.effects),
    {"chase"},
)

# --- Healing ---

# heal-other precondition with stealth effects (Bite the Bullet, A Place For Us)
_rule(
    lambda p: "heal-other" in p.preconditions
    and ("elusive" in p.effects or "grunt-suppress" in p.effects or "noise-suppress" in p.effects),
    {"healing", "stealth"},
)

# heal-other + broken + heal-one-state (Clean Break, Second Wind)
_rule(
    lambda p: "heal-other" in p.preconditions
    and "broken" in p.effects
    and "heal-one-state" in p.effects,
    {"healing"},
    suppress=frozenset({"heal-one-state"}),
)

# Pharmacy — item-addon + chest (gives medkit)
_rule(lambda p: p.name == "Pharmacy", {"healing"})

# Flow State — action-speed that explicitly includes healing
_rule(
    lambda p: "action-speed" in p.effects
    and "generator-complete" in p.preconditions,
    {"healing"},
)

# --- Repair ---

# generator interaction + noise-suppress (Technician)
_rule(
    lambda p: "generator" in p.interactions and "noise-suppress" in p.effects,
    {"repair"},
)

# generator interaction + heal-speed (Road Life — repair context)
_rule(
    lambda p: "generator" in p.interactions and "heal-speed" in p.effects,
    {"repair"},
)

# generator interaction with no effects (Potential Energy, Repressed Alliance)
_rule(
    lambda p: "generator" in p.interactions
    and not p.effects
    and "hook" not in p.interactions,
    {"repair"},
)

# generator interaction + aura-read-generator (Better Together, Rookie Spirit)
_rule(
    lambda p: "generator" in p.interactions and "aura-read-generator" in p.effects,
    {"repair"},
)

# Wiretap — generator trap with aura-read-killer (chase value)
_rule(
    lambda p: "repair-progress" in p.preconditions and "aura-read-killer" in p.effects,
    {"chase"},
)

# Mirrored Illusion — repair-progress + no effects (creates distraction)
_rule(
    lambda p: "repair-progress" in p.preconditions and not p.effects,
    {"chase"},
)

# --- Stealth: haste with no exhaustion (Urban Evasion, Fixated) ---
_rule(
    lambda p: "haste" in p.effects
    and "exhausted" not in p.effects
    and "not-exhausted" not in p.preconditions
    and "endgame" not in p.preconditions
    and "survivor" not in p.interactions
    and "totem" not in p.interactions
    and "killer-hindered" not in p.effects
    and "carry-other" not in p.preconditions
    and "killer-stun" not in p.preconditions
    and "heal-other" not in p.preconditions
    and not p.interactions,
    {"stealth"},
    suppress=frozenset({"haste"}),
)

# --- Anti-slug ---

# carry-self precondition (Power Struggle, Boil Over) — but not DS which is anti-tunnel
_rule(
    lambda p: "carry-self" in p.preconditions
    and "unhook-self" not in p.preconditions,
    {"anti-slug"},
    suppress=frozenset({"killer-stun"}),
)

# dying precondition
_rule(lambda p: "dying" in p.preconditions, {"anti-slug"})

# Buckle Up — heal-other with anti-slug context
_rule(lambda p: p.name == "Buckle Up", {"anti-slug", "altruism"})

# Plot Twist — self-recover-dying + injured precondition
_rule(
    lambda p: "self-recover-dying" in p.effects
    and "injured" in p.preconditions
    and "hook" not in p.interactions,
    {"anti-slug"},
)

# --- Suppress incidental effects on focused perks ---

# Off the Record — primarily anti-tunnel, suppress chase from endurance-self
_rule(
    lambda p: "unhook-self" in p.preconditions
    and "not-conspicuous" in p.preconditions
    and "endurance-self" in p.effects,
    set(),
    suppress=frozenset({"endurance-self"}),
)

# Decisive Strike — primarily anti-tunnel, suppress chase from killer-stun
_rule(
    lambda p: "unhook-self" in p.preconditions
    and "carry-self" in p.preconditions
    and "killer-stun" in p.effects,
    set(),
    suppress=frozenset({"killer-stun"}),
)

# Buckle Up — suppress chase/information/stealth from incidental effects
_rule(
    lambda p: p.name == "Buckle Up",
    set(),
    suppress=frozenset({"haste", "scratch-mark-suppress", "aura-read-killer"}),
)

# No One Left Behind — endgame altruism, suppress chase/information from haste/aura
_rule(
    lambda p: "endgame" in p.preconditions
    and {"hook", "survivor"} <= p.interactions
    and "heal-speed" in p.effects,
    {"altruism"},
    suppress=frozenset({"haste", "aura-read-survivor"}),
)

# Object of Obsession — suppress healing/repair from action-speed (already gets repair from Sole Survivor-like rule)
_rule(
    lambda p: "aura-show-killer" in p.effects and "action-speed" in p.effects,
    {"chase"},
    suppress=frozenset({"action-speed"}),
)

# Resilience — action-speed while injured → chase + repair
_rule(
    lambda p: "injured" in p.preconditions
    and "action-speed" in p.effects
    and len(p.effects) == 1,
    {"chase", "repair"},
    suppress=frozenset({"action-speed"}),
)

# Spine Chill — action-speed + aura-read-killer → information + repair
_rule(
    lambda p: "action-speed" in p.effects
    and "aura-read-killer" in p.effects
    and not p.preconditions
    and not p.interactions,
    {"repair"},
    suppress=frozenset({"action-speed"}),
)


def derive_coverage(perk: Perk) -> set[str]:
    """Derive coverage categories from a perk's structural tags."""
    coverage: set[str] = set()
    suppressed_effects: set[str] = set()

    # Phase 1: Conditional rules
    for pred, cov, suppress in _CONDITIONAL_RULES:
        if pred(perk):
            coverage |= cov
            suppressed_effects |= suppress

    # Phase 2: Flat effect mapping (NO compound expansion — that's for synergy)
    for effect in perk.effects:
        if effect not in suppressed_effects:
            coverage |= EFFECT_COVERAGE.get(effect, set())

    # Phase 3: Fallbacks (only if no coverage yet)
    if not coverage:
        for interaction in perk.interactions:
            coverage |= INTERACTION_FALLBACK.get(interaction, set())
        for pre in perk.preconditions:
            coverage |= PRECONDITION_FALLBACK.get(pre, set())

    return coverage
