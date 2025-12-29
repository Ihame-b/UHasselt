
#Reverse sentence
#Loop
s = str(input("please enrter sentence "))
words = s.split()
res = ""

for word in reversed(words):
    res += word + " "

res = res.strip()
#print(res)

#stack
s1 = str(input("please enrter sentence "))
words1 = s1.split()

stack1 = []
for word1 in words1:
    stack1.append(word1)

res1 = ""
while stack1:
    res1 += stack1.pop() + " "

res1 = res1.strip()
#print(res1)

#reverse sentence and it words
def reversed_string(text):
    result = ""
    for char in text:
        result = char + result
    return result

print(reversed_string(s1))

#reverse words
w="ihame"
for n in reversed(w):
    print(n)