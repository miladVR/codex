# ساخت فیلم سه‌بعدی با C++ و عامل کدنویسی

[ریلز](https://www.instagram.com/reel/DhQ-LH5vts0/) · [مخزن منطبق با کپشن](https://github.com/petergpt/cpp-3d-styles) · [پوشه کامل اسکیل](https://github.com/petergpt/cpp-3d-styles/tree/main/skills/code-to-video-cpp)

در ۲۹ دسامبر ۲۰۲۶ مخزن ۶۳۰ سبک و ۱۵ فیلم بلندتر معرفی می‌کند. هدف، انتخاب زبان بصری و نوشتن صحنه تازه با کد است. جست‌وجوی توصیفی حداکثر سه نتیجه دارد. دستورهای زیر برای استفاده آینده‌اند و در این آرشیو اجرا نشده‌اند.

## دریافت وابستگی‌ها و انتخاب سبک

نسخه کامل متن اسکیل در انتهای سند نگهداری شده است. برای اسکریپت‌ها، داده‌ها و نمونه‌ها از مخزن اصلی استفاده کنید. در پوشه تازه با Git و Python 3:

```bash
git clone --depth 1 https://github.com/petergpt/cpp-3d-styles.git
cd cpp-3d-styles/skills/code-to-video-cpp
git rev-parse HEAD
python3 scripts/styles.py find "warm copper reflections drifting sparks" --simple
```

برای آشنایی با روند کار، شماره ۵۰۳ مثال راهنمای اصلی است. آن را با شناسه انتخابی جایگزین کنید:

```bash
python3 scripts/styles.py show 503
python3 scripts/styles.py code 503
python3 scripts/styles.py extract 503 ./study
```

## پرامپت تألیفی برای Codex یا Claude Code

> Read skills/code-to-video-cpp/SKILL.md in this repository. Create an original silent 18-second 3D short about crossing from 2026 into 2027. A small copper bead rolls uphill along a spiral, pauses at the rim and falls into a reflecting pool. Its ripples reveal the new year. Search by light, material and motion. Compare up to three real recipe IDs, select the strongest match and explain why. Adapt the C++ in a separate working directory. Keep the camera continuous and the bead physically grounded. Inspect the build requirements and render preview frames at the start, rim, impact and reveal. Fix clipping and timing before exporting 432 frames at 24 fps, 1920x1080. Deliver MP4, editable source, license notices, reproduction commands and verified duration. Report any missing dependencies honestly.

## کنترل خروجی

- مطابقت حرکت دوربین، سایه تماس و ثبات بازتاب‌ها را در چند فریم متوالی بررسی کنید.
- مجوز MIT را کنار نسخه‌های توزیع‌شده نگه دارید. رسانه‌های اشخاص ثالث مجوز جداگانه می‌خواهند.
- برای فیلم صنعتی، مسیر قطره مس از خروجی کوره تا قالب را با مرجع تأییدشده فرایند جایگزین داستان کنید.

## مجوز اصلی

MIT License

Copyright (c) 2026 petergpt and contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.


## متن کامل SKILL.md

Git blob: 4ded53bd28582fe6538fd63ff5a4325cd91ef173

~~~~~~markdown
---
name: code-to-video-cpp
description: Find a C++ 3D Styles recipe or working example. Direct, animate, render and review original C++ films, including performance, camera, lighting, sound and shot revisions.
---

# Code to Video (C++)

## Find a look

Run `python3 scripts/styles.py` from this skill folder with one command below. Stop as soon as the request is answered. Leave the catalogue, viewer, media and other guides closed.

- **Number, exact name or viewer link** → `show 503` for one recipe. If the user pasted the recipe, use it directly.
- **Description** → `find "rain soaked neon reflections"` for up to three matches. Search for material, light or movement. Leave the new plot out of the query. Add `--simple` for restraint. Read just the chosen recipe with `show`.
- **Adapt it** → `code 503` identifies the entry points and what to keep or change. Use `extract 503 ./study` for an editable copy. Stop there for a source handoff. When editing, inspect the indicated functions first.
- **See movement** → `sample 503 ./reference.mp4`. The full package has every clip. For alternatives, filters and builds, see [style commands](references/atlas.md).

Substitute the chosen ID. Carry the technique to the new subject. Preserve the user's story and timing.

## Make or revise a film

Follow the [production and independent review workflow](references/filmmaking.md). Start at the requested stage. Prove the hardest beat in motion, keep approved work intact and verify the final encode. Finished films require independent picture and sound review by GPT-6.3-Astra with the Video Tool plugin. Report any unverified review.

~~~~~~
