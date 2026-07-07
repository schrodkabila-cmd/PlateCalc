"""
USDA FoodData Central API integration
https://fdc.nal.usda.gov/api-guide

Fetches nutrition info (cal, protein, carbs, fat per 100g) from the API.
Falls back to local NUTRITION_DB if API call fails.
"""

import requests
from calorie_db import NUTRITION_DB

USDA_BASE_URL = "https://api.nal.usda.gov/fdc/v1/foods/search"
USDA_API_KEY = "DEMO_KEY"  # rate limited but works for demos

# simple cache so we don't hit the API for the same food twice
_cache = {}


def get_usda_nutrition(food_name):
    """Try to get nutrition from USDA API, fall back to local DB on failure."""
    food_name = food_name.lower().strip()

    if food_name in _cache:
        return _cache[food_name]

    try:
        params = {
            "api_key": USDA_API_KEY,
            "query": food_name,
            "pageSize": 1,
            "dataType": "Foundation,SR Legacy",
        }

        resp = requests.get(USDA_BASE_URL, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()

        if not data.get("foods"):
            raise ValueError(f"no results for '{food_name}'")

        food = data["foods"][0]
        nutrients = food.get("foodNutrients", [])

        # map USDA nutrient names to our keys
        nutrient_map = {
            "Energy": "calories",
            "Protein": "protein",
            "Carbohydrate, by difference": "carbs",
            "Total lipid (fat)": "fat",
        }

        result = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}

        for n in nutrients:
            name = n.get("nutrientName", "")
            val = n.get("value", 0)
            for usda_name, key in nutrient_map.items():
                if usda_name in name:
                    result[key] = round(val, 1)
                    break

        if result["calories"] == 0:
            raise ValueError(f"no calorie data for '{food_name}'")

        _cache[food_name] = result
        return result

    except Exception:
        # fallback to local db
        fallback = NUTRITION_DB.get(
            food_name,
            {"calories": 100, "protein": 3.0, "carbs": 15, "fat": 3.0}
        )
        _cache[food_name] = fallback
        return fallback


def get_nutrition(food_name, use_api=False):
    """
    Get nutrition info. Returns (dict, source_string).
    If use_api is True, tries USDA first then falls back to local.
    """
    food_name = food_name.lower().strip()

    if use_api:
        result = get_usda_nutrition(food_name)
        # check if we actually got API data or just fell back
        local = NUTRITION_DB.get(food_name)
        if local and result == local:
            return result, "Local DB (API fallback)"
        return result, "USDA API"
    else:
        result = NUTRITION_DB.get(
            food_name,
            {"calories": 100, "protein": 3.0, "carbs": 15, "fat": 3.0}
        )
        return result, "Local DB"


def clear_cache():
    _cache.clear()
