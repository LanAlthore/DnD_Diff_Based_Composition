#!/usr/bin/env python3
import platform
import tkinter as tk
from tkinter import ttk

from spells import spells
from character_processor import load_character_data
import json

IS_MAC = platform.system() == "Darwin"
IS_WIN = platform.system() == "Windows"

character_data = load_character_data("Hellen_Warlock")
# print(json.dumps(character_data, indent=2))

NAME = character_data["name"]
CLASS_STR = character_data["character_class"]
FEATURES_LIST = character_data["features"]
ACTIONS_LIST = character_data["actions"]
BONUS_ACTIONS_LIST = character_data["bonus_actions"]
REACTIONS_LIST = character_data["reactions"]
OTHER_LIST = character_data["other"]
INVENTORY_LIST = character_data["inventory"]
ARMOR_PROFICIENCY= str(character_data["armor_proficiency"]).replace("[", "").replace("]", "").replace("'", "")
WEAPON_PROFICIENCY= str(character_data["weapon_proficiency"]).replace("[", "").replace("]", "").replace("'", "")
TOOLS_PROFICIENCY= str(character_data["tools_proficiency"]).replace("[", "").replace("]", "").replace('"', "")
LANGUAGES_PROFICIENCY= character_data["languages_proficiency"]
SKILLS_PROFICIENCY = character_data["skills_proficiency"]
PASSIVE_PERCEPTION = character_data["skills_proficiency"]["Perception"]["modifier_value"] + 10
PASSIVE_INVESTIGATION = character_data["skills_proficiency"]["Investigation"]["modifier_value"] + 10
PASSIVE_INSIGHT = character_data["skills_proficiency"]["Insight"]["modifier_value"] + 10
SAVING_THROWS = character_data["saving_throws"]
STATS = character_data["stats"]
INITIATIVE = character_data["initiative_modifier"]
SPEED = character_data["speed"]
ARMOR_CLASS = character_data["armor_class"]
MAX_HP = character_data["max_hp"]
CURRENT_HP = character_data["current_hp"]
PROFICIENCY_VALUE = character_data["proficiency_value"]

# Configuration Flags
BASE_INFO_HEADER = True
SKILLS_HEADER = True
PASSIVE_SKILL_FRAME = True
ACTIVE_SKILL_FRAME = True
ACTIONS_FRAME = True
UNDEFINED_HEADER= True

# Root of whole page
root = tk.Tk()
root.title("Simple Tkinter GUI")
root.geometry("1160x990")

# Use 'clam' theme for consistent look on macOS and Windows
style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", rowheight=25)
style.configure("Treeview.Heading", background="lightgrey", foreground="black")
style.configure("White.TFrame", background="white")
style.configure("White.TLabel", background="white", foreground="black")
style.configure("LightGrey.TFrame", background="lightgrey")
style.configure("LightGrey.TLabel", background="lightgrey", foreground="black")
style.configure("LightBlue.TFrame", background="lightblue")
style.configure("LightGreen.TFrame", background="lightgreen")
style.configure("White.TCheckbutton", background="white", foreground="black")
style.map("White.TCheckbutton",
          foreground=[("disabled", "black")],
          background=[("disabled", "white")])

# DONE
def stat_frame_setup(stats_frame, stat_name, stat_value=10, modifier_value=0):
    frame = ttk.Frame(stats_frame, width=60, height=60, style="White.TFrame")
    frame.pack(anchor="nw", padx=5, pady=5, side="left", fill="both", expand=True)
    frame.propagate(False)
    label = ttk.Label(frame, text=stat_name, font=("Arial", 8), style="White.TLabel")
    label.pack(side="top", pady=2)
    value_frame = ttk.Frame(frame, width=50, height=30, style="White.TFrame")
    value_frame.pack(anchor="n", padx=5)
    value_frame.propagate(False)
    value_mod_label = ttk.Label(value_frame, text=modifier_value, font=("Arial", 12), style="White.TLabel")
    value_mod_label.pack(side="top")
    value_label = ttk.Label(value_frame, text=stat_value, font=("Arial", 6), style="White.TLabel")
    value_label.pack(side="bottom")
    return frame


