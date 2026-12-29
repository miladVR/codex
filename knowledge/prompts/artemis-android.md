# آزمون اندروید با Google ARTEMIS و Codex

۲۰۲۶/۱۲/۲۹ · [ریلز](https://www.instagram.com/reel/Dhe5s1psS8S/) · [مخزن رسمی](https://github.com/google/artemis) · [راهنمای MCP](https://github.com/google/artemis/blob/main/mcp_server/README.md)

ARTEMIS ابزار خودکارسازی اندروید با سرور MCP است. عامل برنامه‌نویسی می‌تواند ساخت برنامه را بر عهده بگیرد و آزمون رابط کاربری را به ARTEMIS بسپارد. نرخ تکمیل بالای ۹۹٪ در AndroidWorld گزارش تیم پروژه است و به برنامه شما تعمیم داده نمی‌شود. پرامپت‌ها بر اساس دو مثال ویدیو تدوین شده‌اند و روی دستگاه اجرا نشده‌اند.

## شروع در ویندوز

از شبیه‌ساز خالی یا دستگاه آزمایشی مجاز با USB debugging استفاده کنید. Git را آماده کنید. در PowerShell اجرا کنید:

```powershell
git clone https://github.com/google/artemis.git
Set-Location artemis
.\start.bat
```

اسکریپت ممکن است وابستگی‌ها را نصب کند و برای تغییر تنظیمات سراسری MCP و قواعد ابزارها پیشنهاد بدهد. فقط اتصال مورد نیاز را انتخاب کنید. ارائه‌دهنده مدل و دسترسی لازم را طبق راهنمای نسخه نصب‌شده تنظیم کنید. هزینه و نحوه پردازش تصاویر را پیش از تست بررسی کنید.

برای بررسی وضعیت و دریافت نمونه تنظیمات دستی Codex در پوشه پروژه:

```powershell
uv run artemis doctor
uv run artemis mcp --generate-config codex
```

دستور دوم فقط تنظیمات را چاپ می‌کند. اگر اتصال خودکار انجام شده، دوباره ثبت نکنید. در صورت خطا ابتدا mobile_diagnose را اجرا کنید.

## آزمون اول | Flash

هدف، خواندن درصد باتری بدون تغییر تنظیمات است.

> Use ARTEMIS Flash on the designated Android test device. Stop if the target is ambiguous. Open Settings, navigate to Battery and report the current battery percentage and the UI label supporting it. Change nothing. If the percentage is hidden, report BLOCKED without guessing.

## آزمون دوم | Pro

هدف، بررسی مسیر ورود در نسخه آزمایشی و تشخیص پنجره‌های مزاحم است.

> Build the debug APK from the current project using its documented build command. Stop if the build fails. Install only on the designated disposable emulator. Do not uninstall existing apps or clear data. Use ARTEMIS Pro with checkpoint verification to launch the app, sign in using the preconfigured test account and verify that the expected home screen appears. If credentials are missing, stop. Record unexpected dialogs before dismissing them. Never grant permissions or accept terms automatically. Capture a redacted screenshot after login only if no sensitive content is visible. Relaunch once to check whether dialogs recur. Report PASS, FAIL or BLOCKED for each step, with expected and observed results and reproduction steps. Never include secrets in the report.

## ارزیابی

- نتیجه ورود را با نشانگر مشخص صفحه مقصد بسنجید. بسته شدن فرم ورود کافی نیست.
- نبود دستگاه یا حساب تست را از خطای برنامه جدا ثبت کنید.
- نسخه برنامه، نسخه اندروید، زبان رابط و شواهد پاک‌سازی‌شده را ثبت کنید.
- تصاویر خصوصی، کلیدها و گزارش خام را در مخزن عمومی نگذارید. پس از آزمون اتصال اشکال‌زدایی را قطع کنید.
