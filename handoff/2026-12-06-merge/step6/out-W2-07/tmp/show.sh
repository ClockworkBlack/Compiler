#!/bin/bash
O=/home/user/Compiler/handoff/2026-12-06-merge/step6/out-W2-07/tmp
for i in "$@"; do awk -v id="$i" 'BEGIN{RS="";} $1==id{print; print ""}' $O/show.txt; done