def base_info_frame_setup(header_frame, character_name="Character Name", character_class="Fighter Level 3"):
    frame = ttk.Frame(header_frame, width=300, height=70, style="LightGrey.TFrame")
    frame.pack(anchor="nw", padx=5, pady=5, side="left")
    frame.propagate(False)

    name_frame = ttk.Frame(frame, width=300, height=30, style="LightGrey.TFrame")
    name_frame.pack(anchor="nw", padx=5, pady=5, side="top")
    name_frame.propagate(False)
    name_label = ttk.Label(name_frame, text="Name", font=("Arial", 12), style="LightGrey.TLabel")
    name_label.pack(side="left")
    name_definition_frame = ttk.Frame(name_frame, width=300, height=25, style="White.TFrame")
    name_definition_frame.pack(anchor="nw", padx=5, side="left")
    name_definition_frame.propagate(False)
    name_info_label = ttk.Label(name_definition_frame, text=character_name, font=("Arial", 12), style="White.TLabel")
    name_info_label.pack(side="left")


    class_frame = ttk.Frame(frame, width=300, height=30, style="LightGrey.TFrame")
    class_frame.pack(anchor="nw", padx=5, side="top")
    class_frame.propagate(False)
    class_label = ttk.Label(class_frame, text="Class", font=("Arial", 6), style="LightGrey.TLabel")
    class_label.pack(side="left")
    class_definition_frame = ttk.Frame(class_frame, width=300, height=25, style="White.TFrame")
    class_definition_frame.pack(anchor="nw", padx=5, side="left")
    class_definition_frame.propagate(False)
    class_info_label = ttk.Label(class_definition_frame, text=character_class, font=("Arial", 10), style="White.TLabel")
    class_info_label.pack(side="left")
    return frame

# DONE
def proficiency_frame_setup(header_frame, proficiency_value=2):
    frame = ttk.Frame(header_frame, width=70, height=70, style="LightGrey.TFrame")
    frame.pack(anchor="nw", padx=0, pady=5, side="left")
    frame.propagate(False)
    label = ttk.Label(frame, text="Proficiency", font=("Arial", 6), wraplength=50, style="LightGrey.TLabel")
    label.pack(side="top")
    value_frame = ttk.Frame(frame, width=40, height=40, style="White.TFrame")
    value_frame.pack(anchor="n", padx=5)
    value_frame.propagate(False)
    value_label = ttk.Label(value_frame, text=proficiency_value, font=("Arial", 24), style="White.TLabel")
    value_label.pack(side="top")
    bottom_label = ttk.Label(frame, text="Bonus", font=("Arial", 6), style="LightGrey.TLabel")
    bottom_label.pack(side="bottom")
    return frame

# DONE
def speed_frame_setup(header_frame, speed_value=30):
    frame = ttk.Frame(header_frame, width=70, height=70, style="LightGrey.TFrame")
    frame.pack(anchor="nw", padx=5, pady=5, side="left")
    frame.propagate(False)
    label = ttk.Label(frame, text="Speed", font=("Arial", 6), style="LightGrey.TLabel")
    label.pack(side="top")
    speed_frame = ttk.Frame(frame, width=50, height=50, style="White.TFrame")
    speed_frame.pack(anchor="n", padx=5)
    speed_frame.propagate(False)
    value_label = ttk.Label(speed_frame, text=f"{speed_value}", font=("Arial", 24), style="White.TLabel")
    value_label.pack(side="top", pady=5, padx=5)
    return frame

# DONE
def hitpoints_frame_setup(header_frame, max_hp=100, current_hp=10):
    frame = ttk.Frame(header_frame, width=115, height=70, style="LightGrey.TFrame")
    frame.pack(anchor="nw", padx=0, pady=5, side="left")
    frame.propagate(False)
    label = ttk.Label(frame, text="Hit Points", font=("Arial", 6), style="LightGrey.TLabel")
    label.pack(side="top")

    value_frame = ttk.Frame(frame, width=140, height=50, style="White.TFrame")
    value_frame.pack(anchor="n", padx=5)
    value_frame.propagate(False)

    currenthp_frame = ttk.Frame(value_frame, width=50, height=50, style="LightGrey.TFrame")
    currenthp_frame.pack(anchor="nw", padx=2.5, pady=5, side="left")
    currenthp_frame.propagate(False)
    currenthp_value_label = ttk.Label(currenthp_frame, text=current_hp, font=("Arial"), style="LightGrey.TLabel")
    currenthp_value_label.pack(side="top")
    currenthp_label = ttk.Label(currenthp_frame, text="Current HP", font=("Arial", 6), style="LightGrey.TLabel")
    currenthp_label.pack(side="top")

    maxhp_frame = ttk.Frame(value_frame, width=50, height=50, style="LightGrey.TFrame")
    maxhp_frame.pack(anchor="nw", padx=2.5, pady=5, side="left")
    maxhp_frame.propagate(False)
    maxhp_value_label = ttk.Label(maxhp_frame, text=max_hp, font=("Arial"), style="LightGrey.TLabel")
    maxhp_value_label.pack(side="top")
    maxhp_label = ttk.Label(maxhp_frame, text="Max HP", font=("Arial", 6), style="LightGrey.TLabel")
    maxhp_label.pack(side="top")
    return frame

