import hashlib

filename = "important.txt"

with open(filename, "rb") as file:
    content = file.read()

hash_value = hashlib.sha256(content).hexdigest()

print("SHA256 Hash:")
print(hash_value)