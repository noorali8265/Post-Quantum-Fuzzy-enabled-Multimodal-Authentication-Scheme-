import hashlib, secrets
from Subfunctions import Utils
import string
from random import randint, random
import numpy as np
from PIL import Image
import io
from cryptography.fernet import Fernet
import base64
from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Cipher import DES3
import codecs
import hashlib, secrets, binascii
from termcolor import cprint
from base64 import b64encode, b64decode
from pycoin.ecdsa import generator_secp256k1, sign, verify
from Subfunctions.BlockChain import *
from glob import glob
import cv2

from Subfunctions.Clous_setup import cloud_setup
from Subfunctions.post_quantum_signature import *


def arnold_transform(image, iterations):
    # Get the dimensions of the image
    rows, cols = image.shape[:2]

    # Create an empty array to store the transformed image
    transformed_image = np.zeros_like(image)

    # Arnold transform
    for k in range(iterations):
        for i in range(rows):
            for j in range(cols):
                x_new = (2 * i + j) % rows
                y_new = (i + j) % cols
                transformed_image[x_new, y_new] = image[i, j]

        # Update the original image with the transformed image
        image = np.copy(transformed_image)

    return transformed_image


def Get_signature_data():
    path = glob(f'Biometric data\\IRIS and FINGERPRINT DATASET\\**\\left\\*.BMP')
    index = randint(1, len(os.listdir('Biometric data\\IRIS and FINGERPRINT DATASET')) - 1)

    fin_path = glob(f'Biometric data\\IRIS and FINGERPRINT DATASET\\{index}\\Fingerprint\\*.BMP')
    eye_path = glob(f'Biometric data\\IRIS and FINGERPRINT DATASET\\{index}\\left\\*.BMP')

    paths = [fin_path, eye_path]
    data_ = {'Hash': {}, 'Byte': {}}
    for path_ in paths:
        path_ = path_[randint(1, len(path_) - 1)]
        image = cv2.imread(path_)
        arnalod_map = arnold_transform(image, iterations=10)
        cv2.imwrite("Temp\\image.jpg", arnalod_map)

        with open(path_, "rb") as image_file:
            # Read the image as bytes
            image_bytes = image_file.read()

        with open('Temp\\image.jpg', 'rb') as f:
            data = f.read()
        name = path_.split('\\')[-2]
        # hash value
        data_['Hash'][name] = hashlib.sha256(data).hexdigest()
        data_['Byte'][name] = image_bytes

    data_['Hash'].update({'Iris': data_['Hash'].pop('left')})
    data_['Byte'].update({'Iris': data_['Byte'].pop('left')})

    return data_


def get_data():
    return ''.join(secrets.choice(string.ascii_letters + string.digits) for i in range(15))


def create_username():
    return ''.join(random.choices(string.ascii_uppercase, k=5))


def create_password():
    return ''.join(secrets.choice(string.ascii_letters + string.digits) for i in range(8))


def get_userid():
    return ''.join(random.choices(string.digits, k=6))


def Get_user(num_user):

    cprint("[⚠️] User Registration ", color='grey', on_color='on_yellow')
    cprint(" ========================================= ", color='blue')

    # get users details
    [address, prikey] = Get_Acc_PKY_Details(randint(1, 9))
    User = {
        'username': create_username(),
        'password': create_password(),
        'index': num_user,
        'user_id': get_userid(),
        'address': address,
        'privatekey': prikey,
        'signature_data': Get_signature_data(),
        'data': get_data()
    }

    cprint("[✅] Registration Successful ", color='grey', on_color='on_green')
    cprint(" ========================================= ", color='blue')

    return User


def OwnerData(userdata, sig):
    # update user details to owner
    Data = []

    for i in range(len(userdata)):

        # create signature value for data
        signature = sig.sign_message(userdata[i]['signature_data'])
        user = {
            'username': userdata[i]['username'],
            'user_id': userdata[i]['user_id'],
            'data': userdata[i]['data'],
            'signature': signature
        }

        Data.append(user)
    return Data


