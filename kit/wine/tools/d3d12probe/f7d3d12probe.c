/*
 * f7d3d12probe: what DirectX 12 a Wine container really offers.
 *
 * Written for GTA V Enhanced on GameNative (Galaxy Z Fold 7), usable for any DirectX 12 game.
 * It loads the container's d3d12.dll (vkd3d-proton under GameNative's VKD3D setting) and
 * dxgi.dll, and reports:
 *
 * - the adapter DXGI reports, with its video memory;
 * - which Direct3D feature levels a device can be created at, the highest shader model, the
 *   feature tiers (tiled resources, binding, rasterizer-ordered views, ray tracing, mesh
 *   shaders and more) and whether a tiled (reserved) resource can really be created;
 * - the same again with VKD3D_FEATURE_LEVEL and VKD3D_SHADER_MODEL removed, when the
 *   container sets them: vkd3d-proton raises its reported abilities to match a forced
 *   feature level, so only the second pass shows what the GPU and driver themselves support;
 * - (version 2) whether the GPU can read and write the program's own memory, the single-copy
 *   path a runtime on unified memory would use (ID3D12Device3::OpenExistingHeapFromAddress);
 * - a present test: a window, a flip-model swap chain on a D3D12 queue, and three seconds
 *   of cleared frames, so a broken swap chain shows up before a game download does;
 * - the CPU features the emulator exposes (AVX, AVX2 and others) and the memory Windows sees.
 *
 * The report goes to d3d12-probe.txt next to the program and to D:\F7\d3d12-probe.txt (the
 * F7 folder in Android's Download folder under GameNative), and a summary is shown at the
 * end. "f7d3d12probe.exe /quiet" skips the window and the summary box.
 *
 * Only Win32 and COM calls through each interface's documented method order are used, so it
 * builds with any MinGW-w64 and needs no Windows SDK. Original code of the Compiler kit.
 *
 * Copyright 2026 The Compiler project authors. LGPL 2.1 or later, as Wine.
 */

#define WIN32_LEAN_AND_MEAN
#define _WIN32_WINNT 0x0A00
#include <windows.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <wchar.h>
#include <intrin.h>

#define PROBE_VERSION "3"
#define COUNTOF(a) (sizeof(a) / sizeof((a)[0]))

/* ---- output ---- */

static FILE *out_files[2];
static WCHAR report_paths[2][MAX_PATH];
static char summary[4096];
static const char *stage = "start";
static BOOL quiet;

static void say( const char *format, ... )
{
    va_list args;
    int i;

    for (i = 0; i < 2; i++)
    {
        if (!out_files[i]) continue;
        va_start( args, format );
        vfprintf( out_files[i], format, args );
        va_end( args );
        fflush( out_files[i] );
    }
}

static void sum( const char *format, ... )
{
    size_t len = strlen( summary );
    va_list args;

    va_start( args, format );
    vsnprintf( summary + len, sizeof(summary) - len, format, args );
    va_end( args );
}

static void open_reports(void)
{
    WCHAR exe[MAX_PATH], *slash;
    DWORD attr;

    if (GetModuleFileNameW( NULL, exe, MAX_PATH ) && (slash = wcsrchr( exe, '\\' )))
    {
        slash[1] = 0;
        swprintf( report_paths[0], MAX_PATH, L"%lsd3d12-probe.txt", exe );
        out_files[0] = _wfopen( report_paths[0], L"w" );
    }
    attr = GetFileAttributesW( L"D:\\F7" );
    if (attr == INVALID_FILE_ATTRIBUTES && GetFileAttributesW( L"D:\\" ) != INVALID_FILE_ATTRIBUTES &&
        CreateDirectoryW( L"D:\\F7", NULL ))
        attr = FILE_ATTRIBUTE_DIRECTORY;
    if (attr != INVALID_FILE_ATTRIBUTES && (attr & FILE_ATTRIBUTE_DIRECTORY))
    {
        wcscpy( report_paths[1], L"D:\\F7\\d3d12-probe.txt" );
        if (!out_files[0] || _wcsicmp( report_paths[0], report_paths[1] ))
            out_files[1] = _wfopen( report_paths[1], L"w" );
    }
}

static void show_summary( UINT icon )
{
    WCHAR text[4096];

    if (quiet) return;
    MultiByteToWideChar( CP_UTF8, 0, summary, -1, text, COUNTOF(text) );
    MessageBoxW( NULL, text, L"F7 DirectX 12 probe", MB_OK | icon | MB_TOPMOST | MB_SETFOREGROUND );
}

static LONG WINAPI crash_filter( EXCEPTION_POINTERS *info )
{
    DWORD code = info->ExceptionRecord->ExceptionCode;
    void *address = info->ExceptionRecord->ExceptionAddress;
    HMODULE module = NULL;
    WCHAR name[MAX_PATH] = L"?";

    GetModuleHandleExW( GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS | GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT,
                        address, &module );
    if (module) GetModuleFileNameW( module, name, MAX_PATH );
    say( "\nCRASH during \"%s\": exception 0x%08lx at %p in %ls\n", stage, code, address, name );
    sum( "\nThe probe crashed during \"%s\" (exception 0x%08lx in %ls). That is a finding too: "
         "send d3d12-probe.txt.\n", stage, code, name );
    show_summary( MB_ICONERROR );
    ExitProcess( 3 );
    return EXCEPTION_EXECUTE_HANDLER;
}

/* ---- COM by method index (the order each interface's IDL gives) ---- */

#define VTBL(obj) (*(void ***)(obj))
#define METHOD(obj, index, type) ((type)VTBL(obj)[index])

static ULONG release( void *obj )
{
    return obj ? METHOD( obj, 2, ULONG (WINAPI *)(void *) )( obj ) : 0;
}

static HRESULT query( void *obj, const GUID *iid, void **out )
{
    *out = NULL;
    return METHOD( obj, 0, HRESULT (WINAPI *)(void *, const GUID *, void **) )( obj, iid, out );
}

static const GUID IID_IDXGIFactory1_ = {0x770aae78, 0xf26f, 0x4dba, {0xa8, 0x29, 0x25, 0x3c, 0x83, 0xd1, 0xb3, 0x87}};
static const GUID IID_IDXGIFactory2_ = {0x50c83a1c, 0xe072, 0x4c48, {0x87, 0xb0, 0x36, 0x30, 0xfa, 0x36, 0xa6, 0xd0}};
static const GUID IID_IDXGIAdapter3_ = {0x645967a4, 0x1392, 0x4310, {0xa7, 0x98, 0x80, 0x53, 0xce, 0x3e, 0x93, 0xfd}};
static const GUID IID_IDXGISwapChain3_ = {0x94d99bdb, 0xf1f8, 0x4ab0, {0xb2, 0x36, 0x7d, 0xa0, 0x17, 0x0e, 0xda, 0xb1}};
static const GUID IID_ID3D12Device_ = {0x189819f1, 0x1db6, 0x4b57, {0xbe, 0x54, 0x18, 0x21, 0x33, 0x9b, 0x85, 0xf7}};
static const GUID IID_ID3D12CommandQueue_ = {0x0ec870a6, 0x5d7e, 0x4c22, {0x8c, 0xfc, 0x5b, 0xaa, 0xe0, 0x76, 0x16, 0xed}};
static const GUID IID_ID3D12CommandAllocator_ = {0x6102dee4, 0xaf59, 0x4b09, {0xb9, 0x99, 0xb4, 0x4d, 0x73, 0xf0, 0x9b, 0x24}};
static const GUID IID_ID3D12GraphicsCommandList_ = {0x5b160d0f, 0xac1b, 0x4185, {0x8b, 0xa8, 0xb3, 0xae, 0x42, 0xa5, 0xa4, 0x55}};
static const GUID IID_ID3D12DescriptorHeap_ = {0x8efb471d, 0x616c, 0x4f49, {0x90, 0xf7, 0x12, 0x7b, 0xb7, 0x63, 0xfa, 0x51}};
static const GUID IID_ID3D12Fence_ = {0x0a753dcf, 0xc4d8, 0x4b91, {0xad, 0xf6, 0xbe, 0x5a, 0x60, 0xd9, 0x5a, 0x76}};
static const GUID IID_ID3D12Resource_ = {0x696442be, 0xa72e, 0x4059, {0xbc, 0x79, 0x5b, 0x5c, 0x98, 0x04, 0x0f, 0xad}};
static const GUID IID_ID3D12Device3_ = {0x81dadc15, 0x2bad, 0x4392, {0x93, 0xc5, 0x10, 0x13, 0x45, 0xc4, 0xaa, 0x98}};
static const GUID IID_ID3D12Device13_ = {0x14eecffc, 0x4df8, 0x40f7, {0xa1, 0x18, 0x5c, 0x81, 0x6f, 0x45, 0x69, 0x5e}};
static const GUID IID_ID3D12Heap_ = {0x6b3b2502, 0x6e51, 0x45b3, {0x90, 0xee, 0x98, 0x84, 0x26, 0x5e, 0x8d, 0xf3}};
static const GUID IID_ID3D12SDKConfiguration_ = {0xe9eb5314, 0x33aa, 0x42b2, {0xa7, 0x18, 0xd7, 0x7f, 0x58, 0xb1, 0xf1, 0xc7}};
static const GUID CLSID_D3D12SDKConfiguration_ = {0x7cda6aca, 0xa03e, 0x49c8, {0x94, 0x58, 0x03, 0x34, 0xd2, 0x0e, 0x07, 0xce}};

