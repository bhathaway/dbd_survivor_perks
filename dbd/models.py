from dataclasses import dataclass, field


@dataclass
class Perk:
    name: str
    character: str
    exhaustion: bool = False
    causes_broken: bool = False
    condition_tags: frozenset[str] = field(default_factory=frozenset)
    coverage_tags: frozenset[str] = field(default_factory=frozenset)


def load_perks() -> dict[str, Perk]:
    from .perks import PERKS

    return {p.name.lower(): p for p in PERKS}
