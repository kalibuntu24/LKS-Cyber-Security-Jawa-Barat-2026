import os

def encrypt_file(filename):
    if not os.path.exists(filename):
        print(f"Error: {filename} not found.")
        return

    with open(filename, "rb") as f:
        data = bytearray(f.read())

    key = 0x5A
    for i in range(len(data)):
        data[i] ^= key
        key = (key + 0x13) ^ 0x55
        key &= 0xFF # 8-bit wrap

    out_name = filename + ".enc"
    with open(out_name, "wb") as f:
        f.write(data)
        
    print(f"Success: {filename} encrypted to {out_name}")

if __name__ == "__main__":
    encrypt_file("secret_data.txt")
