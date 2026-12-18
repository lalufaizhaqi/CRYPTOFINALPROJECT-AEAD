import os
from algorithms import buat_kunci, buat_nonce, enkripsi, dekripsi


def ubah_satu_bit(data):
    # Ubah bit terakhir untuk simulasi serangan/manipulasi data
    temp = bytearray(data)
    temp[-1] ^= 0x01
    return bytes(temp)


def jalankan_tes_keamanan():
    daftar_algo = ["AES-GCM", "ChaCha20-Poly1305", "Ascon-AEAD128", "RC4"]
    pesan = b"Pesan rahasia untuk pengujian tugas akhir kriptografi."
    header = b"HEADER_V1"
    hasil_log = []

    def catat(teks):
        print(teks)
        hasil_log.append(teks)

    catat("=== HASIL PENGUJIAN FUNGSIONAL & KEAMANAN ===\n")

    for algo in daftar_algo:
        catat(f"[{algo}]")
        key = buat_kunci(algo)
        nonce = buat_nonce(algo)
        ct = enkripsi(algo, key, nonce, pesan, header)

        # 1. Cek dekripsi normal
        try:
            pt = dekripsi(algo, key, nonce, ct, header)
            if pt == pesan:
                catat("  1. Dekripsi Normal   : PASS")
            else:
                catat("  1. Dekripsi Normal   : FAIL (Hasil tidak sama)")
        except Exception as err:
            catat(f"  1. Dekripsi Normal   : FAIL ({type(err).__name__})")

        # 2. Cek pakai kunci yang salah
        kunci_salah = ubah_satu_bit(key)
        try:
            dekripsi(algo, kunci_salah, nonce, ct, header)
            if algo == "RC4":
                catat("  2. Kunci Salah       : VULNERABLE (RC4 tetap dekripsi tanpa error)")
            else:
                catat("  2. Kunci Salah       : FAIL (Seharusnya ditolak)")
        except Exception as err:
            catat(f"  2. Kunci Salah       : PASS (Ditolak - {type(err).__name__})")

        # 3. Cek jika ciphertext dimodifikasi
        ct_rusak = ubah_satu_bit(ct)
        try:
            dekripsi(algo, key, nonce, ct_rusak, header)
            if algo == "RC4":
                catat("  3. Tampering Data    : VULNERABLE (RC4 gagal deteksi perubahan)")
            else:
                catat("  3. Tampering Data    : FAIL (Manipulasi lolos)")
        except Exception as err:
            catat(f"  3. Tampering Data    : PASS (Terdeteksi - {type(err).__name__})")

        # 4. Cek jika metadata (AAD) diubah
        if algo != "RC4":
            header_palsu = b"HEADER_V2"
            try:
                dekripsi(algo, key, nonce, ct, header_palsu)
                catat("  4. Tampering AAD     : FAIL (Perubahan header lolos)")
            except Exception as err:
                catat(f"  4. Tampering AAD     : PASS (Terdeteksi - {type(err).__name__})")
        else:
            catat("  4. Tampering AAD     : N/A (RC4 tidak mendukung AAD)")

        catat("")

    os.makedirs("results", exist_ok=True)
    with open("results/security_log.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(hasil_log))

    print("Selesai! Log tersimpan di results/security_log.txt")


if __name__ == "__main__":
    jalankan_tes_keamanan()