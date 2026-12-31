# بازتولید بنچمارک
در پوشه موقت جدا clone هر مخزن با commit ثبت‌شده در گزارش اصلی را انجام بده. پیش از اجرا نسخه/مجوز/وابستگی‌ها و سیاست‌های داده را مرور کن. محیط آزمایش Node 24.24.0 / Python 3.12.16. نسخه آزمون headroom-ai 0.46.0، @playwright/mcp 0.0.88 و @sparticuz/chromium 158.0.1. بسته‌های npm بدون lifecycle script نصب شدند. مرورگر در محیط موقت و صرفاً صفحات loopback آزمایش شد. از اجرای بی‌قید در محیط اصلی خودداری شود.
برای components.mjs فایل‌های omni-poll.ts و op-duration.ts را از commit ثبت‌شده با git show مسیرهای open-sse/handlers/videoGeneration/pollRetry.ts و frontend/src/app/shared/helpers/chronic_duration.ts تهیه کن. کد اصلی این مخازن در این آرشیو بازنشر نشده. مجموعه تست‌های OpenWhispr از مخزن: test/workers/trimSilence.test.js، test/utils/unsupportedSpeechLanguages.test.js، test/utils/splitAtSentenceEnds.test.js، test/helpers/audioContentSniff.test.js، test/helpers/audioActivityDetector.test.js، test/helpers/audioFeaturePolicy.test.js (نیاز به i18next 26.3.6). با node --test اجرا شوند. برای اجرای headroom HEADROOM_OFFLINE=1 و محیط نصب جدا استفاده شد. اعداد شواهد گزارش شده‌اند و زمان‌ها به محیط وابسته‌اند.


## mcp_full.py

~~~text
import subprocess,json,threading,http.server,time,os,re
from pathlib import Path
class H(http.server.BaseHTTPRequestHandler):
 def do_GET(self):
  b=b"""<!DOCTYPE html><html dir="rtl" lang="fa"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><form onsubmit="event.preventDefault();document.querySelector('output').textContent='OK'"><label>Name<input required></label><button>Submit</button><output></output></form><button disabled>Blocked</button></html>"""
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers();self.wfile.write(b)
 def log_message(self,*a):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=server.serve_forever,daemon=True).start()
with open('mcp-stderr.log','w') as err:
 p=subprocess.Popen(['node','runtime/node_modules/@playwright/mcp/cli.js','--headless','--isolated','--no-sandbox','--executable-path','/tmp/chromium'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err,text=True)
 i=0
 def rpc(method,params=None):
  global i
  i+=1;p.stdin.write(json.dumps(dict(jsonrpc='2.0',id=i,method=method,params=params or {}))+'\n');p.stdin.flush()
  while True:
   l=p.stdout.readline()
   if not l:raise RuntimeError('server exited')
   r=json.loads(l)
   if r.get('id')==i:
    if 'error' in r:raise RuntimeError(r['error'])
    return r['result']
 def tool(n,a):
  r=rpc('tools/call',dict(name=n,arguments=a))
  if r.get('isError'):raise RuntimeError(r)
  return '\n'.join(x.get('text','') for x in r.get('content',[]))
 try:
  print('initialize',rpc('initialize',dict(protocolVersion='2024-11-05',capabilities={},clientInfo={'name':'optimus-test','version':'1'})),flush=True)
  p.stdin.write('{"jsonrpc":"2.0","method":"notifications/initialized"}\n');p.stdin.flush()
  names=rpc('tools/list')['tools']; print('tools',len(names),flush=True)
  t=time.perf_counter()
  tool('browser_navigate',{'url':f'http://127.0.0.1:{server.server_port}/'})
  # run_code uses the actual Playwright engine via the MCP server.
  for width in (1440,360):
   for n in range(3):
    tt=time.perf_counter()
    tool('browser_resize',{'width':width,'height':900})
    tool('browser_navigate',{'url':f'http://127.0.0.1:{server.server_port}/'})
    tool('browser_click',{'target':'button[type=submit], form button'})
    empty=tool('browser_evaluate',{'function':"()=>document.querySelector('input').validity.valueMissing && document.querySelector('output').textContent===''"})
    tool('browser_type',{'target':'input','text':'sample'})
    tool('browser_click',{'target':'form button'})
    result=tool('browser_evaluate',{'function':"()=>document.querySelector('output').textContent==='OK' && document.querySelectorAll('button')[1].disabled && document.documentElement.scrollWidth<=innerWidth"})
    print(width,n+1,empty,result,'ms',round((time.perf_counter()-tt)*1000),flush=True)
  print('elapsed ms',round((time.perf_counter()-t)*1000),flush=True)
 finally:
  p.terminate();p.wait(timeout=5)

~~~

## monitor.py

~~~text
import sys,subprocess,time,psutil
with open('mcp-profile.log','w') as f:
 p=subprocess.Popen([sys.executable,'mcp_full.py'],stdout=f,stderr=subprocess.STDOUT)
 peak=0
 while p.poll() is None:
  try:
   root=psutil.Process(p.pid)
   total=sum(x.memory_info().rss for x in [root]+root.children(recursive=True) if x.is_running())
   peak=max(peak,total)
  except (psutil.NoSuchProcess,psutil.AccessDenied):pass
  time.sleep(.05)
 print('exit',p.returncode,'peak summed RSS MiB',round(peak/1024**2,2))

~~~

## headroom_test.py

~~~text
import os,time,json,resource
os.environ['HEADROOM_OFFLINE']='1'
from headroom import compress
from headroom.compress import CompressConfig
fixtures=[
('logs','\n'.join(['2026-01-01 INFO worker ready']*150+['ERROR ERR_592 voltage 37.5']+['2026-01-01 INFO worker ready']*150),['ERR_592','37.5']),
('json',json.dumps([{'id':f'JOB_{i:03}','state':'ok','temperature':20} if i!=147 else {'id':'JOB_147','state':'failed','temperature':87} for i in range(300)]),['JOB_147','failed','87']),
('prose','The target must not exceed 12.5 kg. Approval is required before deployment. '+('Ordinary documentation describes the routine weekly process. '*80),['12.5','kg','Approval','before deployment'])
]
for name,data,must in fixtures:
 for i in range(3):
  t=time.perf_counter()
  try:
   r=compress([{'role':'user','content':'Identify unusual error and preserve constraints.'},{'role':'user','content':data}],model='gpt-4o',config=CompressConfig(compress_user_messages=True,compress_system_messages=False,protect_recent=0))
   msg=json.dumps(r.messages,ensure_ascii=False)
   print(json.dumps({'fixture':name,'run':i+1,'before':r.tokens_before,'after':r.tokens_after,'checks':[x in msg for x in must],'elapsed_ms':round((time.perf_counter()-t)*1000,1),'peak_RSS_MiB':round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,2)}),flush=True)
  except Exception as e:print(name,type(e).__name__,str(e)[:200],flush=True)

