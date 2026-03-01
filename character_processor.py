from typing import TypedDict, List
import json
import re
import yaml
import os

class Feature(TypedDict):
    name: str
    description: str

class Action(TypedDict):
    name: str
    description: str

class Reaction(TypedDict):
    name: str
    description: str

class BonusAction(TypedDict):
    name: str
    description: str

class Item(TypedDict):
    name: str
    description: str
    location: str

class Skill(TypedDict):
    proficient: bool
    ability_mod: str
    modifier_value: int

class SavingThrow(TypedDict):
    proficient: bool
    modifier_value: int

class Stat(TypedDict):
    value: int
    modifier: int

class CharacterData(TypedDict):
    name: str
    character_class: str
    features: List[Feature]
    actions: List[Action]
    bonus_actions: List[BonusAction]
    reactions: List[Reaction]
    other: List[Action]
    inventory: List[Item]
    skills_proficiency: dict[str, Skill]
    saving_throws: dict[str, SavingThrow]
    stats: dict[str, Stat]
    armor_proficiency: List[str]
    weapon_proficiency: List[str]
    tools_proficiency: List[str]
    languages_proficiency: List[str]
    initiative_modifier: int
    speed: int
    armor_class: int
    max_hp: int
    current_hp: int
    proficiency_value: int

character_data: CharacterData = {
"name": "Arin Swiftblade",
"character_class": "Fighter Level 3",
"features": [
  {"name": "Darkvision", "description": "You can see in dim light within 60 feet of you as if it were bright light, and in darkness as if it were dim light."},
  {"name": "Fey Ancestry", "description": "You have advantage on saving throws against being charmed, and magic can't put you to sleep."}
],
"actions": [
  {"name": "Longsword Attack", "description": "Melee Weapon Attack: +5 to hit, reach 5 ft., one target. Hit: 8 (1d8 + 4) slashing damage."},
  {"name": "Shortbow Attack", "description": "Ranged Weapon Attack: +5 to hit, range 80/320 ft., one target. Hit: 6 (1d6 + 3) piercing damage."}
],
"bonus_actions": [
  {"name": "Second Wind", "description": "You have a limited well of stamina that you can draw on to protect yourself from harm. On your turn, you can use a bonus action to regain hit points equal to 1d10 + your fighter level."},
  {"name": "Cunning Action", "description": "Your quick thinking and agility allow you to move and act quickly. You can take a bonus action on each of your turns in combat to Dash, Disengage, or Hide."}
],
"reactions": [
  {"name": "Opportunity Attack", "description": "You can make an opportunity attack when a hostile creature that you can see moves out of your reach."},
  {"name": "Shield", "description": "In response to being hit by an attack, you can use your reaction to raise your shield, increasing your AC by 5 until the start of your next turn."}
],
"other": [
  {"name": "Inspiration", "description": "You have inspiration that you can use to gain advantage on a roll."},
  {"name": "Exhaustion", "description": "You are suffering from exhaustion, which imposes various penalties."}
],
"inventory": [
  {"name": "Longsword", "description": "A versatile melee weapon.", "location": "Weapons"},
  {"name": "Shortbow", "description": "A ranged weapon for attacking from a distance.", "location": "Bag"},
  {"name": "Leather Armor", "description": "Light armor made from toughened leather.", "location": "Bag"},
  {"name": "Health Potion", "description": "A potion that restores health when consumed.", "location": "Belt"}
],
"skills_proficiency": {
  "Acrobatics": {"proficient": False, "ability_mod": "DEX", "modifier_value": 1},
  "Animal Handling": {"proficient": False, "ability_mod": "WIS", "modifier_value": 1},
  "Arcana": {"proficient": False, "ability_mod": "INT", "modifier_value": 1},
  "Athletics": {"proficient": True, "ability_mod": "STR", "modifier_value": 1},
  "Deception": {"proficient": False, "ability_mod": "CHA", "modifier_value": 1},
  "History": {"proficient": True, "ability_mod": "INT", "modifier_value": 1},
  "Insight": {"proficient": False, "ability_mod": "WIS", "modifier_value": 1},
  "Intimidation": {"proficient": False, "ability_mod": "CHA", "modifier_value": 1},
  "Investigation": {"proficient": False, "ability_mod": "INT", "modifier_value": 1},
  "Medicine": {"proficient": False, "ability_mod": "WIS", "modifier_value": 1},
  "Nature": {"proficient": False, "ability_mod": "INT", "modifier_value": 1},
  "Perception": {"proficient": False, "ability_mod": "WIS", "modifier_value": 1},
  "Performance": {"proficient": False, "ability_mod": "CHA", "modifier_value": 1},
  "Persuasion": {"proficient": True, "ability_mod": "CHA", "modifier_value": 1},
  "Religion": {"proficient": False, "ability_mod": "INT", "modifier_value": 1},
  "Sleight of Hand": {"proficient": False, "ability_mod": "DEX", "modifier_value": 1},
  "Stealth": {"proficient": False, "ability_mod": "DEX", "modifier_value": 1},
  "Survival": {"proficient": False, "ability_mod": "WIS", "modifier_value": 1}
},
"saving_throws": {
  "STR": {"proficient": True, "modifier_value": 3},
  "DEX": {"proficient": False, "modifier_value": 1},
  "CON": {"proficient": True, "modifier_value": 4},
  "INT": {"proficient": False, "modifier_value": 1},
  "WIS": {"proficient": False, "modifier_value": 1},
  "CHA": {"proficient": True, "modifier_value": 2}
},
"stats": {
  "STR": {"value":16, "modifier": 3},
  "DEX": {"value":12, "modifier": 1},
  "CON": {"value":18, "modifier": 4},
  "INT": {"value":10, "modifier": 0},
  "WIS": {"value":12, "modifier": 1},
  "CHA": {"value":14, "modifier": 2}
},
"armor_proficiency": ["Light", "Medium", "Heavy", "Shields"],
"weapon_proficiency": ["Simple Weapons", "Martial Weapons"],
"tools_proficiency": ["Thieves' Tools", "Smith's Tools"],
"languages_proficiency": ["Common", "Elvish", "Dwarvish"],
"initiative_modifier": 2,
"speed": 35,
"armor_class": 16,
"max_hp": 45,
"current_hp": 38,
"proficiency_value": 3
}

