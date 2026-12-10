"""Build food.json from Livsmedelsverket's open API (CC BY 4.0).

    python tools/build.py

Each food the teacher knows is one chosen livsmedel (its nummer), so a number
can always be traced back to
https://soknaringsinnehall.livsmedelsverket.se/Home/FoodDetails/<nummer>.
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import convert, write  # noqa: E402

API = "https://dataportal.livsmedelsverket.se/livsmedel/api/v1/livsmedel"
OUT = Path(__file__).resolve().parents[1] / "ovos_teacher_data_food_se" / "data" / "food.json"

FOODS = {
    "carrot": 289, "broccoli": 325, "cucumber": 339, "lettuce": 340, "onion": 344, "tomato": 364,
    "pepper": 351, "apple": 588, "banana": 553, "orange": 551, "strawberry": 526, "pear": 583,
    "bread": 202, "rye_bread": 213, "rice": 2515, "pasta": 846, "oats": 702, "potato": 4458,
    "chicken": 1170, "fish": 1335, "egg": 1225, "beans": 3816, "lentils": 3822, "milk": 150,
    "cheese": 96, "yoghurt": 124, "butter": 29, "oil": 2189, "sweets": 1864, "cake": 1679,
    "fizzy_drink": 1829, "salmon": 1255, "beef": 3618, "peas": 374, "spinach": 4941, "kiwi": 565,
    "blueberries": 555, "avocado": 320, "chocolate": 6907, "milk_chocolate": 2055, "crisps": 1588, "orange_juice": 643,
    "honey": 1896, "liver_paste": 1474, "peanut_butter": 1559,
}
#: euroFIR code -> the teacher's nutrient (energy is split on its unit)
CODES = {"PROT": "protein", "FAT": "fat", "CHO": "carbohydrate", "FIBT": "fibre", "SUGAR": "sugar",
         "VITC": "vitamin_c", "VITA": "vitamin_a", "VITD": "vitamin_d", "VITB12": "vitamin_b12",
         "FOL": "folate", "CA": "calcium", "FE": "iron", "K": "potassium", "NA": "sodium",
         "MG": "magnesium", "ZN": "zinc"}


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "emkay-voice data build"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    names = {x["nummer"]: x["namn"] for x in get(f"{API}?offset=0&limit=3000&sprak=2")["livsmedel"]}
    foods = {}
    for food, n in FOODS.items():
        values = {}
        for v in get(f"{API}/{n}/naringsvarden?sprak=2"):
            code, unit = v["euroFIRkod"], v["enhet"]
            if code == "ENERC":
                values["energy_kcal" if unit == "kcal" else "energy_kj"] = convert(
                    v["varde"], unit, "energy_kcal" if unit == "kcal" else "energy_kj")
            elif code in CODES:
                values[CODES[code]] = convert(v["varde"], unit, CODES[code])
        foods[food] = {"code": str(n), "name": names.get(n, ""), "per_100g": values}
        time.sleep(0.2)
    write(OUT, META, foods)


META = json.loads(Path(__file__).with_name("meta.json").read_text(encoding="utf-8"))

if __name__ == "__main__":
    main()
