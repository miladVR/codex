# ارزیابی Explainer Video
تاریخ ۳۱ دسامبر ۲۰۲۶. [پست](https://www.instagram.com/p/Dg9iyyFJk7E/). لینک kaomae/explainer-video در پست قابل دسترسی نبود. مخزن متناظر با کارکرد و توضیح [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) با مجوز MIT، نسخه 4.0.0، commit 204b6bec0b8b6e8050a1fccdfd36e2de9a115537 دریافت شد. Node 24، playwright-core 1.65.2 و three 0.170.0 نصب شدند (npm ci بدون lifecycle scripts). Chromium 158.0.8127.0.
## جایگاه و انتخاب
media.explainer.code — موشن توضیح مفاهیم، داده، نمودار و آموزش. هم‌پوشانی با Cinetic (فیلم معرفی، طراحی بصری سفارشی) و Motion Studio (خط تولید کامل سناریو تا تحویل). به‌عنوان گزینه تازه در همین دسته با وظیفه خاص ثبت می‌شود. برتری عددی روی ورودی همسان نسبت به آنها ثابت نشده. سبک‌های عمومی را با طراحی اصیل استفاده کن؛ دارایی و موسیقی محافظت‌شده یا اثر مشخص بازسازی نشود.
## آزمون واقعی
یک صحنه ۴ ثانیه‌ای اصیل فارسی، از داده تا یادگیری، بدون صدا یا مدل تولیدی، با ExplainerStage پیاده شد. دو نسبت تصویر 16:9 و 9:16 در readcheck نهایی قبول شدند (minPixelStd 38.73/36.10، maxMotionDiff 7.94/7.84). نمونه منفی ثابت و خالی به‌درستی رد شد (exit 1 هر دو نسبت). چهار مجموعه منتخب unit tests (repo-ingest, server, output-path, ready-timeout) 14/14 پاس. رندر اولیه هر دو 1080p H.264، 24 fps، 96 frame و چهار ثانیه با زمان 16.686 و 17.279 ثانیه؛ پس از دیدن نمونه، ترتیب افقی راست به چپ و خط اتصال عمودی اصلاح شد، QA مجدد قبول. منابع حافظه اندازه گیری نشدند. کل suite و همه ۱۳۳ سبک، TTS و صدا آزمایش نشده‌اند. هزینه API تولید ویدیو در آزمون صفر، با هزینه منابع محلی. کیفیت بصری نسبی و برتری نسبت به Cinetic نیازمند یک مسئله و داده همسان است.
## راهنمای اجرا
در checkout معتبر با فایل قفل، npm ci --ignore-scripts؛ Node، Chromium و ffmpeg لازم. فایل HTML صحنه اصیل را با import از /core/runtime/stage.js ایجاد کن، زمان deterministic باشد، متن و قاب امن هر دو نسبت بررسی شوند. اجرا:
```sh
CHROME_PATH=/path/to/chromium node core/render/readcheck.mjs /path/to/index.html --aspect both
CHROME_PATH=/path/to/chromium node core/render/render-video.mjs /path/to/index.html --aspect 16:9 --fps 24 --out output.mp4
```
با ffprobe مدت، codec و ابعاد و با ffmpeg decode سلامت را کنترل کن. در صورت نیاز به نریشن، مدل/مجوز/هزینه مجاز را مستقل بررسی و ابتدا آزمون کن. بدون ضرورت صدا اضافه نکن.
## کد نمونه مستقل
```html
<!doctype html><html lang="fa"><meta charset="utf-8"><body><script type="module">
import { ExplainerStage } from "/core/runtime/stage.js";
const st=new ExplainerStage({id:"opt-learning",title:"از داده تا یادگیری",duration:4,bg:"#101c28"});
const labels=["شواهد","شایستگی","یادگیری"];
st.start(t=>{
 const {ctx:c,W:w,H:h,isPortrait:p}=st;
 const grd=c.createLinearGradient(0,0,w,h);grd.addColorStop(0,"#101c28");grd.addColorStop(1,"#264554");c.fillStyle=grd;c.fillRect(0,0,w,h);
 const alpha=Math.min(1,t*3+.15), space=p?430:495, x0=p?w*.5:w*.5+space, y0=p?620:580;
 st.drawText("از داده تا یادگیری",w/2,p?290:210,{size:p?86:110,align:"center",color:"#fae9d4",family:"Noto Sans Arabic",maxWidth:w-170});
 st.drawText("مسیر توسعه شایستگی",w/2,p?420:325,{size:p?46:56,align:"center",color:"#a9c8ca",family:"Noto Sans Arabic",maxWidth:w-170});
 for(let i=0;i<3;i++){
  let x=p?x0:x0-i*space,y=p?y0+i*space:y0;
  let g=Math.max(0,Math.min(1,(t-i*.65)*1.5)),r=130+g*16;
  c.strokeStyle="#719c9f";c.lineWidth=5;
  if(i<2&&!p){c.beginPath();c.moveTo(x-r-18,y);c.lineTo(x-space+r+18,y);c.stroke();}
  c.fillStyle="#0e232d";c.beginPath();c.arc(x,y,r,0,Math.PI*2);c.fill();
  c.lineWidth=24;c.strokeStyle="#ba8056";c.beginPath();c.arc(x,y,r-18,-Math.PI/2,-Math.PI/2+Math.PI*2*Math.max(.02,g));c.stroke();
  c.fillStyle="#ffd194";c.beginPath();c.arc(x,y,48+g*60,0,2*Math.PI);c.fill();
  st.drawText(labels[i],x,y+r+95,{size:48,align:"center",family:"Noto Sans Arabic",color:"#fae9d4"});
 }
 const progress=t/4;c.fillStyle="#a8c6c3";c.fillRect(w*.12,h*.93,w*.76,5);c.fillStyle="#ffbc7d";c.fillRect(w*.12,h*.93,w*.76*progress,5);
});
</script></body></html>

```
