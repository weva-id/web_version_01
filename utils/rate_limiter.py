from datetime import datetime, timedelta
from flask import request # type: ignore

# Simpan request history (di production pakai Redis)
request_history = {}

def check_rate_limit(ip_address, max_requests=10, window_minutes=1):
    """Cek apakah IP melebihi rate limit"""
    now = datetime.now()
    window_start = now - timedelta(minutes=window_minutes)
    
    # Hapus request yang sudah expired
    if ip_address in request_history:
        request_history[ip_address] = [
            req_time for req_time in request_history[ip_address] 
            if req_time > window_start
        ]
    
    # Cek jumlah request
    if ip_address in request_history and len(request_history[ip_address]) >= max_requests:
        return False
    
    # Tambahkan request baru
    if ip_address not in request_history:
        request_history[ip_address] = []
    request_history[ip_address].append(now)
    
    return True