/* ---- the structures used, as d3d12.idl and dxgi1_2.idl define them ---- */

typedef struct { UINT Count, Quality; } F7_SAMPLE_DESC;

typedef struct
{
    WCHAR Description[128];
    UINT VendorId, DeviceId, SubSysId, Revision;
    SIZE_T DedicatedVideoMemory, DedicatedSystemMemory, SharedSystemMemory;
    LUID AdapterLuid;
    UINT Flags;
} F7_ADAPTER_DESC1;

typedef struct { UINT64 Budget, CurrentUsage, AvailableForReservation, CurrentReservation; } F7_VIDEO_MEMORY_INFO;

typedef struct
{
    BOOL DoublePrecisionFloatShaderOps, OutputMergerLogicOp;
    int MinPrecisionSupport, TiledResourcesTier, ResourceBindingTier;
    BOOL PSSpecifiedStencilRefSupported, TypedUAVLoadAdditionalFormats, ROVsSupported;
    int ConservativeRasterizationTier;
    UINT MaxGPUVirtualAddressBitsPerResource;
    BOOL StandardSwizzle64KBSupported;
    int CrossNodeSharingTier;
    BOOL CrossAdapterRowMajorTextureSupported, VPAndRTArrayIndexFromAnyShaderFeedingRasterizerSupportedWithoutGSEmulation;
    int ResourceHeapTier;
} F7_OPTIONS;
typedef struct { BOOL WaveOps; UINT WaveLaneCountMin, WaveLaneCountMax, TotalLaneCount; BOOL ExpandedComputeResourceStates, Int64ShaderOps; } F7_OPTIONS1;
typedef struct { BOOL DepthBoundsTestSupported; int ProgrammableSamplePositionsTier; } F7_OPTIONS2;
typedef struct { BOOL CopyQueueTimestampQueriesSupported, CastingFullyTypedFormatSupported; int WriteBufferImmediateSupportFlags, ViewInstancingTier; BOOL BarycentricsSupported; } F7_OPTIONS3;
typedef struct { BOOL MSAA64KBAlignedTextureSupported; int SharedResourceCompatibilityTier; BOOL Native16BitShaderOpsSupported; } F7_OPTIONS4;
typedef struct { BOOL SRVOnlyTiledResourceTier3; int RenderPassesTier, RaytracingTier; } F7_OPTIONS5;
typedef struct { BOOL AdditionalShadingRatesSupported, PerPrimitiveShadingRateSupportedWithViewportIndexing; int VariableShadingRateTier; UINT ShadingRateImageTileSize; BOOL BackgroundProcessingSupported; } F7_OPTIONS6;
typedef struct { int MeshShaderTier, SamplerFeedbackTier; } F7_OPTIONS7;
typedef struct { int MSPrimitivesPipelineStatisticIncludesCulledPrimitives; BOOL EnhancedBarriersSupported, RelaxedFormatCastingSupported; } F7_OPTIONS12;
typedef struct { UINT NodeIndex; BOOL TileBasedRenderer, UMA, CacheCoherentUMA, IsolatedMMU; } F7_ARCHITECTURE1;
typedef struct { UINT MaxGPUVirtualAddressBitsPerResource, MaxGPUVirtualAddressBitsPerProcess; } F7_GPU_VA;
typedef struct { int HighestShaderModel; } F7_SHADER_MODEL;
typedef struct { int HighestVersion; } F7_ROOT_SIGNATURE;
typedef struct { UINT NumFeatureLevels; const int *pFeatureLevelsRequested; int MaxSupportedFeatureLevel; } F7_FEATURE_LEVELS;

typedef struct { int Type, Priority, Flags; UINT NodeMask; } F7_COMMAND_QUEUE_DESC;
typedef struct { int Type; UINT NumDescriptors; int Flags; UINT NodeMask; } F7_DESCRIPTOR_HEAP_DESC;
typedef struct { SIZE_T ptr; } F7_CPU_HANDLE;
typedef struct { int Type, CPUPageProperty, MemoryPoolPreference; UINT CreationNodeMask, VisibleNodeMask; } F7_HEAP_PROPERTIES;
typedef struct
{
    int Dimension;
    UINT64 Alignment, Width;
    UINT Height;
    UINT16 DepthOrArraySize, MipLevels;
    int Format;
    F7_SAMPLE_DESC SampleDesc;
    int Layout, Flags;
} F7_RESOURCE_DESC;
typedef struct
{
    int Type, Flags;
    union
    {
        struct { void *pResource; UINT Subresource; int StateBefore, StateAfter; } Transition;
        struct { void *pResourceBefore, *pResourceAfter; } Aliasing;
    } u;
} F7_RESOURCE_BARRIER;
typedef struct
{
    UINT Width, Height;
    int Format;
    BOOL Stereo;
    F7_SAMPLE_DESC SampleDesc;
    UINT BufferUsage, BufferCount;
    int Scaling, SwapEffect, AlphaMode;
    UINT Flags;
} F7_SWAP_CHAIN_DESC1;

enum
{
    FEATURE_OPTIONS = 0, FEATURE_FEATURE_LEVELS = 2, FEATURE_GPU_VA = 6, FEATURE_SHADER_MODEL = 7,
    FEATURE_OPTIONS1 = 8, FEATURE_ROOT_SIGNATURE = 12, FEATURE_ARCHITECTURE1 = 16, FEATURE_OPTIONS2 = 18,
    FEATURE_OPTIONS3 = 21, FEATURE_OPTIONS4 = 23, FEATURE_OPTIONS5 = 27, FEATURE_OPTIONS6 = 30,
    FEATURE_OPTIONS7 = 32, FEATURE_OPTIONS12 = 41,
};

#define FL_11_0 0xb000
#define FL_11_1 0xb100
#define FL_12_0 0xc000
#define FL_12_1 0xc100
#define FL_12_2 0xc200
#define FORMAT_R8G8B8A8_UNORM 28

