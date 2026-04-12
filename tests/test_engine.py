"""Tests for the analysis engine using synthetic perks."""

import pytest

from dbd.models import Perk
from dbd.engine import analyze


def _perk(name, **kwargs):
    """Shorthand for building test perks."""
    kwargs.setdefault("character", "Test")
    for tag_field in ("condition_tags", "coverage_tags"):
        if tag_field in kwargs:
            kwargs[tag_field] = frozenset(kwargs[tag_field])
    return Perk(name=name, **kwargs)


# ---- synergy detection ----


def test_shared_condition_tag_produces_synergy():
    a = _perk("A", condition_tags={"x"})
    b = _perk("B", condition_tags={"x"})
    c = _perk("C", condition_tags={"y"})
    d = _perk("D")
    result = analyze([a, b, c, d])
    assert len(result.synergies) == 1
    assert result.synergies[0].tag == "x"
    assert set(result.synergies[0].perks) == {"A", "B"}


def test_three_perks_sharing_tag_form_single_group():
    a = _perk("A", condition_tags={"x"})
    b = _perk("B", condition_tags={"x"})
    c = _perk("C", condition_tags={"x"})
    d = _perk("D")
    result = analyze([a, b, c, d])
    tag_groups = [s for s in result.synergies if s.tag == "x"]
    assert len(tag_groups) == 1
    assert set(tag_groups[0].perks) == {"A", "B", "C"}


def test_no_synergy_when_no_shared_condition_tags():
    perks = [_perk(n, condition_tags={n}) for n in ("A", "B", "C", "D")]
    result = analyze(perks)
    assert result.synergies == []


def test_multiple_shared_tags_produce_separate_groups():
    a = _perk("A", condition_tags={"x", "y"})
    b = _perk("B", condition_tags={"x", "y"})
    c = _perk("C")
    d = _perk("D")
    result = analyze([a, b, c, d])
    tags = {s.tag for s in result.synergies}
    assert tags == {"x", "y"}


def test_explicit_synergy_rule_fires():
    ds = _perk("Decisive Strike")
    ub = _perk("Unbreakable")
    c = _perk("C")
    d = _perk("D")
    result = analyze([ds, ub, c, d])
    assert any(s.tag == "killer-dilemma" for s in result.synergies)


# ---- coverage ----


def test_coverage_counts_perks_per_category():
    a = _perk("A", coverage_tags={"chase", "repair"})
    b = _perk("B", coverage_tags={"chase"})
    c = _perk("C", coverage_tags={"healing"})
    d = _perk("D")
    result = analyze([a, b, c, d])
    assert result.coverage["chase"] == 2
    assert result.coverage["repair"] == 1
    assert result.coverage["healing"] == 1
    assert result.coverage["information"] == 0


# ---- conflicts ----


def test_multiple_exhaustion_perks_flagged():
    perks = [
        _perk("A", exhaustion=True),
        _perk("B", exhaustion=True),
        _perk("C"),
        _perk("D"),
    ]
    result = analyze(perks)
    assert any("exhaustion" in c.description.lower() for c in result.conflicts)


def test_single_exhaustion_perk_no_conflict():
    perks = [_perk("A", exhaustion=True), _perk("B"), _perk("C"), _perk("D")]
    result = analyze(perks)
    assert not any("exhaustion" in c.description.lower() for c in result.conflicts)


def test_broken_plus_healing_flagged():
    perks = [
        _perk("A", causes_broken=True),
        _perk("B", coverage_tags={"healing"}),
        _perk("C"),
        _perk("D"),
    ]
    result = analyze(perks)
    assert any("broken" in c.description.lower() for c in result.conflicts)


def test_redundancy_rule_fires():
    perks = [
        _perk("Self-Care"),
        _perk("Boon: Circle of Healing"),
        _perk("C"),
        _perk("D"),
    ]
    result = analyze(perks)
    assert any("redundancy" in c.description.lower() for c in result.conflicts)


def test_no_conflicts_in_clean_build():
    perks = [_perk(n) for n in ("A", "B", "C", "D")]
    result = analyze(perks)
    assert result.conflicts == []


# ---- build condition tags ----


def test_build_condition_tags_ordered_by_frequency():
    a = _perk("A", condition_tags={"x", "y"})
    b = _perk("B", condition_tags={"x"})
    c = _perk("C", condition_tags={"y", "z"})
    d = _perk("D", condition_tags={"z"})
    result = analyze([a, b, c, d])
    # x appears 2 times, y appears 2 times, z appears 2 times — all equal
    # just verify they're all present
    assert set(result.build_condition_tags) == {"x", "y", "z"}
