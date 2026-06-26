# Solver script untuk RevEng Chall 2 (The Phishing App)
#
# Di dalam folder routes/ terdapat file secret.js yang ter-obfuscate.
# Jika kode di-deobfuscate secara statis (atau di-format ulang lalu dianalisis),
# peserta dapat menemukan array kunci enkripsi dan operator XOR (42).

def solve():
    # Array yang ditemukan di dalam payload routes/secret.js (obfuscated)
    target_key = [ 
        102, 97, 121, 81, 26, 72, 76, 95, 89, 73, 30, 94, 25, 78, 117, 25, 82, 90, 88, 25, 89, 89, 117, 72, 30, 73, 65, 78, 26, 26, 88, 87
    ]
    
    # Kunci XOR yang ditemukan di instruksi validasi: (char ^ 42)
    XOR_KEY = 42
    
    # Lakukan XOR kembali untuk mendapatkan string asli
    flag = ''.join(chr(i ^ XOR_KEY) for i in target_key)
    
    print("[+] Flag berhasil di-decode:")
    print(flag)

if __name__ == "__main__":
    solve()
