import numpy as np
import pywt
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from skimage.metrics import mean_squared_error
import hashlib
from Falcon import falcon
import time
from PIL import Image
import io
import requests



# Standard 2D-DWT function
def dwt_2d(image):
    coeffs = pywt.wavedec2(image, 'haar', level=1)
    coeff_arr, coeff_slices = pywt.coeffs_to_array(coeffs)
    return coeff_arr, coeff_slices


# Inverse Standard 2D-DWT function
def idwt_2d(coeff_arr, coeff_slices):
    coeffs = pywt.array_to_coeffs(coeff_arr, coeff_slices, output_format='wavedec2')
    return pywt.waverec2(coeffs, 'haar')


# Enhanced 2D-DWT function
def enhanced_dwt_2d(image, wavelet='db4', level=2):
    coeffs = pywt.wavedec2(image, wavelet, level=level)
    coeff_arr, coeff_slices = pywt.coeffs_to_array(coeffs)
    return coeff_arr, coeff_slices


# Inverse Enhanced 2D-DWT function
def enhanced_idwt_2d(coeff_arr, coeff_slices, wavelet='db4'):
    coeffs = pywt.array_to_coeffs(coeff_arr, coeff_slices, output_format='wavedec2')
    return pywt.waverec2(coeffs, wavelet)


# AES encryption function
def aes_encrypt(data, key):
    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(data)
    return cipher.nonce, ciphertext, tag


# AES decryption function
def aes_decrypt(nonce, ciphertext, tag, key):
    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    try:
        data = cipher.decrypt_and_verify(ciphertext, tag)
        return data
    except ValueError:
        print("MAC check failed. The ciphertext or key might be corrupted.")
        return None

# LWE encryption function (simplified)
def lwe_encrypt(plaintext, n, q, sigma):
    a = np.random.randint(0, q, size=(n,))
    s = np.random.randint(0, q, size=(n,))
    e = np.rint(np.random.normal(0, sigma, size=(n,))).astype(int)
    b = (np.dot(a, s) + plaintext) % q
    return a, s, b


# LWE decryption function (simplified)
def lwe_decrypt(a, s, b, q):
    decrypted_ciphertext = (b - np.dot(a, s)) % q
    return decrypted_ciphertext.astype(np.uint8)


def load_image(url):
    """
    Downloads an image from the given URL and returns it as a PIL Image object.
    """
    response = requests.get(url)
    return Image.open(io.BytesIO(response.content))


def image_to_bytes(image):
    """
    Converts a PIL Image object to a byte string.
    """
    with io.BytesIO() as output:
        image.save(output, format="PNG")
        return output.getvalue()


def bytes_to_image(byte_string):
    """
    Converts a byte string to a PIL Image object.
    """
    return Image.open(io.BytesIO(byte_string))


def sign_image(image, secret_key, max_retries=100):
    """
    Signs an image using the Falcon signature algorithm.
    Retries the signing process if the signature norm is too large.
    """
    image_bytes = image_to_bytes(image)
    retry_count = 0
    error_message = None
    while True:
        try:
            signature = secret_key.sign(image_bytes)
            print(f"Signature generated successfully after {retry_count} retries.")
            return signature, error_message
        except ValueError as e:
            if "Squared norm of signature is too large" in str(e):
                retry_count += 1
                print(f"Signature norm too large. Retrying ({retry_count}/{max_retries})...")
                error_message = str(e)
                if retry_count >= max_retries:
                    return None, error_message
            else:
                raise e


def verify_image(image, signature, public_key):
    """
    Verifies the signature of an image using the Falcon signature algorithm.
    """
    image_bytes = image_to_bytes(image)
    return public_key.verify(image_bytes, signature)