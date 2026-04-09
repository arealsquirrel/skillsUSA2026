
import os, sys, base64
from Crypto.Cipher import AES
from Crypto.Util import Counter
from Crypto.Util.strxor import strxor
from Crypto.Hash import SHA256
from pwn import *

chosen_plaintext = b'gigemCTF{'
chosen_ciphertext = b'3JRIAgPKUlk0'

