import json, urllib.request, datetime
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36','Referer':'https://www.cnbc.com/'}
for sym in ['DELL','NVDA','SOXL','QQQ','COST','.SPX','SOXX']:
    url=("https://webql-redesign.cnbcfm.com/graphql?operationName=getQuoteChartData&variables="
         '{"symbol":"%s","timeRange":"1M"}' % sym +
         '&extensions={"persistedQuery":{"version":1,"sha256Hash":"61b6376df0a948ce77f977c69531a4a8ed6788c5ebcdd5edd29dd878ce879c8b"}}')
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=25))
        bars=d['data']['chartData']['priceBars']
        print('==',sym)
        for b in bars[-5:]:
            print('   ',b.get('tradeTime','')[:10], 'close',b.get('close'))
    except Exception as ex:
        print(sym,'ERR',ex)
