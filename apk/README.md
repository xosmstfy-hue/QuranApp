<!-- SPDX-License-Identifier: GPL-3.0-only -->
> This file was added by an AI agent (OpenHands) on behalf of the repository owner.

# Prebuilt APK / نسخة جاهزة للتثبيت

هذا المجلد يحتوي ملف APK مبنيًا من المشروع الموجود في هذا المستودع، مع بصمة التحقق.

| | |
|---|---|
| Package | `com.quranapp.android.debug` |
| Version | `2026.11.16.1-debug` (versionCode `231111147`) |
| File | `QuranApp-2026.11.16.1-debug.apk` |
| Size | 58,514,984 bytes (55.8 MB) |
| Min Android | 7.0 (API 24) |
| Architectures | arm64-v8a, armeabi-v7a, x86, x86_64 |
| SHA-256 | `6596d21ec16ca4fede8bc481cc3a1796371aef0886faa2e76461cd117e375610` |

## التحقق / Verify

```bash
sha256sum -c SHA256SUMS.txt
```

## التثبيت / Install

1. انقل ملف APK إلى جهاز أندرويد.
2. اسمح بتثبيت التطبيقات من مصدر غير معروف للتطبيق الذي تفتح منه الملف.
3. افتح الملف واتبع خطوات التثبيت.

## ملاحظات / Notes

- الإصدار **debug** وموقّع بمفتاح تطوير، لذلك قد لا يُثبَّت فوق نسخة رسمية موقّعة بمفتاح مختلف (يتطلب إزالة النسخة السابقة أولًا).
- الكود المصدري والترخيص: راجع جذر المستودع (`LICENSE`, GPL-3.0) والمشروع الأصلي <https://github.com/AlfaazPlus/QuranApp>.
- للبناء من المصدر: `./gradlew :androidApp:assembleDebug` (يتطلب JDK 17+ وأندرويد SDK).