~~~

## headroom_verified.py

~~~text
import os,time,json,resource
os.environ['HEADROOM_OFFLINE']='1'
from headroom import compress
from headroom.compress import CompressConfig
fixtures=[
('logs','\n'.join(['2026-01-01 INFO worker ready']*150+['ERROR ERR_592 voltage 37.5']+['2026-01-01 INFO worker ready']*150),['ERR_592','37.5']),
('json',json.dumps([{'id':f'JOB_{i:03}','state':'ok','temperature':20} if i!=147 else {'id':'JOB_147','state':'failed','temperature':87} for i in range(300)]),['JOB_147','failed','87']),
('prose','The target must not exceed 12.5 kg. Approval is required before deployment. '+('Ordinary documentation describes the routine weekly process. '*80),['12.5','kg','Approval','before deployment'])
]
for name,data,must in fixtures:
 for i in range(3):
  t=time.perf_counter()
  try:
   r=compress([{'role':'user','content':'Identify unusual error and preserve constraints.'},{'role':'user','content':data}],model='gpt-4o',config=CompressConfig(compress_user_messages=True,compress_system_messages=False,protect_recent=0,verify_lossless=True))
   msg=json.dumps(r.messages,ensure_ascii=False)
   print(json.dumps({'fixture':name,'run':i+1,'before':r.tokens_before,'after':r.tokens_after,'lossless':r.lossless,'reverted':r.reverted_messages,'checks':[x in msg for x in must],'elapsed_ms':round((time.perf_counter()-t)*1000,1),'peak_RSS_MiB':round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,2)}),flush=True)
  except Exception as e:print(name,type(e).__name__,str(e)[:200],flush=True)

~~~

## components.mjs

