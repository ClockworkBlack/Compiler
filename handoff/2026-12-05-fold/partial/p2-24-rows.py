import re
def rows(listfile='/tmp/claude-0/s/413540291416/scratchpad/fold/lists/p2-24.tsv'):
    out={}
    for l in open(listfile):
        sid,kind,loc,links=(l.rstrip('\n').split('\t')+[''])[:4]
        f,ln=loc.rsplit(':',1)
        line=open('/home/user/Compiler/'+f).read().split('\n')[int(ln)-1]
        cells=[c.strip() for c in re.split(r'(?<!\\)\|',line.strip())[1:-1]]
        out[sid]=dict(kind=kind,file=f,cells=cells)
    return out
if __name__=='__main__':
    r=rows()
    for k in ['VND13','VNL1','VNO1','QFD4']:
        print(k, r[k]['cells'])
