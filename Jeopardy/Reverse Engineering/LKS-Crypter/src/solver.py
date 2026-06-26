# Solver script untuk RevEng Chall 3 (The Linux Ransomware)
#
# Berdasarkan dekompilasi `ransomware.elf`, algoritma enkripsinya adalah:
#   unsigned char key = 0x5A;
#   for (int i = 0; i < len; i++) {
#       data[i] ^= key;
#       key = (key + 0x13) ^ 0x55;
#   }
# 
# Karena XOR bersifat reversibel, kita cukup menjalankan ulang algoritma 
# yang sama persis terhadap file yang terenkripsi.

import os

def solve():
    enc_path = "secret_data.txt.enc"
    
    # Cari file di dist folder jika dijalankan dari src
    if not os.path.exists(enc_path) and os.path.exists("../chall_3_dist/secret_data.txt.enc"):
        enc_path = "../chall_3_dist/secret_data.txt.enc"

    if not os.path.exists(enc_path):
        print(f"[-] Error: {enc_path} not found.")
        return
        
    with open(enc_path, "rb") as f:
        data = bytearray(f.read())
        
    # Kunci awal
    key = 0x5A
    
    # Loop dekripsi
    for i in range(len(data)):
        data[i] ^= key
        key = (key + 0x13) ^ 0x55
        key &= 0xFF # Batasi ke 8-bit integer (unsigned char)
        
    out_path = "secret_data_decrypted.txt"
    with open(out_path, "wb") as f:
        f.write(data)
        
    print(f"[+] Success: decrypted data saved to {out_path}")
    print("\n================ DECRYPTED CONTENT ================\n")
    print(data.decode('utf-8', errors='ignore'))
    print("\n===================================================")

if __name__ == "__main__":
    solve()
