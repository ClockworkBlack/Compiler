/*
 * F7 frame generation: redirecting one imported function of one loaded library. See f7fg_hook.h.
 * Original code of this project, GPL-3.0-or-later.
 */
#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif
#include "f7fg_hook.h"

#include <link.h>
#include <stdint.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

#if defined(__aarch64__)
#define F7_JUMP_SLOT 1026 /* R_AARCH64_JUMP_SLOT */
#define F7_GLOB_DAT 1025  /* R_AARCH64_GLOB_DAT */
#elif defined(__x86_64__)
#define F7_JUMP_SLOT 7 /* R_X86_64_JUMP_SLOT */
#define F7_GLOB_DAT 6  /* R_X86_64_GLOB_DAT */
#endif

struct request {
    const char *suffix, *symbol;
    void *replacement;
    int changed, failed;
};

#ifdef F7_JUMP_SLOT
static void patch(struct request *q, ElfW(Addr) base, const ElfW(Rela) *rel, size_t bytes, const ElfW(Sym) *symtab, const char *strtab)
{
    size_t i, n = bytes / sizeof(ElfW(Rela));
    long page = sysconf(_SC_PAGESIZE);

    for (i = 0; i < n; i++) {
        unsigned long type = ELF64_R_TYPE(rel[i].r_info);
        void **slot;
        if (type != F7_JUMP_SLOT && type != F7_GLOB_DAT) continue;
        if (strcmp(strtab + symtab[ELF64_R_SYM(rel[i].r_info)].st_name, q->symbol) != 0) continue;
        slot = (void **)(base + rel[i].r_offset);
        /* The slot is read-only once the library is loaded (RELRO); it stays writable afterwards, which is harmless. */
        if (mprotect((void *)((uintptr_t)slot & ~(uintptr_t)(page - 1)), (size_t)page, PROT_READ | PROT_WRITE) != 0) {
            q->failed++;
            continue;
        }
        *slot = q->replacement;
        q->changed++;
    }
}

static int each_library(struct dl_phdr_info *info, size_t size, void *data)
{
    struct request *q = data;
    const char *name = info->dlpi_name;
    const ElfW(Dyn) *dyn = NULL;
    const ElfW(Sym) *symtab = NULL;
    const char *strtab = NULL;
    const ElfW(Rela) *jmprel = NULL, *rela = NULL;
    size_t jmprel_bytes = 0, rela_bytes = 0, name_len, suffix_len;
    ElfW(Addr) base = info->dlpi_addr;
    int i;

    (void)size;
    if (!name) return 0;
    name_len = strlen(name);
    suffix_len = strlen(q->suffix);
    if (name_len < suffix_len || strcmp(name + name_len - suffix_len, q->suffix) != 0) return 0;

    for (i = 0; i < info->dlpi_phnum; i++)
        if (info->dlpi_phdr[i].p_type == PT_DYNAMIC) dyn = (const ElfW(Dyn) *)(base + info->dlpi_phdr[i].p_vaddr);
    if (!dyn) return 0;
/* Android's loader leaves these addresses relative to the library; glibc's makes them absolute in place. */
#define AT(value) ((value) < base ? base + (value) : (value))
    for (; dyn->d_tag != DT_NULL; dyn++) {
        switch (dyn->d_tag) {
        case DT_SYMTAB: symtab = (const ElfW(Sym) *)AT(dyn->d_un.d_ptr); break;
        case DT_STRTAB: strtab = (const char *)AT(dyn->d_un.d_ptr); break;
        case DT_JMPREL: jmprel = (const ElfW(Rela) *)AT(dyn->d_un.d_ptr); break;
        case DT_PLTRELSZ: jmprel_bytes = dyn->d_un.d_val; break;
        case DT_RELA: rela = (const ElfW(Rela) *)AT(dyn->d_un.d_ptr); break;
        case DT_RELASZ: rela_bytes = dyn->d_un.d_val; break;
        default: break;
        }
    }
#undef AT
    if (!symtab || !strtab) return 0;
    if (jmprel) patch(q, base, jmprel, jmprel_bytes, symtab, strtab);
    if (rela) patch(q, base, rela, rela_bytes, symtab, strtab);
    return 0;
}
#endif

int f7fg_hook_import(const char *lib_suffix, const char *symbol, void *replacement)
{
    struct request q = { lib_suffix, symbol, replacement, 0, 0 };
#ifdef F7_JUMP_SLOT
    dl_iterate_phdr(each_library, &q);
#endif
    return q.failed && !q.changed ? -1 : q.changed;
}
