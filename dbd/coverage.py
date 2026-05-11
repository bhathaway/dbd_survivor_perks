"""Derive coverage tags from a perk's structural tags (preconditions, effects, interactions)."""

from __future__ import annotations

from .enums import Coverage, Effect, Interaction, Precondition

# Status effects that decompose into sub-effects.
# Used by the synergy engine, NOT by coverage derivation.
COMPOUND_EFFECTS: dict[Effect, set[Effect]] = {
    Effect.ELUSIVE: {
        Effect.SCRATCH_MARK_SUPPRESS,
        Effect.BLOOD_SUPPRESS,
        Effect.GRUNT_SUPPRESS,
        Effect.AURA_BLOCK,
    },
    Effect.ACTION_SPEED: {
        Effect.REPAIR_SPEED,
        Effect.HEAL_SPEED,
        Effect.VAULT_SPEED,
        Effect.CLEANSE_SPEED,
    },
}


def expand_effects(effects: set[Effect]) -> set[Effect]:
    """Expand compound effects into their sub-effects."""
    expanded = set(effects)
    for compound, subs in COMPOUND_EFFECTS.items():
        if compound in expanded:
            expanded |= subs
    return expanded


# ---- Flat effect -> coverage mapping ----
# A perk's coverage is the union of its effects' coverage values.
# No conditional rules, no suppression, no special cases.

EFFECT_COVERAGE: dict[Effect, set[Coverage]] = {
    # Chase
    Effect.HASTE: {Coverage.CHASE},
    Effect.ENDURANCE_SELF: {Coverage.CHASE},
    Effect.VAULT_SPEED: {Coverage.CHASE},
    Effect.KILLER_BLIND: {Coverage.CHASE},
    Effect.KILLER_HINDERED: {Coverage.CHASE},
    Effect.KILLER_STUN: {Coverage.CHASE},
    Effect.EXHAUSTION_RECOVERY: {Coverage.CHASE},
    Effect.AURA_READ_PALLET: {Coverage.CHASE, Coverage.INFORMATION},
    Effect.AURA_READ_WINDOW: {Coverage.CHASE, Coverage.INFORMATION},

    # Stealth
    Effect.SCRATCH_MARK_SUPPRESS: {Coverage.STEALTH},
    Effect.BLOOD_SUPPRESS: {Coverage.STEALTH},
    Effect.GRUNT_SUPPRESS: {Coverage.STEALTH},
    Effect.NOISE_SUPPRESS: {Coverage.STEALTH},
    Effect.AURA_BLOCK: {Coverage.STEALTH},
    Effect.ELUSIVE: {Coverage.STEALTH},
    Effect.SCREAM_SUPPRESS: {Coverage.STEALTH},
    Effect.KILLER_DISTRACT: {Coverage.STEALTH},

    # Repair
    Effect.REPAIR_SPEED: {Coverage.REPAIR},
    Effect.SKILL_CHECK_BONUS: {Coverage.REPAIR},
    Effect.GREAT_SKILL_CHECK: {Coverage.REPAIR},
    Effect.ACTION_SPEED: {Coverage.REPAIR},

    # Information
    Effect.AURA_READ_KILLER: {Coverage.INFORMATION},
    Effect.AURA_READ_SURVIVOR: {Coverage.INFORMATION},
    Effect.AURA_READ_GENERATOR: {Coverage.INFORMATION},
    Effect.AURA_READ_CHEST: {Coverage.INFORMATION},
    Effect.AURA_READ_TOTEM: {Coverage.INFORMATION},
    Effect.AURA_READ_HOOK: {Coverage.INFORMATION},
    Effect.AURA_READ_EXIT_GATE: {Coverage.INFORMATION},
    Effect.AURA_READ_HATCH: {Coverage.INFORMATION},
    Effect.AURA_SHOW_SURVIVOR: {Coverage.INFORMATION},
    Effect.AURA_RANGE_EXTEND: {Coverage.INFORMATION},

    # Healing
    Effect.HEAL_SPEED: {Coverage.HEALING},
    Effect.HEAL_ONE_STATE: {Coverage.HEALING},
    Effect.HEAL_SELF: {Coverage.HEALING},

    # Anti-slug
    Effect.SELF_RECOVER_DYING: {Coverage.ANTI_SLUG},
    Effect.RECOVERY_SPEED: {Coverage.ANTI_SLUG},
    Effect.WIGGLE_PROGRESS: {Coverage.ANTI_SLUG},
    Effect.CRAWL_SPEED: {Coverage.ANTI_SLUG},

    # Anti-tunnel
    Effect.SELF_UNHOOK: {Coverage.ANTI_TUNNEL},

    # Altruism
    Effect.ENDURANCE_OTHER: {Coverage.ALTRUISM},
}

# ---- Precondition -> coverage ----
# Only for preconditions that directly imply a coverage category.

PRECONDITION_COVERAGE: dict[Precondition, set[Coverage]] = {
    Precondition.UNHOOK_SELF: {Coverage.ANTI_TUNNEL},
    Precondition.ENDGAME: {Coverage.ENDGAME},
}


def derive_coverage(perk) -> set[Coverage]:
    """Derive coverage categories from a perk's structural tags."""
    coverage: set[Coverage] = set()

    # Effects -> coverage
    for effect in perk.effects:
        coverage |= EFFECT_COVERAGE.get(effect, set())

    # Preconditions -> coverage
    for pre in perk.preconditions:
        coverage |= PRECONDITION_COVERAGE.get(pre, set())

    return coverage