/* ID3D12Device methods */
#define DEV_CreateCommandQueue(d, desc, out) METHOD(d, 8, HRESULT (WINAPI *)(void *, const F7_COMMAND_QUEUE_DESC *, const GUID *, void **))(d, desc, &IID_ID3D12CommandQueue_, out)
#define DEV_CreateCommandAllocator(d, type, out) METHOD(d, 9, HRESULT (WINAPI *)(void *, int, const GUID *, void **))(d, type, &IID_ID3D12CommandAllocator_, out)
#define DEV_CreateCommandList(d, alloc, out) METHOD(d, 12, HRESULT (WINAPI *)(void *, UINT, int, void *, void *, const GUID *, void **))(d, 0, 0, alloc, NULL, &IID_ID3D12GraphicsCommandList_, out)
#define DEV_CheckFeatureSupport(d, feature, data, size) METHOD(d, 13, HRESULT (WINAPI *)(void *, int, void *, UINT))(d, feature, data, size)
#define DEV_CreateDescriptorHeap(d, desc, out) METHOD(d, 14, HRESULT (WINAPI *)(void *, const F7_DESCRIPTOR_HEAP_DESC *, const GUID *, void **))(d, desc, &IID_ID3D12DescriptorHeap_, out)
#define DEV_GetDescriptorHandleIncrementSize(d, type) METHOD(d, 15, UINT (WINAPI *)(void *, int))(d, type)
#define DEV_CreateRenderTargetView(d, res, handle) METHOD(d, 20, void (WINAPI *)(void *, void *, const void *, F7_CPU_HANDLE))(d, res, NULL, handle)
#define DEV_CreateCommittedResource(d, heap, desc, state, out) METHOD(d, 27, HRESULT (WINAPI *)(void *, const F7_HEAP_PROPERTIES *, int, const F7_RESOURCE_DESC *, int, const void *, const GUID *, void **))(d, heap, 0, desc, state, NULL, &IID_ID3D12Resource_, out)
#define DEV_CreatePlacedResource(d, heap, offset, desc, state, out) METHOD(d, 29, HRESULT (WINAPI *)(void *, void *, UINT64, const F7_RESOURCE_DESC *, int, const void *, const GUID *, void **))(d, heap, offset, desc, state, NULL, &IID_ID3D12Resource_, out)
/* ID3D12Device3::OpenExistingHeapFromAddress is method 48 */
#define DEV3_OpenExistingHeapFromAddress(d, address, out) METHOD(d, 48, HRESULT (WINAPI *)(void *, const void *, const GUID *, void **))(d, address, &IID_ID3D12Heap_, out)
/* ID3D12Device13::OpenExistingHeapFromAddress1 is method 81: a heap over part of an allocation */
#define DEV13_OpenExistingHeapFromAddress1(d, address, size, out) METHOD(d, 81, HRESULT (WINAPI *)(void *, const void *, SIZE_T, const GUID *, void **))(d, address, size, &IID_ID3D12Heap_, out)
#define DEV_CreateReservedResource(d, desc, state, out) METHOD(d, 30, HRESULT (WINAPI *)(void *, const F7_RESOURCE_DESC *, int, const void *, const GUID *, void **))(d, desc, state, NULL, &IID_ID3D12Resource_, out)
#define DEV_CreateFence(d, out) METHOD(d, 36, HRESULT (WINAPI *)(void *, UINT64, int, const GUID *, void **))(d, 0, 0, &IID_ID3D12Fence_, out)
#define DEV_GetDeviceRemovedReason(d) METHOD(d, 37, HRESULT (WINAPI *)(void *))(d)

typedef HRESULT (WINAPI *PFN_CREATE_DEVICE)(void *, int, const GUID *, void **);
typedef HRESULT (WINAPI *PFN_GET_INTERFACE)(const GUID *, const GUID *, void **);
typedef HRESULT (WINAPI *PFN_CREATE_FACTORY2)(UINT, const GUID *, void **);
typedef HRESULT (WINAPI *PFN_CREATE_FACTORY1)(const GUID *, void **);

static PFN_CREATE_DEVICE create_device;

/* ---- helpers ---- */

static const char *fl_name( int fl )
{
    switch (fl)
    {
    case FL_11_0: return "11_0";
    case FL_11_1: return "11_1";
    case FL_12_0: return "12_0";
    case FL_12_1: return "12_1";
    case FL_12_2: return "12_2";
    case 0: return "none";
    default: return "?";
    }
}

static const char *yes( BOOL b ) { return b ? "yes" : "no"; }

static void module_line( const char *label, HMODULE module )
{
    static const char builtin[] = "Wine builtin DLL";
    WCHAR path[MAX_PATH] = L"";
    const char *kind = "native";

    if (!module)
    {
        say( "  %-12s not loaded\n", label );
        return;
    }
    GetModuleFileNameW( module, path, MAX_PATH );
    if (!memcmp( (const char *)module + 0x40, builtin, sizeof(builtin) )) kind = "Wine builtin";
    say( "  %-12s %ls (%s)\n", label, path, kind );
}

/* ---- system ---- */

static BOOL cpu_avx, cpu_avx2;

static void report_system(void)
{
    typedef LONG (WINAPI *PFN_RTLGETVERSION)(OSVERSIONINFOW *);
    typedef const char * (CDECL *PFN_WINE_VERSION)(void);
    typedef BOOL (WINAPI *PFN_ISWOW64PROCESS2)(HANDLE, USHORT *, USHORT *);
    HMODULE ntdll = GetModuleHandleW( L"ntdll.dll" ), kernel32 = GetModuleHandleW( L"kernel32.dll" );
    PFN_RTLGETVERSION rtl_get_version = ntdll ? (PFN_RTLGETVERSION)(void *)GetProcAddress( ntdll, "RtlGetVersion" ) : NULL;
    PFN_WINE_VERSION wine_version = ntdll ? (PFN_WINE_VERSION)(void *)GetProcAddress( ntdll, "wine_get_version" ) : NULL;
    PFN_ISWOW64PROCESS2 is_wow64_2 = kernel32 ? (PFN_ISWOW64PROCESS2)(void *)GetProcAddress( kernel32, "IsWow64Process2" ) : NULL;
    OSVERSIONINFOW os = { sizeof(os) };
    MEMORYSTATUSEX mem = { sizeof(mem) };
    USHORT process_machine = 0, native_machine = 0;
    int regs[4], max_leaf, max_ext;
    char vendor[13] = "", brand[49] = "";
    unsigned int xcr0 = 0;
    BOOL osxsave, ymm;
    SYSTEMTIME now;

    GetLocalTime( &now );
    say( "f7d3d12probe %s, %04u-%02u-%02u %02u:%02u\n\n", PROBE_VERSION, now.wYear, now.wMonth, now.wDay,
         now.wHour, now.wMinute );
    say( "System\n" );
    if (rtl_get_version && !rtl_get_version( &os ))
        say( "  Windows reported: %lu.%lu build %lu\n", os.dwMajorVersion, os.dwMinorVersion, os.dwBuildNumber );
    if (wine_version) say( "  Wine: %s\n", wine_version() );
    if (is_wow64_2 && is_wow64_2( GetCurrentProcess(), &process_machine, &native_machine ))
        say( "  Machine: 0x%04x (this process 0x%04x: x86-64 code, run by the emulator on ARM64)\n",
             native_machine, process_machine );
    GlobalMemoryStatusEx( &mem );
    say( "  Memory: %llu MB total, %llu MB free\n", mem.ullTotalPhys >> 20, mem.ullAvailPhys >> 20 );
    say( "  Processors: %lu\n", GetActiveProcessorCount( ALL_PROCESSOR_GROUPS ) );

    __cpuid( regs, 0 );
    max_leaf = regs[0];
    memcpy( vendor, &regs[1], 4 );
    memcpy( vendor + 4, &regs[3], 4 );
    memcpy( vendor + 8, &regs[2], 4 );
    __cpuid( regs, 0x80000000 );
    max_ext = regs[0];
    if ((unsigned int)max_ext >= 0x80000004)
    {
        int words[12];

        __cpuid( words, 0x80000002 );
        __cpuid( words + 4, 0x80000003 );
        __cpuid( words + 8, 0x80000004 );
        memcpy( brand, words, 48 );
        brand[48] = 0;
    }
    say( "  CPU as the emulator presents it: %s \"%s\"\n", vendor, brand );
    if (max_leaf >= 1)
    {
        int ecx, edx, ebx7 = 0;

        __cpuid( regs, 1 );
        ecx = regs[2];
        edx = regs[3];
        osxsave = (ecx >> 27) & 1;
        if (osxsave)
        {
            unsigned int eax_r, edx_r;
            __asm__ __volatile__( "xgetbv" : "=a"(eax_r), "=d"(edx_r) : "c"(0) );
            xcr0 = eax_r;
        }
        ymm = osxsave && (xcr0 & 6) == 6;
        if (max_leaf >= 7)
        {
            __cpuidex( regs, 7, 0 );
            ebx7 = regs[1];
        }
        cpu_avx = ((ecx >> 28) & 1) && ymm;
        cpu_avx2 = cpu_avx && ((ebx7 >> 5) & 1);
        say( "  CPU features: SSE2 %s, SSE3 %s, SSSE3 %s, SSE4.1 %s, SSE4.2 %s, POPCNT %s, AES %s, F16C %s, FMA %s\n",
             yes( (edx >> 26) & 1 ), yes( ecx & 1 ), yes( (ecx >> 9) & 1 ), yes( (ecx >> 19) & 1 ),
             yes( (ecx >> 20) & 1 ), yes( (ecx >> 23) & 1 ), yes( (ecx >> 25) & 1 ), yes( (ecx >> 29) & 1 ),
             yes( (ecx >> 12) & 1 ) );
        say( "                AVX %s, AVX2 %s, BMI1 %s, BMI2 %s, AVX-512F %s (XSAVE %s, OS saves YMM %s)\n",
             yes( cpu_avx ), yes( cpu_avx2 ), yes( (ebx7 >> 3) & 1 ), yes( (ebx7 >> 8) & 1 ),
             yes( (ebx7 >> 16) & 1 ), yes( osxsave ), yes( ymm ) );
    }
}

