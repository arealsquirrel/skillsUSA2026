from pwn import *

import os, sys, base64
from Crypto.Cipher import AES
from Crypto.Util import Counter
from Crypto.Util.strxor import strxor
from Crypto.Hash import SHA256

context.log_level = "debug"
pr = remote("skillsusa.cybr.club", 443, ssl=True, sni="reduce-reuse-recycle")

payload = b'A' * (64+64+64)
pr.sendline(payload)
rawr = base64.b64decode(str(pr.recvline())[2:-3])
#print(rawr)

keystream = xor(rawr, payload)
#print(keystream)

flag_enc = base64.b64decode('0pNbDg/lb2UuP1q2OlAA94XKXJ7JwuwcezGgt3rCg8sE84RsRJaK6t/MfsZLaJZukyTMG7e87KYFiMoxonIKoHFBzzTvi3tmcSwPRwTnwO/uw4c0cuQj6Y9pWLgd5N4DHHZMV1Haq3xYOXaCwIrDcforDby9SppR1Gg26FZNoGGdgF0wtq1pky2WS1+yxDIPdg==')
#print(flag_enc)
print(xor(flag_enc, keystream))
pr.interactive(prompt="")


