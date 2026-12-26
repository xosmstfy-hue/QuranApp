<!-- SPDX-License-Identifier: GPL-3.0-only -->

<div align="center">

<img src="repo_assets/icon_launcher_round.webp" width="110" alt="QuranApp"/>

# QuranApp — The Holy Qur'an in your hands

An Android app for reading, listening to, and studying the Qur'an — no ads, no tracking, works offline.

[![Release](https://img.shields.io/github/v/release/xosmstfy-hue/QuranApp?label=release&color=1f7a5a&style=flat-square)](../../releases/latest)
[![Downloads](https://img.shields.io/github/downloads/xosmstfy-hue/QuranApp/total?label=downloads&color=1f7a5a&style=flat-square)](../../releases)
[![License](https://img.shields.io/github/license/xosmstfy-hue/QuranApp?label=license&color=1f7a5a&style=flat-square)](LICENSE)
[![Android](https://img.shields.io/badge/Android-7.0%2B-3ddc84?style=flat-square&logo=android&logoColor=white)](#-install)
[![Kotlin](https://img.shields.io/badge/Kotlin-Compose-7f52ff?style=flat-square&logo=kotlin&logoColor=white)](#-build-from-source)

**[🌐 Download page](https://xosmstfy-hue.github.io/QuranApp/)** &nbsp;·&nbsp; **[⬇️ Latest APK](../../releases/latest)** &nbsp;·&nbsp; [العربية](README.md)

</div>

---

## Download

| | |
|---|---|
| **File** | [`QuranApp-2026.11.16.1-debug.apk`](apk/QuranApp-2026.11.16.1-debug.apk) |
| **Version** | `2026.11.16.1` (debug build) |
| **Package** | `com.quranapp.android.debug` |
| **Size** | 55.8 MB (58,514,984 bytes) |
| **Min Android** | 7.0 (API 24) |
| **ABIs** | `arm64-v8a` · `armeabi-v7a` · `x86` · `x86_64` |
| **SHA-256** | `6596d21ec16ca4fede8bc481cc3a1796371aef0886faa2e76461cd117e375610` |

Permanent link: **<https://github.com/xosmstfy-hue/QuranApp/releases/latest>**

```bash
sha256sum -c SHA256SUMS.txt      # inside apk/
```
On Windows: `Get-FileHash .\QuranApp-2026.11.16.1-debug.apk -Algorithm SHA256`

---

## Screenshots

| Mushaf layout | Word by word | Audio player |
|:---:|:---:|:---:|
| <img src="screenshots/01-mushaf.jpg" width="230"> | <img src="screenshots/02-translations.jpg" width="230"> | <img src="screenshots/03-audio.jpg" width="230"> |

| Browse surahs & juz | Home |
|:---:|:---:|
| <img src="screenshots/04-browse.jpg" width="230"> | <img src="screenshots/05-home.jpg" width="230"> |

---

## Features

| Area | What you get |
|---|---|
| 🛡️ **Privacy** | No ads, no in-app purchases, no analytics or tracking, no personal data collected. No sensitive permissions requested. |
| 📙 **Translations** | 51 translations in 25 languages, read several side by side, footnotes preview, available offline after download. |
| 🎙️ **Recitations** | 21 recitations plus 17 translation audio tracks, custom repeat, verse-following auto-scroll, adjustable speed, spotlight mode, background playback. |
| 📖 **Tafsir** | 10 tafsirs in 6 languages, available offline. |
| 🔤 **Word by word** | Word meanings and transliteration in 14 languages, with word audio. |
| 🎨 **Fonts & layout** | Uthmani Hafs, Indopak and KFQPC scripts; adjustable text size; verse-by-verse or Mushaf layout; navigate by chapter, juz or hizb. |
| 🔍 **Search** | Advanced search across translations and the Arabic text, voice search, search history. |
| 🔥 **Extras** | Verse of the day, duas from the Qur'an, bookmarks with notes, personal collections, light and dark themes. |

---

## Install

1. Download the APK from the [releases page](../../releases/latest).
2. Allow installing from the app you opened the file with (browser or file manager).
3. Open the file and follow the prompts.

> **Note:** this is a `debug` build signed with a development key. It will not install over a copy signed with a different key — export your bookmarks and uninstall the previous copy first.

---

## Build from source

**Requirements:** JDK 17 and the Android SDK (compileSdk 37). The Gradle wrapper is included.

```bash
git clone https://github.com/xosmstfy-hue/QuranApp.git
cd QuranApp

echo "sdk.dir=$ANDROID_HOME" > local.properties

./gradlew :androidApp:assembleDebug
./gradlew :androidApp:assembleRelease   # needs a signing key
```

Release builds are signed via environment variables: `QURANAPP_KEYSTORE_FILE`, `QURANAPP_KEYSTORE_PASSWORD`, `QURANAPP_KEY_ALIAS`, `QURANAPP_KEY_PASSWORD`.
Output: `androidApp/build/outputs/apk/debug/`.

---

## Project layout

```text
androidApp/   Android application module: entry point, resources, navigation
shared/       Business logic, database, Compose Multiplatform resources, bundled translations
buildSrc/     Shared build configuration
inventory/    Source data (translations, tafsirs, fonts) and generation tooling
fastlane/     Store metadata: descriptions, screenshots, graphics
gradle/       Gradle wrapper and version catalog
docs/         Project docs and the download page (GitHub Pages)
scripts/      Helper scripts
apk/          Prebuilt APK and checksum
screenshots/  Images used by this README
promo/        Publishing assets: poster and post copy
```

---

## License

| | |
|---|---|
| **License** | GNU General Public License v3.0 — `GPL-3.0-only` |
| **Full text** | [`LICENSE`](LICENSE) (unmodified official text) |
| **Source copyright** | © Faisal Khan (`faisalcodes`) — [upstream project](https://github.com/AlfaazPlus/QuranApp) |
| **Attribution & data sources** | [`NOTICE.md`](NOTICE.md) |
| **Arabic explanation** | [`docs/license-ar.md`](docs/license-ar.md) · [formatted page](https://xosmstfy-hue.github.io/QuranApp/license.html) |

**In short:** the code is free to use, study, modify and redistribute — including commercially — provided you keep the copyright notices, make the complete source available when you distribute a modified version, and impose no further restrictions on recipients.

> ⚠️ **Content data is not covered by the code license.** Translations, tafsirs and fonts come from third parties under their own terms, and audio is streamed from external servers — it is not bundled here. See [`NOTICE.md`](NOTICE.md).

Security policy: [`SECURITY.md`](SECURITY.md) · Changelog: [`CHANGELOG.md`](CHANGELOG.md)
