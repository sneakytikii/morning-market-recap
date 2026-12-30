import json,urllib.request
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'}
syms='@ES.1|@NQ.1|@YM.1|SPY|QQQ|NVDA|SOXL|COST|SOXX|AMD'
u='https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?symbols='+urllib.parse.quote(syms,safe='|@.')+'&requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json'
d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read())
for q in d['FormattedQuoteResult']['FormattedQuote']:
    e=q.get('ExtendedMktQuote') or {}
    print(q.get('symbol'),'| last',q.get('last'),'chg',q.get('change_pct'),'| prev',q.get('previous_day_closing'),'| time',q.get('last_time'),'|| EXT last',e.get('last'),'chg',e.get('change_pct'),'time',e.get('last_time'),'type',e.get('type'))
