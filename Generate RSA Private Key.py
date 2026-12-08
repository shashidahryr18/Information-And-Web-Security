
import subprocess
import sys
from pathlib import Path

# Folder containing this Python program
BASE_DIR = Path(__file__).resolve().parent

PRIVATE_KEY = BASE_DIR / "private.pem"
PUBLIC_KEY = BASE_DIR / "public.pem"
MESSAGE_FILE = BASE_DIR / "message.txt"
ENCRYPTED_FILE = BASE_DIR / "encrypted.bin"
DECRYPTED_FILE = BASE_DIR / "decrypted.txt"


def run_command(command, description):
    """Run an OpenSSL command and display its status."""
    print(f"\n{'=' * 55}")
    print(description)
    print("=" * 55)

    try:
        result = subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True
        )

        if result.stdout:
            print(result.stdout.strip())

        if result.stderr:
            print(result.stderr.strip())

        print("Status: SUCCESS")
        return True

    except FileNotFoundError:
        print("ERROR: OpenSSL was not found.")
        print("Install OpenSSL and add it to your system PATH.")
        return False

    except subprocess.CalledProcessError as error:
        print("ERROR: Command failed.")
        if error.stderr:
            print(error.stderr.strip())
        return False


def main():
    print("RSA ENCRYPTION AND DECRYPTION LAB")
    print("Algorithm: RSA | Key size: 2048 bits")

    # Part A: Generate the RSA private key
    if not run_command(
        ["openssl", "genrsa", "-out", str(PRIVATE_KEY), "2048"],
        "STEP 1: GENERATE RSA PRIVATE KEY"
    ):
        sys.exit(1)

    # Part B: Generate the RSA public key
    if not run_command(
        [
            "openssl", "rsa",
            "-in", str(PRIVATE_KEY),
            "-pubout",
            "-out", str(PUBLIC_KEY)
        ],
        "STEP 2: GENERATE RSA PUBLIC KEY"
    ):
        sys.exit(1)

    # Part C: Create the plaintext message
    print("\n" + "=" * 55)
    print("STEP 3: CREATE MESSAGE FILE")
    print("=" * 55)

    message = "Welcome to Information Security Lab"
    MESSAGE_FILE.write_text(message + "\n", encoding="utf-8")
    print("Message:", MESSAGE_FILE.read_text(encoding="utf-8").strip())
    print("File created:", MESSAGE_FILE.name)

    # Part D: Encrypt using the public key and OAEP padding
    if not run_command(
        [
            "openssl", "pkeyutl",
            "-encrypt",
            "-pubin",
            "-inkey", str(PUBLIC_KEY),
            "-in", str(MESSAGE_FILE),
            "-out", str(ENCRYPTED_FILE),
            "-pkeyopt", "rsa_padding_mode:oaep"
        ],
        "STEP 4: ENCRYPT MESSAGE USING PUBLIC KEY"
    ):
        sys.exit(1)

    print("Encrypted file:", ENCRYPTED_FILE.name)
    print("Ciphertext size:", ENCRYPTED_FILE.stat().st_size, "bytes")

    # Part E: Decrypt using the private key
    if not run_command(
        [
            "openssl", "pkeyutl",
            "-decrypt",
            "-inkey", str(PRIVATE_KEY),
            "-in", str(ENCRYPTED_FILE),
            "-out", str(DECRYPTED_FILE),
            "-pkeyopt", "rsa_padding_mode:oaep"
        ],
        "STEP 5: DECRYPT MESSAGE USING PRIVATE KEY"
    ):
        sys.exit(1)

    # Part F: Display the decrypted message
    print("\n" + "=" * 55)
    print("STEP 6: DISPLAY DECRYPTED MESSAGE")
    print("=" * 55)

    decrypted_message = DECRYPTED_FILE.read_text(encoding="utf-8")
    print(decrypted_message, end="")

    # Verify that decryption recovered the original message
    original_message = MESSAGE_FILE.read_bytes()
    recovered_message = DECRYPTED_FILE.read_bytes()

    print("\n" + "=" * 55)
    if original_message == recovered_message:
        print("VERIFICATION: SUCCESS")
        print("Original and decrypted messages match.")
    else:
        print("VERIFICATION: FAILED")
        print("The messages do not match.")

    # List generated files
    print("\nGenerated files:")
    for file_path in [
        PRIVATE_KEY,
        PUBLIC_KEY,
        MESSAGE_FILE,
        ENCRYPTED_FILE,
        DECRYPTED_FILE
    ]:
        print(f"- {file_path.name}")


if __name__ == "__main__":
    main()
