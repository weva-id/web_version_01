from flask import Flask, render_template, request, redirect, url_for, flash # type: ignore
import os
from datetime import datetime

# Import utilities
from utils.hasher import hash_data # type: ignore
from utils.validator import validate_email, validate_phone, sanitize_input # type: ignore
from utils.security import apply_security_headers, rate_limit_decorator # type: ignore
from data.load_data import load_breach_data, search_in_breaches # type: ignore

app = Flask(__name__)
app.config.from_object('config.DevelopmentConfig')

# Load breach data once at startup
print("Loading breach data...")
BREACH_DATA = load_breach_data()
print(f"Loaded {sum(len(records) for records in BREACH_DATA.values())} total records")

@app.route('/')
def home():
    """Home page dengan form cek data"""
    return render_template('index.html')

@app.route('/about')
def about():
    """Halaman tentang"""
    return render_template('about.html')

@app.route('/check', methods=['POST'])
@rate_limit_decorator
def check_breach():
    """Process breach check request"""
    try:
        # Get and sanitize input
        input_data = sanitize_input(request.form.get('input_data', '').strip())
        
        if not input_data:
            flash('Masukkan email atau nomor HP terlebih dahulu', 'error')
            return redirect(url_for('home'))
        
        # Validate input
        is_email = validate_email(input_data)
        is_phone = validate_phone(input_data)
        
        if not (is_email or is_phone):
            flash('Format email atau nomor HP tidak valid', 'error')
            return redirect(url_for('home'))
        
        # Hash the input
        hashed_input = hash_data(input_data)
        
        # Search in breach data
        results = search_in_breaches(BREACH_DATA, hashed_input)
        
        # Render results
        return render_template('result.html', 
                             input_data=input_data,
                             results=results,
                             is_email=is_email,
                             is_phone=is_phone)
    
    except Exception as e:
        print(f"Error processing request: {e}")
        flash('Terjadi kesalahan sistem. Silakan coba lagi.', 'error')
        return redirect(url_for('home'))

@app.after_request
def apply_security(response):
    """Apply security headers to all responses"""
    return apply_security_headers(response)

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(429)
def too_many_requests(error):
    flash('Terlalu banyak request. Silakan tunggu 1 menit sebelum mencoba lagi.', 'error')
    return redirect(url_for('home'))

@app.errorhandler(500)
def internal_error(error):
    flash('Terjadi kesalahan internal. Silakan coba lagi.', 'error')
    return redirect(url_for('home'))

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)