# DONE
def armorclass_frame_setup(header_frame, ac_value=15):
    frame = ttk.Frame(header_frame, width=70, height=70, style="LightGrey.TFrame")
    frame.pack(anchor="nw", padx=5, pady=5, side="left")
    frame.propagate(False)
    label = ttk.Label(frame, text="Armor Class", font=("Arial", 6), style="LightGrey.TLabel")
    label.pack(side="top")
    value_frame = ttk.Frame(frame, width=80, height=50, style="White.TFrame")
    value_frame.pack(anchor="n", padx=5)
    value_frame.propagate(False)
    value_label = ttk.Label(value_frame, text=ac_value, font=("Arial", 24), style="White.TLabel")
    value_label.pack(side="top", pady=5, padx=5)
    return frame

# DONE
def initiative_frame_setup(header_frame, initiative_value=0):
    if initiative_value >= 0:
        initiative_value = f"+{initiative_value}"
    frame = ttk.Frame(header_frame, width=70, height=70, style="LightGrey.TFrame")
    frame.pack(anchor="nw", padx=0, pady=5, side="left")
    frame.propagate(False)
    label = ttk.Label(frame, text="Initiative", font=("Arial", 6), style="LightGrey.TLabel")
    label.pack(side="top")
    value_frame = ttk.Frame(frame, width=50, height=50, style="White.TFrame")
    value_frame.pack(anchor="n", padx=5)
    value_frame.propagate(False)
    value_label = ttk.Label(value_frame, text=initiative_value, font=("Arial", 20), style="White.TLabel")
    value_label.pack(side="top", pady=5)
    return frame

# DONE
def stat_saving_throws_frame_setup(saves_frame, label_text, value_text):
    if value_text >= 0:
        value_text = f"+{value_text}"
    frame = ttk.Frame(saves_frame, width=40, height=20, style="LightGrey.TFrame")
    frame.pack(anchor="nw", pady=1)
    frame.propagate(False)
    label = ttk.Label(frame, text=label_text, font=("Arial", 6), style="LightGrey.TLabel")
    label.pack(side="left")
    value_label = ttk.Label(frame, text=value_text, font=("Arial", 8), style="White.TLabel")
    value_label.pack(side="left")

# DONE
def saving_throws_frame_setup(passive_abilities_frame, saving_throws):
    frame = ttk.Frame(passive_abilities_frame, width=100, height=100, style="White.TFrame")
    frame.pack(anchor="nw", padx=5, pady=5)
    frame.propagate(False)
    label = ttk.Label(frame, text="Saving Throws", font=("Arial", 8), style="White.TLabel")
    label.pack(side="top", pady=2)
    physicalsaves_frame = ttk.Frame(frame, width=45, height=70, style="LightGrey.TFrame")
    physicalsaves_frame.pack(anchor="nw", padx=2.5, pady=2, side="left")
    physicalsaves_frame.propagate(False)
    stat_saving_throws_frame_setup(physicalsaves_frame, "STR ", saving_throws["STR"]["modifier_value"])
    stat_saving_throws_frame_setup(physicalsaves_frame, "DEX ", saving_throws["DEX"]["modifier_value"])
    stat_saving_throws_frame_setup(physicalsaves_frame, "CON ", saving_throws["CON"]["modifier_value"])

    mentalsaves_frame = ttk.Frame(frame, width=45, height=70, style="LightGrey.TFrame")
    mentalsaves_frame.pack(anchor="nw", padx=2.5, pady=1, side="left")
    mentalsaves_frame.propagate(False)
    stat_saving_throws_frame_setup(mentalsaves_frame, "INT ", saving_throws["INT"]["modifier_value"])
    stat_saving_throws_frame_setup(mentalsaves_frame, "WIS ", saving_throws["WIS"]["modifier_value"])
    stat_saving_throws_frame_setup(mentalsaves_frame, "CHA ", saving_throws["CHA"]["modifier_value"])
    return frame

