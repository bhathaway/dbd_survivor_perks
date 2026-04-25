"""Tests for coverage derivation logic."""

from dbd.models import Perk
from dbd.coverage import derive_coverage


def _perk(name, **kwargs):
    kwargs.setdefault("character", "Test")
    return Perk(name=name, **kwargs)


def test_haste_gives_chase():
    p = _perk("A", effects={"haste", "exhausted"}, preconditions={"not-exhausted"})
    assert "chase" in derive_coverage(p)


def test_heal_speed_gives_healing():
    p = _perk("A", effects={"heal-speed"})
    assert "healing" in derive_coverage(p)


def test_scratch_mark_suppress_gives_stealth():
    p = _perk("A", effects={"scratch-mark-suppress"})
    assert "stealth" in derive_coverage(p)


def test_aura_read_killer_gives_information():
    p = _perk("A", effects={"aura-read-killer"})
    assert "information" in derive_coverage(p)


def test_self_recover_dying_gives_anti_slug():
    p = _perk("A", effects={"self-recover-dying"})
    assert "anti-slug" in derive_coverage(p)


def test_endgame_precondition_gives_endgame():
    p = _perk("A", preconditions={"endgame"}, effects={"haste"})
    assert "endgame" in derive_coverage(p)


def test_unhook_self_gives_anti_tunnel():
    p = _perk("A", preconditions={"unhook-self"}, effects={"aura-read-killer"})
    assert "anti-tunnel" in derive_coverage(p)


def test_carry_self_gives_anti_slug():
    p = _perk("A", preconditions={"carry-self"}, effects={"wiggle-progress"})
    assert "anti-slug" in derive_coverage(p)


def test_carry_self_with_unhook_self_does_not_give_anti_slug():
    """Decisive Strike pattern — carry-self is for the stun, not anti-slug."""
    p = _perk("A", preconditions={"carry-self", "unhook-self"}, effects={"killer-stun"})
    cov = derive_coverage(p)
    assert "anti-tunnel" in cov
    assert "anti-slug" not in cov


def test_action_speed_gives_repair():
    p = _perk("A", preconditions={"injured"}, effects={"action-speed"})
    cov = derive_coverage(p)
    assert "repair" in cov


def test_generator_fallback_gives_repair():
    p = _perk("A", interactions={"generator"})
    assert "repair" in derive_coverage(p)


def test_empty_perk_gets_no_coverage():
    p = _perk("A")
    assert derive_coverage(p) == set()


def test_all_real_perks_with_effects_get_coverage():
    """Almost every real perk that has effects should derive at least one
    coverage category. A few item-utility perks (item-addon, item-recharge)
    don't map to any of the 9 coverage categories — that's expected."""
    from dbd.perks import PERKS

    # Effects that are purely item-utility, no coverage category
    ITEM_ONLY_EFFECTS = {"item-addon", "item-recharge", "item-rarity-bonus"}

    uncovered = []
    for perk in PERKS:
        non_item_effects = perk.effects - ITEM_ONLY_EFFECTS
        if non_item_effects and not derive_coverage(perk):
            uncovered.append(perk.name)
    assert uncovered == [], f"Perks with effects but no coverage: {uncovered}"
