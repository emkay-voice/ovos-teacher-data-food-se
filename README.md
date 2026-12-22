# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-teacher-data-food-se/main/icon.png' card_color='#37474F' width='50' height='50' style='vertical-align:bottom'/> ovos-teacher-data-food-se

What is in the food – energy, protein, fat, carbohydrate, fibre, sugar,
vitamins and minerals per 100 g – from **Livsmedelsverket** (Sweden), packed
as a data package for Emkay's
[Cooking Teacher](https://github.com/emkay-voice/ovos-skill-cooking-teacher).


The data is not ours. It keeps its own licence (CC BY 4.0), so it lives
here, apart from the Apache-2.0 teacher code. See
[LICENSE-NOTES.md](LICENSE-NOTES.md) for what we know about the licence.

## Credit

Näringsvärden från Livsmedelsverkets livsmedelsdatabas (CC BY 4.0). Nutrient values from the Swedish Food Agency's food database (CC BY 4.0).

Source: Livsmedelsverket (Swedish Food Agency), Livsmedelsdatabasen – <https://www.livsmedelsverket.se/livsmedel-och-innehall/naringsamne/livsmedelsdatabasen>

## How the teacher finds it

```toml
[project.entry-points."ovos.teacher.data"]
food-se = "ovos_teacher_data_food_se:DATA"
```

`ovos_teacher_core.data.get("food-se")` gives `path`, `file`, `license`,
`credit`, `name` and `langs` (sv). The Cooking Teacher picks
the numbers for the language it speaks, and says where they are from.

## Building the data

`tools/build.py` fetches the source and writes
`ovos_teacher_data_food_se/data/food.json`; the docstring says how. Each food the teacher knows
is one chosen food in the source (its code is kept), so every number can be
traced back.

## Licence

The code (tools, package) is Apache-2.0 – see [LICENSE](LICENSE). The data
in `ovos_teacher_data_food_se/data/` is CC BY 4.0.
