<div align="center">

<a href="https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17">
  <img src="assets/branding/hero_orangefox_r12.jpg" width="820" alt="OrangeFox R12 · Redmi Note 6 Pro (tulip) · Android 17"/>
</a>

# 🦊 OrangeFox R12.0 · Redmi Note 6 Pro (`tulip`)

**Неофициальное дерево устройства, интеграция ядра A17 и облачная сборка OrangeFox `R12.0` (`fox_16.0`) для динамического `tulip`**

[![Author](https://img.shields.io/badge/Автор_и_сборщик-Skylake159_(Vektor010)-F59E0B?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/Vektor010)
[![Repo](https://img.shields.io/badge/Репозиторий-Vektor010%2FOrangeFox--tulip--R12-00F0FF?style=flat-square&logo=github&logoColor=00F0FF)](https://github.com/Vektor010/OrangeFox-tulip-R12)
[![Releases](https://img.shields.io/badge/Релизы-Скачать_IMG_%26_ZIP-10B981?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/Vektor010/OrangeFox-tulip-R12/releases)
[![Actions](https://img.shields.io/badge/CI-GitHub_Actions_%2B_ccache-8B5CF6?style=flat-square&logo=githubactions&logoColor=FFFFFF)](https://github.com/Vektor010/OrangeFox-tulip-R12/actions)
[![Kernel](https://img.shields.io/badge/Ядро-A17_4.19.325_SouthWest--NG-00F0FF?style=flat-square&logo=linux&logoColor=FFFFFF)](#kernel-a17)

[![English](https://img.shields.io/badge/Language-English-00F0FF.svg?style=flat-square)](README.md)
[![Русский](https://img.shields.io/badge/Язык-Русский-8B5CF6.svg?style=flat-square)](README.ru.md)

![Разделитель](assets/branding/cyber_60fps_divider.svg)

</div>

<a id="toc"></a>
## 📋 Содержание

- [Автор сборки и ссылки](#author)
- [Ядро A17 и аппаратный аудит](#kernel-a17)
- [Исправленные проблемы](#fixes)
- [Безопасность разделов и форматирование](#partitions)
- [Безопасная проверка и прошивка](#flash-guide)
- [Облачная сборка и persistent cache в GitHub Actions](#cloud-build)
- [Связанные проекты `Vektor010` и `Error 1`](#error1)
- [GitHub-теги (Topics)](#topics)

---

<a id="author"></a>
## 👤 Автор сборки и ссылки

- **Автор и сборщик (`OF_MAINTAINER`):** **`Skylake159`** ([`Vektor010`](https://github.com/Vektor010))
- **Репозиторий проекта:** [`github.com/Vektor010/OrangeFox-tulip-R12`](https://github.com/Vektor010/OrangeFox-tulip-R12)
- **Готовые сборки (`.img` / `.zip` / `SHA256SUMS.txt`):** [`OrangeFox-tulip-R12/releases`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases)
- **Сборки, логи и кэши CI:** [`OrangeFox-tulip-R12/actions`](https://github.com/Vektor010/OrangeFox-tulip-R12/actions)
- **Ссылки на автора:** [Telegram (`@skylake159`)](https://t.me/skylake159) · [Канал Telegram (`@nexcorepc`)](https://t.me/nexcorepc) · [GitHub (`Vektor010`)](https://github.com/Vektor010)

---

<a id="kernel-a17"></a>
## ⚙️ Ядро A17 и аппаратный аудит

- **Рабочее ядро:** Android 17 `Linux 4.19.325-cip136-st20-SouthWest-NG-0.23.0` (вшито в [`prebuilt/Image.gz-dtb`](prebuilt/Image.gz-dtb), `19,428,196` байт, оставлен единственный DTB `SDM 636 PM660 + PM660L MTP E7T` для `tulip` через [`ci/trim_dtb.py`](ci/trim_dtb.py)).
- **Жёсткий контроль в CI:** на этапах подготовки и постпроверки `Validate size` сверяются SHA-256 ядра, точная строка версии `4.19.325-cip136-st20-SouthWest-NG-0.23.0` и наличие единственного DTB `E7T` непосредственно внутри итогового `recovery.img`.
- **Проверенные драйверы и подсистемы:** `NVTCapacitiveTouchScreen` (`NVT-ts`, `msmgpio 67`, `1080x2280`), панель `mdss_dsi_nt36672a_e7t_shenchao_fhdplus_video`, `QPNP SMB2` + `FG Gen3` (`power_supply/battery`, `bms`, `usb`), `qti-haptics`, `dwc3` USB FunctionFS (`ffs.adb`, `ffs.mtp`, `ffs.fastboot`), `F2FS` + `EXT4` + Device Mapper (`dm-0`..`dm-4`).

---

<a id="fixes"></a>
## 🛠️ Исправленные проблемы

| Узел | Было ранее | Исправление в сборке |
| :--- | :--- | :--- |
| **Авторство, аватар и тема** | Светлая тема `Cream` (`#F9F1E7`), стандартный силуэт в About | `OF_MAINTAINER := Skylake159`; [`ci/apply_ci_patches.py`](ci/apply_ci_patches.py) задаёт чёрную тему `styles/Black.xml` (`#000000` + `#ed6f02`), круглое фото автора (`About/maintainer.png`) и обновлённый `/twres/credits.txt` |
| **Разблокировка свайпом** | Из за `real_gestures_enable=1` слайдер скрывался, оставалась зона 48 px | По умолчанию включены `real_gestures_enable=0` и `navbar_disable=0` (классический видимый слайдер), а запасная зона жеста расширена до `240 px` (`sense=160`) |
| **Сенсор (`NVT-ts`) и пробуждение** | Конфликт `TW_SCREEN_BLANK_ON_BOOT` и `TW_NO_SCREEN_BLANK` без `FOX_NO_BLANK_DT2W` | Удалён `TW_SCREEN_BLANK_ON_BOOT`, включён `TW_NO_SCREEN_BLANK := true` + `FOX_NO_BLANK_DT2W := 1` (снижение яркости до `0` без отключения панели и сенсора) |
| **Заряд батареи (`0%`)** | Отсутствие HAL `android.hardware.health@2.1` давало `0%` и спам каждую секунду | Включены `TW_USE_LEGACY_BATTERY_SERVICES := true`, `OF_USE_LEGACY_BATTERY_SERVICES := 1` и `TW_CUSTOM_BATTERY_PATH := "/sys/class/power_supply/battery"` |
| **MTP и имя устройства (`Windows`)** | Ошибка `mtp.gs0` (`EBUSY`); `mtp_MtpServer.cpp` передавал `ro.build.product` (`tulip`) + старый кэш `Note 5 Pro` (`05C6:9039`) | Настроен `ffs.mtp` (`18D1:4EE2`) в [`recovery/root/init.recovery.usb.rc`](recovery/root/init.recovery.usb.rc), а `mtp_MtpServer.cpp` пропатчен на передачу `Xiaomi` / `Redmi Note 6 Pro` |
| **Динамические разделы (`super`)** | В AOSP 16 по умолчанию включался `AB_OTA_UPDATER := true` | Жёстко задано `AB_OTA_UPDATER := false` в [`device.mk`](device.mk) — маппятся все 5 разделов (`system_root`, `vendor`, `product`, `system_ext`, `odm`) и удалён лишний `update_engine_sideload` |
| **Циклы падений и лимит размера** | Битый `vendor.qti.hardware.vibrator.service` падал каждые 5 с; ramdisk превышал лимит загрузчика | Удалён несовместимый vibrator HAL и лишние компоненты (`TW_EXTRA_LANGUAGES := false` сохраняет `en`/`ru` и убирает `4.94 МБ` `wqy-microhei.ttf`, `FOX_ENABLE_APP_MANAGER := 0`) |

---

<a id="partitions"></a>
## 🔒 Безопасность разделов и форматирование

- **`/cust` (`mmcblk0p63`):** отображается в обычном списке очистки (`Wipe`) через стандартную галочку (`twrp.flags`). Так как динамический раздел Android 17 (`system_ext` `dm-4`) занимает экстенты на `cust`, патч в `TWPartition::Wipe` ([`ci/apply_ci_patches.py`](ci/apply_ci_patches.py)) безопасно вызывает `PartitionManager.Unmap_Super_Devices()` перед форматированием `/cust`.
- **Защита критических разделов (`modem`, `persist`, `efs`):** разделы `persist`, `persist_image`, `firmware`, `modem`, `bluetooth`, `dsp`, `efs1`, `efs2`, `efsc`, `efsg` и загрузчик (`aboot`, `cmnlib`, `tz`, `rpm`, `keymaster`, `devcfg`) полностью скрыты из меню очистки/форматирования/прошивки (`canbewiped=0`) **и** жёстко заблокированы в `partition.cpp` (`Process_Fstab_Line`, `Wipe`, `Repair`, `Resize`) при сохранении работы **резервного копирования и восстановления (`backup=1`)**.

---

<a id="flash-guide"></a>
## ⚡ Безопасная проверка и прошивка

> **Сначала всегда проверяйте через `fastboot boot`** — текущее рекавери в памяти телефона при этом не перезаписывается.

```bash
fastboot boot recovery.img
```

*(Особенность загрузчика `tulip`: перед повторным `fastboot boot` в одной сессии выполните `fastboot reboot bootloader`.)*

Постоянная прошивка после проверки:

```bash
fastboot flash recovery recovery.img
fastboot reboot recovery
```

---

<a id="cloud-build"></a>
## ☁️ Облачная сборка и persistent cache в GitHub Actions

1. Откройте **[Actions → Build OrangeFox R12.0 (tulip) → Run workflow](https://github.com/Vektor010/OrangeFox-tulip-R12/actions/workflows/build_ofox.yml)**.
2. Выберите `manifest_branch` (`fox_16.0`), `build_type` (`Unofficial`/`Beta`) и `skip_fbe_decryption` (`true` по умолчанию для Android 17).
3. В сборке настроен **persistent `ccache` (`-M 6G`, `compression=true`, `CCACHE_COMPILERCHECK=content`)** и **`GOCACHE`** со скользящими ключами через `github.run_id`, префиксным `restore-keys` и безопасной очисткой старых кэшей после сохранения нового (в рамках лимита `10 GiB`).
4. Готовые `.img`, `.zip`, `SHA256SUMS.txt`, `MD5SUMS.txt`, `build.log` и `ccache_stats.txt` публикуются в **[GitHub Actions Artifacts](https://github.com/Vektor010/OrangeFox-tulip-R12/actions)** и **[GitHub Releases](https://github.com/Vektor010/OrangeFox-tulip-R12/releases)**.

---

<a id="error1"></a>
## 📦 Связанные проекты `Vektor010` и `Error 1`

Ошибка `Error 1: Block device cust size is too small` при прошивке `bouquet` ROM ZIP возникает из-за заголовка `whyred` (`832 MiB`) внутри архива самой прошивки вместо `871,366,656` байт у `tulip`.

- 👉 **[Vektor010/OrangeFox-tulip-R12](https://github.com/Vektor010/OrangeFox-tulip-R12)** — Основной репозиторий (`Skylake159` / `Vektor010`)
- 👉 **[Vektor010/bouquet-dynamic-partitions-fix](https://github.com/Vektor010/bouquet-dynamic-partitions-fix)** — Патчер для `bouquet` ROM ZIP на Android 15/16/17
- 👉 **[Профиль Vektor010](https://github.com/Vektor010)** — Все оптимизаторы, ядра и утилиты автора `Vektor010` / `Skylake159`

---

<a id="topics"></a>
## 🏷️ GitHub-теги (Topics)

`orangefox` · `orangefox-r12` · `fox-16` · `tulip` · `redmi-note-6-pro` · `sdm636` · `dynamic-partitions` · `f2fs` · `android-17` · `skylake159` · `android-recovery` · `github-actions`

---

<div align="center">

![Разделитель](assets/branding/cyber_60fps_divider.svg)

### 🌐 Наши группы, новости и соцсети · Skylake159 (`Vektor010`)

> Подписывайтесь, чтобы не пропускать новые сборки, утилиты, конфиги и обновления:

[![GitHub Repo](https://img.shields.io/badge/Репозиторий-OrangeFox--tulip--R12-050814?style=for-the-badge&logo=github&logoColor=00F0FF)](https://github.com/Vektor010/OrangeFox-tulip-R12)
[![GitHub Profile](https://img.shields.io/badge/GitHub-Vektor010-050814?style=for-the-badge&logo=github&logoColor=8B5CF6)](https://github.com/Vektor010)
[![Telegram Personal](https://img.shields.io/badge/Telegram-%40skylake159-050814?style=for-the-badge&logo=telegram&logoColor=00F5FF)](https://t.me/skylake159)
[![Telegram Channel](https://img.shields.io/badge/Telegram-%40nexcorepc-050814?style=for-the-badge&logo=telegram&logoColor=10B981)](https://t.me/nexcorepc)

<br>

<sub>Если проект оказался полезен — поставьте ⭐ Star репозиторию <a href="https://github.com/Vektor010/OrangeFox-tulip-R12">Vektor010/OrangeFox-tulip-R12</a> и подписывайтесь на <a href="https://github.com/Vektor010">Skylake159 (`Vektor010`)</a>!</sub>

</div>
