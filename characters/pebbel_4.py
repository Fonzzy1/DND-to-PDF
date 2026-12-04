from py import (
    AbilityScore,
    CasterLevel,
    Character,
    ClassLevel,
    Feature,
    HitPoints,
MagicArmour,
    InitiativeProficiency,
    LanguageProficiency,
    MagicMiscItem,
    MiscItem,
    Reference,
    SavingThrow,
    Size,
    Skill,
    Source,
    Speed,
    Spell,
    SpellAccess,
    SpellPool,
    Tool,
    ToolProficiency,
    Weapon,
    WeaponProficiency,
    
)

from characters.pebbel_3 import pebble

level_4_pool = SpellPool(
    name="Wizard",
    ability="intelligence",
    prepared_spell_rule="wizard_table",
    spells=[
        SpellAccess(Spell("Suggestion", 2, school="enchantment")),
        SpellAccess(Spell("Detect Thoughts", 2, school="divination")),
        SpellAccess(Spell("True Strike", 0, school="divination")),

    ],
)



wizard_level_3 = ClassLevel(
    name="Wizard",
    level=4,
    hit_die=6,
    hp_roll=3,
    reference=Reference(page=165),
    features=[CasterLevel(amount=1),
              ],
sources = [Source("Ability Score Improvement", features=[AbilityScore("intelligence", amount=2)])],
    spell_pools=[level_4_pool],
)

pebble.classes.append(wizard_level_3)

pebble.race.features.append(HitPoints(amount=1))

pebble.items += [
MagicMiscItem("Pebble's Woundorus Cloak of Pocket Dimensions", features = [Feature('Deep Pockets', '+50 Carry Capacity, 30 pockets, items that fit in pockets go to a pocket dimension')]),
MagicArmour("Pebble's Skyright Boots", features = [Feature("Fire Resitance"), Feature("+20 foot jump distance")]),
MagicMiscItem("Pebble's Telescopic Glasses", features = [Feature("Darkvision"), Feature("See Through Weather"), Feature("Far Sight", "See objects up to 5 miles away as if they were in normal range")])
            ]



