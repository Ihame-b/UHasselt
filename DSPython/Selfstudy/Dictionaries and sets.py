## Manually compute word frequency dictionary.
def word_frequency(sentence):
    freq = {}
    word = ""
    
    # Manual split (no .split)
    sentence += " "
    for ch in sentence:
        if ch != " ":
            word += ch
        else:
            if word != "":
                if word in freq:
                    freq[word] += 1
                else:
                    freq[word] = 1
                word = ""
    return freq

print(word_frequency("data science data analysis"))

## Compute intersection of two sets manually.
def manual_intersection(a, b):
    result = []
    for x in a:
        for y in b:
            if x == y and x not in result:
                result.append(x)
    return result

print(manual_intersection([1,2,3], [2,3,4]))

## Invert a dictionary (swap keys and values).
def invert_dict(d):
    inv = {}
    for k in d:
        v = d[k]
        inv[v] = k   # assume values unique
    return inv

print(invert_dict({"a":1, "b":2}))

## Remove duplicates from a list using a dictionary.
def uniq(lst):
    seen = {}
    output = []
    for x in lst:
        if x not in seen:
            seen[x] = True
            output.append(x)
    return output

print(uniq([3,3,1,2,2,5]))

## Count items appearing in both lists (like set intersection count).
def common_count(a, b):
    count = 0
    for x in a:
        if x in b:
            count += 1
    return count

print(common_count([1,5,3], [3,5,8]))