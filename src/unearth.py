#!/usr/bin/env python3
"""
Coded History: The Archaeology of Value
Script: unearth.py
Author: Manus AI

This script is the gatekeeper to the artifact. It tests the user's understanding
of the market's philosophy before decrypting the historical data.
"""

import os
import sys
import time
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def slow_print(text, delay=0.03):
    """Print text slowly for dramatic effect."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def generate_key(password: str, salt: bytes) -> bytes:
    """Generate a Fernet key from a password and salt."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
    return key

def decrypt_artifact(key: bytes, encrypted_path: str, output_path: str):
    """Decrypt the artifact using the derived key."""
    try:
        f = Fernet(key)
        with open(encrypted_path, 'rb') as file:
            encrypted_data = file.read()
        
        decrypted_data = f.decrypt(encrypted_data)
        
        with open(output_path, 'wb') as file:
            file.write(decrypted_data)
        return True
    except Exception as e:
        return False

def the_trial():
    """The philosophical trial to unlock the data."""
    os.system('clear' if os.name == 'posix' else 'cls')
    
    slow_print("==================================================")
    slow_print("      CODED HISTORY: THE ARCHAEOLOGY OF VALUE     ")
    slow_print("==================================================\n")
    
    time.sleep(1)
    slow_print("You stand before the vault of the market's memory.")
    slow_print("Inside lies the artifact: a chronicle of 6,972 entities,")
    slow_print("the shadows of human ambition cast upon the ledger of time.\n")
    
    time.sleep(1)
    slow_print("But history is not given. It is unearthed.")
    slow_print("To break the seal, you must answer the Three Riddles of Value.\n")
    
    time.sleep(1)
    
    # Riddle 1
    slow_print("Riddle 1: The Foundation")
    slow_print("I am the ghost of a company, four letters or less.")
    slow_print("I have no physical form, yet billions flow through my name.")
    slow_print("What am I called?")
    ans1 = input("> ").strip().lower()
    
    if ans1 not in ['ticker', 'symbol', 'ticker symbol', 'stock ticker']:
        slow_print("\nIncorrect. The vault remains sealed. Return when your mind is clear.")
        sys.exit(1)
        
    slow_print("\nCorrect. The symbol is the shadow.\n")
    time.sleep(1)
    
    # Riddle 2
    slow_print("Riddle 2: The Medium")
    slow_print("I am the modern clay tablet, separating values with a breath.")
    slow_print("I hold rows of kings and merchants in perfect alignment.")
    slow_print("What format am I?")
    ans2 = input("> ").strip().lower()
    
    if ans2 not in ['csv', 'comma separated values', 'comma-separated values']:
        slow_print("\nIncorrect. The vault remains sealed. Return when your mind is clear.")
        sys.exit(1)
        
    slow_print("\nCorrect. The CSV is the chronicle.\n")
    time.sleep(1)
    
    # Riddle 3
    slow_print("Riddle 3: The Action")
    slow_print("I am the act of gathering what is scattered across the web.")
    slow_print("I am not stealing, but preserving. I read the DOM like an ancient scroll.")
    slow_print("What verb describes my action?")
    ans3 = input("> ").strip().lower()
    
    if ans3 not in ['scrape', 'scraping', 'web scraping', 'parse', 'parsing']:
        slow_print("\nIncorrect. The vault remains sealed. Return when your mind is clear.")
        sys.exit(1)
        
    slow_print("\nCorrect. To scrape is to witness.\n")
    time.sleep(1)
    
    slow_print("You have proven your understanding.")
    slow_print("The password to the vault is the synthesis of your answers.")
    
    # The password is the concatenation of the expected core concepts
    password = "ticker_csv_scrape"
    
    # Hardcoded salt used during encryption
    salt = b'coded_history_salt_2026'
    
    key = generate_key(password, salt)
    
    data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
    encrypted_file = os.path.join(data_dir, 'artifact_encrypted.dat')
    output_file = os.path.join(data_dir, 'us_stock_tickers.csv')
    
    if not os.path.exists(encrypted_file):
        slow_print(f"\nError: The encrypted artifact was not found at {encrypted_file}")
        sys.exit(1)
        
    slow_print("\nDecrypting the artifact...")
    time.sleep(2)
    
    if decrypt_artifact(key, encrypted_file, output_file):
        slow_print("\nSuccess. The seal is broken.")
        slow_print(f"The chronicle has been restored to: {output_file}")
        slow_print("\nGo forth and study the history of value.")
    else:
        slow_print("\nDecryption failed. The artifact remains corrupted.")

if __name__ == "__main__":
    try:
        the_trial()
    except KeyboardInterrupt:
        print("\n\nExcavation abandoned.")
        sys.exit(0)
