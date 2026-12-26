# Basic Class - pretty much an int, and can be added
import operator
from dataclasses import dataclass


@dataclass(frozen=True, eq=False)
class Statistic:
    value: int

    def __post_init__(self):
        if not isinstance(self.value, int):
            raise TypeError(
                "Statistic requires an int; use .value to convert a Statistic"
            )

    def _unwrap(self, other):
        if isinstance(other, Statistic):
            if type(other) is not type(self):
                raise TypeError(
                    "Cannot mix different Statistic subclasses; use .value"
                )
            return other.value
        return other if isinstance(other, int) else NotImplemented

    def _wrap(self, result):
        if type(result) is int:
            return type(self)(result)
        if isinstance(result, tuple):
            return tuple(self._wrap(item) for item in result)
        return result

    def __int__(self):
        return int(self.value)

    __index__ = __int__

    __trunc__ = __floor__ = __ceil__ = __int__


class ProficiencyBonus(Statistic):
    pass


# Ability scores
class AbilityScore(Statistic):
    @property
    def modifier(self):
        return (self.value - 10) // 2


class Strength(AbilityScore):
    pass


class Dexterity(AbilityScore):
    pass


class Constitution(AbilityScore):
    pass


class Intelligence(AbilityScore):
    pass


class Wisdom(AbilityScore):
    pass


class Charisma(AbilityScore):
    pass


class Skill(Statistic):
    pass


class Acrobatics(Skill):
    ability = Dexterity


class AnimalHandling(Skill):
    ability = Wisdom


class Arcana(Skill):
    ability = Intelligence


class Athletics(Skill):
    ability = Strength


class Deception(Skill):
    ability = Charisma


class History(Skill):
    ability = Intelligence


class Insight(Skill):
    ability = Wisdom


class Intimidation(Skill):
    ability = Charisma


class Investigation(Skill):
    ability = Intelligence


class Medicine(Skill):
    ability = Wisdom


class Nature(Skill):
    ability = Intelligence


class Perception(Skill):
    ability = Wisdom


class Performance(Skill):
    ability = Charisma


class Persuasion(Skill):
    ability = Charisma


class Religion(Skill):
    ability = Intelligence


class SleightOfHand(Skill):
    ability = Dexterity


class Stealth(Skill):
    ability = Dexterity


class Survival(Skill):
    ability = Wisdom


class ItemProficiency:
    def __init__(self, value=True):
        self.value = bool(value)

    def __bool__(self):
        return self.value

class LightArmourProficiency(ItemProficiency):
    pass

class MediumArmourProficiency(ItemProficiency):
    pass

class HeavyArmourProficiency(ItemProficiency):
    pass

class SheildProficiency(ItemProficiency):
    pass

class SimpleWeaponProficiency(ItemProficiency):
    pass

class MartialWeaponProficiency(ItemProficiency):
    pass

class ToolProficiency(ItemProficiency):
    def __init__(self, tool_name, value=False):
        self.tool_name = tool_name
        self.value = bool(value)

    def __bool__(self):
        return self.value

    def __eq__(self, other):
        if not isinstance(other, ToolProficiency):
            return NotImplemented
        return self.tool_name == other.tool_name and bool(self) == bool(other)

class LanguageProficiency(ItemProficiency):
    def __init__(self, language_name, value=False):
        self.language_name = language_name
        self.value = bool(value)

    def __bool__(self):
        return self.value

    def __eq__(self, other):
        if not isinstance(other, ToolProficiency):
            return NotImplemented
        return self.language_name == other.tool_name and bool(self) == bool(other)

# Spell Stuff
class SpellcastingModifier(Statistic):
    pass

class SpellSaveDC(Statistic):
    pass

class SpellAttackBonus(Statistic):
    pass



