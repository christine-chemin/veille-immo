#!/usr/bin/env python3
"""Chiffre / déchiffre le contenu de la veille.

Usage :
  python3 crypt.py enc content.json data.enc.json "CODE"
  python3 crypt.py dec data.enc.json content.json "CODE"

PBKDF2-HMAC-SHA256 (310 000 itérations) + AES-256-GCM, compatible Web Crypto.
Le code est normalisé : espaces retirés en bordure, majuscules.
"""
import base64, json, os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ITER = 310000

def key(code, salt, it=ITER):
    k = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=it)
    return k.derive(code.strip().upper().encode("utf-8"))

def b64(b):
    return base64.b64encode(b).decode()

def enc(src, dst, code):
    data = json.dumps(json.load(open(src, encoding="utf-8")), ensure_ascii=False).encode("utf-8")
    salt, iv = os.urandom(16), os.urandom(12)
    ct = AESGCM(key(code, salt)).encrypt(iv, data, None)
    json.dump({"v": 1, "iter": ITER, "salt": b64(salt), "iv": b64(iv), "ct": b64(ct)}, open(dst, "w"))

def dec(src, dst, code):
    e = json.load(open(src))
    raw = AESGCM(key(code, base64.b64decode(e["salt"]), e["iter"])).decrypt(
        base64.b64decode(e["iv"]), base64.b64decode(e["ct"]), None)
    json.dump(json.loads(raw), open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

if __name__ == "__main__":
    mode, src, dst, code = sys.argv[1:5]
    (enc if mode == "enc" else dec)(src, dst, code)
