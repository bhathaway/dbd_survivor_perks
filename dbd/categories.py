"""Derive categories from a perk's structural tags (preconditions, effects, interactions)."""

from __future__ import annotations

from .enums import Category, Effect, Interaction, Precondition

# Status effects that decompose into sub-effects.
# Used by the synergy engine, NOT by category derivation.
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


# ---- Flat effect -> category mapping ----
# A perk's categories is the union of its effects' categories values.
# No conditional rules, no suppression, no special cases.

EFFECT_CATEGORIES: dict[Effect, set[Category]] = {
    # Chase
    Effect.HASTE: {Category.CHASE},
    Effect.ENDURANCE_SELF: {Category.CHASE},
    Effect.VAULT_SPEED: {Category.CHASE},
    Effect.KILLER_BLIND: {Category.CHASE},
    Effect.KILLER_HINDERED: {Category.CHASE},
    Effect.KILLER_STUN: {Category.CHASE},
    Effect.EXHAUSTION_RECOVERY: {Category.CHASE},
    Effect.AURA_READ_PALLET: {Category.CHASE, Category.INFORMATION},
    Effect.AURA_READ_WINDOW: {Category.CHASE, Category.INFORMATION},

    # Stealth
    Effect.SCRATCH_MARK_SUPPRESS: {Category.STEALTH},
    Effect.BLOOD_SUPPRESS: {Category.STEALTH},
    Effect.GRUNT_SUPPRESS: {Category.STEALTH},
    Effect.NOISE_SUPPRESS: {Category.STEALTH},
    Effect.AURA_BLOCK: {Category.STEALTH},
    Effect.ELUSIVE: {Category.STEALTH},
    Effect.SCREAM_SUPPRESS: {Category.STEALTH},
    Effect.KILLER_DISTRACT: {Category.STEALTH},

    # Repair
    Effect.REPAIR_SPEED: {Category.REPAIR},
    Effect.SKILL_CHECK_BONUS: {Category.REPAIR},
    Effect.GREAT_SKILL_CHECK: {Category.REPAIR},
    Effect.ACTION_SPEED: {Category.REPAIR},

    # Information
    Effect.AURA_READ_KILLER: {Category.INFORMATION},
    Effect.AURA_READ_SURVIVOR: {Category.INFORMATION},
    Effect.AURA_READ_GENERATOR: {Category.INFORMATION},
    Effect.AURA_READ_CHEST: {Category.INFORMATION},
    Effect.AURA_READ_TOTEM: {Category.INFORMATION},
    Effect.AURA_READ_HOOK: {Category.INFORMATION},
    Effect.AURA_READ_EXIT_GATE: {Category.INFORMATION},
    Effect.AURA_READ_HATCH: {Category.INFORMATION},
    Effect.AURA_SHOW_SURVIVOR: {Category.INFORMATION},
    Effect.AURA_RANGE_EXTEND: {Category.INFORMATION},

    # Healing
    Effect.HEAL_SPEED: {Category.HEALING},
    Effect.HEAL_ONE_STATE: {Category.HEALING},
    Effect.HEAL_SELF: {Category.HEALING},

    # Anti-slug
    Effect.SELF_RECOVER_DYING: {Category.ANTI_SLUG},
    Effect.RECOVERY_SPEED: {Category.ANTI_SLUG},
    Effect.WIGGLE_PROGRESS: {Category.ANTI_SLUG},
    Effect.CRAWL_SPEED: {Category.ANTI_SLUG},

    # Anti-tunnel
    Effect.SELF_UNHOOK: {Category.ANTI_TUNNEL},

    # Altruism
    Effect.ENDURANCE_OTHER: {Category.ALTRUISM},
}

# ---- Precondition -> categories ----
# Only for preconditions that directly imply a category.

PRECONDITION_CATEGORIES: dict[Precondition, set[Category]] = {
    Precondition.UNHOOK_SELF: {Category.ANTI_TUNNEL},
    Precondition.ENDGAME: {Category.ENDGAME},
}


def derive_categories(perk) -> set[Category]:
    """Derive categories from a perk's structural tags."""
    categories: set[Category] = set()

    # Effects -> categories
    for effect in perk.effects:
        categories |= EFFECT_CATEGORIES.get(effect, set())

    # Preconditions -> categories
    for pre in perk.preconditions:
        categories |= PRECONDITION_CATEGORIES.get(pre, set())

    return categories
