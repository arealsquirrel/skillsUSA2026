#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void init(void) {
    setvbuf(stdin,  NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

void home(void) {
    puts("\n🚀 Thrusters online! You're heading home...");
   
    char flag[64];
    FILE* f = fopen("flag.txt", "r");
    if (!f) {
        perror("Could not read the flag!");
        return;
    }
    fgets(flag, sizeof(flag), f);
    puts(flag);
}

void vuln(void) {
    char line[32];

    puts("\n🔴 WARNING: Main thruster failure!");
    printf("Your malfunctioning thruster is at: %p\n", (void*)vuln);

    printf("Point thruster to (hex address)> ");
    if (!fgets(line, sizeof(line), stdin))
        return;

    unsigned long addr = strtoul(line, NULL, 16);
    void (*thruster)(void) = (void(*)(void))addr;
    thruster();
}

int main(void) {
    init();
    puts("🛰️  You're adrift in deep space. Your only hope is to hack the thruster.");
    vuln();
    return 0;
}
