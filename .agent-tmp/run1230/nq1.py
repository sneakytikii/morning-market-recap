import json,urllib.request,sys
t,c=sys.argv[1:]
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36','Accept':'application/json','Origin':'https://www.nasdaq.com','Referer':'https://www.nasdaq.com/'}
try:
    rows=json.loads(urllib.request.urlopen(urllib.request.Request(f'https://api.nasdaq.com/api/quote/{t}/historical?assetclass={c}&fromdate=2026-11-27&todate=2026-12-30&limit=40',headers=UA),timeout=15).read())['data']['tradesTable']['rows']
    print(t,[(x['date'][:5],x['close']) for x in rows if x['date'][:5]>='12/18' or x['date'][:5]=='11/30'])
except Exception as e: print(t,'ERR',repr(e)[:120])