# DONE
def passive_skills_frame_setup(passive_abilities_frame, passive_perception=10, passive_investigation=10, passive_insight=10):
    frame = ttk.Frame(passive_abilities_frame, width=100, height=145, style="White.TFrame")
    frame.pack(anchor="nw", padx=5, pady=5)
    frame.propagate(False)
    label = ttk.Label(frame, text="Passive Skills", font=("Arial", 8), style="White.TLabel")
    label.pack(side="top", pady=2)
    passive_perception_frame = ttk.Frame(frame, width=90, height=35, style="LightGrey.TFrame")
    passive_perception_frame.pack(anchor="nw", padx=5, pady=2.5)
    passive_perception_frame.propagate(False)
    pp_label = ttk.Label(passive_perception_frame, text="Passive Perception", font=("Arial", 6), style="LightGrey.TLabel")
    pp_label.pack(side="top")
    pp_value_label = ttk.Label(passive_perception_frame, text=passive_perception, font=("Arial", 8), style="White.TLabel")
    pp_value_label.pack(side="top", padx=5)
    passive_investigation_frame = ttk.Frame(frame, width=90, height=35, style="LightGrey.TFrame")
    passive_investigation_frame.pack(anchor="nw", padx=5, pady=2.5)
    passive_investigation_frame.propagate(False)
    pInv_label = ttk.Label(passive_investigation_frame, text="Passive Investigation", font=("Arial", 6), style="LightGrey.TLabel")
    pInv_label.pack(side="top")
    pInv_value_label = ttk.Label(passive_investigation_frame, text=passive_investigation, font=("Arial", 8), style="White.TLabel")
    pInv_value_label.pack(side="top", padx=5)
    passive_insight_frame = ttk.Frame(frame, width=90, height=35, style="LightGrey.TFrame")
    passive_insight_frame.pack(anchor="nw", padx=5, pady=2.5)
    passive_insight_frame.propagate(False)
    pi_label = ttk.Label(passive_insight_frame, text="Passive Insight", font=("Arial", 6), style="LightGrey.TLabel")
    pi_label.pack(side="top")
    pi_value_label = ttk.Label(passive_insight_frame, text=passive_insight, font=("Arial", 8), style="White.TLabel")
    pi_value_label.pack(side="top", padx=5)
    return frame

# DONE
def sub_mundane_proficiency_frame_setup(mundane_proficiency_frame, title, proficiency_text, override_height=25):
    armorProficiency_frame = ttk.Frame(mundane_proficiency_frame, width=90, height=25+override_height, style="LightGrey.TFrame")
    armorProficiency_frame.pack(anchor="nw", padx=5, pady=2.5)
    armorProficiency_frame.propagate(False)
    label = ttk.Label(armorProficiency_frame, text=title, font=("Arial", 8), style="LightGrey.TLabel")
    label.pack(side="top", pady=1)
    definition_frame = ttk.Frame(armorProficiency_frame, width=80, height=override_height, style="White.TFrame")
    definition_frame.pack(anchor="nw", padx=5, side="top")
    definition_frame.propagate(False)
    armorProficiency_label = ttk.Label(definition_frame, text=proficiency_text, wraplength=75 , font=("Arial", 6), style="White.TLabel")
    armorProficiency_label.pack(side="top", pady=2)

# DONE
def mundane_proficiency_frame_setup(passive_abilities_frame, armor_proficiency="", weapon_proficiency="", tools_proficiency="", languages_proficiency=""):
    mundane_proficiency_frame = ttk.Frame(passive_abilities_frame, width=100, height=225, style="White.TFrame")
    mundane_proficiency_frame.pack(anchor="nw", padx=5, pady=5)
    mundane_proficiency_frame.propagate(False)
    sub_mundane_proficiency_frame_setup(mundane_proficiency_frame, "Armor", armor_proficiency)
    sub_mundane_proficiency_frame_setup(mundane_proficiency_frame, "Weapons", weapon_proficiency)
    sub_mundane_proficiency_frame_setup(mundane_proficiency_frame, "Tools", tools_proficiency)
    sub_mundane_proficiency_frame_setup(mundane_proficiency_frame, "Languages", languages_proficiency)

