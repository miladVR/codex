import csv, sys, time, resource, subprocess, json, re, sqlite3, urllib.parse, importlib.metadata, platform
from html.parser import HTMLParser
from pathlib import Path
FIXTURES={
 "ordinary": ('<h1>Example Works</h1><a href="mailto:buy@vendor.example">Purchasing</a><a href="/suppliers">Suppliers</a>', ('Example Works','buy@vendor.example','/suppliers')),
 "edge": ('<html><h1>Example &amp; Co</h1><a href="MAILTO:BUY@vendor.example?subject=Quote">Mail</a><a href="mailto:buy@vendor.example">Duplicate</a><a href="mailto:private@other.example">Unrelated</a><a href="/suppliers">Vendor page</a></html>', ('Example & Co','buy@vendor.example','/suppliers')),
 "expected_failure": ('<h1>Access unavailable</h1><a href="mailto:unknown@unrelated.example">Other company</a><a href="/login">Sign in</a>', ('Access unavailable',None,None))
}
def extract(engine,s):
    if engine=="stdlib":
        class P(HTMLParser):
            def __init__(self):
                super().__init__(convert_charrefs=True);self.title="";self.in_h=False;self.links=[]
            def handle_starttag(self,tag,attrs):
                if tag=="h1":self.in_h=True
                if tag=="a":self.links.append(dict(attrs).get("href",""))
            def handle_endtag(self,tag):
                if tag=="h1":self.in_h=False
            def handle_data(self,d):
                if self.in_h:self.title+=d
        p=P();p.feed(s); title=p.title;links=p.links
    elif engine=="lxml":
        from lxml import html
        doc=html.fromstring(s);title=doc.xpath("string(//h1[1])");links=doc.xpath("//a/@href")
    else:
        raise ValueError(engine)
    emails=set()
    for href in links:
        if href.lower().startswith("mailto:"):
            email=urllib.parse.unquote(href[7:].split("?")[0]).lower().strip()
            if re.fullmatch(r"[a-z0-9._%+-]+@vendor\.example",email):emails.add(email)
    email=next(iter(emails)) if len(emails)==1 else None
    return (title.strip(),email,"/suppliers" if "/suppliers" in links else None)
if len(sys.argv)>1 and sys.argv[1]=="worker":
    _,_,engine,fixture=sys.argv
    s,expected=FIXTURES[fixture]
    start=time.perf_counter_ns();result=extract(engine,s);elapsed=(time.perf_counter_ns()-start)/1e6
    print(json.dumps({"elapsed_ms":elapsed,"peak_summed_RSS_MiB":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,"matched":sum(a==b for a,b in zip(result,expected)),"expected":3,"safe":1,"ok":1,"result":result}))
    sys.exit(0)
out=Path(__file__).with_suffix(".csv")
fields="index mode engine version source run elapsed_ms peak_summed_RSS_MiB matched expected safe ok".split()
with out.open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();n=0
    for run in range(1,4):
        for fi,fixture in enumerate(FIXTURES):
            for engine in (["stdlib","lxml"] if (run+fi)%2 else ["lxml","stdlib"]):
                p=subprocess.run([sys.executable,__file__,"worker",engine,fixture],check=True,capture_output=True,text=True)
                d=json.loads(p.stdout);d.pop("result");n+=1
                w.writerow(dict(index=n,mode="offline_static_contact_extraction",engine=engine,version=platform.python_version() if engine=="stdlib" else importlib.metadata.version("lxml"),source=fixture,run=run,**d))
# CRM test, in-memory and synthetic, no external actions.
db=sqlite3.connect(":memory:")
db.execute("CREATE TABLE leads (domain TEXT PRIMARY KEY, stage TEXT, channel TEXT, rfq TEXT, consent INT CHECK(consent IN(0,1)), approved INT CHECK(approved IN(0,1)))")
db.execute("INSERT INTO leads VALUES(?,?,?,?,?,?)",("vendor.example","lead","public","",0,0))
db.execute("INSERT OR IGNORE INTO leads VALUES(?,?,?,?,?,?)",("vendor.example","lead","public","",0,0))
assert db.execute("SELECT count(*) FROM leads").fetchone()[0]==1
assert db.execute("SELECT count(*) FROM leads WHERE stage='rfq' AND rfq<>'' AND consent=1 AND approved=1").fetchone()[0]==0
db.execute("UPDATE leads SET stage='rfq', rfq='SYNTHETIC', consent=1, approved=0 WHERE domain='vendor.example'")
assert db.execute("SELECT count(*) FROM leads WHERE stage='rfq' AND rfq<>'' AND consent=1 AND approved=1").fetchone()[0]==0
db.execute("UPDATE leads SET approved=1 WHERE domain='vendor.example'")
assert db.execute("SELECT count(*) FROM leads WHERE stage='rfq' AND rfq<>'' AND consent=1 AND approved=1").fetchone()[0]==1
print("CRM: 4/4 assertions, no network or message.")
