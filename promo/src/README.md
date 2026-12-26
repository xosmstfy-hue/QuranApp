<!-- SPDX-License-Identifier: GPL-3.0-only -->

# مصادر مواد النشر · Promo sources

هذا المجلد يحتوي **أصول** الصور الترويجية حتى يمكن إعادة توليدها:

| الملف | الناتج |
|---|---|
| `poster.html` | `promo/quranapp-facebook-post*.{jpg,png}` — بوستر 4:5 (2400×3000) |
| `og.html` | `docs/assets/og.jpg` — صورة مشاركة اجتماعية 1200×630 |
| `make_shots.py` | `shots/*.png` — لقطات مقصوصة من `fastlane/` |
| `fonts/` | خطوط Amiri/Cairo محليًا (بلا إنترنت) |

## إعادة التوليد

```bash
python3 promo/src/make_shots.py          # يحتاج Pillow

# البوستر (مقياس 2 ثم تصغير)
chromium --headless=new --no-sandbox --disable-gpu --hide-scrollbars \
  --allow-file-access-from-files --force-device-scale-factor=2 \
  --window-size=1200,1500 --virtual-time-budget=6000 \
  --screenshot=/tmp/poster.png promo/src/poster.html

chromium --headless=new --no-sandbox --disable-gpu --hide-scrollbars \
  --allow-file-access-from-files --force-device-scale-factor=2 \
  --window-size=1200,630 --virtual-time-budget=6000 \
  --screenshot=/tmp/og.png promo/src/og.html
```

ثم حوّل الناتج بـ Pillow إلى JPG/PNG بالمقاسات المطلوبة (2400×3000 و1200×630).

الخطوط المستخدمة: Amiri وCairo (رخصة SIL OFL 1.1)، محمّلة محليًا في `fonts/`.