static void report_environment(void)
{
    static const char *const prefixes[] = { "VKD3D_", "DXVK_", "FEX_", "TU_", "MESA_", "WRAPPER_", "ZINK_", "GALLIUM_", "VK_", "WINEDLLOVERRIDES", "WINE_F7_" };
    static const char *const secret[] = { "TOKEN", "PASS", "SECRET", "KEY", "AUTH", "COOKIE" };
    WCHAR *block = GetEnvironmentStringsW(), *p;

    say( "\nGraphics and emulator settings in the environment\n" );
    for (p = block; p && *p; p += wcslen( p ) + 1)
    {
        char line[600];
        size_t i, j;
        BOOL want = FALSE, hide = FALSE;

        WideCharToMultiByte( CP_UTF8, 0, p, -1, line, sizeof(line), NULL, NULL );
        line[sizeof(line) - 1] = 0;
        for (i = 0; i < COUNTOF(prefixes); i++)
            if (!_strnicmp( line, prefixes[i], strlen( prefixes[i] ) )) want = TRUE;
        if (!want) continue;
        for (i = 0; line[i] && line[i] != '='; i++)
            for (j = 0; j < COUNTOF(secret); j++)
                if (!_strnicmp( line + i, secret[j], strlen( secret[j] ) )) hide = TRUE;
        if (hide) continue;
        say( "  %s\n", line );
    }
    if (block) FreeEnvironmentStringsW( block );
}

/* ---- DXGI ---- */

static void *factory1, *factory2, *first_adapter;
static F7_ADAPTER_DESC1 first_desc;
static UINT64 first_budget;

static void report_adapters(void)
{
    HMODULE dxgi = LoadLibraryW( L"dxgi.dll" );
    PFN_CREATE_FACTORY2 create2 = dxgi ? (PFN_CREATE_FACTORY2)(void *)GetProcAddress( dxgi, "CreateDXGIFactory2" ) : NULL;
    PFN_CREATE_FACTORY1 create1 = dxgi ? (PFN_CREATE_FACTORY1)(void *)GetProcAddress( dxgi, "CreateDXGIFactory1" ) : NULL;
    HRESULT hr = E_FAIL;
    UINT i;

    stage = "DXGI";
    say( "\nDXGI\n" );
    module_line( "dxgi.dll", dxgi );
    if (create2) hr = create2( 0, &IID_IDXGIFactory2_, &factory2 );
    if (SUCCEEDED(hr)) hr = query( factory2, &IID_IDXGIFactory1_, &factory1 );
    else if (create1) hr = create1( &IID_IDXGIFactory1_, &factory1 );
    if (FAILED(hr) || !factory1)
    {
        say( "  could not create a DXGI factory: 0x%08lx\n", hr );
        return;
    }
    if (!factory2) say( "  no IDXGIFactory2: the present test needs it\n" );
    for (i = 0; i < 8; i++)
    {
        void *adapter = NULL, *adapter3 = NULL;
        F7_ADAPTER_DESC1 desc;

        /* IDXGIFactory1::EnumAdapters1 is method 12 */
        if (FAILED(METHOD( factory1, 12, HRESULT (WINAPI *)(void *, UINT, void **) )( factory1, i, &adapter ))) break;
        memset( &desc, 0, sizeof(desc) );
        /* IDXGIAdapter1::GetDesc1 is method 10 */
        METHOD( adapter, 10, HRESULT (WINAPI *)(void *, F7_ADAPTER_DESC1 *) )( adapter, &desc );
        say( "  adapter %u: %ls, vendor 0x%04x, device 0x%04x, video memory %llu MB, shared %llu MB%s\n", i,
             desc.Description, desc.VendorId, desc.DeviceId, (unsigned long long)desc.DedicatedVideoMemory >> 20,
             (unsigned long long)desc.SharedSystemMemory >> 20, (desc.Flags & 2) ? " (software)" : "" );
        if (SUCCEEDED(query( adapter, &IID_IDXGIAdapter3_, &adapter3 )))
        {
            F7_VIDEO_MEMORY_INFO info;

            memset( &info, 0, sizeof(info) );
            /* IDXGIAdapter3::QueryVideoMemoryInfo is method 14; group 0 is local memory */
            if (SUCCEEDED(METHOD( adapter3, 14, HRESULT (WINAPI *)(void *, UINT, int, F7_VIDEO_MEMORY_INFO *) )( adapter3, 0, 0, &info )))
            {
                say( "             local memory budget %llu MB, in use %llu MB\n", info.Budget >> 20, info.CurrentUsage >> 20 );
                if (!i) first_budget = info.Budget;
            }
            release( adapter3 );
        }
        if (!i)
        {
            first_adapter = adapter;
            first_desc = desc;
        }
        else release( adapter );
    }
    if (!first_adapter) say( "  no adapters\n" );
}

/* ---- D3D12 device and its abilities ---- */

struct caps
{
    BOOL ran;
    HRESULT create[5];
    int max_fl, sm, root_signature;
    HRESULT hr_options;
    F7_OPTIONS o;
    F7_OPTIONS1 o1;
    F7_OPTIONS2 o2;
    F7_OPTIONS3 o3;
    F7_OPTIONS4 o4;
    F7_OPTIONS5 o5;
    F7_OPTIONS6 o6;
    F7_OPTIONS7 o7;
    F7_OPTIONS12 o12;
    HRESULT hr_o12;
    F7_ARCHITECTURE1 arch;
    F7_GPU_VA va;
    HRESULT committed, reserved_texture, reserved_buffer, removed;
};

static const int levels[5] = { FL_11_0, FL_11_1, FL_12_0, FL_12_1, FL_12_2 };

#define CHECK(dev, feature, data) DEV_CheckFeatureSupport( dev, feature, &(data), sizeof(data) )

