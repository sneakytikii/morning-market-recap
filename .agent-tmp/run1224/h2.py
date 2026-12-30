import json,urllib.request
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36','Accept':'application/json'}
u='https://stockanalysis.com/api/symbol/s/NVDA/history?range=3M&period=Daily'
r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
print(r[:600])