def calculate_modifier(stat_value):
    return (stat_value - 10) // 2


# ---------------------------------------------------------------------------
# Helper: create an empty CharacterData with sensible defaults
# ---------------------------------------------------------------------------
def empty_character() -> CharacterData:
    return CharacterData(
        name="",
        character_class="",
        features=[],
        actions=[],
        bonus_actions=[],
        reactions=[],
        other=[],
        inventory=[],
        skills_proficiency={
            "Acrobatics": {"proficient": False, "ability_mod": "DEX", "modifier_value": 0},
            "Animal Handling": {"proficient": False, "ability_mod": "WIS", "modifier_value": 0},
            "Arcana": {"proficient": False, "ability_mod": "INT", "modifier_value": 0},
            "Athletics": {"proficient": False, "ability_mod": "STR", "modifier_value": 0},
            "Deception": {"proficient": False, "ability_mod": "CHA", "modifier_value": 0},
            "History": {"proficient": False, "ability_mod": "INT", "modifier_value": 0},
            "Insight": {"proficient": False, "ability_mod": "WIS", "modifier_value": 0},
            "Intimidation": {"proficient": False, "ability_mod": "CHA", "modifier_value": 0},
            "Investigation": {"proficient": False, "ability_mod": "INT", "modifier_value": 0},
            "Medicine": {"proficient": False, "ability_mod": "WIS", "modifier_value": 0},
            "Nature": {"proficient": False, "ability_mod": "INT", "modifier_value": 0},
            "Perception": {"proficient": False, "ability_mod": "WIS", "modifier_value": 0},
            "Performance": {"proficient": False, "ability_mod": "CHA", "modifier_value": 0},
            "Persuasion": {"proficient": False, "ability_mod": "CHA", "modifier_value": 0},
            "Religion": {"proficient": False, "ability_mod": "INT", "modifier_value": 0},
            "Sleight of Hand": {"proficient": False, "ability_mod": "DEX", "modifier_value": 0},
            "Stealth": {"proficient": False, "ability_mod": "DEX", "modifier_value": 0},
            "Survival": {"proficient": False, "ability_mod": "WIS", "modifier_value": 0},
        },
        saving_throws={
            "STR": {"proficient": False, "modifier_value": -5},
            "DEX": {"proficient": False, "modifier_value": -5},
            "CON": {"proficient": False, "modifier_value": -5},
            "INT": {"proficient": False, "modifier_value": -5},
            "WIS": {"proficient": False, "modifier_value": -5},
            "CHA": {"proficient": False, "modifier_value": -5},
        },
        stats={
            "STR": {"value": 0, "modifier": -5},
            "DEX": {"value": 0, "modifier": -5},
            "CON": {"value": 0, "modifier": -5},
            "INT": {"value": 0, "modifier": -5},
            "WIS": {"value": 0, "modifier": -5},
            "CHA": {"value": 0, "modifier": -5},
        },
        armor_proficiency=[],
        weapon_proficiency=[],
        tools_proficiency=[],
        languages_proficiency=[],
        spells_known=[],
        initiative_modifier=0,
        speed=30,
        armor_class=10,
        max_hp=0,
        current_hp=0,
        proficiency_value=2,
    )


