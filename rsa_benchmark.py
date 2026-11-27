

import time
import statistics

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes


# RSA benchmark settings
TRIALS = 30
KEY_SIZES = [2048, 3072]

MESSAGE = b"This is a test message for the RSA benchmark."


def sign_message(private_key, message):
    return private_key.sign(
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )


def verify_signature(public_key, message, signature):
    public_key.verify(
        signature,
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )


def benchmark_rsa(key_size):
    key_generation_times = []
    signing_times = []
    verification_times = []

    # Warm-up run (not included in measurements)
    test_private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=key_size
    )
    test_public_key = test_private_key.public_key()
    test_signature = sign_message(test_private_key, MESSAGE)
    verify_signature(test_public_key, MESSAGE, test_signature)

    for _ in range(TRIALS):
        # Measure RSA key generation
        start = time.perf_counter()

        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=key_size
        )

        key_generation_times.append(time.perf_counter() - start)

        public_key = private_key.public_key()

        # Measure digital-signature creation
        start = time.perf_counter()
        signature = sign_message(private_key, MESSAGE)
        signing_times.append(time.perf_counter() - start)

        # Measure signature verification
        start = time.perf_counter()
        verify_signature(public_key, MESSAGE, signature)
        verification_times.append(time.perf_counter() - start)

    # Calculate averages and sample standard deviations in milliseconds
    keygen_mean = statistics.mean(key_generation_times) * 1000
    keygen_stdev = statistics.stdev(key_generation_times) * 1000

    signing_mean = statistics.mean(signing_times) * 1000
    signing_stdev = statistics.stdev(signing_times) * 1000

    verification_mean = statistics.mean(verification_times) * 1000
    verification_stdev = statistics.stdev(verification_times) * 1000

    return (
        keygen_mean,
        keygen_stdev,
        signing_mean,
        signing_stdev,
        verification_mean,
        verification_stdev
    )


if __name__ == "__main__":
    print("RSA Digital Signature Benchmark")
    print(f"Trials per key size: {TRIALS}")
    print("Signature scheme: RSA-PSS with SHA-256")
    print("Timing excludes warm-up and public-key extraction.")
    print("Standard deviation uses the sample standard deviation.")
    print()

    for size in KEY_SIZES:
        results = benchmark_rsa(size)

        keygen_mean, keygen_stdev = results[0], results[1]
        signing_mean, signing_stdev = results[2], results[3]
        verification_mean, verification_stdev = results[4], results[5]

        print(f"RSA key size: {size} bits")
        print(f"Average key generation: {keygen_mean:.4f} ms")
        print(f"Key generation standard deviation: {keygen_stdev:.4f} ms")
        print(f"Average signing: {signing_mean:.4f} ms")
        print(f"Signing standard deviation: {signing_stdev:.4f} ms")
        print(f"Average verification: {verification_mean:.4f} ms")
        print(f"Verification standard deviation: {verification_stdev:.4f} ms")
        print("-" * 40)
