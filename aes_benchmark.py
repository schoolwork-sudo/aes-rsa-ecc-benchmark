
import time
import statistics
import os

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.padding import PKCS7


# AES benchmark settings
TRIALS = 100
DATA_SIZES = [1024, 10240, 102400, 1048576]


def encrypt_data(key, data):
    # Generate a fresh IV for each encryption
    iv = os.urandom(16)

    # Pad the data for AES-CBC
    padder = PKCS7(algorithms.AES.block_size).padder()
    padded_data = padder.update(data) + padder.finalize()

    encryptor = Cipher(
        algorithms.AES(key), modes.CBC(iv)
    ).encryptor()

    ciphertext = encryptor.update(padded_data) + encryptor.finalize()

    return iv, ciphertext


def decrypt_data(key, iv, ciphertext):
    decryptor = Cipher(
        algorithms.AES(key), modes.CBC(iv)
    ).decryptor()

    padded_data = decryptor.update(ciphertext) + decryptor.finalize()

    unpadder = PKCS7(algorithms.AES.block_size).unpadder()
    data = unpadder.update(padded_data) + unpadder.finalize()

    return data


def benchmark_aes(data_size):
    key = os.urandom(32)  # AES-256 key
    data = os.urandom(data_size)

    # Warm-up run (not included in measurements)
    iv, ciphertext = encrypt_data(key, data)
    decrypted = decrypt_data(key, iv, ciphertext)

    if decrypted != data:
        raise ValueError("AES correctness check failed.")

    encryption_times = []
    decryption_times = []

    for _ in range(TRIALS):
        # Measure encryption
        start = time.perf_counter()
        iv, ciphertext = encrypt_data(key, data)
        encryption_times.append(time.perf_counter() - start)

        # Measure decryption
        start = time.perf_counter()
        decrypted = decrypt_data(key, iv, ciphertext)
        decryption_times.append(time.perf_counter() - start)

        if decrypted != data:
            raise ValueError("AES correctness check failed.")

    # Calculate average and sample standard deviation in milliseconds
    encryption_mean = statistics.mean(encryption_times) * 1000
    encryption_stdev = statistics.stdev(encryption_times) * 1000

    decryption_mean = statistics.mean(decryption_times) * 1000
    decryption_stdev = statistics.stdev(decryption_times) * 1000

    return (
        encryption_mean,
        encryption_stdev,
        decryption_mean,
        decryption_stdev
    )


if __name__ == "__main__":
    print("AES-256-CBC Benchmark")
    print(f"Trials per data size: {TRIALS}")
    print("Timing includes IV generation and padding/unpadding.")
    print("Standard deviation uses the sample standard deviation.")
    print()

    for size in DATA_SIZES:
        encryption_mean, encryption_stdev, decryption_mean, decryption_stdev = benchmark_aes(size)

        print(f"Data size: {size:,} bytes")
        print(f"Average encryption: {encryption_mean:.4f} ms")
        print(f"Encryption standard deviation: {encryption_stdev:.4f} ms")
        print(f"Average decryption: {decryption_mean:.4f} ms")
        print(f"Decryption standard deviation: {decryption_stdev:.4f} ms")
        print("-" * 40)
