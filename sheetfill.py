"""Populate sheet_template.html from a simple Python dictionary.

Requires: lxml  (pip install lxml)

Skill pip values:
    "none"      -> empty circle
    "half"      -> half-filled circle (Half Proficiency)
    "prof"      -> fully filled circle (Proficiency)
    "expertise" -> fully filled circle + arrow (Expertise)

Boolean pip values:
    True  -> filled / checked
    False -> empty / unchecked
"""

from lxml import html as lhtml
from lxml import etree

TEMPLATE_PATH = "sheet.html"
OUTPUT_PATH = "character_sheet_filled.html"

# =============================================================================
# EDIT YOUR CHARACTER HERE
# =============================================================================
CHARACTER = {
    # --- Header ---
    "char-name": "Pebble",
    "char-class": "Illusionist Wizard",
    "level-field": "4",
    # --- Profile ---
    "char-species": "Dwarf",
    "char-background": "Criminal",
    "char-deity": "N/A",
    "lang-native": "Dwarvish",
    "lang-known": "Common",
    "lang-known2": "Common Sign",
    # --- Appearance ---
    "char-age": "326",
    "char-gender": "Male",
    "char-weight": "89kg",
    "char-height": "4 foot 6",
    "char-eyes": "Brown",
    "char-hair": "Grey",
    "char-appearance-1": "Skin weathered by years in the sun.",
    "char-appearance-2": "Visible scars on his face and hands.",
    "char-appearance-3": "A long grey beard.",
    "char-appearance-4": "Always seen in his purple traveling cloak.",
    "char-appearance-5": "",
    # --- Personality ---
    "char-alignment": "CG",
    "char-ideal": "People are responsible, not organisations.",
    "char-bond": "My home, my nation.",
    "char-flaw": "Can't leave something alone",
    "char-goal-short": "Investigate the continent",
    "char-goal-medium": "Protect the homeland",
    "char-goal-long": "Find a way to retire",
    "trait-1-adj": "Snoopy",
    "trait-1-verb": "Open things even if I'm not supposed to.",
    "trait-2-adj": "Loyal",
    "trait-2-verb": "Will go to war for the people I care about.",
    "trait-3-adj": "Pragmatic",
    "trait-3-verb": "Do what is needed, not what I want.",
    # --- Ability Scores, Mods, Saves & Notes ---
    "prof-bonus": "+2",
    "score-str": "10",
    "mod-str": "+0",
    "save-str": "+0",
    "pip--save-str": False,
    "ability-note-str": "",
    "score-dex": "16",
    "mod-dex": "+3",
    "save-dex": "+3",
    "pip--save-dex": False,
    "ability-note-dex": "",
    "score-con": "14",
    "mod-con": "+2",
    "save-con": "+2",
    "pip--save-con": False,
    "ability-note-con": "",
    "score-int": "18",
    "mod-int": "+4",
    "save-int": "+6",
    "pip--save-int": True,
    "ability-note-int": "",
    "score-wis": "10",
    "mod-wis": "+0",
    "save-wis": "+2",
    "pip--save-wis": True,
    "ability-note-wis": "",
    "score-cha": "8",
    "mod-cha": "-1",
    "save-cha": "-1",
    "pip--save-cha": False,
    "ability-note-cha": "",
    # --- Skills ("none" | "half" | "prof" | "expertise") ---
    "pip-skill-Athletics": "none",
    "skill-Athletics": "-",
    "skill-total-Athletics": "+0",
    "pip-skill-Acrobatics": "none",
    "skill-Acrobatics": "-",
    "skill-total-Acrobatics": "+3",
    "pip-skill-Sleight-of-Hand": "prof",
    "skill-Sleight-of-Hand": "+2",
    "skill-total-Sleight-of-Hand": "+5",
    "pip-skill-Stealth": "prof",
    "skill-Stealth": "+2",
    "skill-total-Stealth": "+5",
    "pip-skill-Arcana": "prof",
    "skill-Arcana": "+2",
    "skill-total-Arcana": "+6",
    "pip-skill-History": "none",
    "skill-History": "—",
    "skill-total-History": "+4",
    "pip-skill-Investigation": "expertise",
    "skill-Investigation": "+4",
    "skill-total-Investigation": "+8",
    "pip-skill-Nature": "none",
    "skill-Nature": "—",
    "skill-total-Nature": "+4",
    "pip-skill-Religion": "none",
    "skill-Religion": "—",
    "skill-total-Religion": "+4",
    "pip-skill-Animal-Handling": "none",
    "skill-Animal-Handling": "—",
    "skill-total-Animal-Handling": "+0",
    "pip-skill-Insight": "none",
    "skill-Insight": "—",
    "skill-total-Insight": "+0",
    "pip-skill-Medicine": "none",
    "skill-Medicine": "—",
    "skill-total-Medicine": "+0",
    "pip-skill-Perception": "none",
    "skill-Perception": "—",
    "skill-total-Perception": "+0",
    "pip-skill-Survival": "none",
    "skill-Survival": "—",
    "skill-total-Survival": "+0",
    "pip-skill-Deception": "none",
    "skill-Deception": "—",
    "skill-total-Deception": "-1",
    "pip-skill-Intimidation": "none",
    "skill-Intimidation": "—",
    "skill-total-Intimidation": "-1",
    "pip-skill-Performance": "none",
    "skill-Performance": "—",
    "skill-total-Performance": "-1",
    "pip-skill-Persuasion": "none",
    "skill-Persuasion": "—",
    "skill-total-Persuasion": "-1",
    # --- Training & Proficiencies ---
    "pip-prof-light": True,
    "pip-prof-medium": False,
    "pip-prof-heavy": False,
    "pip-prof-shields": False,
    "pip-prof-simple": True,
    "pip-prof-martial": False,
    "prof-other": "Thieves' Tools",
    "misc-field-1": "",
    "misc-field-2": "",
    "misc-field-3": "",
    "misc-field-4": "",
    # --- Awareness ---
    "pass-perc": "10",
    "pass-ins": "10",
    "pass-inv": "18",
    "char-darkvision": "60",
    "char-senses-2": "",
    "char-senses-3": "",
    "char-senses-4": "",
    # --- Actions ---
    "action-1-name": "Dagger",
    "action-1-detail": "+5 | 1d4 + 3 Prc | 20/60 ft",
    "action-1-uses": "",
    "action-2-name": "True Strike (Dagger)",
    "action-2-detail": "+6 | 1d4 + 4 Prc/Rad | 20/60ft.",
    "action-2-uses": "",
    "action-3-name": "Mind Sliver",
    "action-3-detail": "Int save | 1d6 Psy + −1d4 to next save | 60 ft",
    "action-3-uses": "",
    "action-4-name": "Mage Hand",
    "action-4-detail": "Floating hand to manupulate objects | 10 turns | 30ft",
    "action-4-uses": "",
    "action-5-name": "Prestidigation",
    "action-5-detail": "Sensory, Fire, Clean, Minor Sense/Create",
    "action-5-uses": "",
    "action-6-name": "Message",
    "action-6-detail": "Whiper to a creature in Range (can be hidden) | 120ft",
    "action-6-uses": "",
    "action-7-name": "",
    "action-7-detail": "",
    "action-7-uses": "",
    "action-8-name": "",
    "action-8-detail": "",
    "action-8-uses": "",
    # --- Bonus Actions ---
    "bonus-1-name": "Minor Illusion",
    "bonus-1-detail": "Int S |Sound + object image (5-ft cube) | 10 turns | 90 ft",
    "bonus-1-uses": "",
    "bonus-2-name": "Stone Cunning",
    "bonus-2-detail": "Blind Vision on Stone | 60 turns | 60 ft",
    "bonus-2-uses": "2/day",
    "bonus-3-name": "",
    "bonus-3-detail": "",
    "bonus-3-uses": "",
    "bonus-4-name": "",
    "bonus-4-detail": "",
    "bonus-4-uses": "",
    "bonus-5-name": "",
    "bonus-5-detail": "",
    "bonus-5-uses": "",
    # --- Features ---
    "feature-track-1": "Initiative Swap",
    "feature-1-detail": "Swap initiative with a willing character",
    "feature-1-uses": "",
    "feature-track-2": "Dwarven Resiliance",
    "feature-2-detail": "Advantage against poision",
    "feature-2-uses": "",
    "feature-track-3": "Far Sight",
    "feature-3-detail": "See through weather sight extended to 5 miles",
    "feature-3-uses": "",
    "feature-track-4": "Drake Knowledge",
    "feature-4-detail": "Advantage on checks about Drakes",
    "feature-4-uses": "",
    "feature-track-5": "Illusion Savant",
    "feature-5-detail": "No need for verbal components on illusions",
    "feature-5-uses": "",
    "feature-track-6": "",
    "feature-6-detail": "",
    "feature-6-uses": "",
    "feature-track-7": "",
    "feature-7-detail": "",
    "feature-7-uses": "",
    "feature-track-8": "",
    "feature-8-detail": "",
    "feature-8-uses": "",
    "feature-track-9": "",
    "feature-9-detail": "",
    "feature-9-uses": "",
    "feature-track-10": "",
    "feature-10-detail": "",
    "feature-10-uses": "",
    # --- Inventory (Page 1 Notable Equipment) ---
    "inventory-plain-1": "Daggers x1",
    "inventory-plain-2": "Theive's Tools x1",
    "inventory-plain-3": "Telescopic Eye Glasses",
    "inventory-plain-4": "Skyryite Boots",
    "inventory-plain-5": "Cloak of Pocket Dimension",
    "inventory-plain-6": "",
    # --- Spellcasting ---
    "spell-ability": "INT",
    "spell-mod": "+4",
    "spell-dc": "14",
    "spell-atk": "+6",
    "spell-slot-1": "4",
    "spell-slot-2": "3",
    "spell-slot-3": "",
    "spell-slot-4": "",
    "spell-slot-5": "",
    "spell-slot-6": "",
    "spell-slot-7": "",
    "spell-slot-8": "",
    "spell-slot-9": "",
    # Optional expended slot pips: "pip-spell-slot-1-1": True, ...
    # --- Physicality ---
    "char-size": "M",
    "speed-field": "30",
    "misc-field-5": "",
    "rc-grapple-dc": "10",
    "rc-unarmed-hit": "+2",
    "rc-unarmed-dmg": "1",
    "rc-carry": "150+50",
    "rc-push": "300",
    "rc-long-jump": "5 / 10 ft",
    "rc-high-jump": "1 / 3 ft",
    # --- Endurance ---
    "ac-field": "13",
    "shield-pip": False,
    "char-hp-max": "28",
    "char-hp-temp": "",
    "hd-field": "4d6",
    # Optional hit dice pips: "pip-hd-1": True, ... (1..20)
    "char-resistances": "psn res, fir res",
    # Optional death save pips: "pip-death-success-1": True, "pip-death-failure-1": True
    "char-conditions": "",
    "char-hp-display": "",
    "char-concentration-spell": "",
    "insp-star-check": False,
    "init-field": "+5",
    # --- Page 2: Inventory, Attunement, Currency, Notes ---
    "p2-inventory-1": "Book on history of Continent \nCrowbar \nInk \nInk Pen \nLamp \n0il x8, \nParchment x8 \nTinderBox \nStaff",
    "p2-inventory-2": "Scroll of Dispell Magic",
    "p2-inventory-3": "",
    "p2-inventory-4": "",
    "attune-1": "Cloak of Pocket Dimension",
    "attune-2": "Skyright Boots",
    "attune-3": "",
    "currency-cp": "",
    "currency-sp": "",
    "currency-gp": "",
    "currency-pp": "",
    "char-xp-extra-1": "",
    "char-xp-extra-2": "",
    "char-xp-extra-3": "",
    "char-xp-extra-4": "",
    "char-xp-extra-5": "",
    "p2-notes-left": "",
    "p2-notes-right": "",
    # --- Page 2: Spells (rows 0..12 have lvl/name/range/atkdc/source; 13..38 have name/source) ---
    # All rows have boolean pips: pip-spell-{i}-prep, conc, ritual, semantic
    # "spell-0-lvl": "0",
    # "spell-0-name": "Minor Illusion",
    # "spell-0-range": "60 ft",
    # "spell-0-atkdc": "Inv",
    # "spell-0-source": "Wiz",
    # "pip-spell-0-prep": True,
    # "pip-spell-0-conc": False,
    # "pip-spell-0-ritual": False,
    # "pip-spell-0-semantic": True,


    "spell-0-lvl": "1",
    "spell-0-name": "Detect Magic: See aura around magical Items",
    "spell-0-range": "30 ft",
    "spell-0-atkdc": "",
    "spell-0-source": "PHB 262",
    "pip-spell-0-prep": False,
    "pip-spell-0-conc": False,
    "pip-spell-0-ritual": True,
    "pip-spell-0-semantic": False,

    "spell-1-lvl": "1",
    "spell-1-name": "Find Familiar: Summon Crabby",
    "spell-1-range": "100 ft",
    "spell-1-atkdc": "",
    "spell-1-source": "PHB 272",
    "pip-spell-1-prep": False,
    "pip-spell-1-conc": False,
    "pip-spell-1-ritual": True,
    "pip-spell-1-semantic": False,

    "spell-2-lvl": "1",
    "spell-2-name": "Fog Cloud: 20ft (+20 per level) cloud of fog",
    "spell-2-range": "120 ft",
    "spell-2-atkdc": "",
    "spell-2-source": "PHB 276",
    "pip-spell-2-prep": False,
    "pip-spell-2-conc": True,
    "pip-spell-2-ritual": False,
    "pip-spell-2-semantic": False,

    "spell-3-lvl": "1",
    "spell-3-name": "Mage Armor: Increace Armour by 3 for 8h",
    "spell-3-range": "Touch",
    "spell-3-atkdc": "",
    "spell-3-source": "PHB 293",
    "pip-spell-3-prep": True,
    "pip-spell-3-conc": False,
    "pip-spell-3-ritual": False,
    "pip-spell-3-semantic": False,

    "spell-4-lvl": "1",
    "spell-4-name": "Disguise Self: Change Apearance 1h",
    "spell-4-range": "Self",
    "spell-4-atkdc": "Int Chk",
    "spell-4-source": "PHB 262",
    "pip-spell-4-prep": False,
    "pip-spell-4-conc": False,
    "pip-spell-4-ritual": False,
    "pip-spell-4-semantic": False,

    "spell-5-lvl": "1",
    "spell-5-name": "Illusory Script: Only you or intended reader can read",
    "spell-5-range": "Touch",
    "spell-5-atkdc": "",
    "spell-5-source": "PHB 288",
    "pip-spell-5-prep": False,
    "pip-spell-5-conc": False,
    "pip-spell-5-ritual": True,
    "pip-spell-5-semantic": False,

    "spell-6-lvl": "1",
    "spell-6-name": "Silent Image: Up to 15 cube, can move as action",
    "spell-6-range": "120ft",
    "spell-6-atkdc": "Int Chk",
    "spell-6-source": "PHB 316",
    "pip-spell-6-prep": False,
    "pip-spell-6-conc": True,
    "pip-spell-6-ritual": False,
    "pip-spell-6-semantic": False,

    "spell-7-lvl": "1",
    "spell-7-name": "Identify: Learn Magical Properties",
    "spell-7-range": "Touch",
    "spell-7-atkdc": "",
    "spell-7-source": "PHB 287",
    "pip-spell-7-prep": False,
    "pip-spell-7-conc": False,
    "pip-spell-7-ritual": True,
    "pip-spell-7-semantic":False ,

    "spell-8-lvl": "2",
    "spell-8-name": "Suggestion: 25 Words to command",
    "spell-8-range": "30ft",
    "spell-8-atkdc": "Wis",
    "spell-8-source": "PHB 321",
    "pip-spell-8-prep": False,
    "pip-spell-8-conc": True,
    "pip-spell-8-ritual": False,
    "pip-spell-8-semantic": False,

    "spell-9-lvl": "2",
    "spell-9-name": "Detect Thoughts: Sense or Read",
    "spell-9-range": "Self",
    "spell-9-atkdc": "Wis",
    "spell-9-source": "PHB 262",
    "pip-spell-9-prep": False,
    "pip-spell-9-conc": False,
    "pip-spell-9-ritual": False,
    "pip-spell-9-semantic": False,

    "spell-10-lvl": "2",
    "spell-10-name": "Invisibility: Turn Invisibule (1h)",
    "spell-10-range": "Touch",
    "spell-10-atkdc": "",
    "spell-10-source": "PHB 289",
    "pip-spell-10-prep": False,
    "pip-spell-10-conc": True,
    "pip-spell-10-ritual": False,
    "pip-spell-10-semantic": False,

    "spell-11-lvl": "2",
    "spell-11-name": "Mirror Image: 3 illusions. If attacked, roll 1d6/illusion to redirect hit",
    "spell-11-range": "Self",
    "spell-11-atkdc": "",
    "spell-11-source": "PHB 299",
    "pip-spell-11-prep": False,
    "pip-spell-11-conc": False,
    "pip-spell-11-ritual": False,
    "pip-spell-11-semantic": False,
    
}


