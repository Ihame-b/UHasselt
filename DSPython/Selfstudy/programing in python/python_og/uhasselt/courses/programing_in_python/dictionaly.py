names =  { 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
          11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen", 16: "sixteen", 17: "seventeen",
    18: "eighteen", 19: "nineteen", 20: "twenty", 30: "thirty",  40: "forty",  50: "fifty", 60: "sixty",  70: "seventy",  80: "eighty",  90: "ninety", 100: "one hundred"
}

num = int(input("enter the number"))
if num <= 100:
    if num in names:
        k = names.get(num)
        print(k , "in words ", k)
    else:
        b = num%10 
        b = names.get(b) 
        c = num // 10
        c = c * 10
        c = names.get(c)
        result = c + b
        print(num,"in word is ", result)
else:
    print("Error! Enter the number from 1 tio 100")