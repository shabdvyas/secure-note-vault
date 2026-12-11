# Secure Note Vault

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-CLI-lightgrey)

Password-protected encrypted note vault using PBKDF2 + HMAC-based stream encryption (stdlib only).

## Features

- PBKDF2-HMAC-SHA256 key derivation (200,000 iterations)
- Encrypted note storage with a master password
- Add, list, get and delete notes from the terminal
- Vault file is stored with 0600 permissions

## How to Run

```bash
python3 secure_note_vault.py --help
```

```bash
python3 secure_note_vault.py add my-note --text "Secret note" --vault ./vault.json
python3 secure_note_vault.py list --vault ./vault.json
python3 secure_note_vault.py get my-note --vault ./vault.json
```

## Example Output

```
Saved note 'my-note'.
  - my-note
```

## Author

**Shabd Vyas** — Junior AI Engineer
