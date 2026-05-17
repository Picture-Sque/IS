from math import gcd

def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

def simple_hash(msg):
    h = 0
    for ch in msg:
        h = h * 31 + ord(ch)
    return h

p = int(input("Enter p: "))
q = int(input("Enter q: "))

n = p * q
phi = (p - 1) * (q - 1)

e = 3
while gcd(e, phi) != 1:
    e += 2

d = mod_inverse(e, phi)

msg = input("Enter message: ")

hash_val = simple_hash(msg)

signature = pow(hash_val, d, n)

verified = pow(signature, e, n)

print("Hash:", hash_val)
print("Signature:", signature)
print("Verified Hash:", verified)

if verified == hash_val % n:
    print("Signature is valid")
else:
    print("Invalid")
