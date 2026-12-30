import json, urllib.request, urllib.error, sys
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36','Accept':'application/json,text/plain,*/*'}
def get(url, timeout=25):
    req=urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.getcode(), r.read().decode('utf-8','replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8','replace')[:200]
    except Exception as e:
        return 0, repr(e)[:200]

ETF={'QQQ','SOXL','SOXX','SOXS','SPY','DIA','IWM','XLK','XLE'}
syms=['QQQ','NVDA','COST','SOXL','SOXX','SOXS','SPY']
print('=== NASDAQ HISTORICAL ===')
out={}
for s in syms:
    ac='etf' if s in ETF else 'stocks'
    code,body=get(f'https://api.nasdaq.com/api/quote/{s}/historical?assetclass={ac}&fromdate=2026-12-10&todate=2026-12-22&limit=20')
    if code!=200:
        print(s,'HTTP',code,body[:120]); continue
    try:
        d=json.loads(body)
        rows=d['data']['tradesTable']['rows']
    except Exception as e:
        print(s,'PARSE',repr(e)[:100], body[:150]); continue
    print(s,'n=',len(rows),'newest',rows[0]['date'],'oldest',rows[-1]['date'])
    for r in rows[:3]:
        print('   ',r['date'],'c',r['close'],'o',r['open'],'h',r['high'],'l',r['low'])
    out[s]=rows
json.dump(out,open('nasdaq_hist.json','w'))
