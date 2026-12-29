# طراحی مسابقه بوکس سه‌بعدی در Three.js

[ریلز @ai_with_mage](https://www.instagram.com/reel/DhdoYUTM3W5/) · ۲۰۲۶/۱۲/۲۹

نام و ترتیب تکنیک‌ها از گفتار و کپشن است. متن انگلیسی پرامپت‌ها تألیفی است. سازنده به Claude، مدل‌های MakeHuman و حرکات دانشگاه کارنگی ملون اشاره کرده است. فایل‌های پروژه و مجوزهای آن‌ها بررسی نشده‌اند.

## روش استفاده

ابتدا صحنه پایه را بسازید. برای اصلاح موضعی، دستور همان بخش را اجرا کنید. برای اجرای کامل، متن انتهای صفحه را یکجا بدهید. بعد از هر تغییر، همان لحظه را از همان زاویه مقایسه کنید.

### 1. Human mesh — تناسب اندام و تغییر شکل مفصل‌ها

> Use two distinct rigged adult boxer meshes with gloves, trunks and boots. Check shoulder and elbow skinning in a tight guard.

### 2. Motion capture — انتقال وزن و تماس پا با زمین

> Retarget licensed boxing mocap to both rigs. Align a jab, a parry and recovery. Lock planted feet and prevent glove penetration. Report missing clips.

### 3. Instancing — پر کردن سکوها با هزینه کمتر

> Instance seated background spectators in batches by mesh. Vary clothing colors and poses with a fixed seed. Compare draw calls before and after.

### 4. Normal map — جزئیات سطح پوست و چرم

> Apply subtle tangent-space normal maps to skin and leather separately. Check seam continuity under moving light.

### 5. Roughness map — کنترل برق عرق و زبری پارچه

> Mask lower roughness onto damp skin and keep fabric matte. Preserve highlight detail without a plastic sheen.

### 6. Soft shadows — تماس بصری پا و کف رینگ

> Cast soft shadows onto the canvas. Tune bias until soles appear grounded without shadow acne.

### 7. Rim light — جداسازی بدن از پس‌زمینه

> Place a narrow backlight above and behind the athletes. Keep a thin edge on shoulders without clipping highlights.

### 8. Volumetric light — نمایان شدن مسیر نور در مه

> Add faint scattering inside overhead light cones. Keep faces clear and provide a low-cost fallback.

### 9. Particles — پاشش عرق هم‌زمان با ضربه

> Emit a brief, pooled burst of sweat droplets at glove contact. Inherit impact direction, apply gravity and fade quickly.

### 10. Depth of field — هدایت نگاه به دو ورزشکار

> Focus on the action plane. Keep both faces and gloves readable while softly blurring distant seats.

### 11. Motion blur — نمایش سرعت مشت

> Use motion vectors that include skeletal deformation for subtle glove blur. Disable blur if only camera motion is supported. Check for ghost trails.

### 12. Color grade — یکدست کردن رنگ و کنتراست

> Apply a restrained grade with cool shadows and natural skin tones. Preserve white ropes and dark fabric detail. Avoid double output conversion.

## پرامپت یکپارچه

```text
Build a runnable Three.js scene of two fictional adult boxers sparring in a lit arena. Create an eight-second loop with guard, approach, jab, parry, recovery and reset. Use a stable ringside camera showing both feet during the approach. Inspect available assets first. Use only licensed assets and document sources. Clearly identify any procedural substitutes.
- Human mesh: Use two distinct rigged adult boxer meshes with gloves, trunks and boots. Check shoulder and elbow skinning in a tight guard.
- Motion capture: Retarget licensed boxing mocap to both rigs. Align a jab, a parry and recovery. Lock planted feet and prevent glove penetration. Report missing clips.
- Instancing: Instance seated background spectators in batches by mesh. Vary clothing colors and poses with a fixed seed. Compare draw calls before and after.
- Normal map: Apply subtle tangent-space normal maps to skin and leather separately. Check seam continuity under moving light.
- Roughness map: Mask lower roughness onto damp skin and keep fabric matte. Preserve highlight detail without a plastic sheen.
- Soft shadows: Cast soft shadows onto the canvas. Tune bias until soles appear grounded without shadow acne.
- Rim light: Place a narrow backlight above and behind the athletes. Keep a thin edge on shoulders without clipping highlights.
- Volumetric light: Add faint scattering inside overhead light cones. Keep faces clear and provide a low-cost fallback.
- Particles: Emit a brief, pooled burst of sweat droplets at glove contact. Inherit impact direction, apply gravity and fade quickly.
- Depth of field: Focus on the action plane. Keep both faces and gloves readable while softly blurring distant seats.
- Motion blur: Use motion vectors that include skeletal deformation for subtle glove blur. Disable blur if only camera motion is supported. Check for ghost trails.
- Color grade: Apply a restrained grade with cool shadows and natural skin tones. Preserve white ropes and dark fabric detail. Avoid double output conversion.
Provide individual effect toggles, a reduced mobile preset, start/build commands and a test report distinguishing measured results from estimates.
```

## کنترل کیفیت

- در پخش آهسته، سر خوردن پا، عبور دستکش از بدن و پرش مرز حلقه را بررسی کنید.
- در لحظه تماس، محوشدگی را خاموش کنید تا زمان‌بندی دفاع و پاشش عرق قابل ارزیابی باشد.
- روی موبایل ابتدا مه حجمی و محوشدگی حرکت را خاموش کنید و زمان هر فریم را با حالت کامل مقایسه کنید.
- برای شبیه‌ساز آموزشی، تماس دست با کنترل‌ها و خوانایی نشانگرها را در اولویت بگذارید.
