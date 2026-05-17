def mod_inverse(a):
    for i in range(26):
        if (a * i) % 26 == 1:
            return i


def encrypt(text, a, b):
    result = ""

    for ch in text.upper():
        x = ord(ch) - 65
        result += chr((a * x + b) % 26 + 65)

    return result


def decrypt(cipher, a, b):
    result = ""
    a_inv = mod_inverse(a)

    for ch in cipher:
        x = ord(ch) - 65
        result += chr((a_inv * (x - b)) % 26 + 65)

    return result


text = input("Enter text: ")
a = int(input("Enter a: "))
b = int(input("Enter b: "))

enc = encrypt(text, a, b)
dec = decrypt(enc, a, b)

print("Encrypted:", enc)
print("Decrypted:", dec)
