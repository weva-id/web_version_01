import re

def validate_email(email):
    """Validasi format email"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email.strip()))

def validate_phone(phone):
    """Validasi format nomor HP Indonesia"""
    # Hapus karakter non-digit
    clean_phone = re.sub(r'\D', '', phone)
    # Cek apakah diawali 62 atau 0 dan panjangnya 10-13 digit
    if clean_phone.startswith('62'):
        return len(clean_phone) in [10, 11, 12, 13]
    elif clean_phone.startswith('0'):
        return len(clean_phone) in [9, 10, 11, 12]
    return False

def sanitize_input(input_data):
    """Bersihkan input dari karakter berbahaya"""
    if not input_data:
        return ""
    # Hapus tag HTML dan karakter khusus
    clean = re.sub(r'<[^>]*>', '', input_data)
    clean = clean.strip()
    return clean