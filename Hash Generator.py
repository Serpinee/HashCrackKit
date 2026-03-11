import hashlib

text = input("Text eingeben: ")

hash_object = hashlib.sha256(text.encode())

print("SHA256 Hash:", hash_object.hexdigest())