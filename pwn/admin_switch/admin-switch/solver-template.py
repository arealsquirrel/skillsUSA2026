from pwn import *

context.log_level = "debug"
io = remote("skillsusa.cybr.club", 443, ssl=True, sni="admin-switch")
io.interactive(prompt="")
