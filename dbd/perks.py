from .models import Perk

PERKS: list[Perk] = [
    # --- Exhaustion perks ---
    Perk(
        name="Dead Hard",
        character="David King",
        exhaustion=True,
        condition_tags=frozenset({"injured-state"}),
        coverage_tags=frozenset({"chase"}),
    ),
    Perk(
        name="Sprint Burst",
        character="Meg Thomas",
        exhaustion=True,
        coverage_tags=frozenset({"chase"}),
    ),
    Perk(
        name="Lithe",
        character="Feng Min",
        exhaustion=True,
        coverage_tags=frozenset({"chase"}),
    ),
    Perk(
        name="Balanced Landing",
        character="Nea Karlsson",
        exhaustion=True,
        coverage_tags=frozenset({"chase"}),
    ),
    Perk(
        name="Head On",
        character="Jane Romero",
        exhaustion=True,
        condition_tags=frozenset({"locker"}),
        coverage_tags=frozenset({"chase"}),
    ),
    Perk(
        name="Adrenaline",
        character="Meg Thomas",
        exhaustion=True,
        condition_tags=frozenset({"endgame-trigger"}),
        coverage_tags=frozenset({"chase", "healing", "endgame"}),
    ),
    Perk(
        name="Overcome",
        character="Jonah Vasquez",
        exhaustion=True,
        condition_tags=frozenset({"injured-state"}),
        coverage_tags=frozenset({"chase"}),
    ),

    # --- Injured-state ---
    Perk(
        name="Resilience",
        character="General",
        condition_tags=frozenset({"injured-state"}),
        coverage_tags=frozenset({"chase", "repair"}),
    ),
    Perk(
        name="Iron Will",
        character="Jake Park",
        condition_tags=frozenset({"injured-state", "noise-suppress"}),
        coverage_tags=frozenset({"chase", "stealth"}),
    ),
    Perk(
        name="This Is Not Happening",
        character="General",
        condition_tags=frozenset({"injured-state", "skill-check"}),
        coverage_tags=frozenset({"repair"}),
    ),
    Perk(
        name="No Mither",
        character="David King",
        causes_broken=True,
        condition_tags=frozenset({"injured-state", "dying-state"}),
        coverage_tags=frozenset({"anti-slug", "stealth"}),
    ),
    Perk(
        name="Made for This",
        character="Gabriel Soma",
        condition_tags=frozenset({"injured-state"}),
        coverage_tags=frozenset({"chase"}),
    ),

    # --- Repair / Gen speed ---
    Perk(
        name="Prove Thyself",
        character="Dwight Fairfield",
        coverage_tags=frozenset({"repair"}),
    ),
    Perk(
        name="Hyperfocus",
        character="Rebecca Chambers",
        condition_tags=frozenset({"skill-check"}),
        coverage_tags=frozenset({"repair"}),
    ),
    Perk(
        name="Stake Out",
        character="David Tapp",
        condition_tags=frozenset({"skill-check"}),
        coverage_tags=frozenset({"repair"}),
    ),
    Perk(
        name="Deja Vu",
        character="General",
        coverage_tags=frozenset({"repair", "information"}),
    ),

    # --- Stealth ---
    Perk(
        name="Quick & Quiet",
        character="Meg Thomas",
        condition_tags=frozenset({"noise-suppress", "locker"}),
        coverage_tags=frozenset({"chase", "stealth"}),
    ),
    Perk(
        name="Dance With Me",
        character="Kate Denson",
        condition_tags=frozenset({"scratch-mark-hide", "locker"}),
        coverage_tags=frozenset({"chase", "stealth"}),
    ),
    Perk(
        name="Urban Evasion",
        character="Nea Karlsson",
        coverage_tags=frozenset({"stealth"}),
    ),
    Perk(
        name="Lightweight",
        character="General",
        condition_tags=frozenset({"scratch-mark-hide"}),
        coverage_tags=frozenset({"stealth"}),
    ),
    Perk(
        name="Distortion",
        character="Jeff Johansen",
        coverage_tags=frozenset({"stealth"}),
    ),

    # --- Information / Aura reading ---
    Perk(
        name="Kindred",
        character="General",
        condition_tags=frozenset({"aura-extend"}),
        coverage_tags=frozenset({"information", "altruism"}),
    ),
    Perk(
        name="Bond",
        character="Dwight Fairfield",
        condition_tags=frozenset({"aura-extend"}),
        coverage_tags=frozenset({"information"}),
    ),
    Perk(
        name="Empathy",
        character="Claudette Morel",
        condition_tags=frozenset({"aura-extend"}),
        coverage_tags=frozenset({"information"}),
    ),
    Perk(
        name="Open-Handed",
        character="Ace Visconti",
        condition_tags=frozenset({"aura-extend"}),
        coverage_tags=frozenset({"information"}),
    ),
    Perk(
        name="Windows of Opportunity",
        character="Kate Denson",
        coverage_tags=frozenset({"information", "chase"}),
    ),
    Perk(
        name="Alert",
        character="Feng Min",
        coverage_tags=frozenset({"information"}),
    ),

    # --- Healing ---
    Perk(
        name="Botany Knowledge",
        character="Claudette Morel",
        condition_tags=frozenset({"heal-speed"}),
        coverage_tags=frozenset({"healing"}),
    ),
    Perk(
        name="We'll Make It",
        character="General",
        condition_tags=frozenset({"heal-speed", "unhook"}),
        coverage_tags=frozenset({"healing", "altruism"}),
    ),
    Perk(
        name="Self-Care",
        character="Claudette Morel",
        coverage_tags=frozenset({"healing"}),
    ),
    Perk(
        name="Boon: Circle of Healing",
        character="Mikaela Reid",
        condition_tags=frozenset({"boon", "totem"}),
        coverage_tags=frozenset({"healing"}),
    ),
    Perk(
        name="Inner Strength",
        character="Nancy Wheeler",
        condition_tags=frozenset({"totem", "locker"}),
        coverage_tags=frozenset({"healing"}),
    ),

    # --- Anti-tunnel ---
    Perk(
        name="Decisive Strike",
        character="Laurie Strode",
        coverage_tags=frozenset({"anti-tunnel"}),
    ),
    Perk(
        name="Off the Record",
        character="Zarina Kassir",
        condition_tags=frozenset({"noise-suppress"}),
        coverage_tags=frozenset({"anti-tunnel", "stealth"}),
    ),
    Perk(
        name="Borrowed Time",
        character="Bill Overbeck",
        condition_tags=frozenset({"unhook"}),
        coverage_tags=frozenset({"altruism", "anti-tunnel"}),
    ),

    # --- Anti-slug ---
    Perk(
        name="Unbreakable",
        character="Bill Overbeck",
        condition_tags=frozenset({"dying-state"}),
        coverage_tags=frozenset({"anti-slug"}),
    ),
    Perk(
        name="Tenacity",
        character="David Tapp",
        condition_tags=frozenset({"dying-state"}),
        coverage_tags=frozenset({"anti-slug"}),
    ),
    Perk(
        name="Flip-Flop",
        character="Ash Williams",
        condition_tags=frozenset({"dying-state"}),
        coverage_tags=frozenset({"anti-slug"}),
    ),
    Perk(
        name="Power Struggle",
        character="Elodie Rakoto",
        condition_tags=frozenset({"dying-state"}),
        coverage_tags=frozenset({"anti-slug"}),
    ),

    # --- Chest / Item ---
    Perk(
        name="Plunderer's Instinct",
        character="General",
        condition_tags=frozenset({"chest"}),
        coverage_tags=frozenset({"information"}),
    ),
    Perk(
        name="Ace in the Hole",
        character="Ace Visconti",
        condition_tags=frozenset({"chest"}),
    ),
    Perk(
        name="Appraisal",
        character="Elodie Rakoto",
        condition_tags=frozenset({"chest"}),
    ),
    Perk(
        name="Pharmacy",
        character="Quentin Smith",
        condition_tags=frozenset({"chest"}),
        coverage_tags=frozenset({"healing"}),
    ),

    # --- Endgame ---
    Perk(
        name="Hope",
        character="General",
        condition_tags=frozenset({"endgame-trigger"}),
        coverage_tags=frozenset({"endgame", "chase"}),
    ),
    Perk(
        name="Wake Up!",
        character="Quentin Smith",
        condition_tags=frozenset({"endgame-trigger"}),
        coverage_tags=frozenset({"endgame", "information"}),
    ),
]
