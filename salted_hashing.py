import hashlib
import os

password = "admin123"

# Generate random salt
salt = os.urandom(16)

# Combine password and salt
salted_password = salt + password.encode()

# Create hash
hash_value = hashlib.sha256(salted_password).hexdigest()

print("Password:", password)
print("Salt:", salt)
print("Salted Hash:", hash_value)
