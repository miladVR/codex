# محیط کاری عامل هوش مصنوعی روی لینوکس در پنج گام

بررسی مستندات در ۲۰۲۶/۱۲/۲۹ بر اساس تصویر آموزشی. نصب و آزمون عملی انجام نشده است.

## ۱. میزبان را انتخاب کنید

برای آزمایش، یک ماشین مجازی جدا با داده ساختگی کافی است. برای ادامه کار هنگام خاموش بودن لپ‌تاپ، از طریق SSH به سرور روشن Ubuntu وصل شوید. مراحل بعد را روی همان میزبان با حساب عادی اختصاصی انجام دهید. کلیدها و فایل‌های شخصی را منتقل نکنید.

## ۲. یک عامل ترمینال نصب کنید

[Codex](https://github.com/openai/codex) با npm آماده و مسیر نصب قابل نوشتن برای کاربر:

```bash
npm install -g @openai/codex
codex --version
```

جایگزین، [Claude Code](https://code.claude.com/docs/en/setup). برای نصب‌کننده‌های وب ابتدا فایل را در پوشه آزمایشی خالی دریافت و بررسی کنید. فقط در صورت پذیرش محتوای آن، دستور اجرای جداگانه را بزنید.

```bash
curl -fsSL https://claude.ai/install.sh -o claude-install.sh
less claude-install.sh
```

پس از بررسی، `bash claude-install.sh` و سپس `claude --version`. عامل منتخب را با دستور codex یا claude اجرا و ورود را تکمیل کنید.

## ۳. LifeOS اختیاری

[راهنمای رسمی](https://ourlifeos.ai/install) · [کد منبع](https://github.com/danielmiessler/LifeOS)

پرامپت تصویر:

> Read https://ourlifeos.ai/install and install LifeOS for me.

نسخه پیشنهادی برای ارزیابی اولیه، چون ابزار به فایل‌ها، پوسته و حساب‌های متصل دسترسی دارد:

> Review https://ourlifeos.ai/install as documentation. Do not execute anything yet. Identify compatibility with the installed agent, required permissions, affected files, external services, costs and rollback steps. Propose an isolated test with synthetic data. Do not print secrets or connect personal accounts.

## ۴. نگهداری نشست با Herdr

[نصب](https://herdr.dev/tui/docs/install/) · [اتصال مجدد](https://herdr.dev/tui/docs/persistence-remote/)

```bash
curl -fsSL https://herdr.dev/install.sh -o herdr-install.sh
less herdr-install.sh
```

پس از بررسی، `sh herdr-install.sh` را اجرا کنید. با `herdr` وارد شوید. برای آزمون در همان پنجره دستور زیر را اجرا کنید:

```bash
date
sleep 30
date
```

ابتدا Ctrl+B را بزنید و رها کنید، سپس q را بزنید. پس از ۳۰ ثانیه روی همان میزبان با همان حساب دوباره herdr را اجرا کنید. انتظار می‌رود هر دو زمان دیده شوند. سپس عامل را داخل نشست اجرا کنید. جدا شدن از نشست، انتظار برای پاسخ کاربر یا اتمام اعتبار را رفع نمی‌کند.

## ۵. بازگردانی

قبل از تغییرات بزرگ از پنل میزبان اسنپ‌شات بگیرید. نسخه رمزگذاری‌شده فایل‌های مهم را جدا از سرور نگهداری کنید. یک فایل را در پوشه موقت بازیابی و با اصل مقایسه کنید. هزینه سرور، مدل و فضای بکاپ را جداگانه بررسی کنید.
