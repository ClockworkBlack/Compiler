import sys
# reads 5 fields separated by lines containing only '@@'
txt = sys.stdin.read()
parts = [p.strip('\n') for p in txt.split('\n@@\n')]
assert len(parts) == 5, len(parts)
for p in parts: assert '\t' not in p and '\n' not in p, p[:60]
open(sys.argv[1], 'a').write('\t'.join(parts) + '\n')
