/*
 * f7-maplimit: how many memory maps may one process hold on this phone?
 *
 * Android lets neither apps nor, on a user build, adb shell read
 * /proc/sys/vm/max_map_count, so this program finds the limit by reaching it.
 * It reserves one range with no access and gives every other page read
 * access. Each step splits the range and adds maps, until the kernel refuses
 * with ENOMEM. It then counts its own lines in /proc/self/maps and leaves out
 * the lines that are not maps: "[page size compat]", which Android kernels
 * print for 16 KB-aligned libraries, and "[vsyscall]" on x86-64 PCs. Last, it
 * frees everything.
 *
 * On Linux 6.6 a split is refused once the process holds vm.max_map_count
 * maps (split_vma: map_count >= sysctl_max_map_count), so the count at the
 * refusal is the limit itself. A new mmap is refused only above the limit
 * (do_mmap: map_count > sysctl_max_map_count), so one more map fits that way;
 * the program checks that too.
 *
 * No root. It runs in its own process, so no other app loses anything.
 * Build and use: README.md next to this file.
 */
#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/utsname.h>
#include <unistd.h>

#define VERSION 1
#define PAD_MARK "[page size compat]"   /* Android: printed, not a map */
#define GATE_MARK "[vsyscall]"          /* x86-64: the gate page, not counted either */

static char buf[1 << 20];        /* static, so counting at the limit needs no new map */

struct count { long lines, pads, gate; };

static int ends_with(const char *tail, size_t tl, const char *mark)
{
    size_t ml = strlen(mark);
    return tl >= ml && memcmp(tail + tl - ml, mark, ml) == 0;
}

/* Lines of /proc/self/maps; how many are "[page size compat]" lines; how many "[vsyscall]". */
static int count_maps(struct count *c)
{
    char tail[sizeof(PAD_MARK)];  /* the last bytes of the current line */
    size_t tl = 0, ml = strlen(PAD_MARK);
    ssize_t n;
    int fd = open("/proc/self/maps", O_RDONLY | O_CLOEXEC);
    if (fd < 0)
        return -1;
    c->lines = c->pads = c->gate = 0;
    memset(tail, 0, sizeof(tail));
    while ((n = read(fd, buf, sizeof(buf))) > 0) {
        for (ssize_t i = 0; i < n; i++) {
            char ch = buf[i];
            if (ch == '\n') {
                c->lines++;
                if (ends_with(tail, tl, PAD_MARK))
                    c->pads++;
                else if (ends_with(tail, tl, GATE_MARK))
                    c->gate++;
                tl = 0;
            } else if (tl < ml) {
                tail[tl++] = ch;
            } else {
                memmove(tail, tail + 1, ml - 1);
                tail[ml - 1] = ch;
            }
        }
    }
    close(fd);
    return n < 0 ? -1 : 0;
}

static long maps_of(const struct count *c) { return c->lines - c->pads - c->gate; }

static void out(const char *s) { (void)!write(1, s, strlen(s)); }