static void probe_device( const char *label, struct caps *c )
{
    F7_FEATURE_LEVELS fl;
    F7_SHADER_MODEL sm;
    F7_ROOT_SIGNATURE rs;
    F7_HEAP_PROPERTIES heap;
    F7_RESOURCE_DESC desc;
    void *device = NULL, *res;
    int i, v;

    memset( c, 0, sizeof(*c) );
    c->ran = TRUE;
    say( "\nDirect3D 12 device, %s\n", label );
    for (i = 0; i < 5; i++)
    {
        void *dev = NULL;

        stage = "D3D12CreateDevice";
        c->create[i] = create_device( first_adapter, levels[i], &IID_ID3D12Device_, &dev );
        say( "  create at feature level %s: %s (0x%08lx)\n", fl_name( levels[i] ),
             SUCCEEDED(c->create[i]) ? "ok" : "refused", c->create[i] );
        if (SUCCEEDED(c->create[i]))
        {
            if (!device) device = dev;
            else release( dev );
        }
    }
    if (!device) return;

    stage = "CheckFeatureSupport";
    memset( &fl, 0, sizeof(fl) );
    fl.NumFeatureLevels = 5;
    fl.pFeatureLevelsRequested = levels;
    if (SUCCEEDED(CHECK( device, FEATURE_FEATURE_LEVELS, fl ))) c->max_fl = fl.MaxSupportedFeatureLevel;
    for (v = 0x69; v >= 0x51; v--)
    {
        if ((v & 0xf) > 9) continue;
        sm.HighestShaderModel = v;
        if (SUCCEEDED(CHECK( device, FEATURE_SHADER_MODEL, sm )))
        {
            c->sm = sm.HighestShaderModel;
            break;
        }
    }
    for (v = 3; v >= 1; v--)
    {
        rs.HighestVersion = v;
        if (SUCCEEDED(CHECK( device, FEATURE_ROOT_SIGNATURE, rs )))
        {
            c->root_signature = rs.HighestVersion;
            break;
        }
    }
    c->hr_options = CHECK( device, FEATURE_OPTIONS, c->o );
    CHECK( device, FEATURE_OPTIONS1, c->o1 );
    CHECK( device, FEATURE_OPTIONS2, c->o2 );
    CHECK( device, FEATURE_OPTIONS3, c->o3 );
    CHECK( device, FEATURE_OPTIONS4, c->o4 );
    CHECK( device, FEATURE_OPTIONS5, c->o5 );
    CHECK( device, FEATURE_OPTIONS6, c->o6 );
    CHECK( device, FEATURE_OPTIONS7, c->o7 );
    c->hr_o12 = CHECK( device, FEATURE_OPTIONS12, c->o12 );
    CHECK( device, FEATURE_ARCHITECTURE1, c->arch );
    CHECK( device, FEATURE_GPU_VA, c->va );

    say( "  highest feature level: %s; shader model %d.%d; root signature 1.%d\n", fl_name( c->max_fl ),
         c->sm >> 4, c->sm & 0xf, c->root_signature ? c->root_signature - 1 : 0 );
    say( "  tiled resources tier %d, resource binding tier %d, resource heap tier %d, typed UAV loads %s\n",
         c->o.TiledResourcesTier, c->o.ResourceBindingTier, c->o.ResourceHeapTier, yes( c->o.TypedUAVLoadAdditionalFormats ) );
    say( "  rasterizer-ordered views %s, conservative rasterization tier %d, stencil ref from shader %s\n",
         yes( c->o.ROVsSupported ), c->o.ConservativeRasterizationTier, yes( c->o.PSSpecifiedStencilRefSupported ) );
    say( "  wave ops %s (lanes %u-%u), 64-bit integers %s, 16-bit shader ops %s, depth bounds %s, barycentrics %s\n",
         yes( c->o1.WaveOps ), c->o1.WaveLaneCountMin, c->o1.WaveLaneCountMax, yes( c->o1.Int64ShaderOps ),
         yes( c->o4.Native16BitShaderOpsSupported ), yes( c->o2.DepthBoundsTestSupported ), yes( c->o3.BarycentricsSupported ) );
    say( "  ray tracing tier %d.%d, mesh shader tier %d, sampler feedback tier %d, variable shading tier %d, render passes tier %d\n",
         c->o5.RaytracingTier / 10, c->o5.RaytracingTier % 10, c->o7.MeshShaderTier, c->o7.SamplerFeedbackTier,
         c->o6.VariableShadingRateTier, c->o5.RenderPassesTier );
    if (SUCCEEDED(c->hr_o12)) say( "  enhanced barriers %s\n", yes( c->o12.EnhancedBarriersSupported ) );
    say( "  GPU: unified memory %s, tile-based %s; GPU addresses %u bits per resource, %u per process\n",
         yes( c->arch.UMA ), yes( c->arch.TileBasedRenderer ), c->va.MaxGPUVirtualAddressBitsPerResource,
         c->va.MaxGPUVirtualAddressBitsPerProcess );

    stage = "CreateCommittedResource";
    memset( &heap, 0, sizeof(heap) );
    heap.Type = 1; /* DEFAULT */
    memset( &desc, 0, sizeof(desc) );
    desc.Dimension = 1; /* BUFFER */
    desc.Width = 64 << 20;
    desc.Height = 1;
    desc.DepthOrArraySize = 1;
    desc.MipLevels = 1;
    desc.SampleDesc.Count = 1;
    desc.Layout = 1; /* ROW_MAJOR */
    res = NULL;
    c->committed = DEV_CreateCommittedResource( device, &heap, &desc, 0, &res );
    release( res );

    stage = "CreateReservedResource";
    res = NULL;
    c->reserved_buffer = DEV_CreateReservedResource( device, &desc, 0, &res );
    release( res );
    memset( &desc, 0, sizeof(desc) );
    desc.Dimension = 3; /* TEXTURE2D */
    desc.Width = 1024;
    desc.Height = 1024;
    desc.DepthOrArraySize = 1;
    desc.MipLevels = 1;
    desc.Format = FORMAT_R8G8B8A8_UNORM;
    desc.SampleDesc.Count = 1;
    desc.Layout = 2; /* 64KB_UNDEFINED_SWIZZLE */
    res = NULL;
    c->reserved_texture = DEV_CreateReservedResource( device, &desc, 0, &res );
    release( res );
    say( "  64 MB buffer: %s; tiled (reserved) buffer: %s; tiled texture: %s\n",
         SUCCEEDED(c->committed) ? "ok" : "failed", SUCCEEDED(c->reserved_buffer) ? "ok" : "failed",
         SUCCEEDED(c->reserved_texture) ? "ok" : "failed" );
    if (FAILED(c->reserved_texture))
        say( "    (0x%08lx: the driver cannot back tiled resources, which feature level 12_0 promises)\n", c->reserved_texture );

    c->removed = DEV_GetDeviceRemovedReason( device );
    if (c->removed != S_OK) say( "  device removed: 0x%08lx\n", c->removed );
    stage = "release device";
    release( device );
}

/* ---- present test ---- */

struct present
{
    BOOL ran, ok;
    UINT frames;
    double seconds;
    char failed[200];
};

static LRESULT CALLBACK window_proc( HWND hwnd, UINT msg, WPARAM wparam, LPARAM lparam )
{
    if (msg == WM_CLOSE) return 0;
    return DefWindowProcW( hwnd, msg, wparam, lparam );
}

static void pump(void)
{
    MSG msg;

    while (PeekMessageW( &msg, NULL, 0, 0, PM_REMOVE ))
    {
        TranslateMessage( &msg );
        DispatchMessageW( &msg );
    }
}

#define FAIL(what, hr) do { snprintf( p->failed, sizeof(p->failed), "%s: 0x%08lx", what, (unsigned long)(hr) ); goto done; } while (0)

