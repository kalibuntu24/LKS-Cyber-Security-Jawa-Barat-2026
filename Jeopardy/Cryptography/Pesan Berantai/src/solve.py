#!/usr/bin/env python3
from sympy.ntheory.modular import crt
import gmpy2
from Crypto.Util.number import long_to_bytes
import os

if not os.path.exists('output.txt'):
    print("Error: File 'output.txt' tidak ditemukan!")
    exit()

n_list = []
c_list = []

# Mem-parsing file output.txt
with open('output.txt', 'r') as f:
    lines = f.readlines()
    for line in lines:
        if line.startswith('n'):
            n_list.append(int(line.split('=')[1].strip()))
        elif line.startswith('c'):
            c_list.append(int(line.split('=')[1].strip()))

print("[*] Memulai Håstad's Broadcast Attack...")
print("[*] Menghitung Chinese Remainder Theorem (CRT)...")

# Menggunakan CRT untuk mencari nilai C_gabungan
# C_gabungan ini setara dengan (m^3) mod (n1 * n2 * n3)
C_gabungan, N_gabungan = crt(n_list, c_list)

print("[*] Menarik akar pangkat tiga dari hasil CRT...")
# Karena m^3 dipastikan lebih kecil dari (n1 * n2 * n3), kita bisa langsung mengakar pangkat tigakannya
m, is_exact = gmpy2.iroot(C_gabungan, 3)

if is_exact:
    flag = long_to_bytes(m)
    print(f"[+] Berhasil dekripsi!\nFlag: {flag.decode()}")
else:
    print("[-] Gagal mengekstrak pesan.")