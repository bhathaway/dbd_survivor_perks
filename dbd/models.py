from dataclasses import dataclass, field


@dataclass
class Perk:
    name: str
    character: str
    description: str = ""
    activation: str = "passive"  # "passive" or "active"
    preconditions: set[str] = field(default_factory=set)
    effects: set[str] = field(default_factory=set)
    interactions: set[str] = field(default_factory=set)
    coverage_tags: set[str] = field(default_factory=set)


def load_perks() -> dict[str, Perk]:
    from .perks import PERKS

    return {p.name.lower(): p for p in PERKS}
