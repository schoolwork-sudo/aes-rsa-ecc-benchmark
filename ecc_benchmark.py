


import time
import statistics

from cryptography.hazmat.primitives.asymmetric import ec


# ECC benchmark settings
TRIALS = 30

CURVES = [
    ("P-256", ec.SECP256R1()),
    ("P-384", ec.SECP384R1())
]


def benchmark_ecc(curve):
    key_generation_times = []
    key_agreement_times = []

    # Warm-up run (not included in measurements)
    test_private_key = ec.generate_private_key(curve)
    test_other_private_key = ec.generate_private_key(curve)

    test_shared_secret = test_private_key.exchange(
        ec.ECDH(),
        test_other_private_key.public_key()
    )

    test_other_secret = test_other_private_key.exchange(
        ec.ECDH(),
        test_private_key.public_key()
    )

    if test_shared_secret != test_other_secret:
        raise ValueError("ECC shared-secret check failed.")

    for _ in range(TRIALS):
        # Measure ECC key generation
        start = time.perf_counter()
        private_key = ec.generate_private_key(curve)
        key_generation_times.append(time.perf_counter() - start)

        # Generate the other participant's key outside the timed region
        other_private_key = ec.generate_private_key(curve)

        # Measure ECDH shared-secret agreement
        start = time.perf_counter()

        shared_secret = private_key.exchange(
            ec.ECDH(),
            other_private_key.public_key()
        )

        key_agreement_times.append(time.perf_counter() - start)

        # Verify both participants derive the same shared secret
        other_secret = other_private_key.exchange(
            ec.ECDH(),
            private_key.public_key()
        )

        if shared_secret != other_secret:
            raise ValueError("ECC shared-secret check failed.")

    # Calculate averages and sample standard deviations in milliseconds
    keygen_mean = statistics.mean(key_generation_times) * 1000
    keygen_stdev = statistics.stdev(key_generation_times) * 1000

    agreement_mean = statistics.mean(key_agreement_times) * 1000
    agreement_stdev = statistics.stdev(key_agreement_times) * 1000

    return (
        keygen_mean,
        keygen_stdev,
        agreement_mean,
        agreement_stdev
    )


if __name__ == "__main__":
    print("ECC Key Generation and Key Agreement Benchmark")
    print(f"Trials per curve: {TRIALS}")
    print("Key agreement: ECDH")
    print("Timing excludes warm-up and the second participant's key generation.")
    print("Standard deviation uses the sample standard deviation.")
    print()

    for name, curve in CURVES:
        results = benchmark_ecc(curve)

        keygen_mean = results[0]
        keygen_stdev = results[1]
        agreement_mean = results[2]
        agreement_stdev = results[3]

        print(f"Curve: {name}")
        print(f"Average key generation: {keygen_mean:.4f} ms")
        print(f"Key generation standard deviation: {keygen_stdev:.4f} ms")
        print(f"Average key agreement: {agreement_mean:.4f} ms")
        print(f"Key agreement standard deviation: {agreement_stdev:.4f} ms")
        print("-" * 40)
