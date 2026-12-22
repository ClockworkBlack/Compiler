/* coldtest MB SECONDS MODE: memory of a write-watched reservation, checked page by page while F7 Wine
 * moves it to storage (patch 0038). MODE: quiet (nobody touches it), busy (writers, reads from files,
 * decommits, write watch), count (single writes that must not get lost, and give-backs) or same (the
 * same bytes read from a file and written by the processor while pages are swapped) */
#define _WIN32_WINNT 0x0A00
#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#define PAGE 4096
static char *base; static size_t pages; static volatile LONG *version; static volatile LONG stop, errors;
static LONG64 writes, reads_ok, recommits, fileios, watch_checks;
static HANDLE file; static volatile LONG burst, round_; static LONG64 sweeps;
#define WAIT_BURST(n) do { static __thread LONG seen; static __thread int left; if (!burst || (seen == round_ && !left)) { Sleep(1); goto next; } if (!(left & 15)) Sleep(n > 1000 ? 6 : 40); if (seen != round_) { seen = round_; left = n; } left--; } while (0)
static CRITICAL_SECTION *lane;
/* a page's content follows from its number and version; version 0 is a zero page */
static void fill(ULONG64 *p, size_t page, LONG ver) {
    ULONG64 x = (page + 1) * 0x9E3779B97F4A7C15ull ^ (ULONG64)ver * 0xC2B2AE3D27D4EB4Full; int i;
    if (!ver) { memset(p, 0, PAGE); return; }
    for (i = 0; i < PAGE / 8; i++) { x ^= x << 13; x ^= x >> 7; x ^= x << 17; p[i] = x; }
}
static int check(size_t page, const char *who) {
    ULONG64 want[PAGE / 8]; ULONG64 *have = (ULONG64 *)(base + page * PAGE); int i;
    fill(want, page, version[page]);
    if (!memcmp(want, have, PAGE)) { InterlockedIncrement64(&reads_ok); return 1; }
    for (i = 0; i < PAGE / 8 && want[i] == have[i]; i++);
    if (InterlockedIncrement(&errors) < 20) printf("BAD %s page %u version %ld word %d: %llx, wanted %llx\n", who, (unsigned)page, version[page], i, have[i], want[i]);
    return 0;
}
static DWORD rnd(DWORD *s) { *s ^= *s << 13; *s ^= *s >> 17; *s ^= *s << 5; return *s; }
/* chunks of 64 pages, each with a lock that keeps the test's own threads apart */
static DWORD WINAPI writer(void *arg) {
    DWORD seed = 1234567 * ((DWORD)(ULONG_PTR)arg + 1);
    while (!stop) {
        size_t page = ((size_t)rnd(&seed) * 7) % pages; CRITICAL_SECTION *l = &lane[page / 64];
        WAIT_BURST(3000);
        EnterCriticalSection(l);
        if (version[page] >= 0) {
            check(page, "before a write");
            version[page]++; fill((ULONG64 *)(base + page * PAGE), page, version[page]);
            InterlockedIncrement64(&writes);
        }
        LeaveCriticalSection(l);
        next:;
    }
    return 0;
}
/* writes with no pause into a few pages in the middle of cold ones, a counter each: a lost write shows */
static DWORD WINAPI hammer(void *arg) {
    size_t slot = (size_t)arg, n = 0; DWORD seed = 99 + slot;
    while (!stop) {
        size_t page = ((size_t)rnd(&seed) * 7) % pages, i; CRITICAL_SECTION *l = &lane[page / 64];
        WAIT_BURST(400);
        EnterCriticalSection(l);
        if (version[page] >= 0) {
            volatile LONG64 *at = (LONG64 *)(base + page * PAGE);
            LONG64 old = *at;
            for (i = 0; i < 20000; i++) InterlockedIncrement64(at);
            if (*at != old + 20000) { InterlockedIncrement(&errors); printf("BAD lost %lld of 20000 increments\n", old + 20000 - *at); }
            *at = old; n++;
        }
        LeaveCriticalSection(l);
        next:;
    }
    return n;
}
static DWORD WINAPI recommit(void *arg) {
    DWORD seed = 777;
    while (!stop) {
        size_t chunk = ((size_t)rnd(&seed) * 7) % (pages / 64), i; char *at = base + chunk * 64 * PAGE;
        WAIT_BURST(12);
        EnterCriticalSection(&lane[chunk]);
        if (!VirtualFree(at, 64 * PAGE, MEM_DECOMMIT)) printf("decommit failed %lu\n", GetLastError());
        if (!VirtualAlloc(at, 64 * PAGE, MEM_COMMIT, PAGE_READWRITE)) { printf("commit failed %lu\n", GetLastError()); InterlockedIncrement(&errors); }
        for (i = 0; i < 64; i++) { version[chunk * 64 + i] = 0; check(chunk * 64 + i, "after a new commit"); }
        for (i = 0; i < 64; i++) { version[chunk * 64 + i] = 1; fill((ULONG64 *)(at + i * PAGE), chunk * 64 + i, 1); }
        LeaveCriticalSection(&lane[chunk]);
        InterlockedIncrement64(&recommits);
        next:;
    }
    return 0;
}
/* a file read straight into the memory, as a game's streaming does: the file holds pages 0-63 at version 1000 */
static DWORD WINAPI reader(void *arg) {
    DWORD seed = 4242;
    while (!stop) {
        size_t chunk = ((size_t)rnd(&seed) * 7) % (pages / 64), i; char *at = base + chunk * 64 * PAGE; DWORD got = 0; OVERLAPPED o = {0};
        ULONG64 want[PAGE / 8];
        WAIT_BURST(12);
        EnterCriticalSection(&lane[chunk]);
        if (!ReadFile(file, at, 64 * PAGE, &got, &o) || got != 64 * PAGE) { InterlockedIncrement(&errors); printf("BAD read %lu bytes, error %lu\n", got, GetLastError()); }
        for (i = 0; i < 64; i++) { fill(want, i, 1000); if (memcmp(want, at + i * PAGE, PAGE)) { InterlockedIncrement(&errors); printf("BAD file page %u\n", (unsigned)i); } }
        for (i = 0; i < 64; i++) { version[chunk * 64 + i]++; fill((ULONG64 *)(at + i * PAGE), chunk * 64 + i, version[chunk * 64 + i]); }
        LeaveCriticalSection(&lane[chunk]);
        InterlockedIncrement64(&fileios);
        next:;
    }
    return 0;
}
/* touches the units of a 32 MB window in turn, as the mover walks them */
static DWORD WINAPI sweeper(void *arg) {
    DWORD seed = 5150 + (DWORD)(ULONG_PTR)arg; LONG last = 0; size_t from = 0, k;
    while (!stop) {
        if (!burst) { Sleep(1); continue; }
        if (last != round_) { last = round_; from = ((size_t)rnd(&seed) * 7) % (pages / 64 > 128 ? pages / 64 - 128 : 1); }
        for (k = from; k < from + 128 && k < pages / 64 && burst; k++) {
            volatile LONG64 *at = (LONG64 *)(base + (k * 64 + 63) * PAGE + 4088); LONG64 old;
            EnterCriticalSection(&lane[k]);
            old = *at; InterlockedIncrement64(at);
            if (*at != old + 1) { InterlockedIncrement(&errors); printf("BAD a sweep's write was lost\n"); }
            InterlockedDecrement64(at);
            if (*at != old) { InterlockedIncrement(&errors); printf("BAD a sweep's second write was lost\n"); }
            LeaveCriticalSection(&lane[k]); sweeps++;
        }
        Sleep(rnd(&seed) % 25);
    }
    return 0;
}
/* the memory's own bytes again, from a file and by the processor, while it is being moved */
static LONG64 same_reads, same_writes;
static DWORD WINAPI same_read(void *arg) {
    size_t k = (size_t)arg * 50 % (pages / 64);
    while (!stop) {
        OVERLAPPED o = {0}; DWORD got = 0; ULONG64 off;
        if (!burst) { Sleep(1); continue; }
        k = (k + 5) % (pages / 64 - 17); off = ((ULONG64)k * 64 + 32) * PAGE;  /* half in one unit, half in the next */ o.Offset = (DWORD)off; o.OffsetHigh = off >> 32;
        if (!ReadFile(file, base + off, 1024 * PAGE, &got, &o) || got != 1024 * PAGE) { InterlockedIncrement(&errors); printf("BAD read of chunk %u: %lu bytes, error %lu\n", (unsigned)k, got, GetLastError()); }
        InterlockedIncrement64(&same_reads);
    }
    return 0;
}
static DWORD WINAPI same_write(void *arg) {
    size_t k = (size_t)arg * 77 % pages;
    while (!stop) {
        volatile LONG64 *at;
        if (!burst) { Sleep(1); continue; }
        k = (k + 61) % pages; at = (LONG64 *)(base + k * PAGE + 128); *at = *at; same_writes++;
    }
    return 0;
}
/* single writes that must not get lost, a few a second into each unit while the units are moved */
static LONG64 single, resets;
static DWORD WINAPI count_write(void *arg) {
    DWORD seed = 8191 * ((DWORD)(ULONG_PTR)arg + 3); int i;
    while (!stop) {
        if (!burst) { Sleep(1); continue; }
        if (rnd(&seed) % 60 == 0) {   /* give a piece of a chunk back: it must read as zeros, as in unpatched Wine */
            size_t chunk = ((size_t)rnd(&seed) * 7) % (pages / 64), from = rnd(&seed) % 48, len = 1 + rnd(&seed) % (64 - from), k;
            char *at = base + (chunk * 64 + from) * PAGE;
            EnterCriticalSection(&lane[chunk]);
            if (!VirtualAlloc(at, len * PAGE, MEM_RESET, PAGE_READWRITE)) { InterlockedIncrement(&errors); printf("BAD reset failed %lu\n", GetLastError()); }
            for (k = 0; k < len; k++) { version[chunk * 64 + from + k] = 0; check(chunk * 64 + from + k, "after a reset"); }
            for (k = 0; k < len; k++) if (k & 3) { version[chunk * 64 + from + k] = 1; fill((ULONG64 *)(at + k * PAGE), chunk * 64 + from + k, 1); }
            resets++;
            LeaveCriticalSection(&lane[chunk]);
        }
        for (i = 0; i < 2 && burst; i++) {
            size_t page = ((size_t)rnd(&seed) * 7) % pages;
            EnterCriticalSection(&lane[page / 64]);
            check(page, "before a write"); version[page]++; fill((ULONG64 *)(base + page * PAGE), page, version[page]); single++;
            LeaveCriticalSection(&lane[page / 64]);
        }
        Sleep(1);
    }
    return 0;
}
static void watch_check(void) {
    /* reset the watch of one chunk, write two pages, ask */
    static DWORD seed = 31337; size_t chunk = ((size_t)rnd(&seed) * 7) % (pages / 64); char *at = base + chunk * 64 * PAGE;
    void *hit[64]; ULONG_PTR n = 64; DWORD gran; int a = 0, b = 0; ULONG_PTR i;
    EnterCriticalSection(&lane[chunk]);
    ResetWriteWatch(at, 64 * PAGE);
    version[chunk * 64 + 5]++; fill((ULONG64 *)(at + 5 * PAGE), chunk * 64 + 5, version[chunk * 64 + 5]);
    version[chunk * 64 + 40]++; fill((ULONG64 *)(at + 40 * PAGE), chunk * 64 + 40, version[chunk * 64 + 40]);
    if (GetWriteWatch(0, at, 64 * PAGE, hit, &n, &gran)) { printf("BAD GetWriteWatch %lu\n", GetLastError()); InterlockedIncrement(&errors); }
    for (i = 0; i < n; i++) { if (hit[i] == at + 5 * PAGE) a = 1; if (hit[i] == at + 40 * PAGE) b = 1; }
    if (!a || !b) { printf("BAD write watch missed a write (%d %d of %u)\n", a, b, (unsigned)n); InterlockedIncrement(&errors); }
    LeaveCriticalSection(&lane[chunk]); watch_checks++;
}
int main(int argc, char **argv) {
    size_t mb = atoi(argv[1]), i; int seconds = atoi(argv[2]), quiet = argc > 3 && !strcmp(argv[3], "quiet"), t; HANDLE th[12]; int n = 0; DWORD w;
    static char buf[64 * PAGE]; char name[MAX_PATH];
    setvbuf(stdout, NULL, _IONBF, 0);
    pages = mb * 256; version = calloc(pages, sizeof(LONG)); lane = calloc(pages / 64, sizeof(*lane));
    for (i = 0; i < pages / 64; i++) InitializeCriticalSection(&lane[i]);
    base = VirtualAlloc(NULL, mb << 20, MEM_RESERVE | MEM_WRITE_WATCH, PAGE_READWRITE);
    if (!base) { printf("reserve failed %lu\n", GetLastError()); return 2; }
    for (i = 0; i < pages; i += 64) if (!VirtualAlloc(base + i * PAGE, 64 * PAGE, MEM_COMMIT, PAGE_READWRITE)) return 3;
    for (i = 0; i < pages; i++) { version[i] = 1; fill((ULONG64 *)(base + i * PAGE), i, 1); }
    for (i = 0; i < 64; i++) fill((ULONG64 *)(buf + i * PAGE), i, 1000);
    GetTempPathA(MAX_PATH, name); sprintf(name + strlen(name), "coldtest%lu.bin", GetCurrentProcessId());
    file = CreateFileA(name, GENERIC_READ | GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_FLAG_DELETE_ON_CLOSE, NULL); WriteFile(file, buf, sizeof(buf), &w, NULL);
    printf("READY %p\n", base);
    if (argc > 3 && !strcmp(argv[3], "count")) {
        for (i = 0; i < 2; i++) th[n++] = CreateThread(0, 0, count_write, (void *)i, 0, 0);
        { DWORD end = GetTickCount() + seconds * 1000; while (GetTickCount() < end) { Sleep(3300); round_++; burst = 1; Sleep(4000); burst = 0; } }
        stop = 1; WaitForMultipleObjects(n, th, TRUE, INFINITE); n = 0; quiet = 1; seconds = 0;
        printf("single writes: %lld, resets %lld\n", single, resets);
    }
    if (argc > 3 && !strcmp(argv[3], "same")) {
        SetFilePointer(file, 0, NULL, FILE_BEGIN);
        for (i = 0; i < pages; i += 64) if (!WriteFile(file, base + i * PAGE, 64 * PAGE, &w, NULL) || w != 64 * PAGE) return 4;
        for (i = 0; i < 2; i++) { th[n++] = CreateThread(0, 0, same_read, (void *)i, 0, 0); th[n++] = CreateThread(0, 0, same_write, (void *)i, 0, 0); }
        { DWORD seed = GetTickCount() | 1, end = GetTickCount() + seconds * 1000; while (GetTickCount() < end) { Sleep(2500 + rnd(&seed) % 900); burst = 1; round_++; Sleep(1500); burst = 0; } }
        stop = 1; WaitForMultipleObjects(n, th, TRUE, INFINITE); n = 0; quiet = 1; seconds = 0;
        printf("same bytes: %lld file reads, %lld writes\n", same_reads, same_writes);
        SetFilePointer(file, 0, NULL, FILE_BEGIN); stop = 0;
    }
    if (!quiet) {
        th[n++] = CreateThread(0, 0, writer, (void *)0, 0, 0); th[n++] = CreateThread(0, 0, writer, (void *)1, 0, 0);
        th[n++] = CreateThread(0, 0, hammer, (void *)1, 0, 0); th[n++] = CreateThread(0, 0, recommit, 0, 0, 0); th[n++] = CreateThread(0, 0, reader, 0, 0, 0); th[n++] = CreateThread(0, 0, sweeper, 0, 0, 0); th[n++] = CreateThread(0, 0, sweeper, (void *)7, 0, 0);
    }
    if (quiet) Sleep(seconds * 1000);
    else { DWORD seed = GetTickCount() | 1, end = GetTickCount() + seconds * 1000;
        while (GetTickCount() < end) { Sleep(2700 + rnd(&seed) % 900); round_++; burst = 1; for (t = 0; t < 40; t++) { watch_check(); Sleep(rnd(&seed) % 90); } burst = 0; } }
    stop = 1; if (n) WaitForMultipleObjects(n, th, TRUE, INFINITE);
    for (i = 0; i < pages; i++) check(i, "at the end");
    /* and the memory still takes writes everywhere */
    for (i = 0; i < pages; i++) { version[i]++; fill((ULONG64 *)(base + i * PAGE), i, version[i]); }
    for (i = 0; i < pages; i++) check(i, "after the last writes");
    printf("DONE errors %ld, checks passed %lld, writes %lld, recommits %lld, file reads %lld, watch checks %lld, sweeps %lld in %ld bursts\n", errors, reads_ok, writes, recommits, fileios, watch_checks, sweeps, round_);
    return errors != 0;
}
