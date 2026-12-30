import json, urllib.request
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36','Referer':'https://www.cnbc.com/'}
syms=".SPX|.IXIC|.DJI|.VIX|NVDA|SOXL|SOXS|SOXX|QQQ|COST|SPY|.NDX"
url="https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?symbols="+syms.replace("|","%7C")+"&requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json&events=1"
r=urllib.request.Request(url,headers=UA)
d=json.load(urllib.request.urlopen(r,timeout=30))
json.dump(d,open('.agent-tmp/run1223/cnbc3.json','w'))
q=d['QuickQuoteResult']['QuickQuote']
if isinstance(q,dict): q=[q]
print("%-8s %10s %8s %10s %10s %10s %10s" % ("sym","last","chg%","prevclose","high","low","time"))
for x in q:
    print("%-8s %10s %8s %10s %10s %10s %10s" % (x.get('symbol'),x.get('last'),x.get('change_pct'),x.get('previous_day_closing'),x.get('high'),x.get('low'),x.get('last_time','')[11:19]))
