import sys
import os
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))
from algorithms import buat_kunci, buat_nonce, enkripsi, dekripsi


class TestCryptoAlgorithms(unittest.TestCase):
    def setUp(self):
        self.algos = ["AES-GCM", "ChaCha20-Poly1305", "Ascon-AEAD128", "RC4"]
        self.pesan = b"Unit test payload kriptografi"
        self.aad = b"METADATA_TEST"

    def test_enkripsi_dekripsi_normal(self):
        for algo in self.algos:
            key = buat_kunci(algo)
            nonce = buat_nonce(algo)
            ct = enkripsi(algo, key, nonce, self.pesan, self.aad)
            pt = dekripsi(algo, key, nonce, ct, self.aad)
            self.assertEqual(pt, self.pesan)

    def test_deteksi_tampering_aead(self):
        for algo in ["AES-GCM", "ChaCha20-Poly1305", "Ascon-AEAD128"]:
            key = buat_kunci(algo)
            nonce = buat_nonce(algo)
            ct = bytearray(enkripsi(algo, key, nonce, self.pesan, self.aad))
            ct[-1] ^= 0x01  # Ubah 1 bit
            with self.assertRaises(Exception):
                dekripsi(algo, key, nonce, bytes(ct), self.aad)


if __name__ == "__main__":
    unittest.main()