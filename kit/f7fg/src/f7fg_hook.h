/*
 * F7 frame generation: redirecting one imported function of one loaded library.
 *
 * GameNative's display daemon (libgamenative_drm.so, a prebuilt library in the app's own process) finds
 * Android's surface functions with dlsym. Pointing that library's dlsym import at ours lets the app hand it
 * stand-ins for five of those functions, without changing the library's file.
 *
 * Original code of this project, GPL-3.0-or-later.
 */
#ifndef F7FG_HOOK_H
#define F7FG_HOOK_H

#ifdef __cplusplus
extern "C" {
#endif

/*
 * In the loaded library whose path ends in lib_suffix, makes calls to the imported function `symbol` go to
 * `replacement`. Returns the number of import slots changed (0 when the library is not loaded or does not
 * import the function), or -1 when a slot could not be made writable.
 */
int f7fg_hook_import(const char *lib_suffix, const char *symbol, void *replacement);

#ifdef __cplusplus
}
#endif
#endif