int main(int argc, char **argv)
{
    long cap = 4L << 20;          /* stop after this many maps: "at least" */
    char line[512];
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--max") && i + 1 < argc) {
            cap = atol(argv[++i]);
        } else {
            out("usage: f7-maplimit [--max MAPS]\n"
                "Finds how many memory maps one process may hold (vm.max_map_count), without root.\n");
            return 2;
        }
    }
    if (cap < 64)
        cap = 64;

    long page = sysconf(_SC_PAGESIZE);
    struct utsname u;
    snprintf(line, sizeof line, "f7-maplimit %d\nkernel=%s\npage_size=%ld\n", VERSION,
             uname(&u) == 0 ? u.release : "unknown", page);
    out(line);

    /* 1. The sysctl itself, where this process may read it. */
    long sysctl = -1;
    int fd = open("/proc/sys/vm/max_map_count", O_RDONLY | O_CLOEXEC);
    if (fd >= 0) {
        char t[32] = {0};
        ssize_t n = read(fd, t, sizeof t - 1);
        close(fd);
        if (n > 0)
            sysctl = atol(t);
    }
    if (sysctl >= 0)
        snprintf(line, sizeof line, "sysctl=%ld\n", sysctl);
    else
        snprintf(line, sizeof line, "sysctl=unreadable errno=%d (%s)\n", errno, strerror(errno));
    out(line);

    /* 2. Where we start. */
    struct count c0, c1, c2;
    if (count_maps(&c0) != 0) {
        snprintf(line, sizeof line, "error=cannot read /proc/self/maps (%s)\n", strerror(errno));
        out(line);
        return 1;
    }
    snprintf(line, sizeof line, "baseline_lines=%ld pad_lines=%ld gate_lines=%ld baseline_maps=%ld\n",
             c0.lines, c0.pads, c0.gate, maps_of(&c0));
    out(line);

    /* 3. One range with no access, two pages per map we may add. */
    size_t pages = (size_t)(2 * cap + 4);
    char *base = MAP_FAILED;
    while (pages > 256) {
        base = mmap(NULL, pages * (size_t)page, PROT_NONE,
                    MAP_PRIVATE | MAP_ANONYMOUS | MAP_NORESERVE, -1, 0);
        if (base != MAP_FAILED)
            break;
        pages /= 2;               /* not enough address space: ask for less */
    }
    if (base == MAP_FAILED) {
        snprintf(line, sizeof line, "error=cannot reserve address space (%s)\n", strerror(errno));
        out(line);
        return 1;
    }
    /* A free spot for step 5, found after the range so the range cannot take it. Nothing maps
     * memory between here and step 5: the loop only splits the range, and counting reads into buf. */
    char *spot = mmap(NULL, 16 * (size_t)page, PROT_NONE, MAP_PRIVATE | MAP_ANONYMOUS | MAP_NORESERVE, -1, 0);
    if (spot != MAP_FAILED)
        munmap(spot, 16 * (size_t)page);

    /* 4. Read access for pages 1, 3, 5, ...: each step splits the range. */
    long splits = 0;
    int err = 0;
    for (size_t p = 1; p + 2 < pages; p += 2) {
        if (maps_of(&c0) + 1 + 2 * splits >= cap) {
            err = -1;             /* the --max cap, not the kernel */
            break;
        }
        if (mprotect(base + p * (size_t)page, (size_t)page, PROT_READ) != 0) {
            err = errno;
            break;
        }
        splits++;
    }
    if (err == 0)
        err = -2;                 /* the range ran out first */
    count_maps(&c1);
    long at_stop = maps_of(&c1);

    /* 5. At the refusal, does a new mmap still fit? Pages two apart in a free
     * spot, so none can merge with another map. (Linux 6.6: exactly one fits.) */
    long extra = 0;
    int extra_ok = 0;             /* 1: the last attempt was refused with ENOMEM, so extra is the answer */
    void *more[4];
    if (err == ENOMEM && spot != MAP_FAILED) {
        for (int k = 0; k < 4; k++) {
            char *want = spot + (size_t)(2 * k + 1) * (size_t)page;
            more[k] = mmap(want, (size_t)page, PROT_READ,
                           MAP_PRIVATE | MAP_ANONYMOUS | MAP_FIXED_NOREPLACE, -1, 0);
            if (more[k] == MAP_FAILED) {
                extra_ok = errno == ENOMEM;
                break;
            }
            if (more[k] != want) {    /* an old kernel took the address as a hint */
                munmap(more[k], (size_t)page);
                break;
            }
            extra++;
        }
    }
    count_maps(&c2);
    long peak = maps_of(&c2);
    for (long k = 0; k < extra; k++)
        munmap(more[k], (size_t)page);
    munmap(base, pages * (size_t)page);

    /* 6. The answer. */
    snprintf(line, sizeof line, "splits=%ld stopped=%s\n", splits,
             err == ENOMEM ? "ENOMEM" : err == -1 ? "cap" : err == -2 ? "range" : strerror(err));
    out(line);
    snprintf(line, sizeof line, "maps_at_stop=%ld lines_at_stop=%ld pad_lines=%ld gate_lines=%ld\n",
             at_stop, c1.lines, c1.pads, c1.gate);
    out(line);
    if (err == ENOMEM) {
        if (extra_ok)
            snprintf(line, sizeof line, "mmap_after_refusal=%ld peak_maps=%ld\n", extra, peak);
        else
            snprintf(line, sizeof line, "mmap_after_refusal=unknown peak_maps=%ld\n", peak);
        out(line);
        snprintf(line, sizeof line, "limit=%ld\n", at_stop);
        out(line);
        snprintf(line, sizeof line,
                 "In words: one process on this device may hold %ld memory maps%s. "
                 "This program's own /proc/self/maps has %ld line(s) that are not maps, "
                 "so a count of lines reads that much high.\n",
                 at_stop, sysctl == at_stop ? " (vm.max_map_count says the same)" :
                 sysctl >= 0 ? " (vm.max_map_count says otherwise: see README)" : "",
                 c1.pads + c1.gate);
        out(line);
        return 0;
    }
    snprintf(line, sizeof line, "limit=at_least_%ld\n"
             "In words: the probe stopped at %ld maps without a refusal; the limit is higher.\n",
             at_stop, at_stop);
    out(line);
    return 0;
}