# DONE
def active_skill_frame_setup(active_skill_frame, skill_name="Acrobatics", modifier_value=0, ability_mod="STR", proficient=True):
    skill_frame = ttk.Frame(active_skill_frame, width=180, height=25, style="White.TFrame")
    skill_frame.pack(anchor="w", padx=5, pady=2)
    skill_frame.propagate(False)

    checkbox_var = tk.BooleanVar(value=proficient)
    checkbox = ttk.Checkbutton(skill_frame, text="  " + skill_name,
                               variable=checkbox_var, style="White.TCheckbutton")
    checkbox.state(["disabled"])
    checkbox.pack(anchor="w", padx=5, pady=2, side="left")

    ability_label = ttk.Label(skill_frame, text=modifier_value, font=("Arial", 8), style="White.TLabel")
    ability_label.pack(anchor="e", padx=5, pady=2, side="right")

    value_label = ttk.Label(skill_frame, text=ability_mod, font=("Arial", 8), style="White.TLabel")
    value_label.pack(anchor="e", padx=5, pady=2, side="right")
    return checkbox

# DONE
def spells_frame_setup(spells_tab, spells_list):
    # Create frame for details
    details_frame = ttk.Frame(spells_tab, width=150, height=150, style="White.TFrame")
    details_frame.pack(expand=False, padx=5, pady=5)
    # details_frame.pack_forget()

    details_label = ttk.Label(details_frame, text="Select a spell to see details", font=("Arial", 10), style="White.TLabel", justify="left", wraplength=150)
    details_label.pack(anchor="nw", padx=10, pady=10, side="left")
    details_body_frame = ttk.Frame(details_frame, width=650, height=150, style="LightGrey.TFrame")
    details_body_frame.pack(anchor="nw", padx=5, pady=5)
    details_body_frame.propagate(False)
    # Create canvas and scrollbar
    canvas = tk.Canvas(details_body_frame, bg="lightgrey", highlightthickness=0)
    scrollbar = ttk.Scrollbar(details_body_frame, orient="vertical", command=canvas.yview)
    scrollable_frame = ttk.Frame(canvas, style="LightGrey.TFrame")

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    details_body_label = ttk.Label(scrollable_frame, text="", font=("Arial", 8), style="LightGrey.TLabel", justify="left", wraplength=630)
    details_body_label.pack(anchor="nw", padx=5, pady=5)

    def on_mousewheel(event):
        # macOS delta is ±1, Windows is ±120
        if IS_MAC:
            canvas.yview_scroll(int(-1 * event.delta), "units")
        else:
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind("<MouseWheel>", on_mousewheel)
    canvas.bind("<Button-4>", lambda e: canvas.yview_scroll(-1, "units"))
    canvas.bind("<Button-5>", lambda e: canvas.yview_scroll(1, "units"))
    # Create treeview table
    tree = ttk.Treeview(spells_tab, columns=("Level", "Time", "Range", "Effect", "Hit/DC", "Duration", "Area"), height=20, style="Treeview")
    tree.column("#0", width=120, minwidth=100)
    tree.column("Level", width=50, minwidth=40)
    tree.column("Time", width=50, minwidth=40)
    tree.column("Range", width=70, minwidth=60)
    tree.column("Effect", width=70, minwidth=60)
    tree.column("Hit/DC", width=50, minwidth=40)
    tree.column("Duration", width=80, minwidth=70)
    tree.column("Area", width=100, minwidth=80)

    tree.heading("#0", text="Name", anchor="w")
    tree.heading("Level", text="Level")
    tree.heading("Time", text="Time")
    tree.heading("Range", text="Range")
    tree.heading("Effect", text="Effect")
    tree.heading("Hit/DC", text="Hit/DC")
    tree.heading("Duration", text="Duration")
    tree.heading("Area", text="Area")

    spell_dict = {}
    for spell in spells_list:
        item_id = tree.insert("", "end", text=spell["name"], values=(spell["level"], spell["time"], spell["range"], spell["effect"], spell["hit/dc"], spell["duration"], spell["area"]))
        spell_dict[item_id] = spell

    def on_spell_select(event):
        selected = tree.selection()
        if selected:
            details_frame.pack(fill="both", expand=False, padx=5, pady=5)
            spell = spell_dict[selected[0]]
            details_text = f"Name: {spell['name']}\nLevel: {spell['level']}\nTime: {spell['time']}\nRange: {spell['range']}\nEffect: {spell['effect']}\nHit/DC: {spell['hit/dc']}\nDuration: {spell['duration']}\nArea: {spell['area']}"
            details_label.config(text=details_text)
            details_body_label.config(text=spell.get("description", spell["description"]))

    tree.bind("<<TreeviewSelect>>", on_spell_select)
    tree.pack(fill="both", expand=True, padx=5, pady=5)

