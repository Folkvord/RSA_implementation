from dmath import *

"""
    This file contains the implementation of the RSA algorithm.
    - Written by: Kristoffer Folkvord, Sofie Emmelin Weber and Bakr Alani
"""

class rsa:

    __e = 65537 # Public exponent
    __d = 0     # Private exponent
    __n = 0     # Modulus
    
    def __init__(self, n_bits: int):
        p = gen_n_bit_prime(n_bits)             #   Two large prime numbers 
        q = gen_n_bit_prime(n_bits)             #

        self.__n = p * q                        # Craft modulus
        phi = (p - 1) * (q - 1)                 # Eulers phi(n)

        while not is_coprime(self.__e, phi):    # For as long as e is not coprime with phi(n)   (Very unlikely)
            self.__e += 1                       # Try new e

        self.__d = mod_inv(self.__e, phi)       # Modulus inverse to find private exponent
    

    # Encodes a message into an integer using ascii byte values
    def __ascii_encode_msg(self, msg: str) -> int:
        encoded_msg = []
        for char in msg:
            encoded_msg.append(ord(char))
        return int.from_bytes(bytes(encoded_msg))
    
    # Decodes a message from an integer
    def __ascii_decode_msg(self, msg: int) -> str:
        n_bytes = (msg.bit_length() + 7) // 8
        return msg.to_bytes(n_bytes, "big").decode()
    

    # Encrypts a message
    def encrypt(self, msg: str) -> int:
        m = self.__ascii_encode_msg(msg)
        if(m > self.__n):
            raise Exception("Message too long to encrypt")
        return pow(m, self.__e, self.__n)
    
    # Decrypts a message
    def decrypt(self, c: int) -> str:
        m = pow(c, self.__d, self.__n)
        return self.__ascii_decode_msg(m)