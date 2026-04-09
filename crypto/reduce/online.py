#!/usr/bin/env python
import sys

def decrypt(keystream, ciphertext):
    pt = ''
    for pos in range(len(ciphertext)):
        if pos >= len(keystream):
            print >>sys.stderr, "Ran out of keystream material at pos = %d" % pos
            break
        else:
            pt += chr(ciphertext[pos] ^ keystream[pos])
    return(pt)

def derivekeystream(chosen_ciphertext, chosen_plaintext):
    return map(lambda x: x[0] ^ x[1], zip(map(ord, chosen_ciphertext), map(ord, chosen_plaintext)))

def main():
    chosen_plaintext = b'gigemCTF{'
    chosen_ciphertext = b'3JRIAgPKUlk0'

    keystream = derivekeystream(chosen_ciphertext, chosen_plaintext)
    target_ciphertext = '0pNbDg/lb2UuP1q2OlAA94XKXJ7JwuwcezGgt3rCg8sE84RsRJaK6t/MfsZLaJZukyTMG7e87KYFiMoxonIKoHFBzzTvi3tmcSwPRwTnwO/uw4c0cuQj6Y9pWLgd5N4DHHZMV1Haq3xYOXaCwIrDcforDby9SppR1Gg26FZNoGGdgF0wtq1pky2WS1+yxDIPdg==' # sys.argv[1]

    print(decrypt(keystream, map(ord, target_ciphertext)))

if '__main__' == __name__:
	main()

# vim: tabstop=8 expandtab shiftwidth=4 softtabstop=4
