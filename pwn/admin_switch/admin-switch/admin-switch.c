#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void init() {
    // ignore this code it's just for setup
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

void win() {
    FILE* flag = fopen("flag.txt", "r");
    if (flag) {
        char flag_content[64];
        fgets(flag_content, sizeof(flag_content), flag);
        printf("Flag: %s\n", flag_content);
        fclose(flag);
    } else {
        printf("Could not open flag file. Please contact the administrators.\n");
    }
}

int main() {
    struct {
        char username[32];
        int admin_key;
    } user;

    init();

    printf("Login: ");
    gets(user.username);

    if (user.admin_key == 0x1337) {
        printf("Welcome, admin %s\n", user.username);
        win();
    } else {
        printf("Welcome, user %s\n", user.username);
    }
}