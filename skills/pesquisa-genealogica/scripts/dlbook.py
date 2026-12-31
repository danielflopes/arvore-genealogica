import json,sys,time,urllib.request,concurrent.futures as cf,os
doc=sys.argv[1];out=sys.argv[2]  # uso: python3 -I dlbook.py <docId> <pasta>
def get(u):
    for t in range(6):
        try:
            d=urllib.request.urlopen(u,timeout=60).read()
            if d[:1] in (b'{',b'[',b'\xff',b'\x89'):return d
        except Exception as e:err=e
        time.sleep(1.5*(t+1))
    return None
base='https://digitarq.arquivos.pt/api/rdigital/%s?fromIndex=%d&max=1'
j=json.loads(get(base%(doc,0)));print(json.dumps(j)[:600],flush=True)
os.makedirs(out,exist_ok=True)
from PIL import Image,ImageFile
import io
def one(i):
    p='%s/p%03d.jpg'%(out,i+1)
    if os.path.exists(p):return 1
    m=get(base%(doc,i))
    if not m:return 0
    fid=json.loads(m)['results'][0]['id']
    d=get('https://digitarq.arquivos.pt/rdigital/dissemination?fileId=%s'%fid)
    if not d or d[:1]!=b'\xff':return 0
    open(p,'wb').write(d);return 1
with cf.ThreadPoolExecutor(3) as ex:
    r=list(ex.map(one,range(j['total'])))
print(sum(r),len(r))
