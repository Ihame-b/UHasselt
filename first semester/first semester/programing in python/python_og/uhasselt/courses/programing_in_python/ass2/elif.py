# write your code here
letters = 'abcdefghijklmnopqrstuvwxyz'
num_letters = len(letters)

def encode(plaintext,n,m):
    ciphertext = ''
    for letter in plaintext:
        if not letter == ' ':
            index = letters.find(letter)
            if letter.isupper() or index == -1:
                ciphertext += letter
            else:
                new_index = index + n + m
                if new_index >= num_letters:
                    new_index=new_index%num_letters
                ciphertext += letters[new_index]
                m = new_index
        
    return ciphertext

def decode(ciphertext, n, m):
    plaintext = ''
    for letter in ciphertext:
        if not letter == ' ':
            index = letters.find(letter)
            if index == -1:
                plaintext += letter
            else:
                new_index = index - n - m
                while new_index < 0:
                    new_index += num_letters 
                plaintext += letters[new_index]
                m = index  
                
    return plaintext

user_input = input().lower()

if user_input == 'encode':
    n = int(input(''))
    m = int(input('' ))
    text = input()
    ciphertext = encode(text,n,m)
    print(ciphertext)

elif user_input == 'decode':
    
    n = int(input())
    m = int(input())
    text = input()
    plaintext = decode(text,n,m)
    print(plaintext)
    