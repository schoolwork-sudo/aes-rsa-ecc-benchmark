# Experimental Evaluation of AES, RSA, and ECC

## Project Overview

This project evaluates the computational performance of three cryptographic approaches: Advanced Encryption Standard (AES), Rivest–Shamir–Adleman (RSA), and Elliptic Curve Cryptography (ECC).

The experiments use Python and the `cryptography` library to measure execution times for selected cryptographic operations.

## Algorithms and Experiments

- **AES-256-CBC:** Encryption and decryption using input sizes ranging from 1 KB to 1 MB.
- **RSA:** Key generation, digital signing, and signature verification using 2048-bit and 3072-bit keys.
- **ECC:** Key generation and Elliptic Curve Diffie–Hellman (ECDH) key agreement using P-256 and P-384 curves.

## Performance Measurements

The experiments calculate:
- Average execution time in milliseconds.
- Sample standard deviation across repeated trials.

## Project Files

- `aes_benchmark.py` – AES encryption and decryption benchmarks.
- `rsa_benchmark.py` – RSA key generation, signing, and verification benchmarks.
- `ecc_benchmark.py` – ECC key generation and ECDH benchmarks.
- `generate_graphs.py` – Generates performance graphs from benchmark results.
- `benchmark_results.csv` – Recorded benchmark measurements.
- `graphs/` – Generated performance graphs.

## Requirements

- Python 3.14.7
- `cryptography` 50.0.2
- `matplotlib`

Install the required libraries using:

```bash
pip install cryptography matplotlib
```

## Running the Experiments

Run each benchmark separately:

```bash
python aes_benchmark.py
python rsa_benchmark.py
python ecc_benchmark.py
```

Generate the performance graphs:

```bash
python generate_graphs.py
```

## Notes

The experiments were conducted on a Windows 10 Home system. Results may vary depending on hardware, operating system, and software configuration.

The measurements evaluate performance and do not independently establish the security of the algorithms.
