import json,urllib.request
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'}
syms='NVDA|SOXL|COST|SOXX|SOXS|QQQ|SPY|.SPX|.IXIC|.DJI|.VIX|AMD|MU'
u='https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?symbols='+urllib.parse.quote(syms,safe='|')+'&requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json&events=1'
r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=45).read()
d=json.loads(r)
open('cnbc.json','wb').write(r)
for q in d['FormattedQuoteResult']['FormattedQuote']:
    print(q.get('symbol'),'| last',q.get('last'),'| chg',q.get('change'),q.get('change_pct'),'| prevclose',q.get('previous_day_closing'),'| open',q.get('open'),'| hi',q.get('high'),'| lo',q.get('low'),'| date',q.get('last_time'),'| yrhi',q.get('yrhiprice'),'| yrlo',q.get('yrloprice'),'| ext',q.get('ExtendedMktQuote',{}).get('last') if isinstance(q.get('ExtendedMktQuote'),dict) else None)
