// Frontend JavaScript untuk BreachChecker
document.addEventListener('DOMContentLoaded', function() {
    const breachCheckForm = document.getElementById('breachCheckForm');
    const loadingElement = document.getElementById('loading');
    const checkButton = document.getElementById('checkButton');
    
    if (breachCheckForm) {
        breachCheckForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const inputData = document.getElementById('input_data').value.trim();
            
            // Validasi input
            if (!inputData) {
                alert('Masukkan email atau nomor HP terlebih dahulu');
                return;
            }
            
            // Tampilkan loading
            loadingElement.classList.remove('hidden');
            checkButton.disabled = true;
            checkButton.textContent = 'Memproses...';
            
            // Submit form setelah validasi
            setTimeout(() => {
                breachCheckForm.submit();
            }, 500);
        });
    }
    
    // Auto-hide loading setelah 10 detik (fallback)
    setTimeout(() => {
        loadingElement.classList.add('hidden');
        if (checkButton) {
            checkButton.disabled = false;
            checkButton.textContent = 'Cek Sekarang';
        }
    }, 10000);
    
    // Input validation real-time
    const inputField = document.getElementById('input_data');
    if (inputField) {
        inputField.addEventListener('input', function(e) {
            const value = e.target.value;
            // Basic sanitization
            e.target.value = value.replace(/[<>]/g, '');
        });
    }
});

// Utility functions
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

function validatePhone(phone) {
    const clean = phone.replace(/\D/g, '');
    return (clean.startsWith('62') || clean.startsWith('0')) && clean.length >= 10;
}