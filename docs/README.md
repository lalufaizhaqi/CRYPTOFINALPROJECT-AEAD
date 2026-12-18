# Comparative Performance and Security Analysis of Modern AEAD Cryptographic Algorithms

**Student Name:** Lalu Ahmad Faiz Haqiqi  
**Student ID (NIM):** F1D02410117  
**Course:** Cryptography and Information Security
**Institution:** Department of Informatics Engineering, University of Mataram  

---

## 1. Project Overview & Objectives
This project implements a controlled cryptographic benchmarking and security evaluation suite to analyze modern Authenticated Encryption with Associated Data (AEAD) primitives alongside a legacy stream cipher baseline. The primary objectives are:
1. Evaluate execution latency (ms) and throughput (MB/s) across varying payload sizes (1 KB to 250 KB).
2. Verify confidentiality, data integrity, and authenticity under simulated adversarial tampering and invalid key scenarios.
3. Demonstrate why legacy unauthenticated ciphers (such as RC4) fail modern integrity requirements compared to AEAD standards.

## 2. Cryptographic Algorithms & Parameters
* **AES-256-GCM:** 256-bit key (`os.urandom(32)`), 96-bit nonce (`os.urandom(12)`), 128-bit authentication tag. Hardware-accelerated via `cryptography` (OpenSSL backend).
* **ChaCha20-Poly1305:** 256-bit key (`os.urandom(32)`), 96-bit nonce (`os.urandom(12)`), 128-bit Poly1305 MAC tag.
* **Ascon-AEAD128:** 128-bit key (`os.urandom(16)`), 128-bit nonce (`os.urandom(16)`), NIST Lightweight Cryptography standard (pure-Python reference implementation via `ascon`).
* **ARC4 / RC4 (Historical Baseline Only):** 128-bit key (`os.urandom(16)`), no nonce or authentication tag. Included strictly for educational comparison and security contrast.

## 3. System Architecture
```mermaid
flowchart TD
    A[Test Payload & CSPRNG Key/Nonce/AAD] --> B[Cryptographic Engine: src/algorithms.py]
    B --> C1[Security Evaluator: src/security_tests.py]
    B --> C2[Performance Benchmarker: src/benchmark.py]
    C1 --> D1[results/security_log.txt]
    C2 --> D2[results/benchmark_data.csv & benchmark_chart.png]