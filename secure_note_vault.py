#!/usr/bin/env python3
"""Secure Note Vault - password-protected notes, encrypted with a PBKDF2-derived key (educational)."""
import argparse
import base64
import getpass
import hashlib
import hmac
import json
import os
import sys

VAULT = os.path.expanduser("~/.secure_note_vault.json")

def derive_key(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200000, dklen=32)

def stream_xor(key, data):
    out = bytearray()
    counter = 0
    while len(out) < len(data):
        block = hmac.new(key, counter.to_bytes(8, "big"), hashlib.sha256).digest()
        out.extend(block)
        counter += 1
    return bytes(b ^ out[i] for i, b in enumerate(data))

def load_vault(password):
    if not os.path.exists(VAULT):
        return {"salt": base64.b64encode(os.urandom(16)).decode(), "notes": {}}, True
    with open(VAULT) as f:
        data = json.load(f)
    return data, False

def save_vault(data):
    with open(VAULT, "w") as f:
        json.dump(data, f, indent=2)
    os.chmod(VAULT, 0o600)

def encrypt(key, text):
    return base64.b64encode(stream_xor(key, text.encode())).decode()

def decrypt(key, blob):
    return stream_xor(key, base64.b64decode(blob)).decode()

def main():
    global VAULT
    p = argparse.ArgumentParser(description="Store private notes in an encrypted vault.")
    p.add_argument("action", choices=["add", "list", "get", "delete"], help="Action")
    p.add_argument("title", nargs="?", help="Note title")
    p.add_argument("--text", help="Note text (for add)")
    p.add_argument("--password", help="Vault password (or type it hidden)")
    p.add_argument("--vault", default=VAULT, help="Vault file path")
    a = p.parse_args()
    VAULT = a.vault
    password = a.password or getpass.getpass("Vault password: ")
    data, is_new = load_vault(password)
    salt = base64.b64decode(data["salt"])
    key = derive_key(password, salt)
    notes = data["notes"]
    if a.action == "add":
        if not a.title or not a.text:
            print("add needs a title and --text.")
            return 1
        notes[a.title] = encrypt(key, a.text)
        save_vault(data)
        print("Saved note '%s'." % a.title)
    elif a.action == "list":
        if not notes:
            print("(vault is empty)")
        for title in sorted(notes):
            print("  - %s" % title)
    elif a.action == "get":
        if a.title not in notes:
            print("No note named '%s'." % a.title)
            return 1
        print(decrypt(key, notes[a.title]))
    elif a.action == "delete":
        if a.title not in notes:
            print("No note named '%s'." % a.title)
            return 1
        del notes[a.title]
        save_vault(data)
        print("Deleted note '%s'." % a.title)
    return 0

if __name__ == "__main__":
    sys.exit(main())