# ---------------------------------------------------------------------------
# Generic command processors for the three field families
# ---------------------------------------------------------------------------

def _apply_string_list_command(current: list[str], command) -> list[str]:
    """Process add / remove / set for a list of strings."""
    if isinstance(command, list):
        # Bare list treated as 'add'
        for item in command:
            if item not in current:
                current.append(item)
        return current
    if isinstance(command, dict):
        if "set" in command:
            return list(command["set"])
        if "add" in command:
            for item in command["add"]:
                if item not in current:
                    current.append(item)
        if "remove" in command:
            current = [i for i in current if i not in command["remove"]]
    return current


def _apply_named_list_command(current: list[dict], command) -> list[dict]:
    """Process add / remove / set for lists of {name, description} objects."""
    if isinstance(command, list):
        # Bare list treated as 'set'
        return list(command)
    if isinstance(command, dict):
        if "set" in command:
            return list(command["set"])
        if "add" in command:
            for item in command["add"]:
                # Upsert by name
                idx = next(
                    (i for i, x in enumerate(current)
                     if x.get("name") == item.get("name")),
                    None,
                )
                if idx is not None:
                    current[idx] = item
                else:
                    current.append(item)
        if "remove" in command:
            names_to_remove: set[str] = set()
            for entry in command["remove"]:
                if isinstance(entry, str):
                    names_to_remove.add(entry)
                elif isinstance(entry, dict):
                    names_to_remove.add(entry.get("name", ""))
            current = [x for x in current if x.get("name") not in names_to_remove]
    return current


def _apply_skill_map_command(current: dict, command) -> dict:
    """Process add / remove / set for maps keyed by skill/ability name."""
    if isinstance(command, dict):
        has_commands = any(k in command for k in ("add", "remove", "set"))
        if not has_commands:
            # Bare map — treat as 'add'
            for k, v in command.items():
                if k in current and isinstance(current[k], dict) and isinstance(v, dict):
                    current[k].update(v)
                else:
                    current[k] = v
            return current
        if "set" in command:
            for k, v in command["set"].items():
                if k in current and isinstance(current[k], dict) and isinstance(v, dict):
                    current[k].update(v)
                else:
                    current[k] = v
        if "add" in command:
            for k, v in command["add"].items():
                if k in current and isinstance(current[k], dict) and isinstance(v, dict):
                    current[k].update(v)
                else:
                    current[k] = v
        if "remove" in command:
            for key in command["remove"]:
                current.pop(key, None)
    return current


