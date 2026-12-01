/*
 * Checks the ARMv8 SHA-256 path added to Wine's libtomcrypt by
 * kit/wine/patches/0003-*.patch against the portable code and known digests.
 *
 * Built and run on Linux by .github/workflows/f7-proton-wine.yml:
 *
 *   cc -O2 -DLTC_SHA256_ARMV8_TEST -DLTC_NO_TEST -DLTC_SOURCE \
 *      -I wine/libs/tomcrypt/src/headers \
 *      wine/libs/tomcrypt/src/hashes/sha2/sha256.c sha256_armv8_test.c -o sha256_armv8_test
 *   ./sha256_armv8_test [megabytes for the speed test]
 *
 * On aarch64 the test needs the CPU's SHA-256 instructions (HWCAP_SHA2) and fails without
 * them; on other machines only the portable code is built, and only that is checked.
 * Exit status 0 means every check passed.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "tomcrypt.h"

#if defined(__aarch64__)
#include <sys/auxv.h>
#ifndef HWCAP_SHA2
#define HWCAP_SHA2 (1 << 6)
#endif
#define HAVE_ARMV8_PATH 1
#else
#define HAVE_ARMV8_PATH 0
#endif

/* read by sha256.c when built with LTC_SHA256_ARMV8_TEST */
int ltc_sha256_armv8_enabled;

static int failures;

/* sha256.c's argument checks call this when built with ARGTYPE 0 */
void crypt_argchk(const char *v, const char *s, int d)
{
    fprintf(stderr, "argument check failed: %s at %s:%d\n", v, s, d);
    abort();
}

static void digest(const unsigned char *data, size_t len, size_t chunk, unsigned char out[32])
{
    hash_state md;
    size_t done = 0;

    sha256_init(&md);
    while (done < len)
    {
        size_t n = len - done;
        if (chunk && n > chunk) n = chunk;
        sha256_process(&md, data + done, (unsigned long)n);
        done += n;
    }
    sha256_done(&md, out);
}

static void to_hex(const unsigned char in[32], char out[65])
{
    static const char hex[] = "0123456789abcdef";
    int i;

    for (i = 0; i < 32; i++)
    {
        out[2 * i] = hex[in[i] >> 4];
        out[2 * i + 1] = hex[in[i] & 15];
    }
    out[64] = 0;
}

static void check_vector(const char *name, const unsigned char *data, size_t len, const char *expect)
{
    static const size_t chunks[] = { 0, 1, 3, 63, 64, 65, 1000 };
    unsigned char out[32];
    char hex[65];
    size_t i;

    for (i = 0; i < sizeof(chunks) / sizeof(chunks[0]); i++)
    {
        digest(data, len, chunks[i], out);
        to_hex(out, hex);
        if (strcmp(hex, expect))
        {
            printf("FAIL %s (%s code, pieces of %zu): got %s, want %s\n", name,
                   ltc_sha256_armv8_enabled ? "ARMv8" : "portable", chunks[i], hex, expect);
            failures++;
            return;
        }
    }
    printf("ok   %s (%s code)\n", name, ltc_sha256_armv8_enabled ? "ARMv8" : "portable");
}

static void known_digests(void)
{
    static const struct { const char *name, *text, *digest; } vectors[] = {
        { "empty", "", "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855" },
        { "abc", "abc", "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad" },
        { "448 bits", "abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq",
          "248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1" },
        { "896 bits", "abcdefghbcdefghicdefghijdefghijkefghijklfghijklmghijklmnhijklmnoijklmnopjklmnopq"
          "klmnopqrlmnopqrsmnopqrstnopqrstu",
          "cf5b16a778af8380036ce59e7b0492370b249b11e8f07a51afac45037afee9d1" },
    };
    unsigned char *million;
    size_t i;

    for (i = 0; i < sizeof(vectors) / sizeof(vectors[0]); i++)
        check_vector(vectors[i].name, (const unsigned char *)vectors[i].text, strlen(vectors[i].text),
                     vectors[i].digest);

    million = malloc(1000000);
    memset(million, 'a', 1000000);
    check_vector("a million a", million, 1000000,
                 "cdc76e5c9914fb9281a1c7e284d73e67f1809a48a497200e046d39ccc7112cd0");
    free(million);
}

#if HAVE_ARMV8_PATH
/* xorshift, so the run is the same everywhere */
static unsigned long long rng_state = 0x9e3779b97f4a7c15ULL;

static unsigned int next_random(void)
{
    rng_state ^= rng_state << 13;
    rng_state ^= rng_state >> 7;
    rng_state ^= rng_state << 17;
    return (unsigned int)(rng_state >> 16);
}

static void compare_paths(int rounds)
{
    unsigned char *data = malloc(70000), portable[32], armv8[32];
    int i, mismatches = 0;
    size_t j;

    for (i = 0; i < rounds; i++)
    {
        size_t len = next_random() % 70000, chunk = next_random() % 300;

        for (j = 0; j < len; j++) data[j] = (unsigned char)next_random();
        ltc_sha256_armv8_enabled = 0;
        digest(data, len, chunk, portable);
        ltc_sha256_armv8_enabled = 1;
        digest(data, len, chunk, armv8);
        if (memcmp(portable, armv8, 32))
        {
            if (!mismatches++) printf("FAIL random input %d: length %zu, pieces of %zu differ\n", i, len, chunk);
        }
    }
    if (mismatches)
    {
        printf("FAIL %d of %d random inputs gave different digests\n", mismatches, rounds);
        failures++;
    }
    else printf("ok   %d random inputs give the same digest on both paths\n", rounds);
    free(data);
}
#endif

static double speed(size_t megabytes)
{
    size_t len = megabytes * 1024 * 1024;
    unsigned char *data = malloc(len), out[32];
    struct timespec start, end;
    double seconds;

    memset(data, 0x5a, len);
    clock_gettime(CLOCK_MONOTONIC, &start);
    digest(data, len, 1024 * 1024, out);
    clock_gettime(CLOCK_MONOTONIC, &end);
    free(data);
    seconds = (end.tv_sec - start.tv_sec) + (end.tv_nsec - start.tv_nsec) / 1e9;
    return seconds > 0 ? megabytes / seconds : 0;
}

int main(int argc, char **argv)
{
    size_t megabytes = argc > 1 ? (size_t)atoi(argv[1]) : 64;
    double portable_speed, armv8_speed;

    ltc_sha256_armv8_enabled = 0;
    known_digests();
    portable_speed = speed(megabytes);
    printf("info portable code: %.0f MB/s\n", portable_speed);

#if HAVE_ARMV8_PATH
    if (!(getauxval(AT_HWCAP) & HWCAP_SHA2))
    {
        printf("FAIL this CPU has no SHA-256 instructions, so the ARMv8 path cannot be checked\n");
        return 1;
    }
    ltc_sha256_armv8_enabled = 1;
    known_digests();
    compare_paths(2000);
    armv8_speed = speed(megabytes);
    printf("info ARMv8 code: %.0f MB/s (%.1f times the portable code)\n", armv8_speed,
           portable_speed > 0 ? armv8_speed / portable_speed : 0);
#else
    (void)armv8_speed;
    printf("info no ARMv8 path on this machine; the portable code was checked\n");
#endif

    if (failures)
    {
        printf("%d check(s) failed\n", failures);
        return 1;
    }
    printf("all checks passed\n");
    return 0;
}
