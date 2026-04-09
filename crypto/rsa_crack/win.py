
from sage.all import *
from Crypto.Util.number import *

n = 22048729724951726101
e = 65537

ct = b'P\x8dX\xe9\x1a\xbd\nrG3\x85\xf6\xf9\xe2Vi\xd6\xb4\x98M\xb2L\xfd3'
blocksize = n.bit_length() // 8

f = factor(n)
p = f[0][0]
q = f[1][0]
phi = (p-1)*(q-1)
d = pow(e,-1,phi)
print(f'heh factored {p} {q}')
flag = b''

for i in range(0, len(ct), blocksize):
    block = ct[i: i+blocksize]
    number = bytes_to_long(block)
    wahoo = long_to_bytes(pow(number,d,n))
    flag += wahoo

print(flag)
    # print(block)
# small n and small e

