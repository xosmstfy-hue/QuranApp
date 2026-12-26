<!-- SPDX-License-Identifier: GPL-3.0-only -->

<div align="center">

<img src="repo_assets/icon_launcher_round.webp" width="110" alt="QuranApp"/>

# QuranApp — القرآن الكريم بين يديك

تطبيق أندرويد لقراءة القرآن الكريم والاستماع إليه وتدبّره — بلا إعلانات، بلا تتبّع، ويعمل دون إنترنت.

[![Release](https://img.shields.io/github/v/release/xosmstfy-hue/QuranApp?label=release&color=1f7a5a&style=flat-square)](../../releases/latest)
[![Downloads](https://img.shields.io/github/downloads/xosmstfy-hue/QuranApp/total?label=downloads&color=1f7a5a&style=flat-square)](../../releases)
[![License](https://img.shields.io/github/license/xosmstfy-hue/QuranApp?label=license&color=1f7a5a&style=flat-square)](LICENSE)
[![Android](https://img.shields.io/badge/Android-7.0%2B-3ddc84?style=flat-square&logo=android&logoColor=white)](#-التثبيت)
[![Kotlin](https://img.shields.io/badge/Kotlin-Compose-7f52ff?style=flat-square&logo=kotlin&logoColor=white)](#-البناء-من-المصدر)

**[🌐 صفحة التحميل](https://xosmstfy-hue.github.io/QuranApp/)** &nbsp;·&nbsp; **[⬇️ تحميل APK](../../releases/latest)** &nbsp;·&nbsp; [English](README.en.md) &nbsp;·&nbsp; [لقطات الشاشة](#-لقطات-الشاشة) &nbsp;·&nbsp; [المميزات](#-المميزات) &nbsp;·&nbsp; [البناء من المصدر](#-البناء-من-المصدر) &nbsp;·&nbsp; [الترخيص](#-الترخيص-والحقوق)

</div>

---

## 📥 التحميل

| | |
|---|---|
| **الملف** | [`QuranApp-2026.11.16.1-debug.apk`](apk/QuranApp-2026.11.16.1-debug.apk) |
| **الإصدار** | `2026.11.16.1` (نسخة تطوير — debug) |
| **معرّف الحزمة** | `com.quranapp.android.debug` |
| **الحجم** | 55.8 ميغابايت (58,514,984 بايت) |
| **أقل إصدار أندرويد** | 7.0 (API 24) |
| **المعماريات** | `arm64-v8a` · `armeabi-v7a` · `x86` · `x86_64` |
| **بصمة SHA-256** | `6596d21ec16ca4fede8bc481cc3a1796371aef0886faa2e76461cd117e375610` |

الرابط الدائم: **<https://github.com/xosmstfy-hue/QuranApp/releases/latest>**
صفحة التحميل: **<https://xosmstfy-hue.github.io/QuranApp/>**

<details>
<summary><b>التحقق من سلامة الملف قبل التثبيت</b></summary>

```bash
sha256sum -c SHA256SUMS.txt      # داخل مجلد apk/
# أو مباشرة:
sha256sum QuranApp-2026.11.16.1-debug.apk
```

يجب أن تكون النتيجة مطابقة للبصمة أعلاه. على ويندوز:

```powershell
Get-FileHash .\QuranApp-2026.11.16.1-debug.apk -Algorithm SHA256
```

</details>

---

## 📸 لقطات الشاشة

<div align="center">

| وضع المصحف | ترجمة كلمة بكلمة | مشغّل صوتي متقدّم |
|:---:|:---:|:---:|
| <img src="screenshots/01-mushaf.jpg" width="230"> | <img src="screenshots/02-translations.jpg" width="230"> | <img src="screenshots/03-audio.jpg" width="230"> |
| قراءة سطرًا بسطر بتنسيق قريب من المصحف | معنى كل كلمة ونطقها | قارئ، سرعة، تكرار، ومتابعة الآية |

| تصفّح السور والأجزاء | الشاشة الرئيسية |
|:---:|:---:|
| <img src="screenshots/04-browse.jpg" width="230"> | <img src="screenshots/05-home.jpg" width="230"> |
| فهرس السور والأجزاء والأحزاب | آية اليوم وسجل القراءة |

</div>

---

## ✨ المميزات

| المجال | ما يقدّمه التطبيق |
|---|---|
| 🛡️ **الخصوصية** | بلا إعلانات، بلا مشتريات داخلية، بلا تتبّع أو تحليلات، وبلا جمع بيانات شخصية. لا يطلب أذونات حساسة (الموقع، الكاميرا، جهات الاتصال). |
| 📙 **الترجمات** | 51 ترجمة في 25 لغة، عرض عدة ترجمات معًا، معاينة الحواشي والآيات المرجعية دون مغادرة الصفحة، وتوفّرها دون إنترنت بعد التحميل. |
| 🎙️ **التلاوات** | 21 تلاوة و17 مسارًا صوتيًا للترجمة، تكرار مخصّص، تمرير تلقائي يتبع الآية، سرعة تشغيل قابلة للتعديل، وضع Spotlight، وتشغيل في الخلفية. |
| 📖 **التفسير** | 10 تفاسير في 6 لغات، متاحة دون إنترنت. |
| 🔤 **كلمة بكلمة** | معاني الكلمات والنطق الصوتي في 14 لغة. |
| 🎨 **الخطوط** | عدة أنماط للرسم العثماني (Uthmani Hafs، Indopak، KFQPC)، وحجم نص عربي وترجمة قابل للتعديل. |
| ⚙️ **التنسيق** | قراءة آية بآية، أو تنسيق مصحف بعدد أسطر قابل للتعديل، وتنقّل بالسورة أو الجزء أو الحزب. |
| 🔍 **البحث** | بحث متقدّم في الترجمات والنص العربي، بحث صوتي، وسجل بحث. |
| 🔥 **إضافات** | آية اليوم، أدعية القرآن، آيات الحلول، مواضيع قرآنية، مفضّلة مع ملاحظات، مجموعات شخصية، وثيمات فاتحة وداكنة. |

---

## 📲 التثبيت

1. نزّل ملف APK من [صفحة الإصدارات](../../releases/latest).
2. من إعدادات أندرويد، اسمح بالتنصيب من المصدر الذي فتحت منه الملف (المتصفح أو مدير الملفات).
3. افتح الملف واتبع خطوات التثبيت.

> **ملاحظة:** هذه نسخة `debug` موقّعة بمفتاح تطوير. إن كانت لديك نسخة أخرى من التطبيق موقّعة بمفتاح مختلف فلن تُثبَّت فوقها، ويلزم إزالة النسخة السابقة أولًا (صدّر مفضّلتك قبل ذلك).

---

## 🔧 البناء من المصدر

**المتطلبات:** JDK 17 و Android SDK (compileSdk 37)؛ Gradle wrapper مرفق مع المستودع.

```bash
git clone https://github.com/xosmstfy-hue/QuranApp.git
cd QuranApp

# مسار الـ SDK
echo "sdk.dir=$ANDROID_HOME" > local.properties

# نسخة تطوير
./gradlew :androidApp:assembleDebug

# نسخة إصدار (تحتاج مفتاح توقيع)
./gradlew :androidApp:assembleRelease
```

نسخة الإصدار توقّع عبر متغيّرات البيئة: `QURANAPP_KEYSTORE_FILE` و`QURANAPP_KEYSTORE_PASSWORD` و`QURANAPP_KEY_ALIAS` و`QURANAPP_KEY_PASSWORD`.
الناتج في `androidApp/build/outputs/apk/debug/`.

---

## 📁 بنية المشروع

```text
androidApp/   وحدة تطبيق أندرويد: نقطة الدخول، الموارد، التنقّل
shared/       منطق العمل، قاعدة البيانات، موارد Compose Multiplatform، الترجمات المضمّنة
buildSrc/     إعدادات البناء المشتركة بين الوحدات
inventory/    بيانات المصادر (ترجمات، تفاسير، خطوط) وأدوات توليدها
fastlane/     بيانات المتجر: الأوصاف، اللقطات، الرسوم الترويجية
gradle/       Gradle wrapper وكتالوج الإصدارات
docs/         وثائق المشروع
scripts/      سكربتات مساعدة
apk/          نسخة APK جاهزة للتثبيت + بصمة التحقق
screenshots/  لقطات الشاشة المستخدمة في هذا الملف
promo/        مواد النشر: البوستر والنصوص، ومصادرها القابلة لإعادة التوليد في promo/src/
CREDITS.md    الشكر والتقدير
README.en.md  نسخة إنجليزية من هذا الملف
```

---

## ❓ أسئلة شائعة

<details>
<summary><b>هل التطبيق مجاني؟</b></summary>

نعم، مجاني بالكامل بلا إعلانات ولا مشتريات داخلية.
</details>

<details>
<summary><b>هل يحتاج إنترنت؟</b></summary>

لا بعد تحميل الترجمات والتلاوات والتفاسير المطلوبة؛ تُحفظ على الجهاز وتعمل دون اتصال.
</details>

<details>
<summary><b>لماذا APK وليس من متجر Google Play؟</b></summary>

لأن النسخة المنشورة هنا نسخة تطوير (`debug`) مخصّصة للتجربة والتثبيت المباشر. للحصول على نسخة المتجر الرسمية استخدم متجر التطبيقات.
</details>

<details>
<summary><b>هل يمكن تثبيتها بجانب النسخة الرسمية؟</b></summary>

نعم، معرّف الحزمة مختلف (`com.quranapp.android.debug`)، لذا يمكن أن تتواجد النسختان معًا.
</details>

---

## 📄 الترخيص والحقوق

| | |
|---|---|
| **الرخصة** | GNU General Public License v3.0 — `GPL-3.0-only` |
| **النص الكامل** | [`LICENSE`](LICENSE) — النص الرسمي غير المعدّل |
| **حقوق المصدر** | © Faisal Khan (`faisalcodes`) — [المستودع الأصلي](https://github.com/AlfaazPlus/QuranApp) |
| **إشعار المصادر والبيانات** | [`NOTICE.md`](NOTICE.md) |
| **شرح عربي مبسّط** | [`docs/license-ar.md`](docs/license-ar.md) — أو [النسخة المنسّقة](https://xosmstfy-hue.github.io/QuranApp/license.html) |

**بإيجاز:** الكود حرّ للاستخدام والدراسة والتعديل والتوزيع — بما في ذلك الاستخدام التجاري — بشرط الإبقاء على إشعارات حقوق النشر، وإتاحة الكود المصدري عند توزيع نسخة معدّلة، وعدم فرض قيود إضافية على المستلمين.

> ⚠️ **بيانات المحتوى ليست تحت رخصة الكود:** الترجمات والتفاسير والخطوط مصادرها خارجية ولكل منها شروطه، والتلاوات الصوتية تُبثّ من خوادم خارجية ولا تُضمَّن في المستودع. التفاصيل في [`NOTICE.md`](NOTICE.md#٤-بيانات-المحتوى-ترجمات--تفاسير--خطوط--تلاوات).

### 🔒 الأمان والمساهمة

| الملف | الغرض |
|---|---|
| [`SECURITY.md`](SECURITY.md) | الإبلاغ الخاص عن الثغرات، ونطاق السياسة، والتحقق من سلامة الملف |
| [`CHANGELOG.md`](CHANGELOG.md) | سجل تغييرات هذا المستودع وبيانات كل نسخة منشورة |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | إرشادات المساهمة في الكود |
| [`NOTICE.md`](NOTICE.md) | الحقوق ومصادر البيانات |
| [`CREDITS.md`](CREDITS.md) | الشكر والتقدير لأصحاب الكود والمحتوى |

جميع ملفات هذا المستودع المُضافة (التوثيق، صفحة التحميل، اللقطات، مواد النشر) موسومة بـ `SPDX-License-Identifier: GPL-3.0-only` ومنشورة بالرخصة نفسها. للمساهمة في الكود نفسه، المستودع الأصلي للمشروع هو المكان الطبيعي لذلك.