# ---------------------------------------------------------------------------
# Key-alias map: translates YAML keys to CharacterData field names
# ---------------------------------------------------------------------------
_KEY_ALIASES: dict[str, str] = {
    "class": "character_class",
    "weapons": "weapon_proficiency",
    "armor": "armor_proficiency",
    "tools": "tools_proficiency",
    "spells": "spells_known",
}

# Fields that are lists of strings
_STRING_LIST_FIELDS = {
    "armor_proficiency", "weapon_proficiency", "tools_proficiency",
    "languages_proficiency", "spells_known",
}

# Fields that are lists of named objects
_NAMED_LIST_FIELDS = {
    "features", "actions", "bonus_actions", "reactions", "other", "inventory",
}

# Fields that are maps (skill-style)
_MAP_FIELDS = {
    "skills_proficiency", "saving_throws", "stats",
}

# Scalar fields that accept direct assignment
_SCALAR_FIELDS = {
    "name", "character_class", "speed", "armor_class", "max_hp",
    "current_hp", "proficiency_value", "initiative_modifier",
}


# ---------------------------------------------------------------------------
# modify_character: apply one top-level key/value from a YAML file
# ---------------------------------------------------------------------------

def modify_character(character: CharacterData, target: str, command) -> CharacterData:
    """Apply a single YAML key's value to the character, mutating in place."""

    # ── Resolve key aliases ──────────────────────────────────────────────
    field = _KEY_ALIASES.get(target, target)

    # ── Handle grouped base_info sections ────────────────────────────────
    if field == "background":
        _process_background(character, command)
        return character
    if field == "species":
        _process_species(character, command)
        return character
    if field == "abilities":
        _process_abilities(character, command)
        return character
    if field == "hit_points":
        if isinstance(command, dict) and "max_hp" in command:
            character["max_hp"] = character.get("max_hp", 0) + command["max_hp"]
        return character
    if field == "skills":
        character["skills_proficiency"] = _apply_skill_map_command(
            character.get("skills_proficiency", {}), command
        )
        return character

    # ── Scalar fields ────────────────────────────────────────────────────
    if field in _SCALAR_FIELDS:
        if isinstance(command, dict) and "set" in command:
            character[field] = command["set"]
        else:
            character[field] = command
        return character

    # ── String-list fields ───────────────────────────────────────────────
    if field in _STRING_LIST_FIELDS:
        character[field] = _apply_string_list_command(
            character.get(field, []), command
        )
        return character

    # ── Named-object-list fields ─────────────────────────────────────────
    if field in _NAMED_LIST_FIELDS:
        character[field] = _apply_named_list_command(
            character.get(field, []), command
        )
        return character

    # ── Map fields ───────────────────────────────────────────────────────
    if field in _MAP_FIELDS:
        character[field] = _apply_skill_map_command(
            character.get(field, {}), command
        )
        return character

    print(f"[warn] Unknown key '{target}' (resolved as '{field}') — skipping")
    return character


# ---------------------------------------------------------------------------
# Section processors for base_info.yaml grouped keys
# ---------------------------------------------------------------------------

def _process_background(character: CharacterData, bg: dict):
    if "skills" in bg:
        character["skills_proficiency"] = _apply_skill_map_command(
            character.get("skills_proficiency", {}), bg["skills"]
        )
    if "tools_proficiency" in bg:
        character["tools_proficiency"] = _apply_string_list_command(
            character.get("tools_proficiency", []), bg["tools_proficiency"]
        )
    if "other" in bg:
        character["other"] = _apply_named_list_command(
            character.get("other", []), bg["other"]
        )
    if "abilities" in bg:
        _process_abilities(character, bg["abilities"])


