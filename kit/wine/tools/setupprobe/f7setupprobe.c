/*
 * f7setupprobe: three things a setup program meets, checked in two minutes instead of with the setup:
 * does a 32-bit program's address space look like Windows's, where does Wine keep memory that has
 * no file behind it, and does a binary file opened with "ccs=UTF-8" stay binary?
 *
 * All three were made for the installer hang of 13 Dec 2026 (kit/wine/README.md, patch 0016):
 *
 * 1. FreeArc's search for the largest block it can reserve. unarc.dll (the unpacker behind ISDone
 *    and most repacked installers) runs this loop before it unpacks anything:
 *
 *        size_t a=0, b=UINT_MAX;
 *        while (b-a>1) { free(); size_t c=(a+b)/2; alloc(c); if(p) a=c; else b=c; }
 *
 *    (FreeArc, Environment.cpp, LargestMemoryBlock; alloc is VirtualAlloc(0, c, MEM_RESERVE, ...)).
 *    The first try is 0x7FFFFFFF bytes. No Windows gives a 32-bit program 2 GB in one piece, so
 *    there the try fails, b drops below 2 GB and a+b never overflows again. Where the try succeeds,
 *    a+b overflows 32 bits on every later round, a halves down to 1 and the loop then asks for 0
 *    bytes for ever. The copy here is the same loop with a limit of 200 rounds.
 *
 * 2. An anonymous file mapping (CreateFileMapping on INVALID_HANDLE_VALUE): 64 MB, written to, and
 *    kept open for "/hold N" seconds so that the host side can look at where wineserver keeps it
 *    (ls -l /proc/<wineserver pid>/fd: "/memfd:wine-mapping" is memory, "tmpmap-..." is a file).
 *
 * 3. fopen(path, "wb, ccs=UTF-8"), as one installer's post-processing step writes its work file
 *    (Wine bug 60000, fixed upstream in 11.14): Windows writes the 4 bytes given, Wine before the
 *    fix put a 3-byte UTF-8 mark in front, which breaks whatever reads the file next.
 *
 * Build: i686-w64-mingw32-gcc (or -clang) -O2 -Wall -municode -static f7setupprobe.c -o f7setupprobe.exe
 *        add -Wl,--large-address-aware for the second copy, f7setupprobe-laa.exe
 * Run:   f7setupprobe.exe [/quiet] [/hold N]
 * Exit:  0 all three as on Windows; 2 the search would never end; 1 another difference or failure.
 *        -DF7_NO_BOX leaves the summary box (and user32) out, for running it from a shell.
 *
 * The report goes to the console, to setup-probe.txt next to the program and, in GameNative, to
 * D:\F7\setup-probe.txt (Download/F7).
 */

#include <windows.h>
#include <limits.h>
#include <stdarg.h>
#include <stdio.h>
#include <string.h>
#include <wchar.h>

#define ROUND_LIMIT 200
#define SECTION_MB  64

static FILE *out_files[2];
static char summary[2048];

static void out( const char *fmt, ... )
{
    char buf[1024];
    va_list args;
    int i;

    va_start( args, fmt );
    vsnprintf( buf, sizeof(buf), fmt, args );
    va_end( args );
    fputs( buf, stdout );
    fflush( stdout );
    for (i = 0; i < 2; i++) if (out_files[i]) { fputs( buf, out_files[i] ); fflush( out_files[i] ); }
}

static void sum( const char *fmt, ... )
{
    char buf[512];
    va_list args;

    va_start( args, fmt );
    vsnprintf( buf, sizeof(buf), fmt, args );
    va_end( args );
    out( "%s\n", buf );
    if (strlen( summary ) + strlen( buf ) + 2 < sizeof(summary))
    {
        strcat( summary, buf );
        strcat( summary, "\n" );
    }
}

static void open_reports(void)
{
    WCHAR path[MAX_PATH], *p;

    if (GetModuleFileNameW( NULL, path, MAX_PATH ) && (p = wcsrchr( path, '\\' )) &&
        p + 1 - path + 15 < MAX_PATH)
    {
        wcscpy( p + 1, L"setup-probe.txt" );
        out_files[0] = _wfopen( path, L"w" );
    }
    if (GetFileAttributesW( L"D:\\F7" ) == INVALID_FILE_ATTRIBUTES &&
        GetFileAttributesW( L"D:\\" ) != INVALID_FILE_ATTRIBUTES)
        CreateDirectoryW( L"D:\\F7", NULL );
    if (GetFileAttributesW( L"D:\\F7" ) != INVALID_FILE_ATTRIBUTES)
        out_files[1] = _wfopen( L"D:\\F7\\setup-probe.txt", L"w" );
}