static void present_test( struct present *p )
{
    WNDCLASSW wc;
    HWND hwnd = NULL;
    RECT rect;
    void *device = NULL, *queue = NULL, *swapchain1 = NULL, *swapchain = NULL, *heap = NULL;
    void *buffers[2] = { NULL, NULL }, *allocator = NULL, *list = NULL, *fence = NULL;
    HANDLE event = NULL;
    F7_COMMAND_QUEUE_DESC queue_desc;
    F7_SWAP_CHAIN_DESC1 sc_desc;
    F7_DESCRIPTOR_HEAP_DESC heap_desc;
    F7_CPU_HANDLE base, handles[2];
    LARGE_INTEGER freq, start, end;
    UINT64 fence_value = 0;
    UINT increment, i, frame;
    HRESULT hr;

    memset( p, 0, sizeof(*p) );
    p->ran = TRUE;
    say( "\nPresent test\n" );
    if (!factory2 || !first_adapter)
    {
        snprintf( p->failed, sizeof(p->failed), "no DXGI factory or adapter" );
        goto done;
    }

    stage = "window";
    memset( &wc, 0, sizeof(wc) );
    wc.lpfnWndProc = window_proc;
    wc.hInstance = GetModuleHandleW( NULL );
    wc.hCursor = LoadCursorW( NULL, (LPCWSTR)IDC_ARROW );
    wc.lpszClassName = L"f7d3d12probe";
    RegisterClassW( &wc );
    hwnd = CreateWindowExW( 0, wc.lpszClassName, L"F7 DirectX 12 probe", WS_OVERLAPPEDWINDOW | WS_VISIBLE,
                            CW_USEDEFAULT, CW_USEDEFAULT, 800, 450, NULL, NULL, wc.hInstance, NULL );
    if (!hwnd) FAIL( "CreateWindow", GetLastError() );
    pump();
    GetClientRect( hwnd, &rect );
    if (rect.right - rect.left < 64) rect.right = rect.left + 640;
    if (rect.bottom - rect.top < 64) rect.bottom = rect.top + 360;

    stage = "present: device";
    if (FAILED(hr = create_device( first_adapter, FL_11_0, &IID_ID3D12Device_, &device ))) FAIL( "D3D12CreateDevice", hr );
    memset( &queue_desc, 0, sizeof(queue_desc) );
    if (FAILED(hr = DEV_CreateCommandQueue( device, &queue_desc, &queue ))) FAIL( "CreateCommandQueue", hr );

    stage = "present: swap chain";
    memset( &sc_desc, 0, sizeof(sc_desc) );
    sc_desc.Width = rect.right - rect.left;
    sc_desc.Height = rect.bottom - rect.top;
    sc_desc.Format = FORMAT_R8G8B8A8_UNORM;
    sc_desc.SampleDesc.Count = 1;
    sc_desc.BufferUsage = 0x20; /* RENDER_TARGET_OUTPUT */
    sc_desc.BufferCount = 2;
    sc_desc.SwapEffect = 4; /* FLIP_DISCARD */
    /* IDXGIFactory2::CreateSwapChainForHwnd is method 15 */
    hr = METHOD( factory2, 15, HRESULT (WINAPI *)(void *, void *, HWND, const F7_SWAP_CHAIN_DESC1 *, const void *, void *, void **) )
         ( factory2, queue, hwnd, &sc_desc, NULL, NULL, &swapchain1 );
    if (FAILED(hr)) FAIL( "CreateSwapChainForHwnd", hr );
    if (FAILED(hr = query( swapchain1, &IID_IDXGISwapChain3_, &swapchain ))) FAIL( "IDXGISwapChain3", hr );

    stage = "present: render targets";
    memset( &heap_desc, 0, sizeof(heap_desc) );
    heap_desc.Type = 2; /* RTV */
    heap_desc.NumDescriptors = 2;
    if (FAILED(hr = DEV_CreateDescriptorHeap( device, &heap_desc, &heap ))) FAIL( "CreateDescriptorHeap", hr );
    increment = DEV_GetDescriptorHandleIncrementSize( device, 2 );
    /* ID3D12DescriptorHeap::GetCPUDescriptorHandleForHeapStart is method 9; the handle is
     * returned through a hidden pointer, as C++ member functions return structures */
    METHOD( heap, 9, F7_CPU_HANDLE * (WINAPI *)(void *, F7_CPU_HANDLE *) )( heap, &base );
    for (i = 0; i < 2; i++)
    {
        /* IDXGISwapChain::GetBuffer is method 9 */
        hr = METHOD( swapchain, 9, HRESULT (WINAPI *)(void *, UINT, const GUID *, void **) )( swapchain, i, &IID_ID3D12Resource_, &buffers[i] );
        if (FAILED(hr)) FAIL( "GetBuffer", hr );
        handles[i].ptr = base.ptr + (SIZE_T)i * increment;
        DEV_CreateRenderTargetView( device, buffers[i], handles[i] );
    }
    if (FAILED(hr = DEV_CreateCommandAllocator( device, 0, &allocator ))) FAIL( "CreateCommandAllocator", hr );
    if (FAILED(hr = DEV_CreateCommandList( device, allocator, &list ))) FAIL( "CreateCommandList", hr );
    METHOD( list, 9, HRESULT (WINAPI *)(void *) )( list ); /* Close */
    if (FAILED(hr = DEV_CreateFence( device, &fence ))) FAIL( "CreateFence", hr );
    event = CreateEventW( NULL, FALSE, FALSE, NULL );

    stage = "present: frames";
    QueryPerformanceFrequency( &freq );
    QueryPerformanceCounter( &start );
    for (frame = 0; frame < 180; frame++)
    {
        static const float palette[3][4] = { { 0.85f, 0.20f, 0.20f, 1 }, { 0.20f, 0.70f, 0.30f, 1 }, { 0.20f, 0.35f, 0.85f, 1 } };
        F7_RESOURCE_BARRIER barrier;
        UINT index;
        float color[4];

        pump();
        /* IDXGISwapChain3::GetCurrentBackBufferIndex is method 36 */
        index = METHOD( swapchain, 36, UINT (WINAPI *)(void *) )( swapchain ) & 1;
        METHOD( allocator, 8, HRESULT (WINAPI *)(void *) )( allocator );                       /* Reset */
        METHOD( list, 10, HRESULT (WINAPI *)(void *, void *, void *) )( list, allocator, NULL ); /* Reset */

        memset( &barrier, 0, sizeof(barrier) );
        barrier.u.Transition.pResource = buffers[index];
        barrier.u.Transition.Subresource = 0xffffffff;
        barrier.u.Transition.StateBefore = 0;   /* PRESENT */
        barrier.u.Transition.StateAfter = 4;    /* RENDER_TARGET */
        METHOD( list, 26, void (WINAPI *)(void *, UINT, const F7_RESOURCE_BARRIER *) )( list, 1, &barrier );
        memcpy( color, palette[(frame / 60) % 3], sizeof(color) );
        color[0] *= 0.6f + 0.4f * (float)(frame % 60) / 60.0f;
        /* ID3D12GraphicsCommandList::ClearRenderTargetView is method 48 */
        METHOD( list, 48, void (WINAPI *)(void *, F7_CPU_HANDLE, const float *, UINT, const RECT *) )( list, handles[index], color, 0, NULL );
        barrier.u.Transition.StateBefore = 4;
        barrier.u.Transition.StateAfter = 0;
        METHOD( list, 26, void (WINAPI *)(void *, UINT, const F7_RESOURCE_BARRIER *) )( list, 1, &barrier );
        if (FAILED(hr = METHOD( list, 9, HRESULT (WINAPI *)(void *) )( list ))) FAIL( "command list Close", hr );

        /* ID3D12CommandQueue::ExecuteCommandLists is method 10, Signal 14 */
        METHOD( queue, 10, void (WINAPI *)(void *, UINT, void *const *) )( queue, 1, &list );
        /* IDXGISwapChain::Present is method 8 */
        hr = METHOD( swapchain, 8, HRESULT (WINAPI *)(void *, UINT, UINT) )( swapchain, 1, 0 );
        if (FAILED(hr)) FAIL( "Present", hr );
        fence_value++;
        METHOD( queue, 14, HRESULT (WINAPI *)(void *, void *, UINT64) )( queue, fence, fence_value );
        /* ID3D12Fence::GetCompletedValue is method 8, SetEventOnCompletion 9 */
        if (METHOD( fence, 8, UINT64 (WINAPI *)(void *) )( fence ) < fence_value)
        {
            METHOD( fence, 9, HRESULT (WINAPI *)(void *, UINT64, HANDLE) )( fence, fence_value, event );
            if (WaitForSingleObject( event, 5000 ) != WAIT_OBJECT_0)
            {
                snprintf( p->failed, sizeof(p->failed), "the GPU did not finish frame %u within 5 seconds", frame );
                goto done;
            }
        }
        p->frames = frame + 1;
    }
    QueryPerformanceCounter( &end );
    p->seconds = (double)(end.QuadPart - start.QuadPart) / (double)freq.QuadPart;
    p->ok = TRUE;
    if ((hr = DEV_GetDeviceRemovedReason( device )) != S_OK) FAIL( "device removed", hr );

done:
    if (p->ok) say( "  %u frames presented in %.2f s (%.0f per second; vsync caps this at the display rate)\n",
                    p->frames, p->seconds, p->seconds > 0 ? p->frames / p->seconds : 0.0 );
    else say( "  failed after %u frames at %s\n", p->frames, p->failed );
    stage = "present: cleanup";
    if (queue && fence && event && fence_value && METHOD( fence, 8, UINT64 (WINAPI *)(void *) )( fence ) < fence_value)
    {
        METHOD( fence, 9, HRESULT (WINAPI *)(void *, UINT64, HANDLE) )( fence, fence_value, event );
        WaitForSingleObject( event, 5000 );
    }
    release( fence );
    release( list );
    release( allocator );
    release( buffers[0] );
    release( buffers[1] );
    release( heap );
    release( swapchain );
    release( swapchain1 );
    release( queue );
    release( device );
    if (event) CloseHandle( event );
    if (hwnd) DestroyWindow( hwnd );
}

/* ---- main ---- */

/* ---- the game's own memory read and written by the GPU (single copy) ---- */

/*
 * A runtime on a phone, where the CPU and the GPU share one memory, can let the GPU read the
 * game's own pages instead of keeping a second copy on the "card": Direct3D 12's
 * ID3D12Device3::OpenExistingHeapFromAddress, which vkd3d-proton builds on Vulkan's
 * VK_EXT_external_memory_host. This test opens 4 MB of private memory, 4 MB of a section
 * view (as a runtime's "physical pages" are) and 4 MB committed in the middle of a 64 MB
 * reservation (as a runtime's arena is; ID3D12Device13::OpenExistingHeapFromAddress1) as heaps,
 * writes a pattern with the CPU after the heap exists, has the GPU copy the first half to the
 * second, and checks the CPU sees it. A vkd3d-proton that cannot import gives the GPU other
 * memory and still says the heap opened: then the copy does not match.
 */
