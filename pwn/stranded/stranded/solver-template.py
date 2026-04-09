from pwn import *

io = remote("skillsusa.cybr.club", 443, ssl=True, sni="stranded")
io.interactive(prompt="")