# DONE
def features_frame_setup(features_tab, features_list):
    for feature in features_list:
        feature_frame = ttk.Frame(features_tab, width=1100, style="White.TFrame")
        feature_frame.pack(anchor="n", padx=5, pady=2.5, side="top", fill="x")
        feature_name_label = ttk.Label(feature_frame, text=feature["name"], font=("Arial", 12), style="White.TLabel", justify="left", wraplength=1080)
        feature_name_label.pack(anchor="nw", padx=5, pady=0)
        feature_description_label = ttk.Label(feature_frame, text=feature["description"], font=("Arial", 10), style="White.TLabel", justify="left", wraplength=1080)
        feature_description_label.pack(anchor="nw", padx=5, pady=0)

# DONE
def actions_frame_setup(actions_tab, actions_list):
    for actions in actions_list:
        actions_frame = ttk.Frame(actions_tab, width=820, style="White.TFrame")
        actions_frame.pack(anchor="n", padx=5, pady=2.5, side="top", fill="x")
        actions_name_label = ttk.Label(actions_frame, text=actions["name"], font=("Arial", 12), style="White.TLabel", justify="left", wraplength=790)
        actions_name_label.pack(anchor="nw", padx=5, pady=0)
        actions_description_label = ttk.Label(actions_frame, text=actions["description"], font=("Arial", 10), style="White.TLabel", justify="left", wraplength=790)
        actions_description_label.pack(anchor="nw", padx=5, pady=0)

# DONE
def bonus_actions_frame_setup(bonus_actions_tab, bonus_actions_list):
    for actions in bonus_actions_list:
        bonus_actions_frame = ttk.Frame(bonus_actions_tab, width=820, style="White.TFrame")
        bonus_actions_frame.pack(anchor="n", padx=5, pady=2.5, side="top", fill="x")
        bonus_actions_name_label = ttk.Label(bonus_actions_frame, text=actions["name"], font=("Arial", 12), style="White.TLabel", justify="left", wraplength=790)
        bonus_actions_name_label.pack(anchor="nw", padx=5, pady=0)
        bonus_actions_description_label = ttk.Label(bonus_actions_frame, text=actions["description"], font=("Arial", 10), style="White.TLabel", justify="left", wraplength=790)
        bonus_actions_description_label.pack(anchor="nw", padx=5, pady=0)

# DONE
def reactions_frame_setup(reactions_tab, reactions_list):
    for actions in reactions_list:
        reactions_frame = ttk.Frame(reactions_tab, width=820, style="White.TFrame")
        reactions_frame.pack(anchor="n", padx=5, pady=2.5, side="top", fill="x")
        reactions_name_label = ttk.Label(reactions_frame, text=actions["name"], font=("Arial", 12), style="White.TLabel", justify="left", wraplength=790)
        reactions_name_label.pack(anchor="nw", padx=5, pady=0)
        reactions_description_label = ttk.Label(reactions_frame, text=actions["description"], font=("Arial", 10), style="White.TLabel", justify="left", wraplength=790)
        reactions_description_label.pack(anchor="nw", padx=5, pady=0)

# DONE
def other_frame_setup(other_tab, other_list):
    for other_items in other_list:
        other_frame = ttk.Frame(other_tab, width=820, style="White.TFrame")
        other_frame.pack(anchor="n", padx=5, pady=2.5, side="top", fill="x")
        other_name_label = ttk.Label(other_frame, text=other_items["name"], font=("Arial", 12), style="White.TLabel", justify="left", wraplength=790)
        other_name_label.pack(anchor="nw", padx=5, pady=0)
        other_description_label = ttk.Label(other_frame, text=other_items["description"], font=("Arial", 10), style="White.TLabel", justify="left", wraplength=790)
        other_description_label.pack(anchor="nw", padx=5, pady=0)

