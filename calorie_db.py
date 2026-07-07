# Nutrition data for all 103 FoodSeg103 classes
# Values are per 100g: calories (kcal), protein (g), carbs (g), fat (g)
# Sourced from USDA FoodData Central

NUTRITION_DB = {
    # sweets & snacks
    "candy":              {"calories": 394, "protein": 0.1, "carbs": 98,  "fat": 0.1},
    "egg tart":           {"calories": 280, "protein": 6.0, "carbs": 25,  "fat": 17.0},
    "french fries":       {"calories": 312, "protein": 3.4, "carbs": 41,  "fat": 15.0},
    "chocolate":          {"calories": 546, "protein": 5.0, "carbs": 60,  "fat": 31.0},
    "biscuit":            {"calories": 430, "protein": 7.0, "carbs": 65,  "fat": 16.0},
    "popcorn":            {"calories": 387, "protein": 13,  "carbs": 78,  "fat": 4.5},
    "pudding":            {"calories": 130, "protein": 2.5, "carbs": 20,  "fat": 4.5},
    "ice cream":          {"calories": 207, "protein": 3.5, "carbs": 24,  "fat": 11.0},
    "cheese butter":      {"calories": 350, "protein": 12,  "carbs": 2,   "fat": 33.0},
    "cake":               {"calories": 350, "protein": 5.0, "carbs": 50,  "fat": 15.0},

    # beverages
    "wine":               {"calories": 83,  "protein": 0.1, "carbs": 2.6, "fat": 0.0},
    "milkshake":          {"calories": 112, "protein": 3.2, "carbs": 18,  "fat": 3.0},
    "coffee":             {"calories": 2,   "protein": 0.3, "carbs": 0.0, "fat": 0.0},
    "juice":              {"calories": 45,  "protein": 0.5, "carbs": 11,  "fat": 0.1},
    "milk":               {"calories": 61,  "protein": 3.2, "carbs": 4.8, "fat": 3.3},
    "tea":                {"calories": 1,   "protein": 0.0, "carbs": 0.3, "fat": 0.0},

    # nuts & seeds
    "almond":             {"calories": 579, "protein": 21,  "carbs": 22,  "fat": 50.0},
    "red beans":          {"calories": 127, "protein": 8.7, "carbs": 22,  "fat": 0.5},
    "cashew":             {"calories": 553, "protein": 18,  "carbs": 30,  "fat": 44.0},
    "dried cranberries":  {"calories": 308, "protein": 0.1, "carbs": 83,  "fat": 1.4},
    "soy":                {"calories": 173, "protein": 17,  "carbs": 10,  "fat": 9.0},
    "walnut":             {"calories": 654, "protein": 15,  "carbs": 14,  "fat": 65.0},
    "peanut":             {"calories": 567, "protein": 26,  "carbs": 16,  "fat": 49.0},

    # eggs
    "egg":                {"calories": 155, "protein": 13,  "carbs": 1.1, "fat": 11.0},

    # fruits
    "apple":              {"calories": 52,  "protein": 0.3, "carbs": 14,  "fat": 0.2},
    "date":               {"calories": 277, "protein": 1.8, "carbs": 75,  "fat": 0.2},
    "apricot":            {"calories": 48,  "protein": 1.4, "carbs": 11,  "fat": 0.4},
    "avocado":            {"calories": 160, "protein": 2.0, "carbs": 9,   "fat": 15.0},
    "banana":             {"calories": 89,  "protein": 1.1, "carbs": 23,  "fat": 0.3},
    "strawberry":         {"calories": 32,  "protein": 0.7, "carbs": 8,   "fat": 0.3},
    "cherry":             {"calories": 50,  "protein": 1.0, "carbs": 12,  "fat": 0.3},
    "blueberry":          {"calories": 57,  "protein": 0.7, "carbs": 14,  "fat": 0.3},
    "raspberry":          {"calories": 52,  "protein": 1.2, "carbs": 12,  "fat": 0.7},
    "mango":              {"calories": 60,  "protein": 0.8, "carbs": 15,  "fat": 0.4},
    "olives":             {"calories": 115, "protein": 0.8, "carbs": 6,   "fat": 11.0},
    "peach":              {"calories": 39,  "protein": 0.9, "carbs": 10,  "fat": 0.3},
    "lemon":              {"calories": 29,  "protein": 1.1, "carbs": 9,   "fat": 0.3},
    "pear":               {"calories": 57,  "protein": 0.4, "carbs": 15,  "fat": 0.1},
    "fig":                {"calories": 74,  "protein": 0.8, "carbs": 19,  "fat": 0.3},
    "pineapple":          {"calories": 50,  "protein": 0.5, "carbs": 13,  "fat": 0.1},
    "grape":              {"calories": 69,  "protein": 0.7, "carbs": 18,  "fat": 0.2},
    "kiwi":               {"calories": 61,  "protein": 1.1, "carbs": 15,  "fat": 0.5},
    "melon":              {"calories": 34,  "protein": 0.8, "carbs": 8,   "fat": 0.2},
    "orange":             {"calories": 47,  "protein": 0.9, "carbs": 12,  "fat": 0.1},
    "watermelon":         {"calories": 30,  "protein": 0.6, "carbs": 8,   "fat": 0.2},

    # meats
    "steak":              {"calories": 271, "protein": 26,  "carbs": 0,   "fat": 18.0},
    "pork":               {"calories": 242, "protein": 27,  "carbs": 0,   "fat": 14.0},
    "chicken duck":       {"calories": 239, "protein": 27,  "carbs": 0,   "fat": 14.0},
    "sausage":            {"calories": 301, "protein": 12,  "carbs": 2,   "fat": 27.0},
    "fried meat":         {"calories": 290, "protein": 24,  "carbs": 8,   "fat": 18.0},
    "lamb":               {"calories": 294, "protein": 25,  "carbs": 0,   "fat": 21.0},
    "sauce":              {"calories": 80,  "protein": 1.5, "carbs": 14,  "fat": 2.0},

    # seafood
    "crab":               {"calories": 97,  "protein": 19,  "carbs": 0,   "fat": 1.5},
    "fish":               {"calories": 136, "protein": 20,  "carbs": 0,   "fat": 6.0},
    "shellfish":          {"calories": 85,  "protein": 18,  "carbs": 3,   "fat": 1.0},
    "shrimp":             {"calories": 99,  "protein": 24,  "carbs": 0.2, "fat": 0.3},

    # soups
    "soup":               {"calories": 35,  "protein": 2.0, "carbs": 5,   "fat": 1.0},

    # grains & staples
    "bread":              {"calories": 265, "protein": 9.0, "carbs": 49,  "fat": 3.2},
    "corn":               {"calories": 96,  "protein": 3.4, "carbs": 21,  "fat": 1.5},
    "hamburg":            {"calories": 295, "protein": 17,  "carbs": 30,  "fat": 14.0},
    "pizza":              {"calories": 266, "protein": 11,  "carbs": 33,  "fat": 10.0},
    "hanamaki baozi":     {"calories": 230, "protein": 7.0, "carbs": 42,  "fat": 3.5},
    "wonton dumplings":   {"calories": 210, "protein": 8.5, "carbs": 28,  "fat": 7.0},
    "pasta":              {"calories": 158, "protein": 5.8, "carbs": 31,  "fat": 1.1},
    "noodles":            {"calories": 138, "protein": 4.5, "carbs": 25,  "fat": 2.1},
    "rice":               {"calories": 130, "protein": 2.7, "carbs": 28,  "fat": 0.3},
    "pie":                {"calories": 260, "protein": 3.5, "carbs": 33,  "fat": 13.0},

    # vegetables
    "tofu":               {"calories": 76,  "protein": 8.0, "carbs": 1.9, "fat": 4.8},
    "eggplant":           {"calories": 25,  "protein": 1.0, "carbs": 6,   "fat": 0.2},
    "potato":             {"calories": 77,  "protein": 2.0, "carbs": 17,  "fat": 0.1},
    "garlic":             {"calories": 149, "protein": 6.4, "carbs": 33,  "fat": 0.5},
    "cauliflower":        {"calories": 25,  "protein": 1.9, "carbs": 5,   "fat": 0.3},
    "tomato":             {"calories": 18,  "protein": 0.9, "carbs": 3.9, "fat": 0.2},
    "kelp":               {"calories": 43,  "protein": 1.7, "carbs": 10,  "fat": 0.6},
    "seaweed":            {"calories": 35,  "protein": 5.8, "carbs": 1.4, "fat": 0.3},
    "spring onion":       {"calories": 32,  "protein": 1.8, "carbs": 7,   "fat": 0.2},
    "rape":               {"calories": 22,  "protein": 1.5, "carbs": 3.2, "fat": 0.3},
    "ginger":             {"calories": 80,  "protein": 1.8, "carbs": 18,  "fat": 0.8},
    "okra":               {"calories": 33,  "protein": 1.9, "carbs": 7,   "fat": 0.2},
    "lettuce":            {"calories": 15,  "protein": 1.4, "carbs": 2.9, "fat": 0.2},
    "pumpkin":            {"calories": 26,  "protein": 1.0, "carbs": 7,   "fat": 0.1},
    "cucumber":           {"calories": 16,  "protein": 0.7, "carbs": 3.6, "fat": 0.1},
    "white radish":       {"calories": 18,  "protein": 0.7, "carbs": 4,   "fat": 0.1},
    "carrot":             {"calories": 41,  "protein": 0.9, "carbs": 10,  "fat": 0.2},
    "asparagus":          {"calories": 20,  "protein": 2.2, "carbs": 3.9, "fat": 0.1},
    "bamboo shoots":      {"calories": 27,  "protein": 2.6, "carbs": 5,   "fat": 0.3},
    "broccoli":           {"calories": 34,  "protein": 2.8, "carbs": 7,   "fat": 0.4},
    "celery stick":       {"calories": 16,  "protein": 0.7, "carbs": 3,   "fat": 0.2},
    "cilantro mint":      {"calories": 23,  "protein": 2.1, "carbs": 3.7, "fat": 0.5},
    "snow peas":          {"calories": 42,  "protein": 2.8, "carbs": 7.5, "fat": 0.2},
    "cabbage":            {"calories": 25,  "protein": 1.3, "carbs": 6,   "fat": 0.1},
    "bean sprouts":       {"calories": 31,  "protein": 3.0, "carbs": 6,   "fat": 0.2},
    "onion":              {"calories": 40,  "protein": 1.1, "carbs": 9,   "fat": 0.1},
    "pepper":             {"calories": 20,  "protein": 0.9, "carbs": 4.6, "fat": 0.2},
    "green beans":        {"calories": 31,  "protein": 1.8, "carbs": 7,   "fat": 0.1},
    "french beans":       {"calories": 31,  "protein": 1.8, "carbs": 7,   "fat": 0.1},
    "king oyster mushroom": {"calories": 35, "protein": 3.3, "carbs": 6,  "fat": 0.4},
    "shiitake":           {"calories": 34,  "protein": 2.2, "carbs": 7,   "fat": 0.5},
    "enoki mushroom":     {"calories": 37,  "protein": 2.7, "carbs": 7,   "fat": 0.3},
    "oyster mushroom":    {"calories": 33,  "protein": 3.3, "carbs": 6,   "fat": 0.4},
    "white button mushroom": {"calories": 22, "protein": 3.1, "carbs": 3, "fat": 0.3},
    "salad":              {"calories": 20,  "protein": 1.5, "carbs": 3.5, "fat": 0.2},
    "other ingredients":  {"calories": 100, "protein": 3.0, "carbs": 15,  "fat": 3.0},
}


