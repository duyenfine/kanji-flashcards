# Runs every word through the widget checker, a few at a time.
# usage: python3 test.py <path to check.mjs> [first word number ...]
import os,re,shutil,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; CHECK=sys.argv[1]; SIZE=2
rows=open(HERE+'words.txt',encoding='utf-8').read().split('\n'); src=open(HERE+'widget.src.js',encoding='utf-8').read()
def run(a):
    d=tempfile.mkdtemp(prefix=f'w{a+1:03d}-'); shutil.copy(HERE+'../widget.json',d)
    s=src.replace('const KEY = `@KEY@`;\n','').replace('@DATA@','~'.join(rows[a:a+SIZE])); s=re.sub(r'const LIST = .*\n','const LIST = WD;\n',s)
    s=s.replace('n: i + 1',f'n: i + {a+1}')
    open(d+'/widget.js','w',encoding='utf-8').write(s)
    o=subprocess.run(['node',CHECK,d],capture_output=True,text=True); return a,d,o.stdout+o.stderr
starts=[int(x)-1 for x in sys.argv[2:]] or range(0,len(rows),SIZE)
with ThreadPoolExecutor(4) as ex:
    for a,d,t in ex.map(run,starts):
        bad=[l for l in t.split('\n') if re.search(r'\b(broken|cut|error|design|contrast)\(',l) or 'Error' in l]
        print(f'words {a+1}-{a+SIZE}:', 'ok' if 'Passed: no fault' in t else 'LOOK', '' if 'Passed: no fault' in t else d); [print('   ',l[:330]) for l in bad[:6]]