# DONE
def inventory_frame_setup(inventory_tab, inventory_list):
    inventory_notebook = ttk.Notebook(inventory_tab, width=830, height=870)
    inventory_notebook.pack(anchor="n", padx=5, pady=5)
    inventory_notebook.propagate(False)

    # Create tabs
    locations = {}
    for items in inventory_list:
        if items["location"] not in locations:
            tab_frame = ttk.Frame(inventory_notebook, width=820, height=840, style="LightGrey.TFrame")
            tab_frame.pack(anchor="n", padx=5, pady=5)
            tab_frame.propagate(False)
            inventory_notebook.add(tab_frame, text=items["location"])
            locations[items["location"]] = tab_frame

    for items in inventory_list:
        inventory_frame = ttk.Frame(locations[items["location"]], width=820, style="White.TFrame")
        inventory_frame.pack(anchor="n", padx=5, pady=2.5, side="top", fill="x")
        inventory_name_label = ttk.Label(inventory_frame, text=items["name"], font=("Arial", 10), style="White.TLabel", justify="left", wraplength=790)
        inventory_name_label.pack(anchor="nw", padx=5, pady=0)
        inventory_description_label = ttk.Label(inventory_frame, text=items["description"], font=("Arial", 8), style="White.TLabel", justify="left", wraplength=790)
        inventory_description_label.pack(anchor="nw", padx=5, pady=0)

if BASE_INFO_HEADER:
  # Header Block
  header_frame = ttk.Frame(root, width=1150, height=80, style="LightBlue.TFrame")
  header_frame.pack(anchor="n", padx=5, pady=5, side="top")
  header_frame.propagate(False)

  base_info_frame_setup(header_frame, character_name=NAME, character_class=CLASS_STR)
  hitpoints_frame_setup(header_frame, max_hp=MAX_HP, current_hp=CURRENT_HP)
  armorclass_frame_setup(header_frame, ac_value=ARMOR_CLASS)
  initiative_frame_setup(header_frame, initiative_value=INITIATIVE)
  speed_frame_setup(header_frame, speed_value=SPEED)
  proficiency_frame_setup(header_frame, proficiency_value=PROFICIENCY_VALUE)

  stats_frame = ttk.Frame(header_frame, width=125, height=65, style="LightGrey.TFrame")
  stats_frame.pack(anchor="nw", padx=5, pady=5, side="left")
  str_frame = stat_frame_setup(stats_frame, "STR", STATS["STR"]["value"], STATS["STR"]["modifier"])
  dex_frame = stat_frame_setup(stats_frame, "DEX", STATS["DEX"]["value"], STATS["DEX"]["modifier"])
  con_frame = stat_frame_setup(stats_frame, "CON", STATS["CON"]["value"], STATS["CON"]["modifier"])
  int_frame = stat_frame_setup(stats_frame, "INT", STATS["INT"]["value"], STATS["INT"]["modifier"])
  wis_frame = stat_frame_setup(stats_frame, "WIS", STATS["WIS"]["value"], STATS["WIS"]["modifier"])
  cha_frame = stat_frame_setup(stats_frame, "CHA", STATS["CHA"]["value"], STATS["CHA"]["modifier"])
