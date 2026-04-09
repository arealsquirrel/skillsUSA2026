from pwn import *

io = remote("skillsusa.cybr.club", 443, ssl=True, sni="aggie-http")
io.interactive(prompt="")
