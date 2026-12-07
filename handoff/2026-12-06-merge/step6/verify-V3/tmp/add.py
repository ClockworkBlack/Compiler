import sys,csv
# usage: add.py file n id column verdict sources why [new]
a=sys.argv[1:]
while len(a)<8: a.append("")
with open("/home/user/Compiler/handoff/2026-12-06-merge/step6/verify-V3/verdicts.tsv","a") as f:
    f.write("\t".join(x.replace("\t"," ").replace("\n"," ") for x in a)+"\n")
