# Empirical Evaluation of Runtime Efficiency and Tamper Resistance in Modern AEAD Ciphers

A reproducible Python benchmarking and security evaluation suite comparing three modern Authenticated Encryption with Associated Data (AEAD) schemes—**AES-256-GCM**, **ChaCha20-Poly1305**, and **Ascon-AEAD128**—against the unauthenticated legacy stream cipher **RC4** (`ARC4`)[cite: 7, 8]. The harness evaluates both adversarial tamper resistance (wrong key, single-bit ciphertext manipulation, and Associated Data alteration) and multi-size runtime performance (latency and throughput across 1 KB to 250 KB payloads)[cite: 7, 8].

- **Repository:** https://github.com/lalufaizhaqi/CRYPTOFINALPROJECT-AEAD
- **Release tag:** `v1.0.0`
- **Conference paper:** submitted separately via SPADA (`FinalProject_F1D02410117.pdf`)[cite: 1, 4, 8]

## Academic Metadata

- **Course:** Cryptography and Information Security (MKL1304132)[cite: 1]
- **Assignment:** Individual Final Project (RTM5, Topic 7: Cryptographic Algorithm Performance Analysis)[cite: 1, 2]
- **Student:** Lalu Ahmad Faiz Haqiqi (Student ID / NIM: F1D02410117)[cite: 7]
- **Institution:** Department of Informatics Engineering, Faculty of Engineering, University of Mataram[cite: 7]
- **Lecturers:** Heri Wijayanto, S.T., M.T., Ph.D. & Ahmad Zafrullah Mardiansyah, S.T., M.Eng.[cite: 1]

## Objectives

1. Design and implement a unified, repeatable Python testbed wrapping vetted AEAD implementations (`cryptography` / OpenSSL and the `ascon` reference package) alongside RC4 strictly as an educational legacy baseline[cite: 7, 8].
2. Validate confidentiality, ciphertext integrity, and header (AAD) authenticity under active tampering scenarios (`wrong key`, single-bit ciphertext flip, and AAD modification)[cite: 7, 8].
3. Profile encryption and decryption latency (ms) and throughput (MB/s) across controlled payload sizes (`1 KB`, `10 KB`, `50 KB`, `250 KB`) with warm-up cycles and repeated monotonic timings.
4. Analyze practical trade-offs between hardware-accelerated block ciphers, software-oriented ARX stream constructions, and pure-Python lightweight cryptography[cite: 7, 9].

## Features

- Unified cryptographic wrapper (`src/algorithms.py`) supporting **AES-256-GCM**, **ChaCha20-Poly1305**, **Ascon-AEAD128**, and **RC4**.
- CSPRNG-based key and nonce generation using `os.urandom`.
- Automated security and negative testing (`src/security_tests.py`) logging pass/fail/vulnerable outcomes to `results/security_log.txt`.
- Controlled performance benchmark (`src/benchmark.py`) with 5 warm-up iterations and 25 timed runs via `time.perf_counter()`[cite: 8].
- Automated export of raw metrics (`results/benchmark_data.csv`) and dual-panel high-resolution plots (`results/benchmark_chart.png`).
- Unit test suite (`tests/test_suite.py`) using Python's built-in `unittest` module.

## Cryptographic Algorithms and Parameters

| Algorithm | Library / Backend | Key Size | Nonce Size | Tag Size | Security Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **AES-256-GCM** | `cryptography` (OpenSSL) | 256-bit (32 B) | 96-bit (12 B) | 128-bit | Modern hardware-accelerated AEAD |
| **ChaCha20-Poly1305** | `cryptography` (OpenSSL) | 256-bit (32 B) | 96-bit (12 B) | 128-bit | Modern software-oriented AEAD |
| **Ascon-AEAD128** | `ascon` (`Ascon-128`, pure Python) | 128-bit (16 B) | 128-bit (16 B) | 128-bit | NIST lightweight AEAD reference |
| **RC4 (ARC4)** | `cryptography` (`decrepit`) | 128-bit (16 B) | None | None | Unauthenticated legacy baseline (educational only) |

> **Security Note:** RC4 is cryptographically broken and provides no integrity or authenticity guarantees. It is included strictly for historical comparison against modern AEAD schemes[cite: 2, 3, 8].

## Architecture and Data Flow

The evaluation pipeline consists of four modular stages:

1. **Input Generator:** Generates random plaintext payloads (`1 KB`, `10 KB`, `50 KB`, `250 KB`) and fresh CSPRNG keys/nonces via `os.urandom`[cite: 8].
2. **Cryptographic Engine (`src/algorithms.py`):** Exposes uniform `buat_kunci`, `buat_nonce`, `enkripsi`, and `dekripsi` interfaces for all four primitives.
3. **Testing & Evaluation:**
   - `src/security_tests.py` runs four adversarial scenarios (valid round-trip, 1-bit flipped key, 1-bit flipped ciphertext, and altered AAD `HEADER_V1` → `HEADER_V2`)[cite: 8].
   - `src/benchmark.py` runs 5 warm-up cycles followed by 25 timed encrypt/decrypt iterations per payload size using `time.perf_counter()`[cite: 8].
4. **Output Results:** Writes `results/security_log.txt`, `results/benchmark_data.csv`, and `results/benchmark_chart.png`[cite: 8].

See `docs/arsitektur.png` for the system architecture diagram.

## Prerequisites

- **Python 3.10+** (verified on Python **3.14.4** on 64-bit Windows 11)[cite: 8].
- Core dependencies (listed in `docs/requirements.txt`):
  - `cryptography==50.0.1`
  - `ascon==0.0.9`
  - `pandas==3.0.2`
  - `matplotlib==3.10.9`

## Installation

```bash
git clone [https://github.com/lalufaizhaqi/CRYPTOFINALPROJECT-AEAD.git](https://github.com/lalufaizhaqi/CRYPTOFINALPROJECT-AEAD.git)
cd CRYPTOFINALPROJECT-AEAD
pip install -r docs/requirements.txt