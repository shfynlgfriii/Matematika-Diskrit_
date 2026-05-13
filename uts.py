import math

# Fungsi mencari GCD
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Fungsi Extended Euclidean
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (d * e) % phi == 1:
            return d
    return None

# Generate key
p = 17
q = 11

n = p * q
phi = (p - 1) * (q - 1)

e = 7

while gcd(e, phi) != 1:
    e += 1

d = mod_inverse(e, phi)

print("Public Key:", (e, n))
print("Private Key:", (d, n))

# Enkripsi
def encrypt(message, e, n):
    cipher = []
    for char in message:
        cipher.append((ord(char) ** e) % n)
    return cipher

# Dekripsi
def decrypt(cipher, d, n):
    plain = ""
    for num in cipher:
        plain += chr((num ** d) % n)
    return plain

message = "HELLO"

ciphertext = encrypt(message, e, n)
plaintext = decrypt(ciphertext, d, n)

print("Message:", message)
print("Ciphertext:", ciphertext)
print("Decrypted:", plaintext)