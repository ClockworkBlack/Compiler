/* push a process's memory in [base, base+size) out to swap, again and again: pageout PID HEXBASE MB EVERY_MS SECONDS */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <time.h>
#include <sys/uio.h>
#include <sys/syscall.h>
#include <sys/mman.h>
#include <signal.h>
int main(int c, char **v)
{
    int fd = syscall(SYS_pidfd_open, atoi(v[1]), 0);
    char *base = (char *)strtoull(v[2], 0, 16);
    size_t size = (size_t)atoi(v[3]) << 20, pos; time_t end = time(0) + atoi(v[5]);
    if (fd < 0) { perror("pidfd"); return 1; }
    while (time(0) < end) {
        for (pos = 0; pos < size; pos += 0x100000) {
            struct iovec io = { base + pos, 0x100000 };
            if (syscall(SYS_process_madvise, fd, &io, 1, MADV_PAGEOUT, 0) == -1 && kill(atoi(v[1]), 0)) return 0;
        }
        usleep(atoi(v[4]) * 1000);
    }
    return 0;
}
