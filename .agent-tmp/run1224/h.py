import json,urllib.request,time,sys
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36','Accept':'application/json'}
for t in ['NVDA','SOXL','COST','SOXX','QQQ']:
    try:
        u=f'https://stockanalysis.com/api/symbol/s/{t}/history?range=3M&period=Daily'
        r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
        d=json.loads(r)
        rows=d['data']['data'] if 'data' in d and isinstance(d['data'],dict) else d['data']
        out=[x for x in rows if x[0][:10] in ('2026-11-30','2026-12-16','2026-12-17','2026-12-18','2026-12-21','2026-12-22','2026-12-23')]
        print(t, json.dumps(out))
    except Exception as e:
        print(t,'ERR',repr(e)[:160])
    time.sleep(1.2)
