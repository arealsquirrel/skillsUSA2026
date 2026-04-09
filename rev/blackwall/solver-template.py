from pwn import *

#context.log_level = "debug"
pr = remote("skillsusa.cybr.club", 443, ssl=True, sni="blackwall")

aid = process('./a.out')
time = int(str(aid.recvline())[2:-3])
targetx = int(str(aid.recvline())[2:-3])
targety = int(str(aid.recvline())[2:-3])

print(time)
print(targetx)
print(targety)

#pr = process('./blackwall')
pr.recvline()
pr.recvuntil(b'): ')
pr.sendline(str(targetx))
pr.recvuntil(b'): ')
pr.sendline(str(targety))


pr.interactive(prompt="")
