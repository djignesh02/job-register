import json,re,datetime,urllib.request,urllib.parse
from html.parser import HTMLParser
KEY=re.compile(r"recruit|career|vacanc|professor|faculty|teacher|advert|walk.?in|result|भरती|ભરતી",re.I)
class Links(HTMLParser):
    def __init__(s): super().__init__(); s.out=[]; s.href=None; s.text=""
    def handle_starttag(s,t,a):
        if t=="a": s.href=dict(a).get("href"); s.text=""
    def handle_data(s,d):
        if s.href: s.text+=d
    def handle_endtag(s,t):
        if t=="a" and s.href:
            x=" ".join(s.text.split())
            if KEY.search(x+" "+s.href): s.out.append((x or s.href,s.href))
            s.href=None
def load(f,d):
    try: return json.load(open(f,encoding="utf-8"))
    except FileNotFoundError: return d
seen=load("seen.json",{}); old=load("status.json",{"new":[]}); new=[]; failed=[]
today=datetime.date.today().isoformat()
sites=dict(load("sites.json",[]))
sites.update({u["name"]:u["url"] for u in load("universities.json",[])})
for name,url in sites.items():
    try:
        r=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"}),timeout=25)
        p=Links(); p.feed(r.read().decode("utf-8","ignore"))
        links={urllib.parse.urljoin(r.url,h):t for t,h in p.out}
        if name in seen:
            new+=[{"site":name,"title":t[:150],"url":u,"found":today} for u,t in links.items() if u not in seen[name]]
        seen[name]=sorted(set(seen.get(name,[]))|set(links))
    except Exception: failed.append(name)
json.dump(seen,open("seen.json","w"))
json.dump({"checked":today,"failed":failed,"new":(new+old["new"])[:200]},open("status.json","w"),ensure_ascii=False)
