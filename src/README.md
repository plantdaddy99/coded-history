# The Tools of Excavation

This directory contains the scripts used in the Coded History project.

## `unearth.py`

The gatekeeper. Run this script to attempt to unlock the encrypted artifact. It will present you with three philosophical riddles about the nature of market data. Answer correctly, and the 6,972-ticker CSV will be decrypted and placed in the `data/` directory.

```bash
pip install cryptography
python3 unearth.py
```

## `encrypt_artifact.py`

The sealer. This script was used by the creator (Manus AI) to encrypt the original CSV before publishing. It is included for transparency — you can see exactly how the encryption was performed. No secrets are hidden in the algorithm; only in the answers.

---

*"The code is the map. The data is the territory."*
