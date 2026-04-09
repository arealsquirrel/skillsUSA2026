# Decompiled with PyLingual (https://pylingual.io)
# Internal filename: 'main.py'
# Bytecode version: 3.11a7e (3495)
# Source timestamp: 2026-04-09 04:56:04 UTC (1775710564)

flag = input('give me the flag: ').encode()
assert flag.startswith(b'gigem{') and flag.endswith(b'}'), 'no no no'
inner = flag[6:(-1)]
if len(inner)!= 24:
    print('Incorrect!')
    exit()
yes = True
w = [3, 13, 6, 2, 18, 9, 1, 10, 15, 12, 7, 0, 4, 11, 17, 22, 19, 21, 20, 14, 16, 23, 5, 8]
x = [131, 84, 201, 121, 33, 162, 229, 66, 179, 17, 77, 239, 227, 204, 94, 131, 254, 76, 70, 174, 46, 238, 47, 231]
y = [51, 10, 38, 28, 17, 14, 43, 53, 6, 10, 31, 4, 46, 12, 63, 1, 61, 38, 12, 39, 39, 60, 59, 26]
z = [12393, 1350, 11248, 6440, 2176, 3738, 11954, 9646, 1704, 1260, 3999, 1416, 15410, 3696, 13167, 179, 18666, 7486, 1980, 11310, 5655, 21300, 5782, 8970]
for i in range(24):
    if (inner[w[i]] + x[i]) * y[i]!= z[i]:
        print('Incorrect!', inner[w[i]], x[i], y[i], z[i], (inner[w[i]] + x[i]) * y[i])
        yes = False
if yes:
    print('Correct!')
else:
    print('Incorrect!')
