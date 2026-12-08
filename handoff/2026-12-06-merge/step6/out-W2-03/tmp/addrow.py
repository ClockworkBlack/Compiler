import sys
# reads 5 fields separated by lines '@@' from stdin
parts=[p.strip().replace('\t',' ').replace('\n',' ') for p in sys.stdin.read().split('\n@@\n')]
assert len(parts)==5, len(parts)
open(sys.argv[1],'a').write('\t'.join(parts)+'\n')
