numbers = [
    2,
    8,
    0,
    1,
    1,
    9,
    7,
    7,
]

description = {
    "length": len(numbers),
    "sum": sum(numbers),
    "mean": sum(numbers) / len(numbers),
}
print(description)

if (n := len(numbers)) > 3:
    print(f"it is good Print{n}")
else:
    print("it is bad")
