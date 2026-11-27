
import csv
import os
import matplotlib.pyplot as plt


# File and folder locations
CSV_FILE = "benchmark_results.csv"
GRAPH_FOLDER = "graphs"

os.makedirs(GRAPH_FOLDER, exist_ok=True)

# Read the benchmark results
with open(CSV_FILE, "r", newline="") as file:
    results = list(csv.DictReader(file))


def get_result(algorithm, operation, configuration=None, data_size=None):
    """Find a benchmark result in the CSV file."""

    for row in results:
        if row["Algorithm"] != algorithm:
            continue

        if row["Operation"] != operation:
            continue

        if configuration is not None and row["Configuration"] != configuration:
            continue

        if data_size is not None and row["Data Size (Bytes)"] != data_size:
            continue

        average = float(row["Average Time (ms)"])
        stdev = float(row["Standard Deviation (ms)"])

        return average, stdev

    raise ValueError(
        f"Could not find result: {algorithm}, {operation}, "
        f"{configuration}, {data_size}"
    )


def save_graph(filename):
    plt.tight_layout()
    plt.savefig(os.path.join(GRAPH_FOLDER, filename), dpi=300)
    plt.close()
    print(f"Saved: {os.path.join(GRAPH_FOLDER, filename)}")


# -------------------------
# Graph 1: AES performance
# -------------------------

aes_sizes = ["1 KB", "10 KB", "100 KB", "1 MB"]
data_sizes = ["1024", "10240", "102400", "1048576"]

encryption_times = []
encryption_stdev = []
decryption_times = []
decryption_stdev = []

for size in data_sizes:
    enc_mean, enc_sd = get_result(
        "AES", "Encryption", "AES-256-CBC", size
    )

    dec_mean, dec_sd = get_result(
        "AES", "Decryption", "AES-256-CBC", size
    )

    encryption_times.append(enc_mean)
    encryption_stdev.append(enc_sd)

    decryption_times.append(dec_mean)
    decryption_stdev.append(dec_sd)

x = range(len(aes_sizes))
width = 0.35

plt.figure(figsize=(8, 5))

plt.bar(
    [i - width / 2 for i in x],
    encryption_times,
    width,
    yerr=encryption_stdev,
    capsize=4,
    label="Encryption"
)

plt.bar(
    [i + width / 2 for i in x],
    decryption_times,
    width,
    yerr=decryption_stdev,
    capsize=4,
    label="Decryption"
)

plt.xticks(list(x), aes_sizes)
plt.xlabel("Data Size")
plt.ylabel("Average Time (ms)")
plt.title("AES-256-CBC Encryption and Decryption Performance")
plt.legend()
save_graph("aes_performance(2).png")


# -------------------------
# Graph 2: RSA key generation
# -------------------------

rsa_sizes = ["2048-bit", "3072-bit"]
keygen_times = []
keygen_stdev = []

for size in rsa_sizes:
    mean, sd = get_result(
        "RSA", "Key Generation", configuration=size
    )

    keygen_times.append(mean)
    keygen_stdev.append(sd)

plt.figure(figsize=(7, 5))

plt.bar(
    rsa_sizes,
    keygen_times,
    yerr=keygen_stdev,
    capsize=4
)

plt.xlabel("RSA Key Size")
plt.ylabel("Average Time (ms)")
plt.title("RSA Key Generation Performance")
save_graph("rsa_key_generation(2).png")


# -------------------------
# Graph 3: RSA signing and verification
# -------------------------

signing_times = []
signing_stdev = []
verification_times = []
verification_stdev = []

for size in rsa_sizes:
    sign_mean, sign_sd = get_result(
        "RSA", "Signing", configuration=f"{size} RSA-PSS SHA-256"
    )

    verify_mean, verify_sd = get_result(
        "RSA", "Verification", configuration=f"{size} RSA-PSS SHA-256"
    )

    signing_times.append(sign_mean)
    signing_stdev.append(sign_sd)

    verification_times.append(verify_mean)
    verification_stdev.append(verify_sd)

x = range(len(rsa_sizes))

plt.figure(figsize=(8, 5))

plt.bar(
    [i - width / 2 for i in x],
    signing_times,
    width,
    yerr=signing_stdev,
    capsize=4,
    label="Signing"
)

plt.bar(
    [i + width / 2 for i in x],
    verification_times,
    width,
    yerr=verification_stdev,
    capsize=4,
    label="Verification"
)

plt.xticks(list(x), rsa_sizes)
plt.xlabel("RSA Key Size")
plt.ylabel("Average Time (ms)")
plt.title("RSA Digital Signature Performance")
plt.legend()
save_graph("rsa_signing_verification(2).png")


# -------------------------
# Graph 4: ECC performance
# -------------------------

curves = ["P-256", "P-384"]
ecc_keygen = []
ecc_keygen_stdev = []
ecc_agreement = []
ecc_agreement_stdev = []

for curve in curves:
    keygen_mean, keygen_sd = get_result(
        "ECC", "Key Generation", configuration=curve
    )

    agreement_mean, agreement_sd = get_result(
        "ECC", "Key Agreement", configuration=f"{curve} ECDH"
    )

    ecc_keygen.append(keygen_mean)
    ecc_keygen_stdev.append(keygen_sd)

    ecc_agreement.append(agreement_mean)
    ecc_agreement_stdev.append(agreement_sd)

x = range(len(curves))

plt.figure(figsize=(8, 5))

plt.bar(
    [i - width / 2 for i in x],
    ecc_keygen,
    width,
    yerr=ecc_keygen_stdev,
    capsize=4,
    label="Key Generation"
)

plt.bar(
    [i + width / 2 for i in x],
    ecc_agreement,
    width,
    yerr=ecc_agreement_stdev,
    capsize=4,
    label="Key Agreement"
)

plt.xticks(list(x), curves)
plt.xlabel("ECC Curve")
plt.ylabel("Average Time (ms)")
plt.title("ECC Key Generation and ECDH Key Agreement")
plt.legend()
save_graph("ecc_performance(2).png")

print("\nAll graphs generated successfully.")