def set_skill_pip(svg, state: str) -> None:
    """Set skill SVG pip to 'none', 'half', 'prof', or 'expertise'."""
    state = (state or "none").strip().lower()
    if state in ("none", "0", "false", ""):
        left_op, right_op, arrow_op = "0", "0", "0"
    elif state in ("half", "0.5"):
        left_op, right_op, arrow_op = "1", "0", "0"
    elif state in ("prof", "proficient", "full", "1", "true"):
        left_op, right_op, arrow_op = "1", "1", "0"
    elif state in ("expertise", "expert", "exp", "2"):
        left_op, right_op, arrow_op = "1", "1", "1"
    else:
        raise ValueError(f"Unknown skill pip state: {state!r}")

    polys = svg.xpath('.//*[local-name()="polygon"]')
    if len(polys) >= 2:
        polys[1].set("opacity", arrow_op)
    paths = svg.xpath('.//*[local-name()="path"]')
    if len(paths) >= 2:
        paths[0].set("opacity", left_op)
        paths[1].set("opacity", right_op)


def populate(template_path: str, output_path: str, data: dict) -> None:
    with open(template_path, "r", encoding="utf-8") as f:
        doc = lhtml.fromstring(f.read())

    # Sync mod-circle spans with mod-* values if present
    for ab in ("str", "dex", "con", "int", "wis", "cha"):
        if f"mod-{ab}" in data:
            for el in doc.xpath(f'//span[@data-mod-circle-val="{ab}"]'):
                el.text = str(data[f"mod-{ab}"])

    for key, val in data.items():
        # Special case: heroic inspiration check uses class selector
        if key == "insp-star-check":
            for el in doc.xpath('//*[contains(@class,"insp-star-check")]'):
                el.set("style", "display:block;" if val else "display:none;")
            continue

        els = doc.xpath(f'//*[@id="{key}"]')
        if not els:
            continue
        el = els[0]
        tag = el.tag.lower().split("}")[-1]

        # 1. Skill pip SVG
        if tag == "svg" and "skill-pip-svg" in (el.get("class") or ""):
            set_skill_pip(el, val)
        # 2. Shield SVG circle
        elif key == "shield-pip":
            el.set(
                "fill",
                "var(--color-border-pip)" if val else "var(--color-bg-page)",
            )
        # 3. Standard boolean pip (save, prof, spell slot, hd, death save, spell prep/conc/ritual/semantic)
        elif key.startswith("pip-"):
            if val:
                el.set(
                    "style",
                    "background-color: var(--color-border-pip); color: white;",
                )
            else:
                el.attrib.pop("style", None)
        # 4. Input
        elif tag == "input":
            el.set("value", "" if val is None else str(val))
        # 5. Textarea / span
        else:
            el.text = "" if val is None else str(val)

    html_out = "<!DOCTYPE html>\n" + etree.tostring(
        doc, encoding="unicode", method="html"
    )
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_out)


if __name__ == "__main__":
    populate(TEMPLATE_PATH, OUTPUT_PATH, CHARACTER)
    print(f"Wrote {OUTPUT_PATH}")
