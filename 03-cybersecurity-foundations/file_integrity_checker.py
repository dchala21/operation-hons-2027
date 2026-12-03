import hashlib

def calculate_file_hash(filename):

    with open(filename, "rb") as file:
        content = file.read()
        hashed_content = hashlib.sha256(content)
    return hashed_content.hexdigest()

current_hash =calculate_file_hash("03-cybersecurity-foundations/integrity_test.txt")

original_hash = "963d27ad808a92950d177a0b6e92cbe64fdbdd5603162b72a85daef1674c26a2"

if original_hash == current_hash:
    print("[OK] File integrity verified")
else:
    print("[ALERT] File has been modified")

    