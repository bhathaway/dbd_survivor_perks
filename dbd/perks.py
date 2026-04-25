from .models import Perk

PERKS: list[Perk] = [
    Perk(
        name="A Place For Us",
        character="Kwon Tae-young",
        description=(
            "While healing another Survivor, you both gain Elusive. "
            "Whenever you finish healing the Obsession, you both gain "
            "Elusive for Xs. When the trial starts, you are less likely "
            "to be the Obsession."
        ),
        activation="triggered",
        preconditions={"heal-other"},
        effects={"elusive", "reduced-obsession-chance"},
        interactions={"survivor"},
        coverage_tags={"healing", "stealth"},
    ),
    Perk(
        name="Ace in the Hole",
        character="Ace Visconti",
        description=(
            "Lady Luck always seems to be throwing something good your "
            "way. When retrieving an item from a chest, there is a 100% "
            "chance that a Visceral (or lower) add-on will be attached "
            "to it. 50/75/100% chance of finding a second add-on of "
            "Uncommon rarity (or lower). When escaping, keep any "
            "add-ons your item has."
        ),
        activation="triggered",
        effects={"item-addon"},
        interactions={"chest", "item"},
    ),
    Perk(
        name="Adrenaline",
        character="Meg Thomas",
        description=(
            "You are fuelled by unexpected energy when on the verge of "
            "escape. This perk activates when the exit gates are "
            "powered. Instantly heal one health state if you are "
            "injured or in the dying state and gain 50% Haste for 3 "
            "seconds. Adrenaline ignores the Exhausted status effect. "
            "Causes the Exhausted status effect for 60/50/40 seconds. "
            "Haste increases Survivor movement speed. Exhausted "
            "prevents Survivors from activating exhausting perks."
        ),
        activation="triggered",
        preconditions={"endgame"},
        effects={"exhausted", "haste", "heal-one-state"},
        coverage_tags={"chase", "endgame", "healing"},
    ),
    Perk(
        name="Aftercare",
        character="Jeff Johansen",
        description=(
            "Unlocks potential in one's aura reading ability. You see "
            "the aura of every Survivor that: You rescue from a hook, "
            "or rescues you from a hook; You complete a healing action "
            "on, or completes a healing action on you. They also see "
            "your aura. This occurs for up to 1/2/3 Survivors. All "
            "effects of Aftercare are reset when you are hooked by The "
            "Killer."
        ),
        activation="triggered",
        preconditions={"heal-other", "unhook-other"},
        effects={"aura-show-survivor", "aura-read-survivor"},
        interactions={"hook", "survivor"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Alert",
        character="Feng Min",
        description=(
            "Your acute senses are on high alert. When the Killer "
            "performs a break action, the Killer is revealed to you for "
            "3/4/5 seconds."
        ),
        activation="triggered",
        effects={"aura-read-killer"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Any Means Necessary",
        character="Yui Kimura",
        description=(
            "You stand up for yourself, using whatever’s on hand to "
            "gain an advantage. You see the auras of dropped Pallets. "
            "Press and hold the Active Ability Button 1 for 5/4/3 "
            "seconds while standing beside a dropped pallet to reset it "
            "to its upright position."
        ),
        activation="active",
        effects={"aura-read-pallet"},
        interactions={"pallet"},
        coverage_tags={"chase", "information"},
    ),
    Perk(
        name="Apocalyptic Ingenuity",
        character="Rick Grimes",
        description=(
            "After you rummage or unlock X Chests, while next to a "
            "Broken Pallet, use X for Xs to create a Fragile Pallet. "
            "Within Xm, you see the Auras of Broken Pallets."
        ),
        activation="active",
        interactions={"chest", "pallet"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Appraisal",
        character="Elodie Rakoto",
        description=(
            "When the trial starts, you earn X Tokens. Spend X Token to "
            "rummage an empty Chest, up to X times per chest. You "
            "rummage Chests X% faster."
        ),
        activation="active",
        interactions={"chest", "item"},
    ),
    Perk(
        name="Autodidact",
        character="Adam Francis",
        description=(
            "You start the trial with a -15% progress penalty for Skill "
            "Checks to heal other Survivors. For every successful Skill "
            "Check while healing another Survivor, you receive a token "
            "up to a maximum of 3/4/5 tokens. Each token grants you a "
            "+15% progress bonus. Great Skill Checks cannot be "
            "performed while using Autodidact . Autodidact is not "
            "active when using a Med-kit to heal."
        ),
        activation="triggered",
        preconditions={"heal-other"},
        effects={"heal-speed"},
        interactions={"survivor"},
        coverage_tags={"healing"},
    ),
    Perk(
        name="Babysitter",
        character="Steve Harrington",
        description=(
            "While you have a reputation for being self-centered, you "
            "risk it all to help those in need. When you unhook a "
            "Survivor, they won’t leave scratch marks or pools of "
            "blood, and they gain a 10% Haste status effect for "
            "20/25/30 seconds. You see the Killer's aura for 8 seconds. "
            "Haste increases Survivor movement speed."
        ),
        activation="triggered",
        effects={"aura-read-killer", "blood-suppress", "haste", "scratch-mark-suppress"},
        interactions={"hook", "survivor"},
        coverage_tags={"altruism", "anti-tunnel"},
    ),
    Perk(
        name="Background Player",
        character="Renato Lyra",
        description=(
            "Whenever the Killer picks-up another Survivor, for the "
            "next Xs, when you start running: Gain X% Haste for Xs. "
            "Gain Exhausted for Xs."
        ),
        activation="triggered",
        preconditions={"not-exhausted", "carry-other"},
        effects={"exhausted", "haste"},
        coverage_tags={"altruism", "chase"},
    ),
    Perk(
        name="Bada Bada Boom",
        character="Dustin Henderson",
        description=(
            "After repairing X% of Generators, while next to a Window, "
            "use X to trap it for Xs. All Survivors see that Window's "
            "Aura for that time. When the Killer vaults that Window, "
            "the trap explodes and they gain X% Hindered for Xs."
        ),
        activation="active",
        preconditions={"repair-progress"},
        effects={"killer-hindered"},
        interactions={"generator", "window"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Balanced Landing",
        character="Nea Karlsson",
        description=(
            "Your agility is incomparable. After falling from a height, "
            "cat-like reflexes reduce your stagger duration from "
            "falling by 75% and reduce the volume of grunts from "
            "falling by 100%. You gain 50% Haste for a maximum of 3 "
            "seconds. Causes the Exhausted status effect for 60/50/40 "
            "seconds. Balanced Landing cannot be used while Exhausted . "
            "Haste increases Survivor movement speed. Exhausted "
            "prevents Survivors from activating exhausting perks."
        ),
        activation="triggered",
        preconditions={"not-exhausted"},
        effects={"exhausted", "haste"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Bardic Inspiration",
        character="The Troupe",
        description=(
            "While idle, use X to perform, empowering all Survivors "
            "within Xm for up to Xs. While you are performing, other "
            "Survivors will see your Aura. Roll a d20: 1 | You scream, "
            "but nothing happens. 2-10 | Basic Skill Checks give +X% "
            "progress. 11-19 | Basic Skill Checks give +X% progress. 20 "
            "| Basic Skill Checks give +X% progress. If you complete "
            "the performance, this effect ends after Xs. Cooldown: Xs."
        ),
        activation="active",
        preconditions={"survivor-proximity"},
        effects={"skill-check-bonus"},
        interactions={"survivor"},
        coverage_tags={"altruism"},
    ),
    Perk(
        name="Better Than New",
        character="Rebecca Chambers",
        description=(
            "Whenever you finish healing another Survivor, until they "
            "take damage: They bless and cleanse X% faster. They heal "
            "X% faster. They unlock Chests X% faster."
        ),
        activation="triggered",
        preconditions={"heal-other"},
        effects={"action-speed", "heal-speed"},
        interactions={"survivor"},
        coverage_tags={"altruism", "healing"},
    ),
    Perk(
        name="Better Together",
        character="Nancy Wheeler",
        description=(
            "You seek justice and uncover the truth no matter what "
            "obstacle stands in your way. The aura of the generator you "
            "are currently repairing is revealed to all other "
            "Survivors. If The Killer downs a Survivor while you are "
            "repairing a generator, you see the aura of all other "
            "Survivors for 20/25/30 seconds."
        ),
        effects={"aura-read-generator", "aura-read-survivor"},
        interactions={"generator"},
        coverage_tags={"information", "repair"},
    ),
    Perk(
        name="Bite the Bullet",
        character="Leon Kennedy",
        description=(
            "While healing, you and the healed Survivor make no noises "
            "or Grunts of Pain. Whenever you miss a basic Skill Check: "
            "You lose only X% progress. The Killer is not alerted."
        ),
        preconditions={"heal-other"},
        effects={"grunt-suppress", "noise-suppress"},
        interactions={"survivor"},
        coverage_tags={"healing", "stealth"},
    ),
    Perk(
        name="Blast Mine",
        character="Jill Valentine",
        description=(
            "After repairing X% of Generators, while next to a "
            "Generator, use X to trap it for Xs. All Survivors see that "
            "Generator's Aura for that time. When the Killer damages "
            "that Generator, the trap explodes, then: They are stunned "
            "for Xs. Everyone nearby looking at the detonation is "
            "blinded."
        ),
        activation="active",
        preconditions={"repair-progress"},
        effects={"killer-blind", "killer-stun"},
        interactions={"generator"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Blood Pact",
        character="Cheryl Mason",
        description=(
            "It’s as if a latent part of yourself has awakened. You "
            "feel like you can reach out beyond yourself for "
            "assistance. When you or the Obsession are injured, you "
            "both see each other's auras. After completing a healing "
            "action on the Obsession, or having the Obsession complete "
            "a healing action on you, you both gain a 5/6/7% Haste "
            "status effect until no longer within 16 meters of each "
            "other. Reduces the odds of being the Obsession. If you are "
            "the Obsession, this perk deactivates. The Killer can only "
            "be obsessed with one Survivor at a time. Haste increases "
            "Survivor movement speed."
        ),
        activation="triggered",
        preconditions={"survivor-proximity", "injured"},
        effects={"reduced-obsession-chance", "aura-show-survivor", "aura-read-survivor", "haste"},
        interactions={"survivor"},
        coverage_tags={"chase", "information"},
    ),
    Perk(
        name="Blood Rush",
        character="Renato Lyra",
        description=(
            "Until all Generators are completed, whenever you are "
            "unhooked, for the next Xs, while Exhausted, use X to lose "
            "Exhausted instantly. This is disabled by conspicuous "
            "actions."
        ),
        activation="active",
        preconditions={"exhausted", "not-all-gens-complete", "not-conspicuous", "unhook-self"},
        effects={"exhaustion-recovery"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Boil Over",
        character="Kate Denson",
        description=(
            "You are a battler and do everything to escape a foe's "
            "grasp. Your struggling effects on The Killer are increased "
            "by 60/70/80%. You obscure The Killer's ability to see hook "
            "auras within 16 meters. You gain 33% of current wiggling "
            "progress when the Killer drops from great heights."
        ),
        activation="triggered",
        preconditions={"carry-self"},
        effects={"wiggle-progress"},
        interactions={"hook"},
        coverage_tags={"anti-slug"},
    ),
    Perk(
        name="Bond",
        character="Dwight Fairfield",
        description=(
            "Unlocks potential in one's aura reading ability. Allies' "
            "auras are revealed to you when they are within a 20/28/36 "
            "meter range."
        ),
        effects={"aura-read-survivor"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Boon: Circle of Healing",
        character="Mikaela Reid",
        description=(
            "While next to a totem, use X to bless it, creating a "
            "unique Boon Totem that combines all your Boons. Survivors "
            "within the Boon's range: While healing without a Med-Kit, "
            "they heal others X% faster. While injured, other Survivors "
            "see their Aura."
        ),
        activation="active",
        effects={"aura-read-survivor", "heal-speed"},
        interactions={"totem"},
        coverage_tags={"healing", "information"},
    ),
    Perk(
        name="Boon: Dark Theory",
        character="Yoichi Asakawa",
        description=(
            "While next to a totem, use X to bless it, creating a "
            "unique Boon Totem that combines all your Boons. Survivors "
            "within the Boon's range gain X% Haste. When leaving the "
            "range, this ends after Xs."
        ),
        activation="active",
        effects={"haste"},
        interactions={"totem"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Boon: Exponential",
        character="Jonah Vasquez",
        description=(
            "While next to a totem, use X to bless it, creating a "
            "unique Boon totem that combines all your Boons. Downed "
            "Survivors within the Boon's range: Recover X% faster. Can "
            "fully recover."
        ),
        activation="active",
        effects={"recovery-speed", "self-recovery"},
        interactions={"totem"},
        coverage_tags={"anti-slug"},
    ),
    Perk(
        name="Boon: Illumination",
        character="Alan Wake",
        description=(
            "While next to a totem, use X to bless it, creating a "
            "unique Boon totem that combines all your Boons. Survivors "
            "within the Boon's range: See the Auras of Chests. See the "
            "Auras of Generators. While you have a Boon Totem, you "
            "bless and cleanse X% faster."
        ),
        activation="active",
        effects={"aura-read-chest", "aura-read-generator", "cleanse-speed"},
        interactions={"totem"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Boon: Shadow Step",
        character="Mikaela Reid",
        description=(
            "While next to a Totem, use X to bless it, creating a "
            "unique Boon Totem that combines all your Boons. Survivors "
            "within the Boon's range: Leave no Scratch Marks. Their "
            "Auras cannot be seen by the Killer. When leaving the "
            "range, this ends after Xs."
        ),
        activation="active",
        effects={"aura-block", "scratch-mark-suppress"},
        interactions={"totem"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Borrowed Time",
        character="Bill Overbeck",
        description=(
            "You are fueled by unexpected energy when saving an ally "
            "from a hook. Survivors you unhook: Keep their Endurance "
            "status effect for an extra 6/8/10 seconds. Retain their "
            "Haste for an extra 10 seconds. Endurance prevents a "
            "Survivor from being downed, inflicting Deep Wound instead. "
            "Deep Wound will put a Survivor in the dying state unless "
            "it is mended before the timer runs out. Haste increases "
            "Survivor movement speed."
        ),
        activation="triggered",
        effects={"endurance-other", "haste"},
        interactions={"hook", "survivor"},
        coverage_tags={"altruism", "anti-tunnel"},
    ),
    Perk(
        name="Botany Knowledge",
        character="Claudette Morel",
        description=(
            "You transform plants found around the campfire into "
            "tinctures that slow down bleeding. Healing speed is "
            "increased by 30/40/50%."
        ),
        effects={"heal-speed"},
        coverage_tags={"healing"},
    ),
    Perk(
        name="Breakdown",
        character="Jeff Johansen",
        description=(
            "Any time you are removed from a hook (escaped or saved), "
            "the hook breaks and the Killer's aura is shown to you for "
            "4/5/6 seconds. A hook broken by this perk takes 180 "
            "seconds to respawn."
        ),
        activation="triggered",
        preconditions={"unhook-self"},
        effects={"aura-read-killer"},
        interactions={"hook"},
        coverage_tags={"anti-tunnel", "information"},
    ),
    Perk(
        name="Breakout",
        character="Yui Kimura",
        description=(
            "You kick into high gear when someone’s in trouble, "
            "inspiring them to overcome any obstacle. When within 5 "
            "meters of a carried Survivor, you gain 6/8/10% Haste "
            "status effect. The carried Survivor’s wiggle speed is "
            "increased by 25%. Haste increases Survivor movement speed."
        ),
        activation="triggered",
        preconditions={"carry-other"},
        effects={"haste", "wiggle-progress"},
        interactions={"survivor"},
        coverage_tags={"altruism", "anti-slug"},
    ),
    Perk(
        name="Buckle Up",
        character="Ash Williams",
        description=(
            "Unlocks potential in one's aura reading ability. While "
            "healing a Survivor in the dying state: You both can see "
            "the Killer's aura. When completing healing a Survivor from "
            "the dying state to injured: The healed Survivor gains 50% "
            "Haste for 3/4/5 seconds and leaves no scratch marks during "
            "this time. Haste increases Survivor movement speed."
        ),
        activation="triggered",
        preconditions={"heal-other"},
        effects={"aura-read-killer", "haste", "scratch-mark-suppress"},
        interactions={"survivor"},
        coverage_tags={"altruism", "anti-slug"},
    ),
    Perk(
        name="Built to Last",
        character="Felix Richter",
        description=(
            "You know how to get the most out of your tools. After "
            "hiding inside a locker for 14/12/10 seconds with a "
            "depleted item in hand, 99% of its charges are refilled. "
            "Each use of Built to Last reduces the amounts of charges "
            "refilled by 33%."
        ),
        activation="active",
        effects={"item-recharge"},
        interactions={"item", "locker"},
    ),
    Perk(
        name="Calm Spirit",
        character="Jake Park",
        description=(
            "Animals seem to trust you as they often stay calm in your "
            "presence. Reduces chances of alerting woodland creatures "
            "by 100%. Allows you to overcome the urge to scream. Allows "
            "you to open chests and cleanse/bless Totems silently, but "
            "at 40/35/30% reduced speed."
        ),
        effects={"noise-suppress", "scream-suppress"},
        interactions={"chest", "totem"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Camaraderie",
        character="Steve Harrington",
        description=(
            "Life has taught you the importance of friendship which has "
            "given you strength. While you are on the hook in the "
            "struggle phase, Camaraderie activates. If another Survivor "
            "is within 16 meters of you while Camaraderie is activated, "
            "the hook timer is paused for 26/30/34 seconds."
        ),
        activation="triggered",
        preconditions={"hook-self"},
        interactions={"hook", "survivor"},
        coverage_tags={"anti-tunnel"},
    ),
    Perk(
        name="Champion of Light",
        character="Alan Wake",
        description=(
            "While you are using a Flashlight, you gain X% Haste. "
            "Whenever you blind the Killer, they gain X% Hindered for "
            "Xs. Cooldown: Xs."
        ),
        activation="triggered",
        effects={"haste", "killer-hindered"},
        interactions={"item"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Change of Plan",
        character="Dustin Henderson",
        description=(
            "When the trial starts, you earn X Tokens. While hiding in "
            "a Locker and holding a non-event Toolbox, use X and spend "
            "1 Token to transform your Toolbox and add-ons into a "
            "Med-Kit of the same rarity with X% Charges and random "
            "add-ons of the same rarity."
        ),
        activation="active",
        interactions={"item", "locker"},
    ),
    Perk(
        name="Chemical Trap",
        character="Ellen Ripley",
        description=(
            "After repairing X% of Generators, while next to a Dropped "
            "Pallet, use X to trap it for Xs. All Survivors see that "
            "Pallet's Aura for that time. When the Killer breaks that "
            "Pallet, the trap explodes and they gain X% Hindered for "
            "Xs."
        ),
        activation="active",
        preconditions={"repair-progress"},
        effects={"killer-hindered"},
        interactions={"generator", "pallet"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Clairvoyance",
        character="Mikaela Reid",
        description=(
            "Whenever you bless or cleanse a Totem, while not holding "
            "an item, use X to, for up to Xs and within Xm: See the "
            "Auras of Chests. See the Auras of Exit Gate Switches. See "
            "the Auras of Generators. See the Aura of the Hatch. See "
            "the Auras of Hooks."
        ),
        activation="active",
        preconditions={"totem-cleanse"},
        effects={"aura-read-chest", "aura-read-exit-gate", "aura-read-generator", "aura-read-hook"},
        interactions={"totem"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Clean Break",
        character="Taurie Cain",
        description=(
            "Whenever you finish healing another Survivor, while being "
            "healed by another Survivor, use X to gain Broken. After "
            "Xs, if you are not downed, you are instantly healed."
        ),
        activation="active",
        preconditions={"heal-other"},
        effects={"broken", "heal-one-state"},
        interactions={"survivor"},
        coverage_tags={"healing"},
    ),
    Perk(
        name="Come and Get Me!",
        character="Rick Grimes",
        description=(
            "Whenever you unhook a Survivor, while crouched and idle, "
            "use X to make injured and downed Survivors within Xm: "
            "Leave no Pools of Blood for Xs. Leave no Scratch Marks for "
            "Xs. You scream, then the Killer sees your Aura for Xs."
        ),
        activation="active",
        effects={"blood-suppress", "scratch-mark-suppress"},
        interactions={"hook", "survivor"},
        coverage_tags={"altruism", "stealth"},
    ),
    Perk(
        name="Conviction",
        character="Michonne Grimes",
        description=(
            "After you finish healing X other Survivor, while downed "
            "with at least X% recovery, use X to recover instantly. You "
            "gain Broken, then, after Xs, you are downed instantly."
        ),
        activation="active",
        preconditions={"heal-other", "dying"},
        effects={"broken", "self-recovery"},
        interactions={"survivor"},
        coverage_tags={"anti-slug"},
    ),
    Perk(
        name="Corrective Action",
        character="Jonah Vasquez",
        description=(
            "When the trial starts, you earn X Tokens, up to X. "
            "Whenever you hit a great basic Skill Check, earn X Token. "
            "Whenever another Survivor misses a basic Skill Check, "
            "spend X Token: The missed Skill Check becomes a good Skill "
            "Check. You see that Survivor's Aura for Xs."
        ),
        preconditions={"great-skill-check"},
        effects={"skill-check-bonus"},
        interactions={"generator", "survivor"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Counterforce",
        character="Jill Valentine",
        description=(
            "When the trial starts, you earn X Token. Whenever you "
            "cleanse a Totem, earn X Token, then, you see the Aura of "
            "the farthest Totem for Xs. For each Token, you cleanse "
            "Totems X% faster."
        ),
        activation="triggered",
        preconditions={"totem-cleanse"},
        effects={"aura-read-totem", "cleanse-speed"},
        interactions={"totem"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Cut Loose",
        character="Thalita Lyra",
        description=(
            "While chased by the Killer, whenever you medium or "
            "fast-vault: For up to Xs, your medium and fast vaults are "
            "silent. During that time, whenever you medium or "
            "fast-vault, the timer is reset. Cooldown: Xs."
        ),
        activation="triggered",
        preconditions={"chase"},
        effects={"noise-suppress"},
        interactions={"window"},
        coverage_tags={"chase", "stealth"},
    ),
    Perk(
        name="Dance With Me",
        character="Kate Denson",
        description=(
            "When performing a rushed vault or leaving a locker in a "
            "sprint, you leave no scratch marks for 5 seconds. Dance "
            "With Me has a cooldown of 25/20/15 seconds."
        ),
        effects={"scratch-mark-suppress"},
        interactions={"locker", "window"},
        coverage_tags={"chase", "stealth"},
    ),
    Perk(
        name="Dark Sense",
        character="General",
        description=(
            "Unlocks potential in one's aura reading ability. Each time "
            "a generator is completed, Dark Sense activates. While Dark "
            "Sense is active, the Killer entering a 24-meter radius "
            "around you reveals their aura for 5/7/10 seconds. Once the "
            "aura's duration expires, Dark Sense deactivates."
        ),
        activation="triggered",
        preconditions={"generator-complete"},
        effects={"aura-read-killer"},
        interactions={"generator"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Dead Hard",
        character="David King",
        description=(
            "You can take a beating. Dead hard activates after you are "
            "unhooked or unhook yourself. When injured, tap into your "
            "adrenaline bank to avoid incoming damage. Press the Active "
            "Ability Button 1 while running to gain the Endurance "
            "status effect for the next 0.5 seconds. Causes the "
            "Exhausted status effect for 60/50/40 seconds. Dead Hard "
            "then deactivates. Endurance prevents a Survivor from being "
            "downed, inflicting Deep Wound instead. Deep Wound will put "
            "a Survivor in the dying state unless it is mended before "
            "the timer runs out. Exhausted prevents survivors from "
            "activating exhausting perks."
        ),
        activation="active",
        preconditions={"injured", "not-exhausted", "unhook-self"},
        effects={"endurance-self", "exhausted"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Deadline",
        character="Alan Wake",
        description=(
            "While injured, basic Skill Checks: Are X% more likely to "
            "appear. Appear in random places. Whenever you miss a basic "
            "Skill Check, you lose X% less progress."
        ),
        preconditions={"injured"},
        effects={"skill-check-bonus"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Deception",
        character="Elodie Rakoto",
        description=(
            "Whenever you attempt to fast-enter a Locker: You do not "
            "enter the Locker. The Killer is alerted. You leave no "
            "Scratch Marks for Xs. Cooldown: Xs."
        ),
        activation="active",
        effects={"scratch-mark-suppress"},
        interactions={"locker"},
        coverage_tags={"chase", "stealth"},
    ),
    Perk(
        name="Decisive Strike",
        character="Laurie Strode",
        description=(
            "Stab at your aggressor in an attempt to escape. After "
            "being unhooked or unhooking yourself, Decisive Strike "
            "activates for 40/50/60 seconds. While active, complete a "
            "Skill Check when grabbed by the Killer to escape, stunning "
            "them for 4 seconds. Succeeding or failing the Skill Check "
            "disables Decisive Strike . You become the Obsession after "
            "stunning the Killer. The perk and its effects are disabled "
            "if the exit gates are powered. Increases your chance to be "
            "the Obsession. Taking any Conspicuous Action will "
            "deactivate Decisive Strike . The Killer can only be "
            "obsessed with one Survivor at a time."
        ),
        activation="triggered",
        preconditions={"not-conspicuous", "carry-self", "unhook-self"},
        effects={"increased-obsession-chance", "killer-stun"},
        coverage_tags={"anti-tunnel"},
    ),
    Perk(
        name="Deja Vu",
        character="General",
        description=(
            "The auras of 3 generators which are in close proximity to "
            "one another are revealed to you. Gain a 4/5/6% repair "
            "speed bonus on the revealed generators."
        ),
        effects={"aura-read-generator", "repair-speed"},
        interactions={"generator"},
        coverage_tags={"information", "repair"},
    ),
    Perk(
        name="Deliverance",
        character="Adam Francis",
        description=(
            "After performing a safe hook rescue on another Survivor, "
            "Deliverance activates. You now have a 100% chance of "
            "unhooking yourself during the escape attempt. A successful "
            "Deliverance from the hook triggers the Broken status "
            "effect for 100/80/60 seconds. Broken prevents Survivors "
            "from being healed."
        ),
        activation="triggered",
        preconditions={"unhook-other"},
        effects={"broken", "self-recovery"},
        interactions={"hook"},
        coverage_tags={"anti-tunnel"},
    ),
    Perk(
        name="Desperate Measures",
        character="Felix Richter",
        description=(
            "You refuse to fail, even during your darkest hour. For "
            "each injured, hooked, or dying Survivor, increase the "
            "speed of your healing and unhook actions by 16/18/20%."
        ),
        effects={"heal-speed"},

        coverage_tags={"healing"},
    ),
    Perk(
        name="Detective's Hunch",
        character="David Tapp",
        description=(
            "When a generator is completed, the auras of Generators, "
            "Chests and Totems within 32/48/64 meters are revealed to "
            "you for 20 seconds."
        ),
        activation="triggered",
        preconditions={"generator-complete"},
        effects={"aura-read-chest", "aura-read-generator", "aura-read-totem"},
        interactions={"chest", "generator", "totem"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Distortion",
        character="Jeff Johansen",
        description=(
            "When your aura would be shown to the Killer, the perk "
            "activates. Distortion starts with 1 token. When your aura "
            "would be read, Distortion activates and consumes a token. "
            "For the next 8/10/12 seconds, your aura and scratch marks "
            "will not be shown to The Killer. For each 15 seconds spent "
            "in chase, regain 1 token , up to 2. This effect cannot "
            "trigger while in the dying state."
        ),
        effects={"aura-block", "scratch-mark-suppress"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Diversion",
        character="Adam Francis",
        description=(
            "Being within the Killer's Terror Radius while not in a "
            "chase for 30/25/20 seconds activates Diversion . Once "
            "Diversion is activated, press the Active Ability Button 1 "
            "while crouched and motionless to throw a pebble, which "
            "creates a distraction for The Killer at a distance of 20 "
            "meters. The perk timer resets once the ability has been "
            "activated. The distraction consists of: A loud noise "
            "notification Scratch marks"
        ),
        activation="active",
        preconditions={"terror-radius"},
        effects={"killer-distract"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Do No Harm",
        character="Orela Rose",
        description=(
            "While healing another Survivor: For each Hook State they "
            "have, you heal X% faster. Whenever you hit a great basic "
            "Skill Check, you gain X% more progress."
        ),
        activation="triggered",
        preconditions={"great-skill-check", "heal-other"},
        effects={"heal-speed", "skill-check-bonus"},
        interactions={"survivor"},
        coverage_tags={"healing"},
    ),
    Perk(
        name="Dramaturgy",
        character="Nicolas Cage",
        description=(
            "While healthy and running, use X: You gain X% Haste for "
            "Xs. You gain Exhausted for Xs. Then, one happens at "
            "random: You gain X% Haste for Xs. You gain Exposed for Xs. "
            "You gain a random rare item with random add-ons. You "
            "scream, but nothing happens. The same effect cannot happen "
            "twice in a row."
        ),
        activation="active",
        preconditions={"healthy", "not-exhausted"},
        effects={"exhausted", "haste"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Duty of Care",
        character="Orela Rose",
        description=(
            "While healthy, whenever you take a protection hit, other "
            "Survivors within Xm gain X% Haste for Xs."
        ),
        activation="triggered",
        preconditions={"healthy"},
        effects={"haste"},
        interactions={"survivor"},
        coverage_tags={"altruism"},
    ),
    Perk(
        name="Empathic Connection",
        character="Yoichi Asakawa",
        description=(
            "You heal other Survivors X% faster. Injured Survivors see "
            "your Aura."
        ),
        effects={"aura-show-survivor", "heal-speed"},
        interactions={"survivor"},
        coverage_tags={"healing", "information"},
    ),
    Perk(
        name="Empathy",
        character="Claudette Morel",
        description=(
            "Injured Survivors are revealed to you when within a "
            "64/96/128 meter range."
        ),
        effects={"aura-read-survivor"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Extrasensory Perception",
        character="Eleven",
        description=(
            "After crouching for Xs: You see Auras in an expanding "
            "radius up to Xm. You gain Elusive. You gain Oblivious. "
            "When you stop crouching, or after Xs, cooldown: Xs."
        ),
        activation="active",
        effects={"aura-read-killer", "aura-read-survivor", "elusive"},
        coverage_tags={"information", "stealth"},
    ),
    Perk(
        name="Exultation",
        character="Trevor Belmont",
        description=(
            "Whenever you Pallet-stun the Killer: Your item rarity is "
            "upgraded to the next tier, if possible. If the item was "
            "upgraded, it recharges X% Charges. Cooldown: Xs."
        ),
        activation="triggered",
        preconditions={"killer-stun"},
        effects={"item-recharge"},
        interactions={"item", "pallet"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Eyes of Belmont",
        character="Trevor Belmont",
        description=(
            "Whenever a Generator is completed, you see the Killer's "
            "Aura for Xs. Whenever you see the Killer's Aura for a "
            "duration, it is Xs longer."
        ),
        activation="triggered",
        preconditions={"generator-complete"},
        effects={"aura-read-killer"},
        interactions={"generator"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Fast Track",
        character="Yun-Jin Lee",
        description=(
            "Whenever another Survivor is hooked, you earn X Token(s), "
            "up to X. While repairing, whenever you hit a great basic "
            "Skill Check, spend all Tokens. For each Token spent, the "
            "Generator gains X% permanent progress."
        ),
        activation="triggered",
        preconditions={"great-skill-check"},
        effects={"repair-speed"},
        interactions={"generator", "hook"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Finesse",
        character="Lara Croft",
        description=(
            "While healthy, you fast-vault X% faster. Whenever you "
            "fast-vault, cooldown: Xs."
        ),
        preconditions={"healthy"},
        effects={"vault-speed"},
        interactions={"window"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Five Moves Ahead",
        character="Kwon Tae-young",
        description=(
            "While you are in the Killer's Terror Radius or chased by "
            "the Killer: You see the Auras of the X closest Pallets and "
            "Windows. After you drop a Pallet, you start moving X% "
            "earlier. Whenever you drop a Pallet, cooldown: Xs."
        ),
        preconditions={"chase"},
        effects={"aura-read-pallet", "aura-read-window"},
        interactions={"pallet", "window"},
        coverage_tags={"chase", "information"},
    ),
    Perk(
        name="Fixated",
        character="Nancy Wheeler",
        description=(
            "When you have a goal in mind, there’s no turning back: "
            "better to ask forgiveness than permission. You can see "
            "your own scratch marks at all times. While walking, you "
            "have 10/15/20% Haste . Haste increases Survivor movement "
            "speed."
        ),
        effects={"haste"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Flashbang",
        character="Leon Kennedy",
        description=(
            "After repairing X% of Generators, while hiding in a "
            "Locker, use X to craft a Flashbang. When you use the "
            "Flashbang: Everyone nearby looking at the detonation is "
            "blinded. The Killer is alerted."
        ),
        activation="active",
        preconditions={"repair-progress"},
        effects={"killer-blind"},
        interactions={"generator", "locker"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Flip-Flop",
        character="Ash Williams",
        description=(
            "You have an uncanny ability to escape the inevitable. "
            "While in dying state, 50% of your recovery progression is "
            "converted into wiggle progression when you are picked up "
            "by The Killer, up to a maximum of 40/45/50% total wiggle "
            "progression."
        ),
        preconditions={"dying"},
        effects={"wiggle-progress"},
        coverage_tags={"anti-slug"},
    ),
    Perk(
        name="Flow State",
        character="Kwon Tae-young",
        description=(
            "Whenever a generator is completed, earn X Token, up to X. "
            "For each Token: You bless and cleanse X% faster. You heal "
            "X% faster. You unhook Survivors X% faster."
        ),
        activation="triggered",
        preconditions={"generator-complete"},
        effects={"action-speed"},
        interactions={"generator"},
        coverage_tags={"healing", "repair"},
    ),
    Perk(
        name="Fogwise",
        character="Vittorio Toscano",
        description=(
            "While repairing, whenever you hit a great basic Skill "
            "Check, you see the Killer's Aura for Xs."
        ),
        activation="triggered",
        preconditions={"great-skill-check"},
        effects={"aura-read-killer"},
        interactions={"generator"},
        coverage_tags={"information"},
    ),
    Perk(
        name="For the People",
        character="Zarina Kassir",
        description=(
            "You risk life and injury for others. For the People is "
            "only active while at full health. Press the Active Ability "
            "Button 1 while healing another Survivor without a Med-kit "
            "to instantly heal them from dying to injured, or from "
            "injured to healthy. You become injured and receive the "
            "Broken status effect for 80/70/60 seconds. You become the "
            "Obsession. Equipping this perk decreases your chances of "
            "being The Killer’s Obsession at the start of the trial. "
            "The Killer can only be obsessed with one Survivor at a "
            "time. Broken prevents Survivors from being healed."
        ),
        activation="active",
        preconditions={"healthy"},
        effects={"broken", "heal-one-state", "increased-obsession-chance"},
        interactions={"survivor"},
        coverage_tags={"altruism", "healing"},
    ),
    Perk(
        name="Friendly Competition",
        character="Thalita Lyra",
        description=(
            "Whenever you finish repairing a Generator with at least 1 "
            "other Survivor, Survivors who finished repairing it repair "
            "X% faster for Xs."
        ),
        activation="triggered",
        preconditions={"survivor-proximity"},
        effects={"repair-speed"},
        interactions={"generator", "survivor"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Ghost Notes",
        character="Vee Boonyasak",
        description=(
            "While you have Exhausted, your Scratch Marks disappear X% "
            "faster. You lose Exhausted X% faster."
        ),
        preconditions={"exhausted"},
        effects={"exhaustion-recovery", "scratch-mark-suppress"},
        coverage_tags={"chase", "stealth"},
    ),
    Perk(
        name="Hardened",
        character="Lara Croft",
        description=(
            "When you have blessed or cleansed a Totem and unlocked a "
            "Chest, whenever you would scream, you see the Killer's "
            "Aura for Xs instead."
        ),
        preconditions={"totem-cleanse"},
        effects={"aura-read-killer", "scream-suppress"},
        interactions={"chest", "totem"},
        coverage_tags={"information", "stealth"},
    ),
    Perk(
        name="Head On",
        character="Jane Romero",
        description=(
            "When your mind is set, there better be no one standing in "
            "your way. While standing in a locker, for 3 seconds, Head "
            "On activates. While Head On is activated, perform a rush "
            "action to leave a locker to use Head On . If The Killer is "
            "standing within Head On's effective range, The Killer is "
            "stunned for 3 seconds. Causes the Exhausted status effect "
            "for 60/50/40 seconds. Head On cannot be used while "
            "Exhausted . You do not recover from the Exhausted status "
            "effect while running. Exhausted prevents Survivors from "
            "activating exhausting perks."
        ),
        activation="active",
        preconditions={"not-exhausted"},
        effects={"exhausted", "killer-stun"},
        interactions={"locker"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Hope",
        character="General",
        description=(
            "The growing odds of a successful escape fill you with hope "
            "and give you wings. As soon as the exit gates are powered "
            "you gain a 3/4/5% Haste status effect. Haste increases "
            "Survivor movement speed."
        ),
        activation="triggered",
        preconditions={"endgame"},
        effects={"haste"},
        coverage_tags={"chase", "endgame"},
    ),
    Perk(
        name="Hyperfocus",
        character="Rebecca Chambers",
        description=(
            "Whenever you hit a great basic Skill Check, you earn X "
            "Token, up to X. For each Token, basic Skill Checks: Appear "
            "X% more often. Spin X% faster. Whenever you hit a great, "
            "give X% more progress. Whenever you miss a basic Skill "
            "Check, hit a good Skill Check, or stop healing or "
            "repairing, lose all Tokens."
        ),
        preconditions={"great-skill-check"},
        effects={"great-skill-check", "skill-check-bonus"},
        interactions={"generator"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Inner Focus",
        character="Haddie Kaur",
        description=(
            "Whenever the Killer damages another Survivor, you see the "
            "Killer's Aura for Xs. You see other Survivors' Scratch "
            "Marks."
        ),
        activation="triggered",
        effects={"aura-read-killer"},

        coverage_tags={"information"},
    ),
    Perk(
        name="Inner Strength",
        character="Nancy Wheeler",
        description=(
            "You look inward and trust your instincts when you feel "
            "lost and alone. Each time you complete a Totem cleanse "
            "action, Inner Strength activates. If you are already "
            "afflicted by the Broken status effect, Inner Strength does "
            "not activate. While Inner Strength is active, hiding "
            "inside a locker for 10/9/8 seconds while injured "
            "automatically heals you from injured to healthy. Inner "
            "Strength becomes deactivated as soon as it has "
            "successfully triggered."
        ),
        preconditions={"totem-cleanse"},
        effects={"heal-one-state"},
        interactions={"locker", "totem"},
        coverage_tags={"healing"},
    ),
    Perk(
        name="Invocation: Treacherous Crows",
        character="Taurie Cain",
        description=(
            "While in the Basement next to the circle, use X to invoke. "
            "While invoking, other Survivors see your Aura and can join "
            "your Invocation. When the Invocation is completed: "
            "Whenever the Killer scares a Crow while a Survivor is in "
            "their Terror Radius, all Survivors see the Killer's Aura "
            "for Xs. You become injured. You gain Broken. Each "
            "Invocation can only be completed once per trial."
        ),
        activation="active",
        interactions={"basement"},
        effects={"aura-read-killer", "broken", "injured"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Invocation: Weaving Spiders",
        character="Sable Ward",
        description=(
            "While in the Basement next to the circle, use X to invoke. "
            "While invoking, other Survivors see your Aura and can join "
            "your Invocation. When the Invocation is completed: All "
            "Generators gain X permanent charges. You become injured. "
            "You gain Broken. Each Invocation can only be completed "
            "once per trial."
        ),
        activation="active",
        effects={"broken", "injured", "repair-speed"},
        interactions={"basement", "generator"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Iron Will",
        character="Jake Park",
        description=(
            "You're able to concentrate and enter a meditative-like "
            "state to numb some pain. Grunts of pain caused by injuries "
            "are reduced by 80/90/100%. Does not function while "
            "Exhausted . Does not inflict Exhausted . Exhausted "
            "prevents Survivors from activating exhausting perks."
        ),
        preconditions={"injured"},
        effects={"grunt-suppress"},
        coverage_tags={"chase", "stealth"},
    ),
    Perk(
        name="Kindred",
        character="General",
        description=(
            "Unlocks potential in one's aura reading ability. While you "
            "are on the hook, all Survivor's auras are revealed to all "
            "other Survivors. If The Killer is within a 8/12/16 meter "
            "range, The Killer's aura is revealed to you and all other "
            "Survivors. While a Survivor other than you is on the hook, "
            "all other Survivors’ auras are revealed to you. If The "
            "Killer is within a 8/12/16 meter range of the hooked "
            "Survivor, The Killer's aura is revealed to you."
        ),
        effects={"aura-show-survivor", "aura-read-killer", "aura-read-survivor"},
        interactions={"hook"},
        coverage_tags={"altruism", "information"},
    ),
    Perk(
        name="Last Stand",
        character="Michonne Grimes",
        description=(
            "After hiding for Xs within the Killer's Terror Radius, "
            "when you fast-vault, once per trial, stun the Killer for "
            "Xs if they are within Xm."
        ),
        activation="active",
        preconditions={"terror-radius"},
        effects={"killer-stun"},
        interactions={"window"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Leader",
        character="Dwight Fairfield",
        description=(
            "You're able to organize a team to cooperate more "
            "efficiently. Increases other Survivors' healing, sabotage, "
            "unhooking, cleansing, opening exit gates, and chest "
            "unlocking speeds by 20/25/30% when they are within a 10 "
            "meter range from you. Survivors can only be affected by "
            "one Leader effect at a time. Once out of range, this "
            "effect persists for 20 seconds."
        ),
        preconditions={"survivor-proximity"},
        effects={"action-speed"},
        interactions={"survivor"},
        coverage_tags={"altruism"},
    ),
    Perk(
        name="Left Behind",
        character="Bill Overbeck",
        description=(
            "Unlocks potential in one's aura reading ability. If you "
            "are the last Survivor remaining in the trial, you can see "
            "the aura of the Hatch within a 24/28/32 meter range."
        ),
        effects={"aura-read-hatch"},
        coverage_tags={"endgame", "information"},
    ),
    Perk(
        name="Light-Footed",
        character="Ellen Ripley",
        description=(
            "While healthy and running, your footsteps are silent to "
            "the Killer. Whenever you do a fast-action, cooldown: Xs."
        ),
        preconditions={"healthy"},
        effects={"noise-suppress"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Lightweight",
        character="General",
        description=(
            "Your running is light and soft, making your tracks harder "
            "to follow. Scratch marks stay visible 3/4/5 seconds less "
            "than normal, and their spacing is inconsistent."
        ),
        effects={"scratch-mark-suppress"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Lithe",
        character="Feng Min",
        description=(
            "After performing a rushed vault, you gain 50% Haste for 3 "
            "seconds. Causes the Exhausted status effect for 60/50/40 "
            "seconds. Lithe cannot be used while Exhausted . Haste "
            "increases Survivor movement speed. Exhausted prevents "
            "Survivors from activating exhausting perks."
        ),
        activation="triggered",
        preconditions={"not-exhausted"},
        effects={"exhausted", "haste"},
        interactions={"window"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Low Profile",
        character="Ada Wong",
        description=(
            "When all other Survivors are downed or hooked, for Xs: You "
            "make no Grunts of Pain. You leave no Pools of Blood. You "
            "leave no Scratch Marks."
        ),
        activation="triggered",
        effects={"blood-suppress", "grunt-suppress", "scratch-mark-suppress"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Lucky Break",
        character="Yui Kimura",
        description=(
            "You’ve had your share of scrapes and bruises, but luck’s "
            "always on your side. Lucky Break activates any time you "
            "are injured. While Lucky Break is active, you won’t leave "
            "trails of blood or scratch marks for a total of 40/50/60 "
            "seconds. While healthy, for each 1 second spent healing "
            "another Survivor, increase Lucky Break 's duration by 1 "
            "second. Lucky Break 's duration cannot increase beyond its "
            "starting value."
        ),
        activation="triggered",
        preconditions={"injured"},
        effects={"blood-suppress", "scratch-mark-suppress"},
        coverage_tags={"chase", "stealth"},
    ),
    Perk(
        name="Lucky Star",
        character="Ellen Ripley",
        description=(
            "While hiding in a Locker, you make no Grunts of Pain. "
            "Whenever you exit a Locker, for Xs: You see the Aura of "
            "the closest Generator. You see the Auras of other "
            "Survivors. You make no Grunts of Pain. You leave no Pools "
            "of Blood. Cooldown: Xs."
        ),
        activation="triggered",
        effects={"aura-read-generator", "aura-read-survivor", "blood-suppress", "grunt-suppress"},
        interactions={"locker"},
        coverage_tags={"information", "stealth"},
    ),
    Perk(
        name="Made for This",
        character="Gabriel Soma",
        description=(
            "While injured, whenever you finish healing another "
            "Survivor, you gain Endurance for Xs. While you have Deep "
            "Wound, you gain X% Haste."
        ),
        preconditions={"injured", "deep-wound", "heal-other"},
        effects={"endurance-self", "haste"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Mettle of Man",
        character="Ash Williams",
        description=(
            "Evil has a way of always finding you. After you earn 3 "
            "Protection Hit scoring events, Mettle of Man activates. "
            "Once activated, the next occasion that would put you into "
            "the dying state from the injured state is ignored. The "
            "next time you heal back to full health, your aura will be "
            "revealed to the Killer when you are further than 12/14/16 "
            "meters from the Killer. Mettle of Man will deactivate the "
            "next time you are put into the dying state. Increases your "
            "chances to be the Killer’s Obsession. The Killer can only "
            "be obsessed with one Survivor at a time."
        ),
        activation="triggered",
        effects={"endurance-self", "increased-obsession-chance"},
        interactions={"survivor"},
        coverage_tags={"altruism", "chase"},
    ),
    Perk(
        name="Mirrored Illusion",
        character="The Troupe",
        description=(
            "After repairing X% of Generators, while next to a Chest, "
            "Exit Gate Switch, Generator, or Totem, use X to create a "
            "static illusion for Xs."
        ),
        activation="active",
        preconditions={"repair-progress"},
        interactions={"chest", "exit-gate", "generator", "totem"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Moment of Glory",
        character="Trevor Belmont",
        description=(
            "After you rummage or unlock X Chests, while not Broken, "
            "when you become injured, gain Broken. If you do not take "
            "damage, after Xs, you are instantly healed."
        ),
        activation="triggered",
        effects={"broken", "heal-one-state"},
        interactions={"chest"},
        coverage_tags={"healing"},
    ),
    Perk(
        name="No Mither",
        character="David King",
        description=(
            "You are affected by the Broken status effect for the "
            "duration of the trial. Your thick blood coagulates "
            "practically instantly. You don't leave pools of blood. "
            "Grunts of pain caused by injuries are reduced by 100% at "
            "any time. Your recovery speed is increased by 15/20/25% "
            "and you can completely recover from the dying state. "
            "Broken prevents Survivors from being healed."
        ),
        effects={"broken", "grunt-suppress", "injured", "self-recovery"},
        coverage_tags={"anti-slug", "stealth"},
    ),
    Perk(
        name="No One Left Behind",
        character="General",
        description=(
            "It is inconceivable to leave someone behind. Once the exit "
            "gates are powered, you gain the following effects: "
            "50/75/100% bonus action speed when healing and unhooking "
            "other Survivors. When unhooking a Survivor, increase the "
            "Haste they gain by 10%. The auras of all other Survivors "
            "are revealed to you. Haste increases Survivor movement "
            "speed."
        ),
        activation="triggered",
        preconditions={"endgame"},
        effects={"aura-read-survivor", "haste", "heal-speed"},
        interactions={"hook", "survivor"},
        coverage_tags={"altruism", "endgame"},
    ),
    Perk(
        name="Object of Obsession",
        character="Laurie Strode",
        description=(
            "A supernatural bond links you to the Killer. While your "
            "aura is revealed to the Killer, the Killer's aura becomes "
            "visible to you and you gain a 2/4/6% bonus to healing, "
            "repairing and cleansing speed. If you are the Obsession, "
            "your aura is revealed to the Killer for 3 seconds once "
            "every 30 seconds. Increases your chances of being the "
            "Obsession. The Killer can only be obsessed with one "
            "Survivor at a time."
        ),
        effects={"aura-show-killer", "action-speed", "aura-read-killer", "increased-obsession-chance"},
        coverage_tags={"chase", "information"},
    ),
    Perk(
        name="Off the Record",
        character="Zarina Kassir",
        description=(
            "You’ve learned that a quiet approach is sometimes best. "
            "Once you are unhooked or escape from the hook, Off the "
            "Record activates for 30/35/40 seconds. This perk and its "
            "effects are disabled once the exit gates are powered. "
            "While Off the Record is active: You gain the Endurance "
            "Status Effect. Your aura will not be revealed to the "
            "Killer. Grunts of pain caused by injuries are reduced by "
            "100%. Endurance prevents a survivor from being downed, "
            "inflicting Deep Wound instead. Deep Wound will put a "
            "Survivor in the dying state unless it is mended before the "
            "timer runs out."
        ),
        activation="triggered",
        preconditions={"not-conspicuous", "unhook-self"},
        effects={"aura-block", "endurance-self", "grunt-suppress"},
        coverage_tags={"anti-tunnel", "stealth"},
    ),
    Perk(
        name="One-Two-Three-Four!",
        character="Vee Boonyasak",
        description=(
            "While idle, use X to perform, empowering all Survivors "
            "within Xm for up to Xs. While you are performing, other "
            "Survivors will see your Aura. You get special Skill Checks "
            "during that time: while healing or repairing, basic Skill "
            "Checks are X% more likely to appear. If you complete the "
            "performance, the effect ends after Xs. Cooldown: Xs."
        ),
        activation="active",
        preconditions={"survivor-proximity"},
        effects={"skill-check-bonus"},
        interactions={"survivor"},
        coverage_tags={"altruism"},
    ),
    Perk(
        name="Open-Handed",
        character="Ace Visconti",
        description=(
            "Strengthens the potential of you and your team's aura "
            "reading abilities. Increases aura reading ranges by "
            "8/12/16 meters. Survivors may only be affected by one "
            "Open-Handed effect at a time."
        ),
        effects={"aura-range-extend"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Overcome",
        character="Jonah Vasquez",
        description=(
            "Whenever you take damage: You retain your speed boost for "
            "Xs longer. You gain Exhausted for Xs."
        ),
        activation="triggered",
        preconditions={"injured", "not-exhausted"},
        effects={"exhausted", "haste"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Overzealous",
        character="Haddie Kaur",
        description=(
            "Whenever you bless or cleanse a Totem, until you take "
            "damage, you repair X% faster. If that Totem was a Hex "
            "Totem, the effect is doubled."
        ),
        activation="triggered",
        preconditions={"totem-cleanse"},
        effects={"repair-speed"},
        interactions={"totem"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Parental Guidance",
        character="Yoichi Asakawa",
        description=(
            "Whenever you stun the Killer, for Xs: You make no Grunts "
            "of Pain. You leave no Pools of Blood. You leave no Scratch "
            "Marks."
        ),
        activation="triggered",
        preconditions={"killer-stun"},
        effects={"blood-suppress", "grunt-suppress", "scratch-mark-suppress"},
        coverage_tags={"chase", "stealth"},
    ),
    Perk(
        name="Pharmacy",
        character="Quentin Smith",
        description=(
            "You have a knack for finding medicine. Unlocking chests is "
            "75/100/125% faster. The hearing distance for noises from "
            "unlocking chests is reduced by 16 meters. Pharmacy "
            "guarantees an Emergency Med-kit upon completing the "
            "interaction."
        ),
        effects={"item-addon"},
        interactions={"chest"},
        coverage_tags={"healing"},
    ),
    Perk(
        name="Plot Twist",
        character="Nicolas Cage",
        description=(
            "While injured, crouched and idle, use X to be downed "
            "silently. While downed this way, once per trial: You make "
            "no Grunts of Pain. You leave no Pools of Blood. You "
            "recover X% faster. You can fully recover. Whenever you "
            "recover this way: You gain X% Haste for Xs. You are healed "
            "instantly. When all Generators are completed, you can use "
            "this ability once again."
        ),
        activation="active",
        preconditions={"injured"},
        effects={"blood-suppress", "grunt-suppress", "haste", "heal-one-state", "self-recovery"},
        coverage_tags={"anti-slug", "stealth"},
    ),
    Perk(
        name="Plunderer's Instinct",
        character="General",
        description=(
            "Unlocks potential in one's aura reading ability. Reveal "
            "unopened chests and items when within a 32/48/64 meter "
            "range. Increases the odds of finding an item of higher "
            "rarity from chests by 50% ."
        ),
        effects={"aura-read-chest", "item-rarity-bonus"},
        interactions={"chest"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Poised",
        character="Jane Romero",
        description=(
            "Achieving goals boosts your confidence. When first "
            "starting repairs on a generator, reveal the Killer's aura "
            "for 8 seconds. When a generator is completed, you leave no "
            "scratch marks for 20/25/30 seconds."
        ),
        activation="triggered",
        preconditions={"generator-complete"},
        effects={"aura-read-killer", "scratch-mark-suppress"},
        interactions={"generator"},
        coverage_tags={"information", "stealth"},
    ),
    Perk(
        name="Potential Energy",
        character="Vittorio Toscano",
        description=(
            "While repairing, use X to earn Tokens instead of progress, "
            "up to X Tokens. While you have at least X Token, X to "
            "spend all Tokens and gain X% progress for each Token "
            "spent. Whenever you take damage, lose all Tokens."
        ),
        activation="active",
        interactions={"generator"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Power Struggle",
        character="Elodie Rakoto",
        description=(
            "While carried by the Killer, while you have at least X% "
            "wiggle and next to an Upright Pallet, you can drop it to "
            "stun the Killer. While downed, you see the Auras of "
            "Upright Pallets."
        ),
        activation="triggered",
        preconditions={"carry-self"},
        effects={"killer-stun"},
        interactions={"pallet"},
        coverage_tags={"anti-slug"},
    ),
    Perk(
        name="Premonition",
        character="General",
        description=(
            "You have the undeniable capability to sense danger. Get an "
            "auditory warning when looking in the direction of the "
            "Killer in a 45 degree cone within a range of 36 meters. "
            "Premonition has a cooldown of 60/45/30 seconds each time "
            "it activates."
        ),
        effects={"aura-read-killer"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Prove Thyself",
        character="Dwight Fairfield",
        description=(
            "For every other Survivor working on a generator within a 4 "
            "meter range, gain 6/8/10% repair speed bonus. This same "
            "bonus is also applied to all other Survivors within range. "
            "Survivors can only be affected by one Prove Thyself effect "
            "at a time."
        ),
        preconditions={"survivor-proximity"},
        effects={"repair-speed"},
        interactions={"generator", "survivor"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Quick & Quiet",
        character="Meg Thomas",
        description=(
            "You do not make as much noise as others when quickly "
            "vaulting over obstacles or hiding in lockers. The vault "
            "and hide actions' noise detection and audio range is "
            "reduced by 100%. This effect can only trigger once every "
            "25/20/15 seconds."
        ),
        effects={"noise-suppress"},
        interactions={"locker", "pallet", "window"},
        coverage_tags={"chase", "stealth"},
    ),
    Perk(
        name="Quick Gambit",
        character="Vittorio Toscano",
        description=(
            "While chased by the Killer: You see the Auras of other "
            "Survivors. Other Survivors repair X% faster. Whenever you "
            "take damage, cooldown: Xs."
        ),
        preconditions={"chase"},
        effects={"aura-read-survivor", "repair-speed"},
        interactions={"generator"},
        coverage_tags={"information", "repair"},
    ),
    Perk(
        name="Rapid Response",
        character="Orela Rose",
        description=(
            "Whenever you fast-exit a Locker, you gain Exhausted for "
            "Xs. Whenever you gain Exhausted, you see the Killer's Aura "
            "for Xs."
        ),
        activation="triggered",
        effects={"aura-read-killer", "exhausted"},
        interactions={"locker"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Reactive Healing",
        character="Ada Wong",
        description=(
            "While injured, whenever another Survivor within Xm of you "
            "takes damage, you gain X% missing healing progress."
        ),
        activation="triggered",
        preconditions={"survivor-proximity", "injured"},
        effects={"heal-speed"},
        interactions={"survivor"},
        coverage_tags={"healing"},
    ),
    Perk(
        name="Reassurance",
        character="Rebecca Chambers",
        description=(
            "Once per Hook State, while within Xm of a hooked Survivor, "
            "use X to stop the sacrifice progress for Xs."
        ),
        activation="active",
        interactions={"hook", "survivor"},
        coverage_tags={"anti-tunnel"},
    ),
    Perk(
        name="Red Herring",
        character="Zarina Kassir",
        description=(
            "You’ve noticed that people pay attention to whatever makes "
            "the loudest noise. After repairing a generator for at "
            "least 1 seconds, it will be highlighted to you with a "
            "yellow aura. The generator stays highlighted until it is "
            "fully repaired, you repair a new generator, or enter a "
            "locker. Entering any locker will trigger a loud noise "
            "indicator for The Killer at the highlighted generator's "
            "location. Red Herring can only be triggered once every "
            "25/20/15 seconds."
        ),
        activation="active",
        effects={"killer-distract"},
        interactions={"generator", "locker"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Repressed Alliance",
        character="Cheryl Mason",
        description=(
            "You’re accustomed to being hunted by malicious forces, and "
            "you’ve begun using it to your advantage. Repressed "
            "Alliance activates after repairing generators for a total "
            "of 55/50/45 seconds. When repairing a generator while the "
            "perk is active, press the Active Ability Button 1 to call "
            "upon The Entity to block the generator for 30 seconds. The "
            "perk deactivates. This interaction is not available if "
            "other Survivors are repairing the generator. Affected "
            "generators will be revealed by a white aura to all "
            "Survivors."
        ),
        activation="active",
        interactions={"generator"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Residual Manifest",
        character="Haddie Kaur",
        description=(
            "Whenever you blind the Killer, they gain Blindness for Xs. "
            "You can rummage Chests X time. The first time you rummage "
            "a Chest, it will contain an uncommon Flashlight."
        ),
        activation="triggered",
        effects={"killer-blind"},
        interactions={"chest", "item"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Resilience",
        character="General",
        description=(
            "You are motivated in dire situations. Grants 3/6/9% "
            "additional speed when repairing, sabotaging, healing, "
            "unhooking, vaulting, cleansing or blessing a Totem, "
            "opening exit gates, and unlocking while injured."
        ),
        preconditions={"injured"},
        effects={"action-speed"},
        coverage_tags={"chase", "repair"},
    ),
    Perk(
        name="Resurgence",
        character="Jill Valentine",
        description="Whenever you are unhooked, you gain X% healing progress.",
        activation="triggered",
        preconditions={"unhook-self"},
        effects={"heal-speed"},
        interactions={"hook"},
        coverage_tags={"anti-tunnel", "healing"},
    ),
    Perk(
        name="Road Life",
        character="Vee Boonyasak",
        description=(
            "While injured, not Broken and repairing a Generator: "
            "Whenever you hit a basic great Skill Check, you earn X "
            "Token. Whenever you miss a basic Skill Check, you lose X "
            "token. When you have X Tokens, spend all Tokens to heal X% "
            "faster until you stop healing."
        ),
        activation="triggered",
        preconditions={"great-skill-check", "injured"},
        effects={"heal-speed"},
        interactions={"generator"},
        coverage_tags={"healing", "repair"},
    ),
    Perk(
        name="Rookie Spirit",
        character="Leon Kennedy",
        description=(
            "After you hit X basic repair Skill Checks, while a "
            "Generator is regressing, you see its Aura."
        ),
        activation="triggered",
        effects={"aura-read-generator"},
        interactions={"generator"},
        coverage_tags={"information", "repair"},
    ),
    Perk(
        name="Saboteur",
        character="Jake Park",
        description=(
            "Unlocks potential in one's aura reading ability. See hook "
            "auras in a 56 meter radius from the pickup spot if another "
            "Survivor is being carried. Scourge Hooks are shown in "
            "yellow. Unlocks the ability to sabotage hooks without a "
            "Toolbox. Sabotaging a hook without a Toolbox takes 2.3 "
            "seconds. The sabotage action has a 70/65/60 second "
            "cooldown."
        ),
        activation="active",
        effects={"aura-read-hook"},
        interactions={"hook"},
        coverage_tags={"altruism"},
    ),
    Perk(
        name="Scavenger",
        character="Gabriel Soma",
        description=(
            "While repairing and while your Toolbox is empty, whenever "
            "you hit a great basic Skill Check, you earn X Token. When "
            "you have X Tokens, spend them all: Your Toolbox is "
            "recharged instantly. You repair X% slower for Xs. You can "
            "rummage Chests X time. The first time you rummage a Chest, "
            "it will contain an uncommon Toolbox."
        ),
        activation="triggered",
        preconditions={"great-skill-check"},
        effects={"item-recharge"},
        interactions={"chest", "generator", "item"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Scene Partner",
        character="Nicolas Cage",
        description=(
            "While you are within the Killer's Terror Radius, whenever "
            "you look at them: Scream, then see the Killer's Aura for "
            "Xs. There is a X% chance you will scream again.If you do, "
            "you see the Killer's Aura for Xs more. Cooldown: Xs."
        ),
        activation="triggered",
        preconditions={"terror-radius"},
        effects={"aura-read-killer"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Second Wind",
        character="Steve Harrington",
        description=(
            "When you have healed other Survivors for the equivalent of "
            "one health state, Second Wind activates. If you are "
            "already afflicted by the Broken status effect, Second Wind "
            "does not activate. While Second Wind is activated, the "
            "next time you are unhooked or you unhook yourself, you are "
            "affected by the Broken status effect. After a total "
            "duration of 28/24/20 seconds, Second Wind automatically "
            "heals you from injured to healthy. Second Wind deactivates "
            "once you become healthy or if you are put into the dying "
            "state before Second Wind successfully triggers. You lose "
            "the Broken status effect. Broken prevents Survivors from "
            "being healed."
        ),
        activation="triggered",
        preconditions={"heal-other", "unhook-self"},
        effects={"broken", "heal-one-state"},
        interactions={"hook", "survivor"},
        coverage_tags={"healing"},
    ),
    Perk(
        name="Self-Care",
        character="Claudette Morel",
        description=(
            "Unlocks the Self Care ability, which allows you to heal "
            "without a Med-kit at 25/30/35% normal healing speed."
        ),
        activation="active",
        preconditions={"injured", "not-broken"},
        effects={"heal-self"},
        coverage_tags={"healing"},
    ),
    Perk(
        name="Self-Preservation",
        character="Yun-Jin Lee",
        description="Whenever another Survivor is hooked, you gain Elusive for Xs.",
        activation="triggered",
        effects={"elusive"},
        interactions={"hook"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Shoulder the Burden",
        character="Taurie Cain",
        description=(
            "Once per trial, while you do not have X Hook States and "
            "are next to a hooked Survivor, use X to unhook them: They "
            "lose 1 Hook State. You gain 1 Hook State. You scream. You "
            "gain Exposed for Xs."
        ),
        activation="active",
        interactions={"hook", "survivor"},
        coverage_tags={"altruism"},
    ),
    Perk(
        name="Slippery Meat",
        character="General",
        description=(
            "You have developed an efficient way to get off hooks. "
            "Unlocks the ability to attempt to unhook yourself. Grants "
            "up to 3 extra escape attempts on the hook. Hook escape "
            "attempts have a 2/3/4% increased chance to succeed."
        ),
        interactions={"hook"},
    ),
    Perk(
        name="Small Game",
        character="General",
        description=(
            "You have the undeniable capability to sense danger. Get an "
            "auditory warning when looking in the direction of Totems "
            "in a 45-degree cone within a range of 8/10/12 meters. "
            "Small Game has a cooldown of 14/12/10 seconds each time it "
            "activates. For each Dull Totem and Hex Totem cleansed by "
            "any player, gain a Token. Small Game's detection cone is "
            "reduced by 5 degrees per token."
        ),
        effects={"aura-read-totem"},
        interactions={"totem"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Smash Hit",
        character="Yun-Jin Lee",
        description=(
            "Whenever you Pallet-stun the Killer: You gain X% Haste for "
            "Xs. You gain Exhausted for Xs."
        ),
        activation="triggered",
        preconditions={"killer-stun", "not-exhausted"},
        effects={"exhausted", "haste"},
        interactions={"pallet"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Sole Survivor",
        character="Laurie Strode",
        description=(
            "As more of your friends fall to the Killer, you become "
            "shrouded in isolation and the Killer's aura-reading "
            "abilities towards you are disrupted. Every time a fellow "
            "Survivor is killed or sacrificed, gain a token. For each "
            "token, your aura cannot be read by The Killer within a max "
            "range of 20/22/24 meters. When you're the last Survivor "
            "alive: Gain 75% action speed when repairing generators. "
            "Gain 50% action speed while opening an exit gate or the "
            "Hatch. Increases your chances of being The Killer's "
            "Obsession. The Killer can only be obsessed with one "
            "Survivor at a time."
        ),
        effects={"increased-obsession-chance", "action-speed", "aura-block"},
        coverage_tags={"endgame", "repair", "stealth"},
    ),
    Perk(
        name="Solidarity",
        character="Jane Romero",
        description=(
            "Sharing painful experiences has the power to heal. While "
            "injured, healing a Survivor without using a Med-kit also "
            "heals you at a 50/60/70% conversion rate."
        ),
        preconditions={"injured"},
        effects={"heal-speed"},
        interactions={"survivor"},
        coverage_tags={"healing"},
    ),
    Perk(
        name="Soul Guard",
        character="Cheryl Mason",
        description=(
            "You have been through immense hardship and you’re stronger "
            "for it. Gain the Endurance status effect for 4/6/8 seconds "
            "after being healed or having recovered from the dying "
            "state. While cursed by a Hex, you can fully recover from "
            "the dying state. This effect can only trigger once every "
            "30 seconds. Endurance prevents a Survivor from being "
            "downed, inflicting Deep Wound instead. Deep Wound will put "
            "a Survivor in the dying state unless it is mended before "
            "the timer runs out."
        ),
        activation="triggered",
        effects={"endurance-self", "self-recovery"},
        coverage_tags={"anti-slug", "chase"},
    ),
    Perk(
        name="Specialist",
        character="Lara Croft",
        description=(
            "Whenever you rummage or unlock a Chest, you earn X Token, "
            "up to X. While repairing a Generator, whenever you hit a "
            "great basic Skill Check, spend all Tokens. For each Token "
            "spent, the Generator gains X% permanent progress."
        ),
        activation="triggered",
        preconditions={"great-skill-check"},
        effects={"repair-speed"},
        interactions={"chest", "generator"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Spine Chill",
        character="General",
        description=(
            "An unnatural tingle warns you of impending doom. Get "
            "notified when the Killer is looking at you with a clear "
            "line of sight within a 36-meter range. Your speed while "
            "repairing, sabotaging, healing, unhooking, cleansing, "
            "blessing, opening exit gates and unlocking is increased by "
            "2/4/6%. The effects of Spine Chill linger for 0.5 seconds "
            "after the Killer looks away or is out of range."
        ),
        effects={"aura-read-killer", "action-speed"},
        coverage_tags={"information", "repair"},
    ),
    Perk(
        name="Sprint Burst",
        character="Meg Thomas",
        description=(
            "When you start running, gain 50% Haste for a maximum of 3 "
            "seconds. Causes the Exhausted status effect for 60/50/40 "
            "seconds. Sprint Burst cannot be used while Exhausted . You "
            "do not recover from the Exhausted status effect while "
            "running. Haste increases Survivor movement speed. "
            "Exhausted prevents Survivors from activating exhausting "
            "perks."
        ),
        activation="triggered",
        preconditions={"not-exhausted"},
        effects={"exhausted", "haste"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Stake Out",
        character="David Tapp",
        description=(
            "Getting close to the Killer fills you with determination. "
            "For each 15 seconds you are standing within the Killer "
            "Terror Radius and not in a chase, you gain a token up to a "
            "maximum of 2/3/4 tokens. When Stake Out has at least 1 "
            "token, good Skill Checks are considered great Skill "
            "Checks, consume 1 token , and grant an additional 1% bonus "
            "to generator repair progress."
        ),
        preconditions={"terror-radius"},
        effects={"great-skill-check", "skill-check-bonus"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Still Sight",
        character="The Troupe",
        description=(
            "After being idle for Xs, within Xm, until you start "
            "moving: You see the Killer's Aura. You see the Auras of "
            "Chests. You see the Auras of Generators."
        ),
        effects={"aura-read-chest", "aura-read-generator", "aura-read-killer"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Streetwise",
        character="Nea Karlsson",
        description=(
            "Long nights out taught you to do a lot with what you've "
            "got. The first time you deplete an Item with charges, see "
            "the Killer's Aura for 8 seconds. Items with charges "
            "retrieved from Chests have +60/70/80% charges. \"You're "
            "doing it wrong! Let me show you how it's done.\" - Nea"
        ),
        activation="triggered",
        effects={"aura-read-killer"},
        interactions={"chest", "item"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Strength in Shadows",
        character="Sable Ward",
        description=(
            "While in the Basement: You can heal yourself at X% speed. "
            "Whenever you finish healing, you see the Killer's Aura for "
            "Xs."
        ),
        interactions={"basement"},
        effects={"aura-read-killer", "heal-self"},
        coverage_tags={"healing", "information"},
    ),
    Perk(
        name="Teamwork: Collective Stealth",
        character="Renato Lyra",
        description=(
            "Whenever another Survivor finishes healing you, while "
            "within Xm of each other, you both leave no Scratch Marks. "
            "When either of you leaves the range, this ends after Xs."
        ),
        activation="triggered",
        preconditions={"survivor-proximity", "heal-other"},
        effects={"scratch-mark-suppress"},
        interactions={"survivor"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Teamwork: Full Circuit",
        character="Dustin Henderson",
        description=(
            "For each other Survivor repairing a Generator with you, "
            "good basic Skill Check zones are X% bigger. While "
            "repairing with at least 1 other Survivor, you repair X% "
            "faster."
        ),
        preconditions={"survivor-proximity"},
        effects={"repair-speed", "skill-check-bonus"},
        interactions={"generator", "survivor"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Teamwork: Power of Two",
        character="Thalita Lyra",
        description=(
            "Whenever you finish healing another Survivor, while you "
            "stay within Xm of each other, you both gain X% Haste. When "
            "either of you leaves the range, this ends after Xs."
        ),
        activation="triggered",
        preconditions={"survivor-proximity", "heal-other"},
        effects={"haste"},
        interactions={"survivor"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Teamwork: Soft-Spoken",
        character="Eleven",
        description=(
            "For each other Survivor repairing a Generator with you, "
            "the range of Generator repair noises is X% smaller. While "
            "repairing with at least 1 other Survivor, you repair X% "
            "faster."
        ),
        preconditions={"survivor-proximity"},
        effects={"noise-suppress", "repair-speed"},
        interactions={"generator", "survivor"},
        coverage_tags={"repair", "stealth"},
    ),
    Perk(
        name="Teamwork: Throw Down",
        character="Michonne Grimes",
        description=(
            "Whenever you blind or Pallet-stun the Killer, for Xs, "
            "other injured Survivors within Xm: Gain Endurance. See the "
            "Killer's Aura."
        ),
        activation="triggered",
        preconditions={"killer-stun"},
        effects={"aura-read-killer", "endurance-other"},
        interactions={"pallet", "survivor"},
        coverage_tags={"altruism", "chase"},
    ),
    Perk(
        name="Teamwork: Toughen Up",
        character="Rick Grimes",
        description=(
            "Whenever another Survivor within Xm of you blinds or "
            "Pallet-stuns the Killer, for Xs: You make no Grunts of "
            "Pain. You leave no Pools of Blood. You leave no Scratch "
            "Marks."
        ),
        activation="triggered",
        preconditions={"killer-stun"},
        effects={"blood-suppress", "grunt-suppress", "scratch-mark-suppress"},
        interactions={"survivor"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Technician",
        character="Feng Min",
        description=(
            "You are apt at handling machinery with the greatest care "
            "and precision. The noises caused by your repairs and their "
            "hearing distance are reduced by 8 meters. On a failed "
            "repair Skill Check, the following effects happen: The "
            "generator explosion will be prevented. The generator loses "
            "progress as usual. An additional 5/4/3% progress is lost."
        ),
        effects={"noise-suppress"},
        interactions={"generator"},
        coverage_tags={"repair", "stealth"},
    ),
    Perk(
        name="Tenacity",
        character="David Tapp",
        description=(
            "There is nothing stopping you. Your ferocious tenacity in "
            "dire situations allows you to, while in the dying state, "
            "have 30/40/50% Haste and gain recovery progress while "
            "crawling. While you are in the dying state, your aura "
            "cannot be read by the Killer and Grunts of pain are "
            "reduced by 75%. Haste increases Survivor movement speed."
        ),
        preconditions={"dying"},
        effects={"crawl-speed", "recovery-speed"},
        coverage_tags={"anti-slug"},
    ),
    Perk(
        name="This Is Not Happening",
        character="General",
        description=(
            "You perform at your best when you are under extreme "
            "stress. Great Skill Check success zones when repairing and "
            "healing get 10/20/30% bigger when you are injured."
        ),
        preconditions={"injured"},
        effects={"great-skill-check", "skill-check-bonus"},
        coverage_tags={"repair"},
    ),
    Perk(
        name="Troubleshooter",
        character="Gabriel Soma",
        description=(
            "While chased by the Killer: You see the Aura of the "
            "Generator with the most progress. Whenever you drop a "
            "Pallet, you see the Killer's Aura for Xs. When the Killer "
            "stops chasing you, this ends after Xs."
        ),
        preconditions={"chase"},
        effects={"aura-read-generator", "aura-read-killer"},
        interactions={"generator", "pallet"},
        coverage_tags={"chase", "information"},
    ),
    Perk(
        name="Unbreakable",
        character="Bill Overbeck",
        description=(
            "Past battles have taught you a thing or two about "
            "survival. Grants the ability to fully recover from the "
            "dying state once per trial . Increases dying recovery "
            "speed by 25/30/35%."
        ),
        preconditions={"dying"},
        effects={"recovery-speed", "self-recovery"},
        coverage_tags={"anti-slug"},
    ),
    Perk(
        name="Up the Ante",
        character="Ace Visconti",
        description=(
            "All will be well in the end; you just know it. Your "
            "confidence strengthens the feeling of hope for those "
            "around you. For each other Survivor still alive, grant a "
            "1/2/3% bonus of luck to all remaining Survivors. Unlocks "
            "the ability to attempt to unhook yourself for all "
            "Survivors."
        ),

    ),
    Perk(
        name="Urban Evasion",
        character="Nea Karlsson",
        description=(
            "Years of evading the cops taught you a thing or two about "
            "stealth. While crouching, you have 90/95/100% Haste . "
            "Haste increases Survivor movement speed."
        ),
        effects={"haste"},
        coverage_tags={"stealth"},
    ),
    Perk(
        name="Vigil",
        character="Quentin Smith",
        description=(
            "You look over your friends even in dire situations. You "
            "and Survivors within 16 meters recover 44/55/66% faster "
            "from the Blindness , Broken , Exhausted , Exposed , "
            "Hemorrhage , Hindered , Mangled and Oblivious status "
            "effects. Survivors can only be affected by one Vigil's "
            "effect at a time. Once out of range, this effect persists "
            "for 15 seconds."
        ),
        preconditions={"survivor-proximity"},
        effects={"exhaustion-recovery"},
        interactions={"survivor"},
        coverage_tags={"chase"},
    ),
    Perk(
        name="Visionary",
        character="Felix Richter",
        description=(
            "You’re remarkably focused on your means of escape. You see "
            "generator’s auras within 32 meters. Anytime a generator is "
            "completed, Visionary is disabled for 20/18/16 seconds."
        ),
        effects={"aura-read-generator"},
        interactions={"generator"},
        coverage_tags={"information"},
    ),
    Perk(
        name="Wake Up!",
        character="Quentin Smith",
        description=(
            "Unlocks potential in one's aura reading ability. Once all "
            "generators are powered, exit gates are revealed to you. "
            "While opening the exit gates, reveal your aura to other "
            "Survivors. While this perk is active, open the exit gates "
            "8/10/12.5% faster for each Survivor still alive."
        ),
        activation="triggered",
        preconditions={"endgame"},
        effects={"aura-show-survivor", "aura-read-exit-gate"},
        interactions={"exit-gate"},
        coverage_tags={"endgame", "information"},
    ),
    Perk(
        name="We See You",
        character="Eleven",
        description=(
            "Whenever the Killer sees your Aura, you earn X Token. "
            "Cooldown: Xs. When you have X Tokens, spend them all. "
            "Then, all Survivors see the Killer's Aura for Xs."
        ),
        activation="triggered",
        effects={"aura-read-killer"},
        coverage_tags={"information"},
    ),
    Perk(
        name="We'll Make It",
        character="General",
        description=(
            "Helping others heightens your morale. When you rescue a "
            "Survivor from a hook, gain a 100% speed increase while "
            "healing others for 30/60/90 seconds."
        ),
        preconditions={"unhook-other"},
        effects={"heal-speed"},
        interactions={"hook", "survivor"},
        coverage_tags={"altruism", "healing"},
    ),
    Perk(
        name="We're Gonna Live Forever",
        character="David King",
        description=(
            "Your few friends deserve the best protection. When healing "
            "another Survivor in the dying state, your healing speed is "
            "increased by 100%. Once healing is complete, the healed "
            "Survivor gains the Endurance status effect for 6/8/10 "
            "seconds. This effect has a 30-second cooldown. Endurance "
            "prevents a Survivor from being downed, inflicting Deep "
            "Wound instead. Deep Wound will put a Survivor in the dying "
            "state unless it is mended before the timer runs out."
        ),
        activation="triggered",
        effects={"endurance-other", "heal-speed"},
        interactions={"survivor"},
        coverage_tags={"altruism", "healing"},
    ),
    Perk(
        name="Wicked",
        character="Sable Ward",
        description=(
            "While in the Basement, you can unhook yourself. Whenever "
            "you are unhooked, you see the Killer's Aura for Xs."
        ),
        effects={"aura-read-killer", "self-recovery"},
        interactions={"basement", "hook"},
        coverage_tags={"anti-tunnel", "information"},
    ),
    Perk(
        name="Windows of Opportunity",
        character="Kate Denson",
        description=(
            "Unlocks potential in one's aura reading ability. Auras of "
            "pallets, breakable walls, and vault locations are revealed "
            "to you when within a 24/28/32 meter range."
        ),
        effects={"aura-read-pallet", "aura-read-window"},
        interactions={"pallet", "window"},
        coverage_tags={"chase", "information"},
    ),
    Perk(
        name="Wiretap",
        character="Ada Wong",
        description=(
            "After repairing X% of Generators, while next to a "
            "Generator, use X to trap it for Xs or until the Killer "
            "damages that Generator. All Survivors see that Generator's "
            "Aura for that time. While the Killer is within Xm of that "
            "Generator, all Survivors see the Killer's Aura."
        ),
        activation="active",
        preconditions={"repair-progress"},
        effects={"aura-read-generator", "aura-read-killer"},
        interactions={"generator"},
        coverage_tags={"chase", "information"},
    ),
]

