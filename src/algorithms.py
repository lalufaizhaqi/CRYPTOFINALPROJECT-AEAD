import os
import ascon
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers import Cipher
from cryptography.hazmat.decrepit.ciphers import algorithms


def buat_kunci(algo):
    if algo in ("AES-GCM", "ChaCha20-Poly1305"):
        return os.urandom(32)  # 256-bit
    elif algo in ("Ascon-AEAD128", "RC4"):
        return os.urandom(16)  # 128-bit
    raise ValueError("Algoritma tidak didukung")


def buat_nonce(algo):
    if algo in ("AES-GCM", "ChaCha20-Poly1305"):
        return os.urandom(12)  # 96-bit
    elif algo == "Ascon-AEAD128":
        return os.urandom(16)  # 128-bit
    elif algo == "RC4":
        return b""
    raise ValueError("Algoritma tidak didukung")


def enkripsi(algo, key, nonce, plaintext, aad=b""):
    if algo == "AES-GCM":
        return AESGCM(key).encrypt(nonce, plaintext, aad)
    elif algo == "ChaCha20-Poly1305":
        return ChaCha20Poly1305(key).encrypt(nonce, plaintext, aad)
    elif algo == "Ascon-AEAD128":
        return ascon.encrypt(key, nonce, aad, plaintext, variant="Ascon-128")
    elif algo == "RC4":
        cipher = Cipher(algorithms.ARC4(key), mode=None).encryptor()
        return cipher.update(plaintext) + cipher.finalize()
    raise ValueError("Algoritma tidak didukung")


def dekripsi(algo, key, nonce, ciphertext, aad=b""):
    if algo == "AES-GCM":
        return AESGCM(key).decrypt(nonce, ciphertext, aad)
    elif algo == "ChaCha20-Poly1305":
        return ChaCha20Poly1305(key).decrypt(nonce, ciphertext, aad)
    elif algo == "Ascon-AEAD128":
        hasil = ascon.decrypt(key, nonce, aad, ciphertext, variant="Ascon-128")
        if hasil is None:
            raise ValueError("Tag autentikasi Ascon tidak cocok")
        return hasil
    elif algo == "RC4":
        cipher = Cipher(algorithms.ARC4(key), mode=None).decryptor()
        return cipher.update(ciphertext) + cipher.finalize()
    raise ValueError("Algoritma tidak didukung")