if SKILLS_HEADER:
  # Stats Block
  skills_frame = ttk.Frame(root, width=1150, height=880, style="LightGreen.TFrame")
  skills_frame.pack(anchor="n", padx=5, pady=5, side="top")
  skills_frame.propagate(False)

  left_skills_frame = ttk.Frame(skills_frame, width=325, height=880, style="LightGreen.TFrame")
  left_skills_frame.pack(anchor="nw", padx=0, pady=0, side="left")
  left_skills_frame.propagate(False)
  left_skills_top_frame = ttk.Frame(left_skills_frame, width=325, height=600, style="LightGreen.TFrame")
  left_skills_top_frame.pack(anchor="nw", padx=0, pady=0, side="top")
  left_skills_top_frame.propagate(False)
  if PASSIVE_SKILL_FRAME:
    passive_abilities_frame = ttk.Frame(left_skills_top_frame, width=110, height=600, style="LightGrey.TFrame")
    passive_abilities_frame.pack(anchor="nw", padx=5, pady=5, side="left")
    passive_abilities_frame.propagate(False)

    saving_throws_frame_setup(passive_abilities_frame, SAVING_THROWS)
    passive_skills_frame_setup(passive_abilities_frame, PASSIVE_PERCEPTION, PASSIVE_INVESTIGATION, PASSIVE_INSIGHT)
    mundane_proficiency_frame_setup(passive_abilities_frame, armor_proficiency=ARMOR_PROFICIENCY, weapon_proficiency=WEAPON_PROFICIENCY, tools_proficiency=TOOLS_PROFICIENCY, languages_proficiency=LANGUAGES_PROFICIENCY)

    defenses_frame = ttk.Frame(passive_abilities_frame, width=100, height=80, style="White.TFrame")
    defenses_frame.pack(anchor="nw", padx=5, pady=5)
    defenses_frame.propagate(False)
    defenses_label = ttk.Label(defenses_frame, text="Defenses", font=("Arial", 8), style="White.TLabel")
    defenses_label.pack(side="top", pady=2)
    defense_details_frame = ttk.Frame(defenses_frame, width=90, height=50, style="LightGrey.TFrame")
    defense_details_frame.pack(anchor="nw", padx=5, pady=2)
    defense_details_frame.propagate(False)
    defense_details_label = ttk.Label(defense_details_frame, text="Resistances, Immunities, or Vulnerabilities", font=("Arial", 6), style="LightGrey.TLabel", wraplength=85)
    defense_details_label.pack(side="top")
    # Add defense details here as needed

  if ACTIVE_SKILL_FRAME:
    active_skill_frame = ttk.Frame(left_skills_top_frame, width=200, height=600, style="LightGrey.TFrame")
    active_skill_frame.pack(anchor="nw", padx=0, pady=5, side="left")
    active_skill_frame.propagate(False)
    active_skill_frame_label = ttk.Label(active_skill_frame, text="Skills", font=("Arial", 12), style="LightGrey.TLabel")
    active_skill_frame_label.pack(side="top", pady=5)


    for skill_name, skill_info in SKILLS_PROFICIENCY.items():
        checkbox = active_skill_frame_setup(active_skill_frame, skill_name=skill_name, proficient=skill_info["proficient"], ability_mod=skill_info["ability_mod"], modifier_value=skill_info["modifier_value"])
        if skill_info["proficient"]:
            checkbox.state(["selected"])
        else:
            checkbox.state(["!selected"])

  if UNDEFINED_HEADER:
    undefined_frame = ttk.Frame(left_skills_frame, width=325, height=280, style="LightGreen.TFrame")
    undefined_frame.pack(anchor="n", side="bottom")
    undefined_frame.propagate(False)
    pack_frame = ttk.Frame(undefined_frame, width=1130, height=270, style="LightGrey.TFrame")
    pack_frame.pack(anchor="n", padx=5, pady=5, side="top")
    pack_frame.propagate(False)

  if ACTIONS_FRAME:
    actions_frame = ttk.Frame(skills_frame, width=840, height=880, style="LightGrey.TFrame")
    actions_frame.pack(anchor="nw", padx=5, pady=5, side="top")
    actions_frame.propagate(False)
    notebook = ttk.Notebook(actions_frame, width=830, height=870)
    notebook.pack(anchor="n", padx=5, pady=5)
    notebook.propagate(False)

    # Create tabs
    a_tab = ttk.Frame(notebook)
    ba_tab = ttk.Frame(notebook)
    reactions_tab = ttk.Frame(notebook)
    spells_tab = ttk.Frame(notebook)
    feature_tab = ttk.Frame(notebook)
    inventory_tab = ttk.Frame(notebook)
    other_tab = ttk.Frame(notebook)

    notebook.add(a_tab, text="Actions")
    notebook.add(ba_tab, text="Bonus Actions")
    notebook.add(reactions_tab, text="Reactions")
    notebook.add(spells_tab, text="Spells")
    notebook.add(feature_tab, text="Features & Traits")
    notebook.add(other_tab, text="Other")
    notebook.add(inventory_tab, text="Inventory")

    spells_frame_setup(spells_tab, spells_list=spells)
    features_frame_setup(feature_tab, features_list=FEATURES_LIST)
    actions_frame_setup(a_tab, actions_list=ACTIONS_LIST),
    bonus_actions_frame_setup(ba_tab, bonus_actions_list=BONUS_ACTIONS_LIST)
    reactions_frame_setup(reactions_tab, reactions_list=REACTIONS_LIST)
    other_frame_setup(other_tab, other_list=OTHER_LIST)
    inventory_frame_setup(inventory_tab, inventory_list=INVENTORY_LIST)

root.mainloop()
