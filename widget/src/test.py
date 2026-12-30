# Runs every word through the widget checker, two at a time.
# usage: python3 test.py <path to check.mjs> [first word number ...]
import os,re,shutil,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,HERE)
import build
CHECK=sys.argv[1]; SIZE=2
src=build.read('widget.src.js')+'\n'; cols=[c.split('\n') for c in build.text().split('\n\n')]; N=len(cols[0])
def run(a):
    d=tempfile.mkdtemp(prefix=f'w{a+1:03d}-'); shutil.copy(HERE+'../widget.json',d)
    part=[cols[0][a:a+SIZE]]+[c[a*3:(a+SIZE)*3] for c in cols[1:4]]+cols[4:]
    s=src.replace('@DATA@',build.pack('\n\n'.join('\n'.join(c) for c in part))); assert s.count('n: i + 1,')==1; s=s.replace('n: i + 1,',f'n: i + {a+1},')
    open(d+'/widget.js','w',encoding='utf-8').write(s)
    o=subprocess.run(['node',CHECK,d],capture_output=True,text=True); return a,d,o.stdout+o.stderr
starts=[int(x)-1 for x in sys.argv[2:]] or range(0,N,SIZE)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for a,d,t in ex.map(run,starts):
            ok='Passed: no fault' in t; print(f'words {a+1}-{a+SIZE}:','ok' if ok else 'LOOK '+d)
            if ok: shutil.rmtree(d)
            else: [print('   ',l[:330]) for l in t.split('\n') if l.startswith('- ')][:6]
