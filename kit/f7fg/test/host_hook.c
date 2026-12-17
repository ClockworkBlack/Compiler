/* Tests f7fg_hook_import on a desktop: the victim library's dlsym is redirected, this program's own is not. */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <string.h>

#include "../src/f7fg_hook.h"

static int calls;

static void *my_dlsym(void *handle, const char *name)
{
    calls++;
    if (!strcmp(name, "f7-test")) return (void *)0x1234;
    return dlsym(handle, name);
}

int main(int argc, char **argv)
{
    void *lib = dlopen(argc > 1 ? argv[1] : "./libvictim.so", RTLD_NOW);
    void *(*lookup)(const char *);
    int n;

    if (!lib) { printf("FAIL cannot load the victim library: %s\n", dlerror()); return 1; }
    lookup = (void *(*)(const char *))dlsym(lib, "victim_lookup");
    if (!lookup || !lookup("puts") || lookup("f7-test")) { printf("FAIL the victim does not behave before the hook\n"); return 1; }

    n = f7fg_hook_import("libvictim.so", "dlsym", (void *)my_dlsym);
    if (n < 1) { printf("FAIL no import slot changed (%d)\n", n); return 1; }
    if (lookup("f7-test") != (void *)0x1234) { printf("FAIL the victim's dlsym was not redirected\n"); return 1; }
    if (lookup("puts") != dlsym(RTLD_DEFAULT, "puts")) { printf("FAIL other look-ups changed\n"); return 1; }
    if (calls != 2) { printf("FAIL expected 2 redirected calls, saw %d\n", calls); return 1; }
    if (dlsym(RTLD_DEFAULT, "f7-test")) { printf("FAIL this program's own dlsym changed\n"); return 1; }
    if (f7fg_hook_import("libnot-there.so", "dlsym", (void *)my_dlsym) != 0) { printf("FAIL a missing library should change nothing\n"); return 1; }
    if (f7fg_hook_import("libvictim.so", "no_such_import", (void *)my_dlsym) != 0) { printf("FAIL a missing import should change nothing\n"); return 1; }
    printf("ok   the victim's dlsym import goes to the stand-in (%d slot), nothing else changed\n", n);
    return 0;
}
