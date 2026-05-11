from pydantic import BaseModel, ConfigDict

from .enums import Activation, Category, Effect, Interaction, Precondition


class Perk(BaseModel):
    model_config = ConfigDict(frozen=False)

    name: str
    character: str
    description: str = ""
    activation: Activation = Activation.PASSIVE
    preconditions: set[Precondition] = set()
    effects: set[Effect] = set()
    interactions: set[Interaction] = set()
    categories: set[Category] = set()


def load_perks() -> dict[str, Perk]:
    from .perks import PERKS
    from .categories import derive_categories

    for p in PERKS:
        p.categories = derive_categories(p)
    return {p.name.lower(): p for p in PERKS}
