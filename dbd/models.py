from dataclasses import dataclass, field


@dataclass
class Perk:
    name: str
    character: str
    description: str = ""
    activation: str = "passive"  # "passive", "triggered", or "active"
    preconditions: set[str] = field(default_factory=set)
    effects: set[str] = field(default_factory=set)
    interactions: set[str] = field(default_factory=set)
    coverage_tags: set[str] = field(default_factory=set, init=False)


def load_perks() -> dict[str, Perk]:
    from .perks import PERKS
    from .coverage import derive_coverage

    for p in PERKS:
        p.coverage_tags = derive_coverage(p)
    return {p.name.lower(): p for p in PERKS}
