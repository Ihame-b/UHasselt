# You are a powerful wizard who has a collection of magical potions.
# Each potion has a name, a description, and a set of ingredients. 
# You want to create a function find_brewable_potions that takes a dictionary of potions and a string of ingredients as input 
# and returns the names of all the potions, alphabetically ordered, that can be brewed using those ingredients.

potions = {
    'Healing Potion': {'unicorn hair', 'phoenix feather', 'mandrake root'},
    'Invisibility Potion': {'bat wing', 'mandrake root', 'spider silk'},
    'Strength Potion': {'dragon scale', 'mandrake root', 'troll fat'}
}
ingredients = 'unicorn hair, phoenix feather, mandrake root, bat wing, spider silk'

available_ingredients = set(ingredients.split(', '))
brewable_potions = []

for name, potion_ingredients in potions.items():
    if potion_ingredients.issubset(available_ingredients):
        brewable_potions.append(name)

brewable_potions.sort()

print(brewable_potions)  # Output: ['Healing Potion', 'Invisibility Potion']

# ...existing code...