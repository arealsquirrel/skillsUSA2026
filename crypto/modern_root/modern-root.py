from Crypto.Util.number import bytes_to_long
from random import randint
from sympy.ntheory import primitive_root
from sympy import isprime

k = randint(1 << 256, 1 << 257)
p = 2
while True:
   p = 65537 * k + 1
   if isprime(p):
     break
   k += 1

g = pow(primitive_root(p), (p - 1) // 65537, p)
# so p is factorable by e
# g=2^[(p-1)/65537] mod p
# g=

print(f"p = {p}")
print(f"g = {g}")

with open('flag.txt', 'rb') as infile:
  flag = infile.read().strip()

# Alice sends A to Bob
a = randint(2, p - 2)
A = pow(g, a, p)

print(f'a={a}')

print(f"A = {A}")

# Bob sends B to Alice 
b = randint(2, p - 2)
B = pow(g, b, p)

print(f"B = {B}")

# Alice computes the shared key from B
key = pow(B, a, p)
print(f'key={key}')

# Alice encrypts a message with the shared key
print(bytes_to_long(b'flag: ' + flag) ^ key)
