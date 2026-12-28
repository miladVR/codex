# طراحی وب‌سایت سه‌بعدی واقع‌گرایانه با هوش مصنوعی

[منبع ویدیو](https://www.instagram.com/reel/Dhfz7q4TMpv/) · ثبت ۲۰۲۶/۱۲/۲۸ · WebGL / Three.js / Prompt Engineering

## اصل پرامپت‌نویسی

برای هر نتیجه بصری، موضوع، تکنیک و معیار قابل مشاهده را کنار هم بنویسید. مثلاً مشخص کنید با اسکرول چه چیزی حرکت می‌کند، کجا متوقف می‌شود و در مسیر برگشت چه اتفاقی می‌افتد.

## هشت نکته ویدیو به ترتیب نمایش

| زمان | تکنیک | کاربرد در صحنه |
|---|---|---|
| ۰۰:۰۶ | Procedural Geometry | فرم بدنه ون را از ابعاد و منحنی‌های قابل تنظیم بسازید. |
| ۰۰:۱۰ | PBR Materials | رنگ بدنه، زبری و بازتاب پوشش شفاف را با نور محیط هماهنگ کنید. |
| ۰۰:۱۳ | GPU Instancing | درخت‌ها و دسته‌های چمن را با هندسه مشترک و تنوع مقیاس و چرخش تکثیر کنید. |
| ۰۰:۱۶ | Procedural Textures | برای جاده شنی از نویز چندمقیاسی در رنگ و ناهمواری سطح استفاده کنید. |
| ۰۰:۱۸ | Shadow Mapping | منبع نور را نزدیک افق قرار دهید تا سایه‌ها بلند شوند و نقشه سایه بسازید. |
| ۰۰:۲۰ | Depth of Field | روی ون فوکوس کنید و پس‌زمینه را به‌آرامی محو کنید. |
| ۰۰:۲۲ | Scroll Animation | هم‌زمان با اسکرول، آشپزخانه و تخت را به ترتیب آشکار کنید. |
| ۰۰:۲۵ | Emissive Materials | چراغ‌ها را در شب درخشان کنید. برای روشن شدن محیط، نور موضعی هم اضافه کنید. |

عنوان Scroll Animation با توجه به بافت جمله از روی متن خودکار تفسیر شده است.

## پرامپت آماده اجرا

نسخه پیشنهادی توسعه‌یافته با جزئیات اجرایی و معیارهای ارزیابی

```text
Build a responsive, interactive 3D camper van landing page using Three.js,
React Three Fiber and GSAP ScrollTrigger. Deliver runnable source, a lockfile,
local setup and build instructions, and a list of assets and licenses.

Start with a three-quarter view of a camper van parked on a gravel road
at golden hour. Use procedural geometry for the rounded van body and wheel
arches, PBR clearcoat paint, and HDR environment lighting. Use GPU instancing
for thousands of grass clumps and distant trees with seeded variation.
Generate non-repeating procedural gravel textures at multiple scales.
Use a low directional sun and shadow mapping for long grounded shadows.
Keep the van sharp with subtle depth of field. Keep HTML text crisp.

Bind the camera and scene to one reversible scroll timeline:
0–30% orbit toward the side door. 30–55% slide the door open and reveal
the kitchen. 55–80% unfold the bed without clipping through cabinetry.
80–100% transition to night, fade in emissive lamps and warm local lights.
Reverse scrolling must restore all previous states without jumps.

Use adaptive pixel ratio and lower shadow resolution on mobile. Disable
depth of field first on slower devices. Respect reduced motion, provide
keyboard-accessible section navigation, and show a static fallback if WebGL
is unavailable. Dispose of GPU resources and scroll handlers on unmount.
Test desktop and mobile layouts and report measured performance separately
from targets. State what was not tested.
```

## کنترل کیفیت و استفاده مجدد

- در عرض‌های ۳۹۰ و ۱۴۴۰ پیکسل، نوشته‌ها و سوژه اصلی بدون بریدگی دیده شوند.
- با رفت و برگشت اسکرول، در و تخت به وضعیت اولیه برگردند.
- در نمای شب، روشنایی چراغ روی اجسام نزدیک دیده شود.
- عملکرد را روی دستگاه هدف بسنجید و نرخ فریم، مرورگر و دستگاه را ثبت کنید.
- برای معرفی شبیه‌ساز صنعتی، ون را با دستگاه و مراحل آشکارسازی را با نمای کلی، کابین، کنترل‌ها و اجرای یک تمرین جایگزین کنید.
