#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void encrypt_file(const char* filename) {
    FILE *fp = fopen(filename, "rb");
    if (!fp) {
        printf("Error: target file not found.\n");
        return;
    }

    fseek(fp, 0, SEEK_END);
    long fsize = ftell(fp);
    fseek(fp, 0, SEEK_SET);

    unsigned char *buffer = (unsigned char *)malloc(fsize);
    fread(buffer, 1, fsize, fp);
    fclose(fp);

    // LKS-Crypter Custom Algorithm
    unsigned char key = 0x5A; 
    for (long i = 0; i < fsize; i++) {
        buffer[i] = buffer[i] ^ key;
        // Obscure key generation
        key = (key + 0x13) ^ 0x55; 
    }

    char outname[256];
    snprintf(outname, sizeof(outname), "%s.enc", filename);
    FILE *out = fopen(outname, "wb");
    if (out) {
        fwrite(buffer, 1, fsize, out);
        fclose(out);
        printf("Success: file encrypted to %s\n", outname);
        
        // Anti-recovery: Overwrite original file with 0s and delete
        FILE *wipe = fopen(filename, "wb");
        if(wipe) {
            unsigned char* zeros = (unsigned char*)calloc(1, fsize);
            fwrite(zeros, 1, fsize, wipe);
            fclose(wipe);
            remove(filename);
        }
    }
    free(buffer);
}

// Anti-analysis dummy function
void check_debugger() {
    int x = 0;
    for(int i = 0; i < 1000; i++) {
        x += i;
    }
    if (x == -1) {
        exit(1);
    }
}

int main() {
    check_debugger();
    printf("LKS-Crypter v1.0\n");
    printf("Encrypting local secret_data.txt...\n");
    encrypt_file("secret_data.txt");
    return 0;
}
