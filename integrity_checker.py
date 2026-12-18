import hashlib


def get_file_hash(filename):
    sha256 = hashlib.sha256()
    with open(filename, "rb") as file:
        data = file.read()
        sha256.update(data)
    return sha256.hexdigest()

target_file = "password_checker.py"
original_hash = get_file_hash(target_file)
print("Original Fingerprint:", original_hash)

input("Press Enter after modifying (or not modifying) the file to check integrity...")

new_hash = get_file_hash(target_file)
if original_hash == new_hash:
    print("SAFE: File has not been changed.")
else:
    print("ALERT: File was modified!")
