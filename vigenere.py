def encrypt(text, key):
    result = ""
    text=text.upper()
    key=key.upper()

    for i in range(len(text)):
        p = ord(text[i])-65
        k = ord(key[i%len(key)])-65

        result += chr((p+k)%26 + 65)
    return result

def decrypt(text,key):
    result = ""
    key=key.upper()
    text=text.upper()

    for i in range(len(text)):
        c=ord(text[i])-65
        k = ord(key[i%len(key)])-65

        result += chr((c-k)%26 + 65)
    return result

msg = input("Enter message:")
key = input("Enter key:")

enc = encrypt(msg, key)
dec = decrypt(enc, key)

print("Encrypted:", enc)
print("Decrypted:", dec)
