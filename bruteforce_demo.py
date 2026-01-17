import hashlib

# Target password (for demo)
target_password = "admin123"
target_hash = hashlib.sha256(target_password.encode()).hexdigest()

# Small demo wordlist
wordlist = ["123456", "password", "admin", "admin123", "welcome"]

for word in wordlist:
    if hashlib.sha256(word.encode()).hexdigest() == target_hash:
        print("Password Cracked:", word)
        break
else:
    print("Password not found")

