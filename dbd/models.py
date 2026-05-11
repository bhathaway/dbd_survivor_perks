from pydantic import BaseModel, ConfigDict

from .enums import Activation, Coverage, Effect, Interaction, Precondition


class Perk(BaseModel):
    model_config = ConfigDict(frozen=False)

    name: str
    character: str
    description: str = ""
    activation: Activation = Activation.PASSIVE
    preconditions: set[Precondition] = set()
    effects: set[Effect] = set()
    interactions: set[Interaction] = set()
    coverage_tags: set[Coverage] = set()


def load_perks() -> dict[str, Perk]:
    from .perks import PERKS
    from .coverage import derive_coverage

    for p in PERKS:
        p.coverage_tags = derive_coverage(p)
    return {p.name.lower(): p for p in PERKS}
