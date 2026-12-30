import json,urllib.request,time
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36','Accept':'application/json'}
for t in ['NVDA','SOXL','COST','SOXX','QQQ','SOXS','AMD']:
    try:
        u=f'https://stockanalysis.com/api/quotes/s/{t}'
        d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=35).read())
        print(t, json.dumps(d.get('data',d),ensure_ascii=False)[:300])
    except Exception as e:
        print(t,'ERR',repr(e)[:140])
    time.sleep(0.8)
