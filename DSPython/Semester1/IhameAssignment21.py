# write your code here
def fibo(x,y,max_v):
    fibo_numbers = [x,y]
    while True:
        next_fibo = x+y
        if next_fibo > max_v:
            break
        fibo_numbers += [next_fibo]
        x,y = y, next_fibo
    return fibo_numbers

x=int(input('enter first value'))
y=int(input('enter second value'))
numbers = []
while True:
    i = int(input())
    if i == 0:
        break
    numbers +=[i]
max_v = max(numbers) if numbers else 0
fibo_valid = fibo(x,y, max_v)
valid_value = [i for i in numbers if i in fibo_valid]
if len(numbers) == 0:
    print('No value given')
else:
    if valid_value:
        print(f"{len(valid_value)} is valid values: {', '.join(map(str, valid_value))}")
    else:
        print('No valid values')