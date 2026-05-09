#!/usr/bin/env python3
"""
Utility script to encrypt the CSV file before publishing.
This is NOT meant to be run by the user, only by the creator (Manus AI).
"""

import os
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def generate_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
    return key

def encrypt_file(input_path, output_path, password):
    salt = b'coded_history_salt_2026'
    key = generate_key(password, salt)
    f = Fernet(key)
    
    with open(input_path, 'rb') as file:
        file_data = file.read()
        
    encrypted_data = f.encrypt(file_data)
    
    with open(output_path, 'wb') as file:
        file.write(encrypted_data)
        
    print(f"Successfully encrypted {input_path} to {output_path}")

if __name__ == "__main__":
    # The password must match the synthesis of answers in unearth.py
    password = "ticker_csv_scrape"
    
    input_csv = "/home/ubuntu/us_stock_tickers.csv"
    output_dat = "/home/ubuntu/coded-history/data/artifact_encrypted.dat"
    
    if not os.path.exists(input_csv):
        print(f"Error: Source CSV not found at {input_csv}")
        exit(1)
        
    encrypt_file(input_csv, output_dat, password)
