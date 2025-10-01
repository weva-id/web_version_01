import hashlib

def hash_data(data):
    """Hash data menggunakan SHA256"""
    if not data:
        return None
    return hashlib.sha256(data.strip().lower().encode()).hexdigest()

def check_hash_match(input_data, hashed_target):
    """Cek apakah hash input cocok dengan hash target"""
    return hash_data(input_data) == hashed_target