def return_money(cash_register, cost, received):
    change = received - cost
    if change == 0:
        return []
    coins = sorted(cash_register.keys(), reverse=True)
    result = []

    for coin in coins:
        if change <= 0:
            break

        if coin in cash_register and cash_register[coin] > 0:
            num_coins = min(change // coin, cash_register[coin])
            if num_coins > 0:
                result.append((coin, num_coins))
                change -= coin * num_coins
    return result

print(return_money({10: 10, 5: 5, 2: 2}, 8, 10))


# def morse_to_letters(morse, morse_code):
#     decoded_message = []
#     words = morse.split(' / ')

#     for word in words:
#         letters = word.split()
#         decoded_word = ''.join(morse_code[letter] for letter in letters)
#         decoded_message.append(decoded_word)

#     return ' '.join(decoded_message)

# def letters_to_morse(text, morse_code):

#     morse_dict = {v: k for k, v in morse_code.items()}
#     encoded_message = []

#     for word in text.split():
#         encoded_word = ' '.join(morse_dict[char.upper()] for char in word)
#         encoded_message.append(encoded_word)

#     return ' / '.join(encoded_message)




# def people_at_risk(city_map, coordinates):
#     rows = len(city_map)
#     cols = len(city_map[0]) if rows > 0 else 0

#     visited = set()

#     total_people = 0

#     directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

#     for r, c in coordinates:
#         for dr, dc in directions:
#             adj_r, adj_c = r + dr, c + dc
            
#             if 0 <= adj_r < rows and 0 <= adj_c < cols:
#                 if (adj_r, adj_c) not in visited:
#                     total_people += city_map[adj_r][adj_c]
#                     visited.add((adj_r, adj_c))

#     return total_people