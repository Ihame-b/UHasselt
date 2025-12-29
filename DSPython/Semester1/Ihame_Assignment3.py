# write your code here
ALPHABET = 'abcdefghijklmnopqrstuvwxyz'
ALPHABET_LEN = len(ALPHABET)

def encode(encode_text, n, m):
    cipher_text = ''
    for i in encode_text:
        if not i == ' ':
            index = ALPHABET.find(i)
            if i.isupper() or index == -1:
                cipher_text += i
                
            else:
                new_index = index + n + m
                if new_index >= ALPHABET_LEN:
                    new_index = new_index % ALPHABET_LEN
                cipher_text += ALPHABET[new_index]
                m = new_index
    return cipher_text

def decode(decode_text, n, m):
    cipher_text = ''
    for i in decode_text:
        if not i == ' ':
            index = ALPHABET.find(i)
            if index == -1:
                cipher_text += i
                
            else:
                new_index = index - n - m
                while new_index < 0:
                    new_index += ALPHABET_LEN
                cipher_text += ALPHABET[new_index]
                m = index

    return cipher_text

action_input = input().lower()
if action_input == 'encode':
    n = int(input(''))
    m = int(input(''))
    message = input()
    cipher_text = encode(message, n, m)
    print(cipher_text)

elif action_input == 'decode':
    n = int(input(''))
    m = int(input(''))
    message = input()
    cipher_text = decode(message, n, m)
    print(cipher_text)