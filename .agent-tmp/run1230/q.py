import json,urllib.request,urllib.parse
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'}
syms='.SPX|.IXIC|.DJI|.VIX|US10Y|US2Y|SPY|QQQ|DIA|NVDA|SOXL|COST|SOXX|SOXS|AMD|MU|AVGO|TSM|DELL|DJT|@SP.1|@ND.1|@DJ.1|@CL.1|@LCO.1|@GC.1'
u='https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?symbols='+urllib.parse.quote(syms,safe='|')+'&requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json&events=1'
r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=45).read()
open('cnbc.json','wb').write(r)
for q in json.loads(r)['FormattedQuoteResult']['FormattedQuote']:
    e=q.get('ExtendedMktQuote') or {}
    print(q.get('symbol'),'| last',q.get('last'),'chg',q.get('change'),q.get('change_pct'),'| prev',q.get('previous_day_closing'),'| ohl',q.get('open'),q.get('high'),q.get('low'),'|',q.get('last_time'),'| yr',q.get('yrhiprice'),q.get('yrloprice'),'| EXT',e.get('last'),e.get('change_pct'),e.get('last_time'),e.get('type'))
