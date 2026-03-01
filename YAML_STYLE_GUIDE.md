# YAML Style Guide for Character Composition

This guide defines a **diff-based YAML format** that supports `add`, `remove`, and `set` operations so multiple files (for example `base_info.yaml` + `level_N.yaml`) can be processed into one `CharacterData` object.

## 1) Composition model

- Process files in a deterministic order:
  1. `base_info.yaml`
  2. `level_1.yaml` ... `level_20.yaml` (ascending)
- Each file is a patch applied to the current character state.
- Unknown keys should be ignored with a warning (not a hard failure).

## 2) Core command keywords

A field can be expressed as either:
- a direct value (literal replacement), or
- a command object using reserved keys below.

### `set`
Replace the target field entirely.

```yaml
speed:
  set: 30
```

### `add`
Add data to the target field.

```yaml
languages_proficiency:
  add:
    - Common
    - Elvish
```

### `remove`
Remove data from the target field.

```yaml
languages_proficiency:
  remove:
    - Goblin
```

## 3) Type-specific behavior

## Scalars (`name`, `character_class`, `speed`, `max_hp`, etc.)

- `set`: replace scalar value.
- `add` / `remove`: invalid for scalars.

## Lists of primitives (`armor_proficiency`, `weapon_proficiency`, `languages_proficiency`, `tools_proficiency`)

- `add`: append unique values (no duplicates).
- `remove`: remove matching values.
- `set`: replace entire list.

## Lists of objects with `name` key (`features`, `actions`, `bonus_actions`, `reactions`, `other`)

- `add`: upsert by `name` (add if missing, replace if same name exists).
- `remove`: remove by `name`.
- `set`: replace the entire list.

Example:

```yaml
features:
  add:
    - name: Darkvision
      description: You can see in dim light within 60 feet.
  remove:
    - name: Old Feature
```

## Maps keyed by ability/skill name (`skills_proficiency`, `saving_throws`, `stats`)

- `add`: add missing keys only; if key exists, replace it.
- `remove`: remove keys.
- `set`: replace whole map.

Example:

```yaml
saving_throws:
  add:
    WIS:
      proficient: true
      modifier_value: 3
```

## 4) Recommended YAML structure

- Use lowercase snake_case for top-level keys matching `CharacterData`.
- Use 2-space indentation.
- Prefer block style lists/maps (avoid inline JSON style).
- Use block scalars (`|-`) for long multi-line descriptions.
- Keep one concern per file:
  - `base_info.yaml` for identity/background/species defaults
  - `level_N.yaml` for level-specific deltas

## 5) Canonical patch file example

```yaml
character_class:
  set: Warlock Level 1

max_hp:
  set: 8

saving_throws:
  add:
    WIS:
      proficient: true
    CHA:
      proficient: true

skills_proficiency:
  add:
    Intimidation:
      proficient: true
      ability_mod: CHA
      modifier_value: 2

weapon_proficiency:
  add:
    - Simple Weapons

armor_proficiency:
  add:
    - Light

features:
  add:
    - name: Pact of the Chain
      description: |-
        You learn the Find Familiar spell and can cast it as a Magic action without expending a spell slot.

actions:
  add:
    - name: Pact of the Chain Attack
      description: When you take the Attack action, you can forgo one of your own attacks to allow your familiar to attack with its Reaction.

spells_known:
  add:
    - Find Familiar
    - Friends
```

## 6) Compatibility mapping for current files

If legacy files use grouped sections like `background`, `species`, or `abilities`, map them to `CharacterData` keys during processing:

- `abilities.set` -> `stats` (converted to `{ value, modifier }`)
- `species.speed.set` -> `speed`
- `species.languages.add` -> `languages_proficiency.add`
- `species.skills` / `background.skills` -> `skills_proficiency.add`
- `species.features.add` / `background.other.add` -> `features.add` / `other.add`
- `class` -> `character_class`
- `hit_points.max_hp` -> `max_hp`
- `weapons` -> `weapon_proficiency`
- `armor` -> `armor_proficiency`
- `spells.add` -> `spells_known.add` (or your chosen spell field)

## 7) Validation rules (recommended)

- Required final keys: `name`, `character_class`, `stats`, `max_hp`, `speed`.
- No duplicate `name` in object lists after composition.
- `stats` values must be integers.
- `proficient` fields must be booleans.
- Reject command objects that mix incompatible operations for scalars.

---

Following this guide keeps YAML human-readable while making patch processing deterministic and safe.
