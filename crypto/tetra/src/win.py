
from Crypto.Util.number import bytes_to_long, long_to_bytes
from sage.all import *

n = 952894136693
def thing(g) -> str:
    a = ((g+1)*8) + (g%11)
    val= pow(pow(a,a,n), a,n)
    out = val % n
    return out

def tet(a):
    val= pow(pow(a,a,n), a,n)
    return val

def revit(wanted):
    possible_g = (wanted//8)-1
    if possible_g % 11 == 0 and wanted % 8 == 0:
        print(f'{possible_g} -> {thing(possible_g)}')


p1 = '0'+hex(6432035422670)[2:]
p2 = '0'+hex(11672953174476)[2:]

print(p1)
print(p2)

entry1 = bytes_to_long(bytes.fromhex(p1))
print(entry1)

entry1 = bytes_to_long(bytes.fromhex(p2))
print(entry1)

# we need t1=((g+1)*8 + (g%11)) to be this


