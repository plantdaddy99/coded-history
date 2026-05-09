# The Vault

This directory contains the encrypted artifact: `artifact_encrypted.dat`.

It is a Fernet-encrypted file containing a CSV of 6,972 publicly traded US stock tickers with full metadata (symbol, name, exchange, sector, industry, market cap, country, index membership, and source provenance).

The file was encrypted using PBKDF2-HMAC-SHA256 key derivation with 100,000 iterations. The password is derived from the answers to the Three Riddles in `src/unearth.py`.

Once decrypted, the CSV will appear in this directory as `us_stock_tickers.csv`.

Do not attempt to brute-force the encryption. The riddles are fair. The answers are simple. Read the README. Think. Answer.

---

*"The vault does not resist the worthy. It resists the impatient."*
