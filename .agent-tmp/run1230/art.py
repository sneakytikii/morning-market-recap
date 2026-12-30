import re,html,sys,urllib.request
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36','Accept':'text/html'}
for u in sys.argv[2:]:
    try:
        s=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25).read().decode('utf-8','replace')
        d=re.findall(r'"date(?:Published|Modified)"\s*:\s*"([^"]+)"',s)[:2]
        s=re.sub(r'(?is)<(script|style|nav|header|footer|svg)[^>]*>.*?</\1>',' ',s)
        ps=[re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',p))).strip() for p in re.findall(r'(?is)<(?:p|h1|h2|li)[^>]*>(.*?)</(?:p|h1|h2|li)>',s)]
        t='\n'.join(p for p in ps if len(p)>45)
        print('=====',u,d); print(t[:int(sys.argv[1])])
    except Exception as e: print('=====',u,'ERR',repr(e)[:120])
