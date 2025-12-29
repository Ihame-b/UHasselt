# fruits = ["apple", "orange", "banana" 
#           ,"coconut"]
# print(fruits[::-1 ])
# for x in fruits:
#     print([x],end=" ")
# len(fruits)
# print("apple" in fruits)
# print("ogi" in fruits)
# fruits[0] = "pome"
# print(fruits)
# fruits.insert(0,"pome")
# fruits.sort()
# fruits.reverse()
# fruits.clear()
# print(fruits)
# print(fruits.count("banana"))
# print(fruits)

# fruits = {"apple", "orange", "banana" 
#           ,"coconut" }

# fruits.clear()
# print(fruits)




# hasselt now 

# def is_good(i):
#     return (i ** 3) % 2 == 0

# l1 = [((i ** 2) - 1) for i in range(1, 100) if is_good(i)]
# print(l1)


# Q 2

def lucky_number(n):
    sequence = list(range(1,n+1))
    current_step = 2

    while current_step <= len(sequence):
        position_to_remove = []

        position = current_step - 1
        while position < len(sequence):
            position_to_remove.append(position)
            position = current_step + position
        for pos in reversed(position_to_remove):
            sequence.pop(pos)
        current_step = current_step+1
    return sequence
print(lucky_number(22))