# foods that come in discrete countable pieces
# for these we count instances using connected components
COUNTABLE_FOODS = {
    "egg", "apple", "banana", "orange", "strawberry", "cherry",
    "blueberry", "raspberry", "peach", "pear", "lemon", "kiwi",
    "fig", "apricot", "mango", "grape", "olives", "date",
    "sausage", "egg tart", "hamburg", "wonton dumplings",
    "hanamaki baozi", "shrimp", "candy", "biscuit", "almond",
    "cashew", "walnut", "peanut",
}

# average weight in grams for one piece of each countable food
AVG_WEIGHT = {
    "egg": 60, "apple": 180, "banana": 120, "orange": 150,
    "strawberry": 15, "cherry": 8, "blueberry": 2, "raspberry": 4,
    "peach": 150, "pear": 170, "lemon": 65, "kiwi": 75,
    "fig": 50, "apricot": 40, "mango": 200, "grape": 5,
    "olives": 5, "date": 8, "sausage": 80, "egg tart": 70,
    "hamburg": 200, "wonton dumplings": 20, "hanamaki baozi": 80,
    "shrimp": 10, "candy": 8, "biscuit": 15, "almond": 1.2,
    "cashew": 1.5, "walnut": 5, "peanut": 1,
}


# grams per pixel of mask area (at 640px image size)
# rough calibration: a standard plate ~75k px holding ~300g => ~0.004 g/px
# dense stuff gets a higher factor, light/leafy stuff gets lower
DENSITY_FACTOR = {
    # dense solid
    "steak": 0.006, "pork": 0.006, "chicken duck": 0.006,
    "fried meat": 0.005, "lamb": 0.006, "fish": 0.005,
    "crab": 0.004, "shellfish": 0.004,
    "bread": 0.004, "pizza": 0.005, "pie": 0.005,
    "cake": 0.004, "cheese butter": 0.005,
    "chocolate": 0.005, "french fries": 0.003,
    "tofu": 0.005, "potato": 0.005,

    # medium density
    "rice": 0.004, "pasta": 0.004, "noodles": 0.003,
    "corn": 0.004, "eggplant": 0.003, "pumpkin": 0.004,
    "red beans": 0.004, "soy": 0.003,

    # light / leafy
    "salad": 0.002, "lettuce": 0.002, "cabbage": 0.002,
    "broccoli": 0.002, "cauliflower": 0.002,
    "bean sprouts": 0.001, "cilantro mint": 0.001,
    "spring onion": 0.001, "celery stick": 0.001,
    "snow peas": 0.002, "green beans": 0.002,
    "french beans": 0.002, "asparagus": 0.002,
    "bamboo shoots": 0.003, "okra": 0.002,
    "rape": 0.002, "pepper": 0.002,
    "carrot": 0.003, "cucumber": 0.003,
    "white radish": 0.003, "tomato": 0.003,
    "onion": 0.003, "garlic": 0.003, "ginger": 0.003,

    # mushrooms
    "king oyster mushroom": 0.003, "shiitake": 0.002,
    "enoki mushroom": 0.001, "oyster mushroom": 0.002,
    "white button mushroom": 0.002,

    # seaweed
    "kelp": 0.002, "seaweed": 0.001,

    # liquids
    "soup": 0.005, "sauce": 0.004,
    "wine": 0.005, "milkshake": 0.005,
    "coffee": 0.005, "juice": 0.005,
    "milk": 0.005, "tea": 0.005,

    # snacks
    "popcorn": 0.001, "pudding": 0.004,
    "ice cream": 0.004, "dried cranberries": 0.002,

    "other ingredients": 0.003,
}

DEFAULT_DENSITY_FACTOR = 0.003