"""Tests for the analysis engine using synthetic perks."""

import pytest

from dbd.models import Perk
from dbd.engine import analyze


def _perk(name, **kwargs):
    """Shorthand for building test perks."""
    kwargs.setdefault("character", "Test")
    return Perk(name=name, **kwargs)


# ---- synergy detection: preconditions ----


def test_shared_precondition_produces_synergy():
    a = _perk("A", preconditions={"injured"})
    b = _perk("B", preconditions={"injured"})
    c = _perk("C", preconditions={"healthy"})
    d = _perk("D")
    result = analyze([a, b, c, d])
    pre_synergies = [s for s in result.synergies if s.kind == "precondition"]
    assert len(pre_synergies) == 1
    assert pre_synergies[0].tag == "injured"
    assert set(pre_synergies[0].perks) == {"A", "B"}


def test_three_perks_sharing_precondition_form_single_group():
    a = _perk("A", preconditions={"injured"})
    b = _perk("B", preconditions={"injured"})
    c = _perk("C", preconditions={"injured"})
    d = _perk("D")
    result = analyze([a, b, c, d])
    pre_synergies = [
        s for s in result.synergies
        if s.kind == "precondition" and s.tag == "injured"
    ]
    assert len(pre_synergies) == 1
    assert set(pre_synergies[0].perks) == {"A", "B", "C"}


# ---- synergy detection: effects ----


def test_shared_effect_produces_synergy():
    a = _perk("A", effects={"haste"})
    b = _perk("B", effects={"haste"})
    c = _perk("C")
    d = _perk("D")
    result = analyze([a, b, c, d])
    eff_synergies = [s for s in result.synergies if s.kind == "effect"]
    assert any(s.tag == "haste" for s in eff_synergies)


# ---- synergy detection: interactions ----


def test_shared_interaction_produces_synergy():
    a = _perk("A", interactions={"locker"})
    b = _perk("B", interactions={"locker"})
    c = _perk("C", interactions={"chest"})
    d = _perk("D")
    result = analyze([a, b, c, d])
    int_synergies = [s for s in result.synergies if s.kind == "interaction"]
    assert len(int_synergies) == 1
    assert int_synergies[0].tag == "locker"


# ---- synergy detection: explicit rules ----


def test_explicit_synergy_rule_fires():
    ds = _perk("Decisive Strike")
    ub = _perk("Unbreakable")
    c = _perk("C")
    d = _perk("D")
    result = analyze([ds, ub, c, d])
    assert any(
        s.tag == "killer-dilemma" and s.kind == "explicit"
        for s in result.synergies
    )


# ---- no synergy ----


def test_no_synergy_when_nothing_shared():
    perks = [
        _perk("A", preconditions={"injured"}, effects={"haste"}, interactions={"locker"}),
        _perk("B", preconditions={"healthy"}, effects={"broken"}, interactions={"pallet"}),
        _perk("C", preconditions={"dying"}, effects={"elusive"}, interactions={"totem"}),
        _perk("D"),
    ]
    result = analyze(perks)
    assert result.synergies == []


# ---- coverage ----


def test_coverage_counts_perks_per_category():
    # Use effects that derive to known coverage categories
    a = _perk("A", effects={"haste", "repair-speed"})  # chase + repair
    b = _perk("B", effects={"haste"})  # chase
    c = _perk("C", effects={"heal-speed"})  # healing
    d = _perk("D")
    # Manually set coverage since derive_coverage won't run on synthetic perks
    a.coverage_tags = {"chase", "repair"}
    b.coverage_tags = {"chase"}
    c.coverage_tags = {"healing"}
    d.coverage_tags = set()
    result = analyze([a, b, c, d])
    assert result.coverage["chase"] == 2
    assert result.coverage["repair"] == 1
    assert result.coverage["healing"] == 1
    assert result.coverage["information"] == 0


# ---- conflicts: exhaustion ----


def test_multiple_exhaustion_perks_flagged():
    perks = [
        _perk("A", preconditions={"not-exhausted"}, effects={"exhausted"}),
        _perk("B", preconditions={"not-exhausted"}, effects={"exhausted"}),
        _perk("C"),
        _perk("D"),
    ]
    result = analyze(perks)
    assert any("exhaustion" in c.description.lower() for c in result.conflicts)


def test_single_exhaustion_perk_no_conflict():
    perks = [
        _perk("A", preconditions={"not-exhausted"}, effects={"exhausted"}),
        _perk("B"),
        _perk("C"),
        _perk("D"),
    ]
    result = analyze(perks)
    assert not any("exhaustion" in c.description.lower() for c in result.conflicts)


# ---- conflicts: effect blocks precondition ----


def test_effect_blocks_precondition():
    perks = [
        _perk("Breaker", effects={"broken"}),
        _perk("Healer", preconditions={"not-broken"}),
        _perk("C"),
        _perk("D"),
    ]
    result = analyze(perks)
    assert any(
        "Breaker" in c.description and "Healer" in c.description
        for c in result.conflicts
    )


def test_broken_effect_blocks_not_broken_precondition():
    """A perk producing 'broken' conflicts with a perk requiring 'not-broken'."""
    perks = [
        _perk("No Mither", effects={"broken"}),
        _perk("Self-Care", preconditions={"injured", "not-broken"}),
        _perk("C"),
        _perk("D"),
    ]
    result = analyze(perks)
    assert any(
        "No Mither" in c.description and "Self-Care" in c.description
        for c in result.conflicts
    )


# ---- conflicts: diminishing returns ----


def test_three_perks_sharing_effect_flags_diminishing_returns():
    perks = [
        _perk("A", effects={"haste"}),
        _perk("B", effects={"haste"}),
        _perk("C", effects={"haste"}),
        _perk("D"),
    ]
    result = analyze(perks)
    assert any("diminishing returns" in c.description.lower() for c in result.conflicts)


def test_two_perks_sharing_effect_no_diminishing_returns():
    perks = [
        _perk("A", effects={"haste"}),
        _perk("B", effects={"haste"}),
        _perk("C"),
        _perk("D"),
    ]
    result = analyze(perks)
    assert not any("diminishing returns" in c.description.lower() for c in result.conflicts)


# ---- conflicts: redundancy ----


def test_redundancy_rule_fires():
    perks = [
        _perk("Self-Care"),
        _perk("Boon: Circle of Healing"),
        _perk("C"),
        _perk("D"),
    ]
    result = analyze(perks)
    assert any("redundancy" in c.description.lower() for c in result.conflicts)


# ---- clean build ----


def test_no_conflicts_in_clean_build():
    perks = [_perk(n) for n in ("A", "B", "C", "D")]
    result = analyze(perks)
    assert result.conflicts == []


# ---- build tags ----


def test_build_tags_include_all_tag_types():
    a = _perk("A", preconditions={"injured"}, effects={"haste"}, interactions={"locker"})
    b = _perk("B")
    c = _perk("C")
    d = _perk("D")
    result = analyze([a, b, c, d])
    assert "injured" in result.build_tags
    assert "haste" in result.build_tags
    assert "locker" in result.build_tags
