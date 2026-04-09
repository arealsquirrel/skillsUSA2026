from pwn import *
import hashlib

target = '7fa25ad1554a3d3436f93d5e696cba801a7a82bb7a12242f686e7885d93b50d4'
io = remote("skillsusa.cybr.club", 443, ssl=True, sni="crackme1")

# usename
# tamu_admin

io.recvuntil('Username: ')
io.sendline(b'tamu_admin')

io.recvline('Password: ')
io.sendline('GigemAggies')

io.interactive(prompt="")
