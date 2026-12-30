import json,urllib.request,time
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36','Accept':'application/json','Origin':'https://www.nasdaq.com','Referer':'https://www.nasdaq.com/'}
for t,c in [('SOXL','etf'),('SOXS','etf'),('SOXX','etf'),('NVDA','stocks'),('COST','stocks'),('QQQ','etf'),('SPX','index'),('COMP','index'),('INDU','index')]:
    try:
        r=urllib.request.urlopen(urllib.request.Request(f'https://api.nasdaq.com/api/quote/{t}/historical?assetclass={c}&fromdate=2026-11-27&todate=2026-12-30&limit=40',headers=UA),timeout=30).read()
        rows=json.loads(r)['data']['tradesTable']['rows']
        print(t,[(x['date'][:5],x['close'],x.get('volume')) for x in rows if x['date'][:5]>='12/18' or x['date'][:5]=='11/30'])
    except Exception as e: print(t,'ERR',repr(e)[:120])
    time.sleep(.5)
