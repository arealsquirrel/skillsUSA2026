#!/usr/bin/env python3
import os, sys, base64
from Crypto.Cipher import AES
from Crypto.Util import Counter
from Crypto.Util.strxor import strxor
from Crypto.Hash import SHA256


def aes_ctr_encrypt(key, nonce, plaintext):
    print(nonce)
    ctr = Counter.new(64, prefix=nonce, initial_value=0)
    cipher = AES.new(key, AES.MODE_CTR, counter=ctr)
    return cipher.encrypt(plaintext)

def main():
    plaintext = sys.stdin.buffer.readline().rstrip(b"\n")
    ciphertext = aes_ctr_encrypt(KEY, NONCE, plaintext)

    b64 = base64.b64encode(ciphertext).decode('utf-8')
    sys.stdout.write(b64 + "\n")
    sys.stdout.flush()
    sys.exit(0)

if __name__ == "__main__":
    try:
        KEY = open("flag.txt","rb").read()[:16]
        h = SHA256.new()
        h.update(KEY)
        NONCE = h.digest()[:8]
        main()
    except Exception as exc:
        # Minimal error output (still JSON) and exit
        try:
            sys.stdout.write(f"An error occured :( \n")
            sys.stdout.flush()
        finally:
            sys.exit(1)
