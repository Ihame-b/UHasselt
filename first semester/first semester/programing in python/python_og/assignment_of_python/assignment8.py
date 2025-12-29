def verify_words(characters, words):

    result = []
    max_count = {char: max_occ for char, max_occ, _ in characters}
    base_scores = {char: score for char, _, score in characters}
    for word in words:
        char_count = {}
        for char in word:
            char_count[char] = char_count.get(char, 0) + 1
        valid = True
        for char in word:
            if char not in max_count or char_count[char] > max_count[char]:
                valid = False
                break
        if valid:
            positional_score = 0
            for i, char in enumerate(word):
                multiplier = i if i % 2 == 0 else -i
                positional_score += base_scores[char] * multiplier
            bonus_score = 0
            for char, count in char_count.items():
                if count > 1:
                    bonus_score += base_scores[char] * count
            result.append((word, positional_score + bonus_score))
        else:
            result.append((word, None))
    return result


def sum_scores(scores):

    total = 0
    for word, score in scores:
        if score is not None:
            total += score

    return total