~~~text
import assert from 'node:assert/strict';
import {performance} from 'node:perf_hooks';
import {snapTime,detectOverlaps} from './VoiceStudio/electron/src/shared/utils/timeline.js';
import {safeHttpUrl,safeHostname} from './open-seo/src/shared/safe-url.ts';
import {parseSettings} from './open-higgsfield/src/generation/catalog/parse-settings.ts';
import {calculateNewDateRange} from './cal.diy/packages/ui/components/form/date-range-picker/dateRangeLogic.ts';
import {calculateScrollTop} from './chatwoot/app/javascript/dashboard/components/widgets/conversation/helpers/scrollTopCalculationHelper.js';
import {isRetryablePollStatus,parseRetryAfterMs,computePollRetryDelayMs} from './omni-poll.ts';
import {parseChronicDuration} from './op-duration.ts';
const cases=[];
function add(tool,fixture,fn){cases.push({tool,fixture,fn})}
add('VoiceStudio','snap',()=>assert.deepEqual(snapTime(1.1,[1,2],.2),{time:1,candidate:1}));
add('VoiceStudio','overlap',()=>assert.deepEqual([...detectOverlaps([{id:1,start:0,end:2},{id:2,start:1,end:3}])],['1','2']));
add('VoiceStudio','touching',()=>assert.equal(detectOverlaps([{id:1,start:0,end:1},{id:2,start:1,end:2}]).size,0));
add('OpenSEO','url',()=>assert.equal(safeHostname("https://www.example.com/a"),"example.com"));
add('OpenSEO','missing',()=>assert.equal(safeHttpUrl(null),null));
add('OpenSEO','unsafe',()=>{assert.equal(safeHttpUrl('javascript:alert(1)'),null);assert.equal(safeHttpUrl('https://abc:abc@example.com'),null)});
const model={settings:{quality:{type:'enum',values:['low','high'],default:'low'},size:{type:'range',min:1,max:5,default:2},sound:{type:'boolean',default:false}}};
add('OpenHiggsfield','valid',()=>assert.deepEqual(parseSettings(model,{quality:'high',size:5,sound:true}),{quality:'high',size:5,sound:true}));
add('OpenHiggsfield','defaults',()=>assert.deepEqual(parseSettings(model,{}),{quality:'low',size:2,sound:false}));
add('OpenHiggsfield','reject out of range',()=>{assert.throws(()=>parseSettings(model,{size:6}));assert.throws(()=>parseSettings(model,{quality:'unknown'}))});
const d1=new Date('2027-01-01'),d2=new Date('2027-01-05'),d3=new Date('2027-01-08');
add('Cal.diy','start',()=>assert.deepEqual(calculateNewDateRange({clickedDate:d1}),{startDate:d1,endDate:undefined}));
add('Cal.diy','reverse',()=>assert.deepEqual(calculateNewDateRange({startDate:d2,clickedDate:d1}),{startDate:d1,endDate:d2}));
add('Cal.diy','reset',()=>assert.deepEqual(calculateNewDateRange({startDate:d1,endDate:d2,clickedDate:d3}),{startDate:d3,endDate:undefined}));
add('Chatwoot','scroll normal',()=>assert.equal(calculateScrollTop(1000,300,[{scrollHeight:100},{scrollHeight:100},{scrollHeight:100}]),550));
add('Chatwoot','empty',()=>assert.equal(calculateScrollTop(1000,300,[]),850));
add('Chatwoot','zero',()=>assert.equal(calculateScrollTop(0,0,[]),0));
add('OmniRoute','transient',()=>{assert.equal(isRetryablePollStatus(429),true);assert.equal(isRetryablePollStatus(503),true);assert.equal(isRetryablePollStatus(401),false)});
add('OmniRoute','retry header',()=>{assert.equal(parseRetryAfterMs('37'),37000);assert.equal(parseRetryAfterMs('junk'),0)});
add('OmniRoute','backoff cap',()=>assert.equal(computePollRetryDelayMs(2000,6,60000),30000));
add('OpenProject','hours minutes',()=>assert.equal(parseChronicDuration('2h 30m'),9000));
add('OpenProject','empty',()=>assert.equal(parseChronicDuration(''),null));
add('OpenProject','decimal',()=>assert.equal(parseChronicDuration('1.5h'),5400));
for(const {tool,fixture,fn} of cases){const time=performance.now();try{fn();console.log(JSON.stringify({tool,fixture,ok:true,ms:performance.now()-time}));}catch(e){console.log(JSON.stringify({tool,fixture,ok:false,error:e.message,ms:performance.now()-time}));}}
console.log('peak process RSS MiB',process.resourceUsage().maxRSS/1024)

~~~

## seo_fixture.py

~~~text
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',headless=True,args=['--no-sandbox'])
 pg=b.new_page()
 pg.set_content('<html><head><meta name="robots" content="noindex"><script>document.addEventListener("DOMContentLoaded",()=>{let s=document.createElement("script");s.type="application/ld+json";s.textContent=JSON.stringify({"@context":"https://schema.org","@type":"Course","name":"Course A"});document.head.appendChild(s)})</script></head><body><h1>Course A</h1><h1>Learn</h1></body></html>')
 r=pg.evaluate('''()=>({noindex:document.querySelector('meta[name=robots]').content.includes('noindex'),title:document.title,h1:document.querySelectorAll('h1').length,jsonld:document.querySelectorAll('script[type="application/ld+json"]').length})''')
 assert r=={'noindex':True,'title':'','h1':2,'jsonld':1},r
 print(r)
 b.close()

~~~
