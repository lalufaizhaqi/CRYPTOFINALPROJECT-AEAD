import os
import time
import platform
import statistics
import pandas as pd
import matplotlib.pyplot as plt
from algorithms import buat_kunci, buat_nonce, enkripsi, dekripsi


def cek_spesifikasi():
    info = [
        f"OS        : {platform.system()} {platform.release()}",
        f"Processor : {platform.processor()}",
        f"Python    : {platform.python_version()}"
    ]
    return "\n".join(info)


def jalankan_benchmark():
    daftar_algo = ["AES-GCM", "ChaCha20-Poly1305", "Ascon-AEAD128", "RC4"]
    # Variasi ukuran data: 1 KB, 10 KB, 100 KB, 1 MB
    ukuran_data = {
        "1 KB": 1024,
        "10 KB": 10 * 1024,
        "50 KB": 50 * 1024,
        "250 KB": 250 * 1024
    }
    jumlah_ulang = 25
    header = b"BENCHMARK_HEADER"
    hasil_semua = []

    print("=== MULAI PENGUJIAN PERFORMA KRIPTOGRAFI ===")
    print(cek_spesifikasi())
    print(f"Iterasi per skenario: {jumlah_ulang} kali\n")

    for label_ukuran, byte_size in ukuran_data.items():
        data_uji = os.urandom(byte_size)
        print(f"Mengukur ukuran data: {label_ukuran}...")

        for algo in daftar_algo:
            key = buat_kunci(algo)
            nonce = buat_nonce(algo)

            # Warm-up 5 kali supaya cache CPU siap
            for _ in range(5):
                ct_tmp = enkripsi(algo, key, nonce, data_uji, header)
                dekripsi(algo, key, nonce, ct_tmp, header)

            waktu_enc = []
            waktu_dec = []

            for _ in range(jumlah_ulang):
                t0 = time.perf_counter()
                ct = enkripsi(algo, key, nonce, data_uji, header)
                t1 = time.perf_counter()

                t2 = time.perf_counter()
                dekripsi(algo, key, nonce, ct, header)
                t3 = time.perf_counter()

                waktu_enc.append((t1 - t0) * 1000)  # milidetik (ms)
                waktu_dec.append((t3 - t2) * 1000)  # milidetik (ms)

            rata_enc = statistics.mean(waktu_enc)
            std_enc = statistics.stdev(waktu_enc)
            rata_dec = statistics.mean(waktu_dec)
            std_dec = statistics.stdev(waktu_dec)

            # Hitung throughput (MB per detik)
            ukuran_mb = byte_size / (1024 * 1024)
            tp_enc = ukuran_mb / (rata_enc / 1000)
            tp_dec = ukuran_mb / (rata_dec / 1000)

            hasil_semua.append({
                "Algoritma": algo,
                "Ukuran_Data": label_ukuran,
                "Byte": byte_size,
                "Enc_Avg_ms": round(rata_enc, 4),
                "Enc_Std_ms": round(std_enc, 4),
                "Dec_Avg_ms": round(rata_dec, 4),
                "Dec_Std_ms": round(std_dec, 4),
                "Enc_Throughput_MBs": round(tp_enc, 2),
                "Dec_Throughput_MBs": round(tp_dec, 2)
            })

    os.makedirs("results", exist_ok=True)
    df = pd.DataFrame(hasil_semua)
    df.to_csv("results/benchmark_data.csv", index=False)
    print("\nData mentah tersimpan di: results/benchmark_data.csv")

    # Buat grafik perbandingan untuk dimasukkan ke paper
    buat_grafik(df)


def buat_grafik(df):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.8), dpi=600)

    for algo in df["Algoritma"].unique():
        subset = df[df["Algoritma"] == algo]
        ax1.plot(subset["Ukuran_Data"], subset["Enc_Avg_ms"], marker="o", markersize=4, linewidth=1.3, label=algo)
        ax2.plot(subset["Ukuran_Data"], subset["Enc_Throughput_MBs"], marker="s", markersize=4, linewidth=1.3, label=algo)

    ax1.set_title("(a) Mean Encryption Latency (ms)", fontsize=8.5, fontweight="bold")
    ax1.set_xlabel("Payload Size", fontsize=7.5)
    ax1.set_ylabel("Execution Time (ms, log)", fontsize=7.5)
    ax1.set_yscale("log")
    ax1.tick_params(labelsize=7)
    ax1.grid(True, linestyle="--", alpha=0.6)
    ax1.legend(fontsize=6.5)

    ax2.set_title("(b) Encryption Throughput (MB/s)", fontsize=8.5, fontweight="bold")
    ax2.set_xlabel("Payload Size", fontsize=7.5)
    ax2.set_ylabel("Throughput (MB/s)", fontsize=7.5)
    ax2.tick_params(labelsize=7)
    ax2.grid(True, linestyle="--", alpha=0.6)
    ax2.legend(fontsize=6.5)

    plt.tight_layout(pad=0.3)
    plt.savefig("results/benchmark_chart.png", dpi=600)
    print("Grafik resolusi tinggi tersimpan di: results/benchmark_chart.png")


if __name__ == "__main__":
    jalankan_benchmark()