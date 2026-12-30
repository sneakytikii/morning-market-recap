import json, urllib.request
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36','Referer':'https://www.cnbc.com/'}
syms="DELL|HOOD|UBER|DJT"
url="https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?symbols="+syms.replace("|","%7C")+"&requestMethod=quick&noform=1&partnerId=2&fund=1&exthrs=1&output=json&events=1"
d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=30))
k=list(d.keys())[0]; q=d[k][list(d[k].keys())[0]]
if isinstance(q,dict): q=[q]
for x in q:
    print(x.get('symbol'), 'last',x.get('last'),'chg%',x.get('change_pct'),'prevclose',x.get('previous_day_closing'),'prevprev',x.get('prev_prev_closing'),'high',x.get('high'),'low',x.get('low'))
