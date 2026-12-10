/* A small library that, like the display daemon, finds functions with dlsym. For test/host_hook.c. */
#define _GNU_SOURCE
#include <dlfcn.h>

void *victim_lookup(const char *name)
{
    return dlsym(RTLD_DEFAULT, name);
}
