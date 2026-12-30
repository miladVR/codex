# ممیزی ظاهر قالبی در رابط موجود
[ریلز](https://www.instagram.com/reel/DhBNpk4IGSz/) از mahbodpour در ۱۶ دسامبر. مبنا کپشن است. نام دقیق، مجوز، نسخه و سازگاری ابزار تأیید نشده‌اند. این متن اقتباس مستقل است.
## جایگاه
design.existing-ui.review — پیش از Taste برای تشخیص نیاز به تغییر. Web Design Guidelines برای کنترل دسترس‌پذیری و تعامل باقی می‌ماند. [UI Craft](https://github.com/educlopez/ui-craft) و [Anti-Slop UI](https://github.com/Surajmaurya1/anti-slop-ui) نمونه مشابه‌اند. انتخاب قبلی حفظ شد. هیچ نصب، امتیاز یا دسترسی تازه‌ای ثبت نشد.
## پرامپت قابل استفاده
صفحه موجود را با هدف اصلی کاربر از روی تصویر، کد یا نشانی عمومی ارزیابی کن. اگر صفحه قابل مشاهده نیست محدودیت را گزارش کن. پیش از ویرایش، در موبایل و دسکتاپ مسیر انجام کار، ترتیب خواندن فارسی، تراکم کارت‌ها، تمایز اقدام اصلی، خوانایی، فوکوس صفحه‌کلید و وضعیت خالی و خطا را بررسی کن. برای هر ایراد، محل، شاهد، اثر و کوچک‌ترین اصلاح آزمون‌پذیر را بنویس. سلیقه را از مانع انجام کار جدا کن. اگر دلیل کافی نداری طرح را حفظ کن. یک جهت بصری و فهرست اجزایی که حفظ می‌شوند پیشنهاد بده و منتظر تأیید بمان. بعد از تأیید در شاخه مجزا فقط تغییرات تصویری مصوب را اجرا کن. مسیرها، داده، دسترسی و منطق را حفظ کن. قبل و بعد را در عرض ۳۶۰ و ۱۴۴۰ پیکسل با ورودی یکسان مقایسه کن. گزارش تغییر، تست‌ها و روش بازگشت بده.
## آزمون مستقل
سه ورودی مصنوعی در پایتون طبق انتظار به بررسی، حفظ و کمبود داده رسیدند. فقط شمارش دکمه اصلی و یک عرض ثابت خاص بررسی شد. این آزمون کیفیت طراحی، مرورگر یا اسکیل اصلی را نمی‌سنجد.
~~~python
from html.parser import HTMLParser
class Audit(HTMLParser):
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='button' and 'primary' in a.get('class','').split(): self.primary+=1
        if 'width:1200px' in a.get('style','').replace(' ',''): self.fixed=True
def audit(html):
    if not html.strip():return 'insufficient'
    p=Audit();p.primary=0;p.fixed=False;p.feed(html)
    return 'review' if p.primary>1 or p.fixed else 'preserve'
for html,expected in [('<main dir="rtl" style="width:1200px">'+3*'<button class="primary">عملیات</button>'+'</main>','review'),('<main dir="rtl"><button class="primary">ثبت درخواست</button></main>','preserve'),('','insufficient')]:
    assert audit(html)==expected
    print(expected)
~~~