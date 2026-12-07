<div align="center">

# 🦊 OrangeFox R12.0 · Redmi Note 6 Pro (`tulip`)

**Неофициальное дерево устройства и облачная сборка OrangeFox `R12.0` (`fox_16.0`) для динамического `tulip`**

[![OrangeFox](https://img.shields.io/badge/OrangeFox-R12.0_%7C_fox__16.0-F59E0B?style=flat-square)](https://gitlab.com/OrangeFox/manifest)
[![Device](https://img.shields.io/badge/Устройство-Redmi_Note_6_Pro_(tulip)-00F0FF?style=flat-square)](#overview)
[![F2FS](https://img.shields.io/badge/ФС-F2FS_%2B_EXT4_%2B_Metadata-10B981?style=flat-square)](#fixes)
[![Partition Limit](https://img.shields.io/badge/Лимит_Recovery-64_MiB_(67%2C108%2C864_Б)-8B5CF6?style=flat-square)](#fixes)

[![English](https://img.shields.io/badge/Language-English-00F0FF.svg?style=flat-square)](README.md)
[![Русский](https://img.shields.io/badge/Язык-Русский-8B5CF6.svg?style=flat-square)](README.ru.md)

![Разделитель](assets/branding/cyber_60fps_divider.svg)

</div>

<a id="toc"></a>
## 📋 Содержание

- [Зачем этот проект](#overview)
- [Какие баги исправлены](#fixes)
- [Безопасная проверка и прошивка](#flash-guide)
- [Облачная сборка в GitHub Actions](#cloud-build)
- [Про `Error 1` при прошивке ROM](#error1)
- [GitHub-теги (Topics)](#topics)

---

<a id="overview"></a>
## 🎯 Зачем этот проект

Старые сборки `OrangeFox R11.1` (`fox_12.1`) для `tulip` часто уходили в цикл перезагрузки на `F2FS`, не знали про раздел `/metadata` (`logdump`), имели неверный размер `cust` от `whyred` (`832 MiB`), кривую высоту экрана `2160` и зависали или просили пароль на современном шифровании Android 15/16/17.

Этот репозиторий содержит обновлённое дерево под **актуальный `OrangeFox R12.0` (`fox_16.0`)** и готовый сценарий **GitHub Actions** — всё собирается в облаке, на ПК скачивать десятки гигабайт не нужно.

---

<a id="fixes"></a>
## 🛠️ Какие баги исправлены

| Узел | Проблема старого дерева | Решение в этом дереве |
| :--- | :--- | :--- |
| **`F2FS` и `/metadata`** | В `fstab` и `twrp.flags` был только `ext4`, раздел `/metadata` отсутствовал | Прописаны `f2fs` и `ext4` для `/data` и `/cache`, добавлен `/metadata` (`logdump`), утилиты `check_f2fs` / `checkpoint_gc` / `f2fs_io`, флаги `OF_UNBIND_SDCARD_F2FS=1` и `OF_WIPE_METADATA_AFTER_DATAFORMAT=1` |
| **Шифрование `/data`** | Пароль шифрования / зависание на A16 и A17 | Переключатель `skip_fbe_decryption` в Actions (по умолчанию `true`, `OF_SKIP_FBE_DECRYPTION=1` — без окна пароля и для систем без шифрования; `false` — тест `FBE v2`) |
| **Размер `cust` для `tulip`** | Стояло `872,415,232` Б (`whyred`) | Указан точный размер `mmcblk0p63` на `tulip`: **`871,366,656` байт** (`BOARD_SUPER_PARTITION_SIZE=6240075776`) |
| **Безопасный `twrp.flags`** | Физические `system`/`vendor`/`cust` были с флагом вайпа (`wipeingui`) | Логические разделы перенесены только в `recovery.fstab`, убрана возможность случайно стереть `cust`/`persist`/`modem`, SD-карта и USB-OTG в режиме `auto` |
| **Модель и экран `tulip`** | В конфигах стояло `Redmi Note 5 Pro` и высота `2160` | Прописан `Redmi Note 6 Pro` (`tulip`, `tulip_global`, `twolip`), экран `1080x2280` с учётом выреза (`OF_SCREEN_H=2280`, `OF_STATUS_H=80`) |
| **Лимит `64 MiB`** | Лишние DTB раздували образ | `ci/trim_dtb.py` оставляет только DTB от `tulip` (`E7T`, `msm-id 345`) и проверяет размер `<= 67,108,864` байт |

---

<a id="flash-guide"></a>
## ⚡ Безопасная проверка и прошивка

> **Сначала всегда проверяйте через `fastboot boot`** — текущее рекавери в памяти телефона при этом не перезаписывается.

```bash
fastboot boot recovery.img
```

После проверки работоспособности можно прошить на постоянной основе:

```bash
fastboot flash recovery recovery.img
fastboot reboot recovery
```

---

<a id="cloud-build"></a>
## ☁️ Облачная сборка в GitHub Actions

1. Откройте **Actions → Build OrangeFox R12.0 (tulip) → Run workflow**.
2. Выберите параметры:
   - **`manifest_branch`**: `fox_16.0` (актуальный OrangeFox R12.0 на базе Android 16; резервные варианты `14.1` и `12.1`)
   - **`skip_fbe_decryption`**: `true` (без запроса пароля шифрования и для разделов без шифрования) или `false` (экспериментальная расшифровка `FBE v2`)
3. Готовый `recovery.img` и `.zip` появятся в разделе **Releases** и в артефактах запуска.

*(Для `16 GB` RAM и безлимитных минут на бесплатном аккаунте репозиторий должен оставаться **публичным**.)*

---

<a id="error1"></a>
## 📦 Про `Error 1` (`Block device cust size is too small`)

Ошибка `Error 1` при установке ZIP-прошивок `bouquet` возникает из-за файла `super_dummy.img` / `unsparse_super_empty`, который разработчики ROM собирают с размером `cust` от `whyred` (`832 MiB`) вместо `871,366,656` байт у `tulip`. Этот заголовок зашит **внутри ZIP самой прошивки**, а не в рекавери.

Для исправления любого такого ZIP-архива прошивки за пару секунд используйте:
👉 **[Vektor010/bouquet-dynamic-partitions-fix](https://github.com/Vektor010/bouquet-dynamic-partitions-fix)**

---

<a id="topics"></a>
## 🏷️ GitHub-теги (Topics)

`orangefox` · `orangefox-r12` · `fox-16` · `tulip` · `redmi-note-6-pro` · `sdm636` · `dynamic-partitions` · `f2fs` · `android-recovery` · `github-actions`

---

<div align="center">

![Разделитель](assets/branding/cyber_60fps_divider.svg)

### 🌐 Наши группы, новости и соцсети · NexCore PC / Vektor010

> Подписывайтесь, чтобы не пропускать новые утилиты, гайды, конфиги и обновления:

[![Telegram](https://img.shields.io/badge/Telegram-NexCore_PC_%7C_%40nexcorepc-050814?style=for-the-badge&logo=telegram&logoColor=00F5FF)](https://t.me/nexcorepc/)
[![YouTube](https://img.shields.io/badge/YouTube-%40Skylake159-050814?style=for-the-badge&logo=youtube&logoColor=FF00E5)](https://www.youtube.com/@Skylake159/videos)
[![Steam](https://img.shields.io/badge/Steam-159rus-050814?style=for-the-badge&logo=steam&logoColor=BD00FF)](https://steamcommunity.com/id/159rus/)
[![GitHub](https://img.shields.io/badge/GitHub-Vektor010-050814?style=for-the-badge&logo=github&logoColor=00F0FF)](https://github.com/Vektor010)

<br>

<sub>Если репозиторий оказался полезен — поставьте ⭐ Star и присоединяйтесь к нашему Telegram-сообществу!</sub>

</div>
