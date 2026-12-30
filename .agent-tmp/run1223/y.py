import json, urllib.request, datetime
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
for host in ['query1','query2']:
  for sym in ['DELL']:
    url=f"https://{host}.finance.yahoo.com/v8/finance/chart/{sym}?range=10d&interval=1d"
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=25))
        r=d['chart']['result'][0]
        ts=r['timestamp']; c=r['indicators']['quote'][0]['close']
        print(host,sym)
        for t,v in zip(ts,c):
            print('   ',datetime.datetime.utcfromtimestamp(t).strftime('%Y-%m-%d'), round(v,2) if v else v)
    except Exception as ex:
        print(host,sym,'ERR',ex)
