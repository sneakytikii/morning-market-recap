import re,html,sys
s=open(sys.argv[1],encoding='utf-8',errors='replace').read()
parts=re.split(r'<div class="status"',s)[1:]
if not parts: parts=re.split(r'data-status-url=',s)[1:]
for p in parts:
    u=re.search(r'statuses/(\d+)',p); 
    dt=re.search(r'>([A-Z][a-z]+ \d+, 2026, \d+:\d+ [AP]M)',p)
    t=re.sub(r'<[^>]+>',' ',p); t=re.sub(r'\s+',' ',html.unescape(t)).strip()
    print(u and u.group(1),dt and dt.group(1),'|',t[:900]); print()
