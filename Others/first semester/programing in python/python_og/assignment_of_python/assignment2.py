def fibonaccisequence(a, b, maximumvalue):

    fibonaccinumbers = [a, b]
    while True:
        nextfibonacci = a + b
        if nextfibonacci > maximumvalue:
            break
        fibonaccinumbers += [nextfibonacci]
        a, b = b, nextfibonacci

    return fibonaccinumbers


a = int(input())
b = int(input())
numbers = []
while True:
    num = int(input())
    if num == 0:
        break
    numbers += [num]

maximumvalue = max(numbers) if numbers else 0
validfibonaccinumbers = fibonaccisequence(a, b, maximumvalue)
validvalues = [num for num in numbers if num in validfibonaccinumbers]
if len(numbers) == 0:
    print("No values given")
else:
    if validvalues:
        print(f"{len(validvalues)} valid values: {', '.join(map(str, validvalues))}")
    else:
        print("No valid values")