/* the free and reserved pieces of the address space, as VirtualQuery lists them */
static SIZE_T largest_free_region( void **where, SIZE_T *total_free )
{
    MEMORY_BASIC_INFORMATION info;
    SYSTEM_INFO si;
    char *addr, *end;
    SIZE_T best = 0;

    GetSystemInfo( &si );
    addr = si.lpMinimumApplicationAddress;
    end = si.lpMaximumApplicationAddress;
    *where = NULL;
    *total_free = 0;
    while (addr < end && VirtualQuery( addr, &info, sizeof(info) ) == sizeof(info))
    {
        if (info.State == MEM_FREE)
        {
            *total_free += info.RegionSize;
            if (info.RegionSize > best)
            {
                best = info.RegionSize;
                *where = info.BaseAddress;
            }
        }
        if ((char *)info.BaseAddress + info.RegionSize <= addr) break;
        addr = (char *)info.BaseAddress + info.RegionSize;
    }
    return best;
}

/* FreeArc's LargestMemoryBlock, with a limit on the rounds; returns the rounds used, or -1 */
static int freearc_search( SIZE_T *found, int verbose )
{
    void *p = NULL;
    size_t a = 0, b = UINT_MAX, c;
    int rounds = 0;

    while (b - a > 1)
    {
        if (++rounds > ROUND_LIMIT) break;
        VirtualFree( p, 0, MEM_RELEASE );
        p = NULL;
        c = (a + b) / 2;
        p = VirtualAlloc( 0, c, MEM_RESERVE, PAGE_READWRITE );
        if (verbose && rounds <= 40)
            out( "  round %2d: reserve %10lu bytes (0x%08lx): %s%s\n", rounds, (unsigned long)c,
                 (unsigned long)c, p ? "ok" : "refused",
                 (a + b < a) ? "   <- a+b overflowed 32 bits" : "" );
        if (p) a = c; else b = c;
    }
    if (p) VirtualFree( p, 0, MEM_RELEASE );
    *found = a;
    return rounds > ROUND_LIMIT ? -1 : rounds;
}

static int section_test( int hold_seconds )
{
    SIZE_T size = (SIZE_T)SECTION_MB << 20, i;
    HANDLE mapping;
    char *view;
    DWORD t0 = GetTickCount();

    mapping = CreateFileMappingW( INVALID_HANDLE_VALUE, NULL, PAGE_READWRITE, 0, size, NULL );
    if (!mapping)
    {
        sum( "Memory with no file: CreateFileMapping of %d MB FAILED, error %lu", SECTION_MB, GetLastError() );
        return 0;
    }
    view = MapViewOfFile( mapping, FILE_MAP_ALL_ACCESS, 0, 0, 0 );
    if (!view)
    {
        sum( "Memory with no file: MapViewOfFile FAILED, error %lu", GetLastError() );
        CloseHandle( mapping );
        return 0;
    }
    for (i = 0; i < size; i += 4096) view[i] = (char)(i >> 12);
    sum( "Memory with no file: %d MB made and written in %lu ms", SECTION_MB, GetTickCount() - t0 );
    if (hold_seconds > 0)
    {
        out( "Holding it for %d s (process %lu): look at wineserver's /proc/<pid>/fd now.\n",
             hold_seconds, GetCurrentProcessId() );
        Sleep( hold_seconds * 1000 );
    }
    UnmapViewOfFile( view );
    CloseHandle( mapping );
    return 1;
}

/* Wine bug 60000: a file opened "wb, ccs=UTF-8" must hold exactly the bytes written */
static int bom_test(void)
{
    static const unsigned char payload[4] = { 0x00, 0x00, 0x22, 0x74 };
    WCHAR dir[MAX_PATH], path[MAX_PATH];
    unsigned char back[16];
    size_t got = 0;
    FILE *f;

    if (!GetTempPathW( MAX_PATH, dir ) || !GetTempFileNameW( dir, L"f7p", 0, path ))
    {
        sum( "Binary file with ccs=UTF-8: no temporary file, error %lu", GetLastError() );
        return 0;
    }
    if (!(f = _wfopen( path, L"wb, ccs=UTF-8" )))
    {
        sum( "Binary file with ccs=UTF-8: could not be opened for writing" );
        DeleteFileW( path );
        return 0;
    }
    fwrite( payload, 1, sizeof(payload), f );
    fclose( f );
    if ((f = _wfopen( path, L"rb" )))
    {
        got = fread( back, 1, sizeof(back), f );
        fclose( f );
    }
    DeleteFileW( path );
    if (got == sizeof(payload) && !memcmp( back, payload, sizeof(payload) ))
    {
        sum( "Binary file with ccs=UTF-8: holds the 4 bytes written, as on Windows." );
        return 1;
    }
    sum( "Binary file with ccs=UTF-8: holds %u bytes for 4 written%s. An installer step that writes "
         "its work file this way breaks.", (unsigned int)got,
         got == 7 && back[0] == 0xef && back[1] == 0xbb && back[2] == 0xbf ? " (a UTF-8 mark was put in front)" : "" );
    return 0;
}

