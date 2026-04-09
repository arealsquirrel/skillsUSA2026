
#include <stdint.h>
#include <stdio.h>
#include <time.h>
int main() {
	time_t t = time(NULL);
	printf("%lu\n", t);
	uint64_t a = t >> 3 ^ 0x42;
	uint64_t b = t >> 2 ^ 0x37;
	uint32_t targetx = (uint32_t)a - (int32_t)(a / 0x64 * 0x64);
	uint32_t targety = (uint32_t)b - (int32_t)(b / 0x64 * 0x64);
	printf("%u\n", targetx);
	printf("%u\n", targety);
}


