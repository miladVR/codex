# رالی برفی با پراید در مسیری الهام‌گرفته از جاده چالوس

[ریلز اصلی](https://www.instagram.com/reel/Dhdhe3wAQdF/) · ۲۰۲۶/۱۲/۲۹

ترتیب و موضوع تکنیک‌ها از گفتار و کپشن است. دستورهای انگلیسی تألیفی‌اند و در موتور بازی آزمایش نشده‌اند.

## استفاده مرحله‌ای

در پروژه موجود فقط دستور مربوط به مشکل را اجرا کنید. برای مقایسه، مسیر و ورودی راننده را ثابت نگه دارید و پس از هر تغییر، همان پیچ را بازپخش کنید.

### 1. Procedural Noise — تغییر ضخامت برف کنار جاده

> Blend seeded world-space noise at three scales for uneven snowbanks. Keep the driving line compacted and prevent texture swimming.

### 2. Normal Map — رد لاستیک در پیچ

> Stamp wheel contacts into a persistent track mask, interpolate between samples and blend tread normals only inside the mask. Stop stamping airborne wheels.

### 3. Roughness Map — تشخیص یخ از برف پودری

> Lower roughness on exposed ice and raise it on powder. Use the surface mask to select separate tire grip parameters.

### 4. Ambient Occlusion — تیرگی تماس‌ها

> Add subtle short-range ambient occlusion beneath the chassis and around guardrail posts. Avoid dark halos on snow.

### 5. HDRI Sky — غروب کوهستان

> Light the scene with a licensed sunset HDRI. Align the directional sun with its brightest region and retain snow detail.

### 6. Soft Shadows — سایه درختان روی مسیر

> Enable filtered shadows from trees and the car onto the road. Stabilize shadows during chase-camera movement.

### 7. Planar Reflection — بازتاب دریاچه

> Reflect mountains and trees on flat lake ice with a clipped mirror camera. Fade reflections under snow and skip the pass offscreen.

### 8. Subsurface Scattering — عبور نرم نور از لبه برف

> Approximate light scattering on thin backlit snow ridges with a thickness mask. Keep dense banks opaque.

### 9. Particles — پاشش برف زیر چرخ

> Pool snow particles at tire contacts. Scale emission with slip, speed and loose snow depth. Suppress spray on bare ice.

### 10. Volumetric Light — پرتو چراغ در مه

> Add faint fog scattering inside headlight cones. Respect occlusion and keep the next turn visible.

### 11. Motion Blur — القای سرعت

> Apply restrained velocity-based blur to moving scenery and wheels. Keep the HUD sharp and clear motion history on reset.

### 12. Color Grade — رنگ نهایی غروب

> Balance cool snow shadows with warm highlights. Preserve detail in whites and keep brake lights distinguishable.

## پرامپت یکپارچه برای پروژه جدید

```text
Build an original playable Three.js snow rally time trial with a Pride-inspired compact sedan, a fictional Chalus mountain pass, pine forest, hairpins and a frozen lake. Include keyboard and touch controls, a chase camera, checkpoints, timer, finish and reset. Use fixed-step driving physics with separate traction for packed snow, powder and ice. Make the route playable before adding visual effects.
Procedural Noise: Blend seeded world-space noise at three scales for uneven snowbanks. Keep the driving line compacted and prevent texture swimming.
Normal Map: Stamp wheel contacts into a persistent track mask, interpolate between samples and blend tread normals only inside the mask. Stop stamping airborne wheels.
Roughness Map: Lower roughness on exposed ice and raise it on powder. Use the surface mask to select separate tire grip parameters.
Ambient Occlusion: Add subtle short-range ambient occlusion beneath the chassis and around guardrail posts. Avoid dark halos on snow.
HDRI Sky: Light the scene with a licensed sunset HDRI. Align the directional sun with its brightest region and retain snow detail.
Soft Shadows: Enable filtered shadows from trees and the car onto the road. Stabilize shadows during chase-camera movement.
Planar Reflection: Reflect mountains and trees on flat lake ice with a clipped mirror camera. Fade reflections under snow and skip the pass offscreen.
Subsurface Scattering: Approximate light scattering on thin backlit snow ridges with a thickness mask. Keep dense banks opaque.
Particles: Pool snow particles at tire contacts. Scale emission with slip, speed and loose snow depth. Suppress spray on bare ice.
Volumetric Light: Add faint fog scattering inside headlight cones. Respect occlusion and keep the next turn visible.
Motion Blur: Apply restrained velocity-based blur to moving scenery and wheels. Keep the HUD sharp and clear motion history on reset.
Color Grade: Balance cool snow shadows with warm highlights. Preserve detail in whites and keep brake lights distinguishable.
Provide effect toggles, a low-cost mobile preset with environment reflections instead of a mirror pass, source files, asset licenses, run instructions and measured test results. Flag untested features.
```

## بررسی نتیجه

- با سرعت اولیه یکسان، فاصله توقف روی یخ و برف را مقایسه کنید. تغییر ظاهر به تنهایی اصطکاک را تغییر نمی‌دهد.
- در پیچ تند، مسیر حک‌شده باید با محل تماس چرخ‌ها منطبق بماند.
- پس از بازنشانی، رد محوشدگی فریم قبل نباید باقی بماند.
- هزینه بازتاب و مه را با ثبت زمان هر فریم در بازپخش یکسان بسنجید.