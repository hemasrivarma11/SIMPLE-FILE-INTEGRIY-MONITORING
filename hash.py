import hashlib

filename = "important.txt"

def get_hash():
    with open(filename, "rb") as file:
        return hashlib.sha256(file.read()).hexdigest()

original_hash = get_hash()

print("Monitoring file...")
input("Modify the file and press ENTER")

new_hash = get_hash()

if original_hash == new_hash:
    print("No Changes Detected")
else:
    print("File Modified!")