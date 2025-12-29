def find_brewable_potions(potions, ingredients):

    name_ingredient = set(ingredients.split(", "))
    brewable_potions = [
        name for name, i in potions.items() if i.issubset(name_ingredient)
    ]

    return sorted(brewable_potions)