int wmain( int argc, WCHAR **argv )
{
    IMAGE_NT_HEADERS *nt = (IMAGE_NT_HEADERS *)((char *)GetModuleHandleW( NULL ) +
                           ((IMAGE_DOS_HEADER *)GetModuleHandleW( NULL ))->e_lfanew);
    BOOL laa = (nt->FileHeader.Characteristics & IMAGE_FILE_LARGE_ADDRESS_AWARE) != 0;
    SIZE_T largest, total_free, found = 0;
    MEMORYSTATUSEX mem;
    MEMORYSTATUS mem32;
    char var[64];
    void *where;
    SYSTEM_INFO si;
    int i, rounds, hold = 0, quiet = 0, ok;

    for (i = 1; i < argc; i++)
    {
        if (!_wcsicmp( argv[i], L"/quiet" ) || !_wcsicmp( argv[i], L"--quiet" )) quiet = 1;
        else if ((!_wcsicmp( argv[i], L"/hold" ) || !_wcsicmp( argv[i], L"--hold" )) && i + 1 < argc)
            hold = _wtoi( argv[++i] );
    }
    open_reports();

    GetSystemInfo( &si );
    memset( &mem, 0, sizeof(mem) );
    memset( &mem32, 0, sizeof(mem32) );
    mem.dwLength = sizeof(mem);
    mem32.dwLength = sizeof(mem32);
    GlobalMemoryStatusEx( &mem );
    GlobalMemoryStatus( &mem32 );
    out( "f7setupprobe (%d-bit program, large-address-aware flag %s)\n", (int)sizeof(void *) * 8, laa ? "set" : "not set" );
    if (GetEnvironmentVariableA( "WINE_LARGE_ADDRESS_AWARE", var, sizeof(var) ))
        out( "WINE_LARGE_ADDRESS_AWARE=%s\n", var );
    else
        out( "WINE_LARGE_ADDRESS_AWARE is not set (GameNative's Wine then treats every 32-bit program as large-address-aware)\n" );
    out( "Addresses a program may use: %p to %p\n", si.lpMinimumApplicationAddress, si.lpMaximumApplicationAddress );
    out( "Memory as Windows reports it: %lu MB in all, %lu MB available (GlobalMemoryStatusEx); "
         "%lu MB and %lu MB (GlobalMemoryStatus, what a 32-bit unpacker reads)\n",
         (unsigned long)(mem.ullTotalPhys >> 20), (unsigned long)(mem.ullAvailPhys >> 20),
         (unsigned long)(mem32.dwTotalPhys >> 20), (unsigned long)(mem32.dwAvailPhys >> 20) );

    largest = largest_free_region( &where, &total_free );
    out( "Largest free piece as VirtualQuery shows it: %lu MB at %p (0x%08lx bytes); free in all: %lu MB\n",
         (unsigned long)(largest >> 20), where, (unsigned long)largest, (unsigned long)(total_free >> 20) );

    out( "\nFreeArc's search for the largest block (the loop unarc.dll runs before unpacking):\n" );
    rounds = freearc_search( &found, 1 );
    out( "\n" );
    if (rounds < 0)
        sum( "FreeArc's memory search: NEVER ENDS (stopped here after %d rounds). An installer that unpacks "
             "with unarc.dll hangs at 0%%.", ROUND_LIMIT );
    else
        sum( "FreeArc's memory search: ends after %d rounds with %lu MB, as on Windows.", rounds,
             (unsigned long)(found >> 20) );
    /* the fact behind it, asked directly: VirtualQuery above also counts space Wine keeps apart */
    if ((where = VirtualAlloc( NULL, 0x7fffffff, MEM_RESERVE, PAGE_NOACCESS )))
    {
        VirtualFree( where, 0, MEM_RELEASE );
        sum( "A reservation of 2 GB less one byte: given, at %p. No Windows gives a 32-bit program that.", where );
    }
    else sum( "A reservation of 2 GB less one byte: refused, as on Windows." );

    ok = section_test( hold );
    ok = bom_test() && ok;

    for (i = 0; i < 2; i++) if (out_files[i]) fclose( out_files[i] );
#ifndef F7_NO_BOX
    if (!quiet)
        MessageBoxA( NULL, summary, "F7 setup probe", MB_OK | MB_TOPMOST | MB_SETFOREGROUND |
                     (rounds < 0 || !ok ? MB_ICONWARNING : MB_ICONINFORMATION) );
#else
    (void)quiet;
#endif
    if (rounds < 0) return 2;
    return ok ? 0 : 1;
}
