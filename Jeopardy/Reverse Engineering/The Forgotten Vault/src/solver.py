# Solver script untuk RevEng Chall 1 (The Forgotten Vault)
# Script ini mengasumsikan peserta telah berhasil mendecompile vault.pyc
# dan menemukan array 'encoded' di dalam source code.

def solve():
    # Array yang ditemukan di dalam source code hasil decompile
    encoded = [76, 75, 83, 123, 112, 121, 49, 110, 115, 116, 52, 108, 108, 51, 114, 95, 117, 110, 112, 52, 99, 107, 49, 110, 103, 95, 49, 115, 95, 51, 97, 115, 121, 125]
    
    # Mengubah array desimal ASCII menjadi karakter string
    flag = ''.join(chr(i) for i in encoded)
    
    print("[+] Flag berhasil ditemukan:")
    print(flag)

if __name__ == "__main__":
    solve()
