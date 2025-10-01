from functools import wraps
from flask import request, jsonify # type: ignore
from .rate_limiter import check_rate_limit # type: ignore

def apply_security_headers(response):
    """Tambahkan security headers ke response"""
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    return response

def rate_limit_decorator(f):
    """Decorator untuk rate limiting"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not check_rate_limit(request.remote_addr):
            return jsonify({
                'error': 'Terlalu banyak request. Coba lagi dalam 1 menit.'
            }), 429
        return f(*args, **kwargs)
    return decorated_function