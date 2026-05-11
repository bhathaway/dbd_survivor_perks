"""Tests for CLI commands using subprocess to catch import/attribute errors."""

import subprocess
import sys


def _run(*args):
    result = subprocess.run(
        [sys.executable, "cli.py", *args],
        capture_output=True,
        text=True,
    )
    return result


def test_list_runs():
    r = _run("list")
    assert r.returncode == 0
    assert "Dead Hard" in r.stdout


def test_list_tag_filter():
    r = _run("list", "--tag", "locker")
    assert r.returncode == 0
    assert "Head On" in r.stdout
    # Should not include non-locker perks
    assert "Sprint Burst" not in r.stdout


def test_list_unknown_tag():
    r = _run("list", "--tag", "nonexistent-tag-xyz")
    assert r.returncode == 0
    assert "No perks found" in r.stdout


def test_analyze_valid_build():
    r = _run("analyze", "Dead Hard", "Resilience", "Iron Will", "This Is Not Happening")
    assert r.returncode == 0
    assert "Build:" in r.stdout
    assert "Synergies:" in r.stdout
    assert "Categories:" in r.stdout


def test_analyze_unknown_perk():
    r = _run("analyze", "Dead Hard", "Fake Perk", "Iron Will", "Resilience")
    assert r.returncode == 1
    assert "Unknown perk" in r.stderr or "Unknown perk" in r.stdout


def test_analyze_wrong_perk_count():
    r = _run("analyze", "Dead Hard", "Iron Will")
    assert r.returncode == 1
    assert "exactly 4" in r.stderr or "exactly 4" in r.stdout


def test_help():
    r = _run()
    assert r.returncode == 0
