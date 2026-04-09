#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void init(){
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

void win(){
    puts("You have bested me! Here is your flag");

    char flag[64];
    FILE* f = fopen("flag.txt", "r");
    if (!f) {
        perror("Could not read the flag!");
        return;
    }
    fgets(flag, sizeof(flag), f);
    puts(flag);
}

void vuln(){
    char buf[8192];
    puts("🏋️‍♂️ - Behold, challenger! I am Atlas Prime, forged in sweat and steel.");
    puts("My code-bound muscles scoff at limits—no payload can faze me.");
    puts("Dare you feed me your fiercest input?");

    gets(buf);

    puts("😏 That… was your best shot?");
}

int main(){
    init();
    vuln();
}
