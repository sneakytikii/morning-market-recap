import json,urllib.request,time
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36','Accept':'application/json'}
want={'2026-11-30','2026-12-16','2026-12-17','2026-12-18','2026-12-21','2026-12-22','2026-12-23'}
res={}
for t in ['NVDA','SOXL','COST','SOXX','QQQ','SOXS']:
    try:
        u=f'https://stockanalysis.com/api/symbol/s/{t}/history?range=3M&period=Daily'
        r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
        d=json.loads(r)['data']
        res[t]={x['t']:x for x in d}
        sel={k:(res[t][k]['c'],res[t][k]['ch'],res[t][k]['h'],res[t][k]['l']) for k in sorted(want) if k in res[t]}
        print(t,json.dumps(sel))
    except Exception as e:
        print(t,'ERR',repr(e)[:120])
    time.sleep(1.0)
json.dump(res,open('hist.json','w'))
print()
# derived
def pct(a,b): return (a/b-1)*100
for t in ['NVDA','SOXL','COST','SOXX','QQQ']:
    if t not in res: continue
    r=res[t]
    c=r['2026-12-23']['c']; w=r['2026-12-16']['c']; mo=r['2026-11-30']['c']
    print(f'{t}: close {c} | wk(from Dec16 {w}) {pct(c,w):+.2f}% | Dec(from Nov30 {mo}) {pct(c,mo):+.2f}%')
