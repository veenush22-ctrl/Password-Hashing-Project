import hashlib

# User password (demo)
password = "admin123"

# Convert password to SHA-256 hash
hashed_password = hashlib.sha256(password.encode()).hexdigest()

print("Original Password:", password)
print("SHA-256 Hashed Password:", hashed_password)
