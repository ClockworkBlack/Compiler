# The desk test of patch 0038 (cold memory on storage)

Run it again after any change to the patch, or to Wine code that maps, frees or protects memory. It needs an x86-64 build of the patched Wine and a computer with swap on; `nouffd` refuses `userfaultfd`, so Wine watches writes by page protection, as on the phone.

```bash
export WINE=/path/to/build/wine WORK=/path/to/an/empty/directory
gcc -O2 -o $WORK/nouffd nouffd.c && gcc -O2 -o $WORK/pageout pageout.c
x86_64-w64-mingw32-gcc -O2 -static -o $WORK/coldtest.exe coldtest.c
WINEPREFIX=$WORK/pfx $WORK/nouffd $WINE wineboot -u
WINE_F7_COLD_RATE=200 ./run.sh quiet 192 26 quiet 1024 4 250     # nobody touches the memory: all of it moves
export WINE_F7_COLD_BACK=100 WINE_F7_COLD_RATE=200               # without the automatic stop
./run.sh busy 193 28 busy 4096 3 250                              # writers, file reads, decommits, write watch
./run.sh count 160 29 count 4096 3 250                            # single writes and MEM_RESET
./run.sh same 128 27 same 4096 3 250                              # reads from a file across a swap
```

Each ends with `DONE errors 0`; the `F7 cold:` line under it must show memory moved. A pass means little unless the memory was swapped while it was in use, so widen the race once: put `usleep( 5000 )` between the `mprotect` and the second `f7_cold_same` in `f7_cold_swap` and run the last three again. "writes waited" must then be over 0.

**The test finds faults (22 Dec).** With the read-only step taken out, `count` lost 10 writes; with the continued read taken out, `same` had 5 short reads; before the patch handled `MEM_RESET`, `count` read old bytes in given-back pages.