def _process_species(character: CharacterData, sp: dict):
    if "speed" in sp:
        val = sp["speed"]
        character["speed"] = val["set"] if isinstance(val, dict) and "set" in val else val
    if "features" in sp:
        character["features"] = _apply_named_list_command(
            character.get("features", []), sp["features"]
        )
    if "skills" in sp:
        character["skills_proficiency"] = _apply_skill_map_command(
            character.get("skills_proficiency", {}), sp["skills"]
        )
    if "languages" in sp:
        character["languages_proficiency"] = _apply_string_list_command(
            character.get("languages_proficiency", []), sp["languages"]
        )
    if "tools_proficiency" in sp:
        character["tools_proficiency"] = _apply_string_list_command(
            character.get("tools_proficiency", []), sp["tools_proficiency"]
        )
    if "spells" in sp:
        character["spells_known"] = _apply_string_list_command(
            character.get("spells_known", []), sp["spells"]
        )


def _process_abilities(character: CharacterData, ab: dict):
    """Set or add base ability scores and compute modifiers."""
    stats = character.get("stats", {})

    if "set" in ab:
        for ability, value in ab["set"].items():
            v = int(value)
            stats[ability] = Stat(value=v, modifier=calculate_modifier(v))

    if "add" in ab:
        for ability, value in ab["add"].items():
            delta = int(value)
            if ability in stats:
                print(f"[warn] Adding ability modifier to existing stat '{ability}' — check for double-counting")
                new_val = stats[ability]["value"] + delta
                stats[ability] = Stat(value=new_val, modifier=calculate_modifier(new_val))

    character["stats"] = stats


# ---------------------------------------------------------------------------
# File-ordering helper
# ---------------------------------------------------------------------------

def _file_sort_key(filename: str) -> tuple[int, int]:
    """Sort so base_info comes first (0), then level_N in numeric order."""
    if filename == "base_info.yaml":
        return (0, 0)
    m = re.match(r"level_(\d+)\.yaml", filename)
    if m:
        return (1, int(m.group(1)))
    return (2, 0)


# ---------------------------------------------------------------------------
# Entry point: load all YAML files into a CharacterData object
# ---------------------------------------------------------------------------

def load_character_data(character_name: str) -> CharacterData:
    character = empty_character()
    base_dir = os.path.dirname(os.path.abspath(__file__))
    char_dir = os.path.join(base_dir, "character_data", character_name)

    if not os.path.isdir(char_dir):
        print(f"[error] Character directory not found: {char_dir}")
        return character

    yaml_files = sorted(
        [f for f in os.listdir(char_dir) if f.endswith(".yaml")],
        key=_file_sort_key,
    )

    for filename in yaml_files:
        filepath = os.path.join(char_dir, filename)
        with open(filepath, "r") as f:
            data = yaml.safe_load(f)
        if data is None:
            continue
        for key, value in data.items():
            modify_character(character, key, value)

    # Calculate skill modifier_values from stats + proficiency
    stats = character.get("stats", {})
    prof_bonus = character.get("proficiency_value", 0)
    for skill_name, skill_info in character.get("skills_proficiency", {}).items():
        ability = skill_info.get("ability_mod", "")
        base_mod = stats.get(ability, {}).get("modifier", 0)
        skill_info["modifier_value"] = base_mod + (prof_bonus if skill_info.get("proficient") else 0)

    # Calculate saving throw modifier_values from stats + proficiency
    for throw_name, throw_info in character.get("saving_throws", {}).items():
        base_mod = stats.get(throw_name, {}).get("modifier", 0)
        throw_info["modifier_value"] = base_mod + (prof_bonus if throw_info.get("proficient") else 0)

    # Derive initiative from DEX modifier if not explicitly set
    if character["initiative_modifier"] == 0 and "DEX" in stats:
        character["initiative_modifier"] = stats["DEX"]["modifier"]

    # current_hp defaults to max_hp
    if character["current_hp"] == 0:
        character["current_hp"] = character["max_hp"]

    return character