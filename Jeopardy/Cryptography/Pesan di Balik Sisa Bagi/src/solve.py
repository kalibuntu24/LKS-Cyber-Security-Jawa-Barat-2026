#!/usr/bin/env python3
from Crypto.Util.number import long_to_bytes, inverse
import os

if not os.path.exists('output.txt'):
    print("Error: File 'output.txt' tidak ditemukan!")
    exit()

with open('output.txt', 'r') as f:
    lines = f.readlines()
    p = int(lines[0].split('=')[1].strip())
    c = int(lines[1].split('=')[1].strip())

print("[*] Sedang memproses angka...")

d = len(str(p))
k = d ** 2
n = 10 ** d

m = (c - p) * inverse(k, n) % n

flag_numerik = str(m).rstrip('1')
flag_bytes = long_to_bytes(int(flag_numerik))

print("[*] Proses dekripsi selesai!\n")
print(f"Flag: {flag_bytes.decode('utf-8')}")