class Signature:
    def __init__(self):
        # Verify signature using ECDSA
        self.privKey = secrets.randbelow(generator_secp256k1.order())
        self.pubKey = (generator_secp256k1 * self.privKey).pair()

        p = Utils.generate_prime_number(2, 100)
        q = Utils.generate_prime_number(2, 100)

        self.n = p * q
        # Euler's totient function
        self.phi = (p - 1) * (q - 1)
        # public key
        self.e = self.generate_public_key()
        # private key
        self.d = Utils.multiplicative_inverse(self.e, self.phi)

        self.aes_key = get_random_bytes(16)

        self.rsa_key = RSA.generate(2048)

        key = Fernet.generate_key()
        self.fernet_key = Fernet(key)

        n = 1024  # Revert to a supported security parameter

        # Generate a secret key and the corresponding public key
        self.secret_key_pq = falcon.SecretKey(n)
        self.public_key_pq = falcon.PublicKey(self.secret_key_pq)

    def generate_public_key(self):
        public_key = 2
        while public_key < self.phi:
            if Utils.gcd(public_key, self.phi) == 1:
                return public_key
            public_key += 1

    def sha3_256Hash(self, msg):
        hashBytes = hashlib.sha3_256(msg.encode("utf8")).digest()
        return int.from_bytes(hashBytes, byteorder="big")

    def signECDSAsecp256k1(self, msg, privKey):
        msgHash = self.sha3_256Hash(msg)
        signature = sign(generator_secp256k1, privKey, msgHash)
        return signature

    def aes_signature(self, message):

        cipher = AES.new(self.aes_key, AES.MODE_EAX)
        nonce = cipher.nonce
        ciphertext, tag = cipher.encrypt_and_digest(message.encode('utf-8'))
        aes_signature = base64.b64encode(nonce + ciphertext).decode('utf-8')

        return aes_signature

    def rsa_signature(self, message):

        public_key = self.rsa_key.publickey()

        cipher = PKCS1_OAEP.new(public_key)
        encrypted_message = cipher.encrypt(message.encode())
        rsa_signature = encrypted_message.hex()

        return rsa_signature

    def fernet_signature(self, message):

        return self.fernet_key.encrypt(bytes(message, 'utf-8'))

    def post_quantum_sig(self, message):
        image_stream = io.BytesIO(message)
        image = Image.open(image_stream)
        rgb_im = image.convert('RGB')
        # save the image
        rgb_im.save("temp\\image_sig.jpg")

        image = mpimg.imread('temp\\image_sig.jpg')
        if len(image.shape) > 2:
            image = np.dot(image[..., :3], [0.2989, 0.5870, 0.1140])
        size = (image.shape[0] // 2 * 2, image.shape[1] // 2 * 2)
        image = image[:size[0], :size[1]]

        pil_image = Image.fromarray((image * 255).astype(np.uint8))
        pq_signature, error_message = sign_image(pil_image, self.secret_key_pq)

        return pq_signature

    def verifyECDSAsecp256k1(self, msg, signature, pubKey):
        valid = []
        for key, val in msg.items():
            msgHash = self.sha3_256Hash(val)
            valid.append(verify(generator_secp256k1, pubKey, msgHash, signature[key]))

        return all(valid)

    def verify_hash(self, message, signature):

        valid = []
        for key, val in message.items():
            message_hash = hashlib.sha256(val.encode("UTF-8")).hexdigest()
            signature_hash_value = "".join([chr(pow(char, self.e, self.n)) for char in signature[key]])
            valid.append(True if message_hash == signature_hash_value else False)

        return all(valid)

    def verify_aes(self, message, signature):

        valid = []
        for key, val in message.items():
            enc_data = base64.b64decode(signature[key])
            nonce = enc_data[:16]
            ciphertext = enc_data[16:]
            cipher = AES.new(self.aes_key, AES.MODE_EAX, nonce=nonce)
            data = cipher.decrypt(ciphertext)
            sig_meg = data.decode('utf-8')

            valid.append(True if sig_meg == val else False)

        return all(valid)

    def verify_rsa(self, message, signature):

        valid = []
        for key, val in message.items():

            encrypted_message = bytes.fromhex(signature[key])
            cipher = PKCS1_OAEP.new(self.rsa_key)
            sig_meg = cipher.decrypt(encrypted_message).decode()

            valid.append(True if sig_meg == val else False)

        return all(valid)

    def verify_fernet(self, message, signature):

        valid = []
        for key, val in message.items():

            decrypted_text = self.fernet_key.decrypt(signature[key])
            sig_meg = codecs.decode(decrypted_text)

            valid.append(True if sig_meg == val else False)

        return all(valid)

    def verify_post_quantum(self, message, signature):
        valid = []
        for key, val in message.items():
            image_stream = io.BytesIO(val)
            image = Image.open(image_stream)
            rgb_im = image.convert('RGB')
            # save the image
            rgb_im.save("temp\\image_sig.jpg")

            image = mpimg.imread('temp\\image_sig.jpg')
            if len(image.shape) > 2:
                image = np.dot(image[..., :3], [0.2989, 0.5870, 0.1140])
            size = (image.shape[0] // 2 * 2, image.shape[1] // 2 * 2)
            image = image[:size[0], :size[1]]

            pil_image = Image.fromarray((image * 255).astype(np.uint8))

            valid.append(verify_image(pil_image, signature[key], self.public_key_pq))

        return all(valid)

    def sign_message(self, message):

        hash_message = message['Hash']
        byte_message = message['Byte']

        Ecdsa = {}
        Hash = {}
        Aes = {}
        Rsa = {}
        Fernet = {}
        PQ = {}

        for key, val in hash_message.items():

            ecdsa_signature = self.signECDSAsecp256k1(val, self.privKey)

            message_hash1 = hashlib.sha256(val.encode("UTF-8")).hexdigest()
            hash_signature = [(pow(ord(char), self.d) % self.n) for char in message_hash1]

            aes_signature = self.aes_signature(val)

            rsa_signature = self.rsa_signature(val)

            fernet_signature = self.fernet_signature(val)

            Ecdsa[key] = ecdsa_signature
            Hash[key] = hash_signature
            Aes[key] = aes_signature
            Rsa[key] = rsa_signature
            Fernet[key] = fernet_signature

        for key, val in byte_message.items():

            pq_signature = self.post_quantum_sig(val)

            PQ[key] = pq_signature

        signature = {'ECDSA': Ecdsa, 'HFSHE': Hash, 'Zero-trust authentication': Aes, 'EBIAS': Rsa, 'BSHAHA': Fernet, 'PQFMAu': PQ}

        return signature

    def verify_signature(self, signature_, message, methode):
        try:

            hash_message = message['Hash']
            byte_message = message['Byte']

            signature = signature_[methode]

            if methode == 'ECDSA':

                valid = self.verifyECDSAsecp256k1(hash_message, signature, self.pubKey)

            elif methode == 'HFSHE':

                valid = self.verify_hash(hash_message, signature)

            elif methode == 'Zero-trust authentication':
                valid = self.verify_aes(hash_message, signature)

            elif methode == 'EBIAS':
                valid = self.verify_rsa(hash_message, signature)

            elif methode == 'BSHAHA':
                valid = self.verify_fernet(hash_message, signature)

            else:
                valid = self.verify_post_quantum(byte_message, signature)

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


def Registration(num_users):
    Data = []
    for i in range(num_users):
        user = Get_user(i)
        Data.append(user)
    return Data


def get_signature_value(name, id, owner_data):
    # check user requested data present in owner details
    names = [i['username'] for i in owner_data]
    ids = [i['user_id'] for i in owner_data]
    sig_value = [i['signature'] for i in owner_data]
    data = [i['data'] for i in owner_data]
    # check username is present or not
    if name in names:
        inx = names.index(name)
        # check username id is correct
        if ids[inx] == id:
            cprint("[✅✅] Signature value for the user", color='grey', on_color='on_green')
            cprint(" ========================================= ", color='blue')
            return sig_value[inx], data[inx]


def user_verification(name, id, owner_data):
    # check user requested data present in owner details
    names = [i['username'] for i in owner_data]
    ids = [i['user_id'] for i in owner_data]
    # check username is present or not
    if name in names:
        inx = names.index(name)
        cprint("[✅] Username verified", color='grey', on_color='on_green')
        cprint(" ========================================= ", color='blue')
        # check username id is correct
        if ids[inx] == id:
            cprint("[✅✅] User Verification Successful", color='grey', on_color='on_green')
            cprint(" ========================================= ", color='blue')
            return True

        else:
            cprint("[❌] UserId doesn't match", color='grey', on_color='on_red')
            cprint(" ========================================= ", color='blue')

            return False
    else:
        cprint("[❌] Don't have registered user", color='grey', on_color='on_red')
        cprint(" ========================================= ", color='blue')
        return False


def fake_user(userdata):
    choice = [0, 1]

    probabilities = [0.7, 0.3]

    results = random.choices(choice, weights=probabilities)[0]

    if results != 0:
        return hashlib.sha256(''.join(random.choices(string.ascii_lowercase, k=5)).encode("UTF-8")).hexdigest()

    else:
        return userdata


def fake_signature(userdata):
    choice = [0, 1]

    probabilities = [0.7, 0.3]

    results = random.choices(choice, weights=probabilities)[0]

    fake_sig = Get_signature_data()

    if results != 0:
        return fake_sig

    else:
        return userdata

