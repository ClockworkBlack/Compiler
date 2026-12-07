#!/bin/bash
# show the line itself (as in chain) plus each From ID
cd /home/user/Compiler
for id in "$@"; do python3 kit/f7.py chain show "$id" 2>&1 | grep -v '^  Rests on it in all' ; echo; done