#define HOSTMEM_KINDS 3
struct hostmem
{
    BOOL ran, device3, device13, feature;
    HRESULT open[HOSTMEM_KINDS], copy[HOSTMEM_KINDS];
    int result[HOSTMEM_KINDS];  /* 0 not run, 1 the copy matches, 2 a mismatch, 3 timed out */
    int flagged[HOSTMEM_KINDS]; /* 1 the buffer was made with ALLOW_CROSS_ADAPTER, 2 without it */
    size_t bad_at[HOSTMEM_KINDS];
};

#define HOSTMEM_SIZE (4u << 20)

static int hostmem_round( void *device, void *device13, void *queue, void *allocator, void *list, void *fence, HANDLE event,
                          UINT64 *fence_value, unsigned char *base, HRESULT *open_hr, HRESULT *copy_hr, size_t *bad_at,
                          int *flagged )
{
    void *heap = NULL, *buffer = NULL;
    F7_RESOURCE_DESC desc;
    size_t half = HOSTMEM_SIZE / 2, i;
    int result = 0;

    stage = "host memory: open heap";
    if (device13) *open_hr = DEV13_OpenExistingHeapFromAddress1( device13, base, HOSTMEM_SIZE, &heap );
    else *open_hr = DEV3_OpenExistingHeapFromAddress( device, base, &heap );
    if (FAILED(*open_hr)) return 0;
    memset( &desc, 0, sizeof(desc) );
    desc.Dimension = 1; /* BUFFER */
    desc.Width = HOSTMEM_SIZE;
    desc.Height = 1;
    desc.DepthOrArraySize = 1;
    desc.MipLevels = 1;
    desc.SampleDesc.Count = 1;
    desc.Layout = 1; /* ROW_MAJOR */
    stage = "host memory: placed buffer";
    /* vkd3d-proton asks for ALLOW_CROSS_ADAPTER (0x10) on a buffer in a heap it imported; a heap it
     * made of other memory refuses nothing, so which one works says which heap this is */
    desc.Flags = 0x10;
    *flagged = 1;
    *copy_hr = DEV_CreatePlacedResource( device, heap, 0, &desc, 0 /* COMMON */, &buffer );
    if (FAILED(*copy_hr))
    {
        desc.Flags = 0;
        *flagged = 2;
        *copy_hr = DEV_CreatePlacedResource( device, heap, 0, &desc, 0 /* COMMON */, &buffer );
    }
    if (FAILED(*copy_hr)) goto done;
    /* written by the CPU after the heap exists: what a runtime does every frame */
    for (i = 0; i < half; i++) base[i] = (unsigned char)(i * 7 + (i >> 12) + 1);
    memset( base + half, 0, half );
    stage = "host memory: GPU copy";
    METHOD( allocator, 8, HRESULT (WINAPI *)(void *) )( allocator );
    METHOD( list, 10, HRESULT (WINAPI *)(void *, void *, void *) )( list, allocator, NULL );
    /* ID3D12GraphicsCommandList::CopyBufferRegion is method 15 */
    METHOD( list, 15, void (WINAPI *)(void *, void *, UINT64, void *, UINT64, UINT64) )( list, buffer, half, buffer, 0, half );
    if (FAILED(*copy_hr = METHOD( list, 9, HRESULT (WINAPI *)(void *) )( list ))) goto done;
    METHOD( queue, 10, void (WINAPI *)(void *, UINT, void *const *) )( queue, 1, &list );
    (*fence_value)++;
    METHOD( queue, 14, HRESULT (WINAPI *)(void *, void *, UINT64) )( queue, fence, *fence_value );
    if (METHOD( fence, 8, UINT64 (WINAPI *)(void *) )( fence ) < *fence_value)
    {
        METHOD( fence, 9, HRESULT (WINAPI *)(void *, UINT64, HANDLE) )( fence, *fence_value, event );
        if (WaitForSingleObject( event, 5000 ) != WAIT_OBJECT_0) { result = 3; goto done; }
    }
    result = 1;
    for (i = 0; i < half; i++)
        if (base[half + i] != base[i]) { result = 2; *bad_at = i; break; }
done:
    release( buffer );
    release( heap );
    return result;
}

static void hostmem_test( struct hostmem *h )
{
    static const char *const what[4] = { "not run", "works: the GPU read and wrote the CPU's own pages",
                                         "MISMATCH: the GPU's copy differs", "the GPU did not finish within 5 s" };
    static const char *const kinds[HOSTMEM_KINDS] = { "private memory (VirtualAlloc)", "a section view (CreateFileMapping)",
                                                      "4 MB inside a 64 MB reservation (OpenExistingHeapFromAddress1)" };
    void *device = NULL, *device3 = NULL, *device13 = NULL, *queue = NULL, *allocator = NULL, *list = NULL, *fence = NULL;
    F7_COMMAND_QUEUE_DESC queue_desc;
    HANDLE event = NULL, section = NULL;
    unsigned char *mem[HOSTMEM_KINDS] = { NULL, NULL, NULL }, *arena = NULL;
    UINT64 fence_value = 0;
    BOOL existing = FALSE;
    int k;

    memset( h, 0, sizeof(*h) );
    h->ran = TRUE;
    say( "\nThe game's own memory used by the GPU (ID3D12Device3::OpenExistingHeapFromAddress)\n" );
    stage = "host memory: device";
    if (!first_adapter || FAILED(create_device( first_adapter, FL_11_0, &IID_ID3D12Device_, &device )))
    {
        say( "  no device\n" );
        return;
    }
    h->device3 = SUCCEEDED(query( device, &IID_ID3D12Device3_, &device3 ));
    h->device13 = SUCCEEDED(query( device, &IID_ID3D12Device13_, &device13 ));
    /* D3D12_FEATURE_EXISTING_HEAPS is 22: vkd3d-proton says yes when the driver has VK_EXT_external_memory_host */
    h->feature = SUCCEEDED(DEV_CheckFeatureSupport( device, 22, &existing, sizeof(existing) )) && existing;
    say( "  ID3D12Device3: %s, ID3D12Device13: %s, existing heaps supported: %s\n", h->device3 ? "yes" : "no",
         h->device13 ? "yes" : "no", h->feature ? "yes" : "no" );
    if (!h->device3) goto done;
    memset( &queue_desc, 0, sizeof(queue_desc) );
    if (FAILED(DEV_CreateCommandQueue( device, &queue_desc, &queue )) || FAILED(DEV_CreateCommandAllocator( device, 0, &allocator )) ||
        FAILED(DEV_CreateCommandList( device, allocator, &list )) || FAILED(DEV_CreateFence( device, &fence )))
    {
        say( "  could not make a queue, list or fence\n" );
        goto done;
    }
    METHOD( list, 9, HRESULT (WINAPI *)(void *) )( list ); /* Close */
    event = CreateEventW( NULL, FALSE, FALSE, NULL );
    mem[0] = VirtualAlloc( NULL, HOSTMEM_SIZE, MEM_RESERVE | MEM_COMMIT, PAGE_READWRITE );
    section = CreateFileMappingW( INVALID_HANDLE_VALUE, NULL, PAGE_READWRITE, 0, HOSTMEM_SIZE, NULL );
    if (section) mem[1] = MapViewOfFile( section, FILE_MAP_ALL_ACCESS, 0, 0, HOSTMEM_SIZE );
    arena = VirtualAlloc( NULL, 64u << 20, MEM_RESERVE, PAGE_NOACCESS );
    if (arena && h->device13) mem[2] = VirtualAlloc( arena + (16u << 20), HOSTMEM_SIZE, MEM_COMMIT, PAGE_READWRITE );
    for (k = 0; k < HOSTMEM_KINDS; k++)
    {
        if (!mem[k]) { say( "  %s: %s\n", kinds[k], k == 2 && !h->device13 ? "not run (no ID3D12Device13)" : "could not allocate" ); continue; }
        h->result[k] = hostmem_round( device3, k == 2 ? device13 : NULL, queue, allocator, list, fence, event, &fence_value,
                                      mem[k], &h->open[k], &h->copy[k], &h->bad_at[k], &h->flagged[k] );
        say( "  %s: open 0x%08lx, buffer and copy 0x%08lx: %s", kinds[k], h->open[k], h->copy[k], what[h->result[k]] );
        if (h->result[k] == 2) say( " (first at byte %lu)", (unsigned long)h->bad_at[k] );
        if (h->flagged[k] == 2) say( "; the buffer was made only without ALLOW_CROSS_ADAPTER, so the heap is not an import" );
        say( "\n" );
    }
    if (FAILED(h->open[0]))
        say( "  A refused open (0x80070057) with vkd3d-proton F7 build 5 means it could not import the memory: its log "
             "line starting \"F7: host memory\" or \"F7: OpenExistingHeapFromAddress1\" says why (the driver lacks "
             "VK_EXT_external_memory_host, or refused)\n" );
    else if (h->result[0] == 2)
        say( "  A mismatch after an open that succeeded is vkd3d-proton's quiet second allocation: the GPU read other "
             "memory. It needs a driver with VK_EXT_external_memory_host (F7 Turnip with patch 0002)\n" );
done:
    stage = "host memory: cleanup";
    if (mem[0]) VirtualFree( mem[0], 0, MEM_RELEASE );
    if (mem[1]) UnmapViewOfFile( mem[1] );
    if (arena) VirtualFree( arena, 0, MEM_RELEASE );
    if (section) CloseHandle( section );
    if (event) CloseHandle( event );
    release( fence );
    release( list );
    release( allocator );
    release( queue );
    release( device13 );
    release( device3 );
    release( device );
}

