import platform
import sys

# Kontrollera operativsystem
system = platform.system()

if system == "Windows":
    print("[+] Windows upptäckt. Scriptet fortsätter.")

elif system == "Linux":
    print("[!] Linux upptäckt. Scriptet är avsett för Windows.")
    sys.exit(1)

elif system == "Darwin":
    print("[!] macOS upptäckt. Scriptet är avsett för Windows.")
    sys.exit(1)

else:
    print(f"[!] Okänt operativsystem ({system}). Avbryter.")
    sys.exit(1)

import hashlib

# EICAR test string
eicar_string = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

# Calculate SHA-256
sha256_hash = hashlib.sha256(eicar_string.encode("ascii")).hexdigest()

print(f"[+] SHA-256: {sha256_hash}")
print(f"[+] VirusTotal: https://www.virustotal.com/gui/search/{sha256_hash}")

import time
from pathlib import Path

# Create a dedicated test directory
test_dir = Path.home() / "EDR-Test"
test_file = test_dir / "eicar.com"

try:
    test_dir.mkdir(exist_ok=True)

    print("[+] Creating EICAR test file...")
    test_file.write_text(eicar_string, encoding="ascii")

    print("[+] EICAR test file created.")
    print("[+] Waiting 10 seconds for Windows Defender...")

    time.sleep(10)

    if test_file.exists():
        try:
            content = test_file.read_text(encoding="ascii")
            print("[!] Test file still exists and is readable.")
        except OSError:
            print("[+] Test file exists but cannot be read.")

    else:
        print("[+] Test file was removed or quarantined by antivirus.")

except OSError as error:
    print(f"[!] File operation failed: {error}")