# Takes the script out of app/index.html, for the harness files to run.
import os,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
os.makedirs(R+'build',exist_ok=True)
s=open(R+'app/index.html',encoding='utf-8').read()
open(R+'build/app.js','w',encoding='utf-8').write(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)[1])
