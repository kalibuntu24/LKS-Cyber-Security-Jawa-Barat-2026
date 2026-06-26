import sys
import time

def print_banner():
    print("=============================================")
    print("      CYBERNUSA LEGACY VAULT - v1.0.4        ")
    print("=============================================")
    print("[!] SYSTEM OFFLINE. LOCAL AUTHENTICATION ONLY.")
    print("=============================================\n")

def get_secret():
    # Array desimal dari string: "LKS{py1nst4ll3r_unp4ck1ng_1s_3asy}"
    # Ini dibuat sedemikian rupa agar command 'strings' atau hex editor tidak langsung memunculkan flag
    encoded = [76, 75, 83, 123, 112, 121, 49, 110, 115, 116, 52, 108, 108, 51, 114, 95, 117, 110, 112, 52, 99, 107, 49, 110, 103, 95, 49, 115, 95, 51, 97, 115, 121, 125]
    return ''.join(chr(i) for i in encoded)

def check_access(key):
    secret = get_secret()
    if key == secret:
        return True
    return False

def main():
    print_banner()
    try:
        user_key = input("Enter Vault Access Key: ")
        print("Authenticating...")
        time.sleep(1.5)
        
        if check_access(user_key):
            print("\n[+] ACCESS GRANTED!")
            print(f"[+] Welcome back, Admin. Your flag is: {user_key}")
            print("\nPress ENTER to close.")
            input()
        else:
            print("\n[-] ACCESS DENIED! INCORRECT KEY.")
            time.sleep(2)
    except KeyboardInterrupt:
        print("\n[!] Authentication cancelled.")
        sys.exit(1)

if __name__ == "__main__":
    main()
