import csv
import os
from utils.hasher import hash_data # type: ignore

def load_breach_data():
    """Load data breach dari CSV files"""
    breach_data = {}
    breaches_dir = os.path.join(os.path.dirname(__file__), 'breaches')
    
    if not os.path.exists(breaches_dir):
        print("Folder breaches tidak ditemukan!")
        return breach_data
    
    for filename in os.listdir(breaches_dir):
        if filename.endswith('.csv'):
            source_name = filename.replace('.csv', '')
            breach_data[source_name] = []
            
            filepath = os.path.join(breaches_dir, filename)
            with open(filepath, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    breach_data[source_name].append(row)
            
            print(f"Loaded {len(breach_data[source_name])} records from {source_name}")
    
    return breach_data

def search_in_breaches(breach_data, hashed_input):
    """Cari hashed input di semua breach data"""
    results = []
    for source, records in breach_data.items():
        for record in records:
            # Asumsi CSV punya kolom 'hashed_email' atau 'hashed_phone'
            if ('hashed_email' in record and record['hashed_email'] == hashed_input) or \
               ('hashed_phone' in record and record['hashed_phone'] == hashed_input):
                results.append({
                    'source': source,
                    'data': record
                })
    return results