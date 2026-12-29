# پنج روش برای طراحی و کنترل کیفیت سایت با Codex

[ریلز اول](https://www.instagram.com/reel/DhiMDaNIDU0/) · ۲۰۲۶/۱۲/۲۹

تطبیق ابزارها بر پایه نام و توضیح ویدیو انجام شد. لینک‌های دایرکت سازنده در دسترس نبودند. دستورها برای استفاده آینده‌اند.

1. [Taste Skill](https://github.com/Leonxlnx/taste-skill) — جهت بصری، ترکیب‌بندی، تایپوگرافی و هویت صفحه را پیش از اجرا تعیین کن.
2. [Web Design Guidelines](https://github.com/vercel-labs/web-interface-guidelines) — کد را از نظر دسترس‌پذیری، فرم‌ها، پیمایش، تمرکز صفحه‌کلید و حرکت بررسی کن. موارد را با نام فایل و راه اصلاح گزارش کن.
3. [Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md) — محتمل‌ترین تطبیق برای Awesome Design. یک نمونه را مطالعه کن و قواعد رنگ، فاصله‌گذاری و اجزای مناسب پروژه را در DESIGN.md اختصاصی بنویس.
4. تصویر به کد — تصویر مرجع بدون داده شخصی ضمیمه کن. سلسله‌مراتب و نسبت‌ها را استخراج کن. ساختار معنایی و واکنش‌گرا بساز و حالت‌های تعاملی پنهان در تصویر را مشخص کن.
5. [Playwright CLI](https://github.com/microsoft/playwright-cli) — سایت را در مرورگر محلی اجرا کن و مسیرهای مهم را پیش و پس از تغییر ثبت کن.

## راه‌اندازی اختیاری با Node.js و npm

پس از بررسی منبع، در ریشه پروژه اجرا کن. نصب npm با گزینه g سراسری است.

```sh
npx skills add https://github.com/Leonxlnx/taste-skill --skill design-taste-frontend
npx skills add https://github.com/vercel-labs/agent-skills --skill web-design-guidelines
npm install -g @playwright/cli@latest
playwright-cli install --skills
```

## پرامپت آماده برای سایت فارسی

> ابتدا صفحه فعلی و DESIGN.md را بخوان. با توجه به هدف اصلی کاربر و تصویر مرجع، یک جهت بصری مشخص پیشنهاد بده و آن را با اجزای موجود اجرا کن. ساختار RTL، فونت فارسی، نمایش اعداد و متن ترکیبی انگلیسی را بررسی کن. منطق کسب‌وکار و API را ثابت نگه دار. طبق Web Design Guidelines موارد مهم را رفع کن. با Playwright در عرض ۳۹۰ و ۱۴۴۰ پیکسل مسیر اصلی، پیمایش با Tab، اعتبارسنجی فرم و حالت خطا را روی داده آزمایشی بررسی کن. چیزی به سامانه واقعی ارسال نکن. تصاویر قبل و بعد، خطاهای کنسول، تغییرات فایل‌ها و تست‌های اجرا نشده را گزارش کن.