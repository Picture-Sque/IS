from sympy import mod_inverse, gcd

p = int(input("Enter p: "))
q = int(input("Enter q: "))

n = p * q
phi = (p - 1) * (q - 1)

for e in range(2, phi):
    if gcd(e, phi) == 1:
        break

d = mod_inverse(e, phi)

print("Public Key:", (e, n))
print("Private Key:", (d, n))

M = int(input("Enter message: "))

C = pow(M, e, n)
print("Encrypted:", C)

D = pow(C, d, n)
print("Decrypted:", D)
