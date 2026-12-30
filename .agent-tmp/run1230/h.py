import json,urllib.request,time
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36','Accept':'application/json'}
res={}
for t in ['NVDA','SOXL','COST','SOXX','QQQ','SOXS','SPY']:
    try:
        r=urllib.request.urlopen(urllib.request.Request(f'https://stockanalysis.com/api/symbol/s/{t}/history?range=3M&period=Daily',headers=UA),timeout=40).read()
        d=json.loads(r)['data']; res[t]={x['t']:x for x in d}
        for k in sorted(res[t])[-11:]:
            x=res[t][k]; print(t,k,{a:x.get(a) for a in('o','h','l','c','a','ch','v')})
        k='2026-11-30'; print(t,k,res[t].get(k))
    except Exception as e: print(t,'ERR',repr(e)[:150])
    time.sleep(.8)
json.dump(res,open('hist.json','w'))
