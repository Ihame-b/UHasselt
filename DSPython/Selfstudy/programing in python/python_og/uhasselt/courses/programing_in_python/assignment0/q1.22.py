number = int(input("Enter the number" ))
euro2 = number//200
print(f"2-euros: {euro2}")
number = number%200

euro1 = number//100
print(f"1-euros: {euro1}")
number = number%100

euro50c = number//50
print(f"50c-euros: {euro50c}")

number = number%50
euro20c = number//20
print(f"20c-euros: {euro20c}")

number = number%20
euro10c = number//10
print(f"10c-euros: {euro10c}")

number = number%10
euro5c = number//5
print(f"5c-euros: {euro5c}")

number = number%5
euro2c = number//2
print(f"2c-euros: {euro2c}")

number = number%2
euro1c = number//1
print(f"1c-euros: {euro1c}")