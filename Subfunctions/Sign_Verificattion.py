import hashlib, secrets
import string
from random import randint, random
import numpy as np
import pandas as pd
from termcolor import cprint
from pycoin.ecdsa import generator_secp256k1, sign, verify
from glob import glob
import cv2


class Signature:
    def __init__(self):
        # Verify signature using ECDSA
        self.privKey = secrets.randbelow(generator_secp256k1.order())
        self.pubKey = (generator_secp256k1 * self.privKey).pair()

    def sha3_256Hash(self, msg):
        hashBytes = hashlib.sha3_256(msg.encode("utf8")).digest()
        return int.from_bytes(hashBytes, byteorder="big")

    def signECDSAsecp256k1(self, msg, privKey):
        msgHash = self.sha3_256Hash(msg)
        signature = sign(generator_secp256k1, privKey, msgHash)
        return signature

    def verifyECDSAsecp256k1(self, msg, signature, pubKey):
        msgHash = self.sha3_256Hash(msg)
        valid = verify(generator_secp256k1, pubKey, msgHash, signature)
        return valid

    def sign_message(self, message):

        signature = self.signECDSAsecp256k1(message, self.privKey)

        return signature

    def verify_signature(self, signature, message):
        try:

            valid = self.verifyECDSAsecp256k1(message, signature, self.pubKey)

            if valid:
                cprint("[✅✅] Signature Verified Successfully", color='grey', on_color='on_green')
                cprint(" ========================================= ", color='blue')

                return True
            else:
                cprint("[❌❌] Signature and Authentication doesn't match ", color='grey', on_color='on_red')
                cprint(" ========================================= ", color='blue')

                return False

        except Exception:
            print("Error: Signature verification process failed")
            return False