static void restore_env( const char *name, const char *value )
{
    SetEnvironmentVariableA( name, value && *value ? value : NULL );
}

int WINAPI wWinMain( HINSTANCE instance, HINSTANCE prev, LPWSTR cmdline, int show )
{
    char fl_env[32] = "", sm_env[32] = "";
    BOOL fl_set, sm_set, real_pass;
    struct caps configured, real;
    struct present present;
    struct hostmem hostmem;
    PFN_GET_INTERFACE get_interface;
    HMODULE d3d12;
    BOOL ok12, real12;
    HRESULT hr;

    quiet = cmdline && (wcsstr( cmdline, L"/quiet" ) || wcsstr( cmdline, L"--quiet" ));
    SetUnhandledExceptionFilter( crash_filter );
    open_reports();
    report_system();
    report_environment();
    report_adapters();

    stage = "load d3d12.dll";
    say( "\nDirect3D 12 runtime\n" );
    d3d12 = LoadLibraryW( L"d3d12.dll" );
    module_line( "d3d12.dll", d3d12 );
    create_device = d3d12 ? (PFN_CREATE_DEVICE)(void *)GetProcAddress( d3d12, "D3D12CreateDevice" ) : NULL;
    get_interface = d3d12 ? (PFN_GET_INTERFACE)(void *)GetProcAddress( d3d12, "D3D12GetInterface" ) : NULL;
    sum( "GPU: %ls\n", first_adapter ? first_desc.Description : L"(DXGI found none)" );
    if (!create_device || !first_adapter)
    {
        say( "  no D3D12CreateDevice or no adapter: DirectX 12 is not available here\n" );
        sum( "DirectX 12: NOT available (no d3d12.dll entry point or no adapter).\n"
             "In the container's Graphics settings choose the VKD3D DirectX wrapper.\n" );
        goto finish;
    }
    if (get_interface)
    {
        void *config = NULL;

        stage = "D3D12GetInterface";
        hr = get_interface( &CLSID_D3D12SDKConfiguration_, &IID_ID3D12SDKConfiguration_, &config );
        say( "  D3D12 SDK configuration interface (games built with the Agility SDK ask for it): %s (0x%08lx)\n",
             SUCCEEDED(hr) ? "present" : "missing", hr );
        release( config );
    }
    else say( "  no D3D12GetInterface export\n" );

    fl_set = GetEnvironmentVariableA( "VKD3D_FEATURE_LEVEL", fl_env, sizeof(fl_env) ) > 0;
    sm_set = GetEnvironmentVariableA( "VKD3D_SHADER_MODEL", sm_env, sizeof(sm_env) ) > 0;
    probe_device( fl_set || sm_set ? "as the container configures it" : "as configured (no overrides set)", &configured );
    module_line( "d3d12core", GetModuleHandleW( L"d3d12core.dll" ) );

    real_pass = fl_set || sm_set;
    memset( &real, 0, sizeof(real) );
    if (real_pass)
    {
        SetEnvironmentVariableA( "VKD3D_FEATURE_LEVEL", NULL );
        SetEnvironmentVariableA( "VKD3D_SHADER_MODEL", NULL );
        probe_device( "with VKD3D_FEATURE_LEVEL and VKD3D_SHADER_MODEL removed: what the GPU and driver support", &real );
        restore_env( "VKD3D_FEATURE_LEVEL", fl_set ? fl_env : NULL );
        restore_env( "VKD3D_SHADER_MODEL", sm_set ? sm_env : NULL );
    }

    hostmem_test( &hostmem );
    if (!quiet) present_test( &present );
    else memset( &present, 0, sizeof(present) );

    /* summary */
    ok12 = SUCCEEDED(configured.create[2]);
    real12 = real_pass ? SUCCEEDED(real.create[2]) : ok12;
    sum( "Feature level 12_0 (GTA V Enhanced asks for it): %s\n", ok12 ? "yes" : "NO" );
    if (real_pass)
        sum( "  without VKD3D_FEATURE_LEVEL=%s the GPU reaches %s%s\n", fl_set ? fl_env : "(unset)",
             fl_name( real.max_fl ), ok12 && !real12 ? ": 12_0 is only claimed" : "" );
    if (ok12 && !real12)
    {
        if (real.o.TiledResourcesTier < 2) sum( "  missing for real 12_0: tiled resources (sparse memory in the driver)\n" );
        if (real.o.ResourceBindingTier < 2) sum( "  missing for real 12_0: resource binding tier 2\n" );
        if (!real.o.TypedUAVLoadAdditionalFormats) sum( "  missing for real 12_0: typed UAV loads\n" );
    }
    sum( "Shader model %d.%d; ray tracing tier %d.%d; mesh shaders tier %d\n", configured.sm >> 4, configured.sm & 0xf,
         configured.o5.RaytracingTier / 10, configured.o5.RaytracingTier % 10, configured.o7.MeshShaderTier );
    sum( "Tiled texture: %s; rasterizer-ordered views: %s%s\n",
         configured.ran && SUCCEEDED(configured.reserved_texture) ? "works" : "FAILS",
         yes( configured.o.ROVsSupported ),
         real_pass && configured.o.ROVsSupported && !real.o.ROVsSupported ? " (claimed only)" : "" );
    if (present.ran)
    {
        if (present.ok) sum( "Present test: %u frames in %.1f s (%.0f per second)\n", present.frames, present.seconds,
                             present.seconds > 0 ? present.frames / present.seconds : 0.0 );
        else sum( "Present test FAILED: %s\n", present.failed );
    }
    if (hostmem.ran)
        sum( "GPU on the game's own memory: %s\n", !hostmem.device3 ? "NO (no ID3D12Device3)" :
             hostmem.result[0] == 1 && hostmem.result[1] == 1 && hostmem.result[2] == 1 ? "works (private memory, section views, part of a reservation)" :
             hostmem.result[0] == 1 && hostmem.result[2] == 1 ? "works for private memory and part of a reservation, NOT for section views" :
             hostmem.result[0] == 1 ? "works for whole private allocations only (see the report)" :
             FAILED(hostmem.open[0]) ? "NO (the heap cannot be opened)" :
             hostmem.result[0] == 2 ? "NO (the GPU read other memory: no import)" : "FAILS (see the report)" );
    sum( "Video memory reported: %llu MB (Enhanced lists 4096 MB)\n", (unsigned long long)first_desc.DedicatedVideoMemory >> 20 );
    sum( "CPU as emulated: AVX %s, AVX2 %s\n", yes( cpu_avx ), yes( cpu_avx2 ) );

finish:
    say( "\nSummary\n%s", summary );
    if (out_files[1]) sum( "\nFull report: D:\\F7\\d3d12-probe.txt" );
    else if (out_files[0]) sum( "\nFull report: d3d12-probe.txt next to the probe" );
    show_summary( MB_ICONINFORMATION );
    release( first_adapter );
    release( factory1 );
    release( factory2 );
    if (out_files[0]) fclose( out_files[0] );
    if (out_files[1]) fclose( out_files[1] );
    return 0;
}
