from typing import TypedDict, List
import json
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

def modify_character(character, target, command):
    print(f"Received command: {command} on target: {target}")
    return character

def load_character_data(character_name: str) -> CharacterData:
    print(f"Attempting to load character data for: {character_name}")
    new_character = CharacterData()
    for root, dirs, files in os.walk(f"character_data/{character_name}"):
        print(f"Checking directory: {root} with files: {files}")
        for file in files:
            if file.endswith(".yaml"):
                with open(os.path.join(root, file), "r") as f:
                    data = yaml.safe_load(f)
                if data == None:
                    continue
                for key, value in data.items():
                    modify_character(new_character, key, value)
                    
    return character_data