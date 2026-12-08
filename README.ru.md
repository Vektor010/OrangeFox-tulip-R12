<div align="center">

<a href="https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17">
  <img src="assets/branding/hero_orangefox_r12.jpg" width="820" alt="OrangeFox R12 · Redmi Note 6 Pro (tulip) · Android 17 + дешифрование FBEv2"/>
</a>

# 🔓 OrangeFox R12.0 (tulip) · Шифрование FBEv2 РАБОТАЕТ! (Проверено на Android 17)

**TWRP / OrangeFox Recovery для Xiaomi Redmi Note 6 Pro (`tulip`) · Дешифрование `/data` (`FBEv2`) · Ядро A17 4.19.325 · Динамика и GSI (`fastbootd`)**

[![FBEv2](https://img.shields.io/badge/FBEv2_Дешифрование-ПРОВЕРЕНО_(Android_17)-10B981?style=flat-square&logo=shield&logoColor=FFFFFF)](#decryption)
[![Release](https://img.shields.io/badge/Unofficial_Release-R12.0--A17-00F0FF?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)
[![Maintainer](https://img.shields.io/badge/Maintainer-Skylake159-F59E0B?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/Vektor010)
[![Actions](https://img.shields.io/badge/CI-GitHub_Actions_%2B_ccache-8B5CF6?style=flat-square&logo=githubactions&logoColor=FFFFFF)](https://github.com/Vektor010/OrangeFox-tulip-R12/actions)
[![Donate](https://img.shields.io/badge/Поддержать-DonationAlerts-FF6B00?style=flat-square&logo=ko-fi&logoColor=FFFFFF)](https://www.donationalerts.com/r/nexcorepc)

[![English](https://img.shields.io/badge/Language-English-00F0FF.svg?style=flat-square)](README.md)
[![Русский](https://img.shields.io/badge/Язык-Русский-8B5CF6.svg?style=flat-square)](README.ru.md)

![Разделитель](assets/branding/cyber_60fps_divider.svg)

</div>

> **Актуальная ссылка на скачивание (всегда обновляется здесь):**
> **[`https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)**

<a id="toc"></a>
## 📋 Содержание

- [Рабочее дешифрование FBEv2 (статус проверки)](#decryption)
- [Как мы починили шифрование (разбор под капотом)](#how-decryption-fixed)
- [Инструкция по прошивке GSI (OrangeFox TWRP и `fastbootd`)](#gsi-guide)
- [Безопасная проверка и прошивка рекавери](#flash-guide)
- [Ядро A17 и аппаратный аудит](#kernel-a17)
- [Полный список исправлений](#fixes)
- [Безопасность разделов и форматирование](#partitions)
- [Важно для владельцев Redmi Note 5 Pro (`whyred`) и `bouquet`](#whyred)
- [Облачная сборка и persistent cache](#cloud-build)
- [Автор сборки, донат и связанные проекты](#author)
- [GitHub-теги (Topics)](#topics)

---

<a id="decryption"></a>
## 🔓 Рабочее дешифрование FBEv2 (реальный статус проверки)

**Автоматическое дешифрование `/data` и внутренней памяти `/data/media/0` теперь работает прямо «из коробки» и проверено на реальном Xiaomi Redmi Note 6 Pro (`tulip`) с зашифрованным Android 17!**

- **`twrp.decrypt.done=true` и `twrp.all.users.decrypted=true`** при чистом холодном старте рекавери, без единой ручной команды.
- **Сохранение настроек и полный MTP:** папка `/sdcard/Fox`, настройки OrangeFox, логи и бэкапы сохраняются на шифрованных прошивках, а внутренняя память сразу видна по MTP (`Xiaomi / Redmi Note 6 Pro`).
- **0 ошибок в `/tmp/recovery.log`:** все 5 системных криптослужб (`hwservicemanager`, `keystore2`, `qseecomd`, `android.hardware.keymaster@3.0-service`, `android.hardware.gatekeeper@1.0-service`) стартуют автоматически в штатном порядке.

| Сценарий шифрования | Статус проверки | Подробности |
| :--- | :--- | :--- |
| **Android 17 (`InfinityX`, SDK 36), штатное шифрование** | 🟢 **ПРОВЕРЕНО** | Проверено вживую на `tulip` (`aes-256-xts` / `aes-256-cts:v2`, холодный старт с флешки и через `fastboot boot`, `/data/media/0` открыт) |
| **Блокировка PIN / графический ключ / пароль (`synthetic password`)** | ⚪ **ЕЩЁ НЕ ПРОВЕРЕНО** | Патчи `KeystoreInfo::backupDatabase` (`sqlite3_backup`) и `fscrypt_reload_de_keys` вшиты в сборку, ожидается проверка на устройстве с паролем |
| **Шифрованные прошивки Android 12 / 13 / 14 / 15 / 16** | ⚪ **ЕЩЁ НЕ ПРОВЕРЕНО** | Используется та же база QTI `keymaster@3.0` + `FBEv2` + защита от понижения SPL в `prepdecrypt.sh`, но на A12–A16 пока не тестировалось |

<div align="center">

![Схема автодешифрования FBEv2](assets/branding/fbev2_chain_ru.svg)

</div>

---

<a id="how-decryption-fixed"></a>
## 🧠 Как мы починили шифрование (разбор под капотом)

Чтобы завести **FBEv2-дешифрование** в базе **`fox_16.0` (Android 16/17)** на `SDM636` (`tulip`), пришлось распутать и устранить цепочку из пяти связанных сбоев:

| # | Найденная причина поломки | Реализованное инженерное решение |
| :--- | :--- | :--- |
| **1** | **Битые криптобинарники от `fox_12.1` (`tedomi2705`)** требовали `/sbin/linker64`, отсутствующую библиотеку `ubsan`, несовпадающий символ `libpuresoftkeymasterdevice.so` и искали несуществующий `/vendor/firmware_mnt/image/keymaster.mdt` | Заменены на проверенные по байтам бинарники QTI `qseecomd`, `keymaster@3.0` и `gatekeeper@1.0`, совпадающие с живым `/vendor` `tulip`, со стандартным `/system/bin/linker64` и `/dev/binderfs` |
| **2** | **Ошибка QSEE Keymaster `-38` (`Configure failed`)** на прошивках с более старым патчем безопасности (`2026-09-01`) по сравнению с рекавери (`2026-11-01`) | В `prepdecrypt.sh` добавлена **защита от понижения (no-downgrade)** для `ro.build.version.security_patch` и OS Version, а также монтирование `/dev/block/mapper/*` |
| **3** | **Зависание на заставке из-за отсутствующего VINTF-манифеста:** `hwservicemanager` не находил `/system/etc/vintf/manifest.xml`, получал `-2`, отключался (`hwservicemanager.disabled=true`) и стопорил запуск HAL | В [`recovery/root/system/etc/vintf`](recovery/root/system/etc/vintf) добавлены системный `manifest.xml` (`android.hidl.manager@1.2::IServiceManager/default`) и `compatibility_matrix.xml` |
| **4** | **Гонка запуска служб + блокировка базы Keystore2 в Android 16/17:** ранний старт сервисов и `copySqliteDb` не работали с активной WAL-базой | Убран преждевременный старт в `init.recovery.qcom.rc` (строго после `crypto.ready=1`), добавлены безопасный снимок `KeystoreInfo::backupDatabase` (`sqlite3_backup`) и `fscrypt_reload_de_keys` |
| **5** | **Превышение лимита загрузчика `tulip` (`33 МиБ` на сжатый ramdisk)** после добавления криптобиблиотек (`34.9 MiB > 33.0 MiB`) | Проведён строгий ELF-аудит зависимостей и удалено 17 неиспользуемых библиотек (`6.95 МБ` без сжатия, `0` потерянных зависимостей) |

---

<a id="gsi-guide"></a>
## 🚀 Инструкция по прошивке GSI (OrangeFox TWRP и `fastbootd`)

### Реальная разметка динамических разделов на `tulip`

На `tulip` используются **динамические разделы `qti_dynamic_partitions`**, объединённые поверх физических разделов `system`, `vendor` и `cust` (`871,366,656` байт) в [`BoardConfig.mk`](BoardConfig.mk) и [`recovery.fstab`](recovery.fstab).

- **Размер логического `system` не фиксирован:** каждая динамическая прошивка при установке сама подгоняет `/dev/block/mapper/system` под свой объём, а остаток держит в пуле `qti_dynamic_partitions` свободным.
- **Реальный пример замеров на телефоне (`InfinityX` A17, 64 ГБ — НЕ является универсальным стандартом для всех ROM):**
  - Физические разделы: `by-name/system = 5,220,859,904` Б (`~4.86 GiB`), `vendor = 2,147,483,648` Б (`2.0 GiB`), `cust = 871,366,656` Б (`~831 MiB`)
  - Логические разделы: `system = 1,425,793,024` Б (`~1.33 GiB`), `system_ext = ~971 MiB`, `product = 626,683,904` Б (`~598 MiB`), `vendor = ~679 MiB`, `odm = 228 KiB`
  - Неразмеченный свободный пул (`/system/bin/lptools free`): **`2,453,708,800` Б (`~2.28 GiB`)**

### Таблица выбора метода

| Способ | Что нужно | Когда выбирать | Реальный статус аудита |
| :--- | :--- | :--- | :--- |
| **Способ 1: OrangeFox `Install Image`** | Без ПК | GSI `.img` помещается в текущий размер `system` (например `<= 1.33 GiB` на замеренной схеме) | 🟢 **Путь проверен:** `/system_image` привязан к `/dev/block/mapper/system` в [`twrp.flags`](recovery/root/system/etc/twrp.flags), метаданные `super` не затираются |
| **Способ 2: Встроенный `fastbootd`** | ПК и USB-кабель | Крупные GSI (`1.5 – 3.5+ ГБ`), требующие расширения `system` | 🟡 **Частично проверен:** `TW_INCLUDE_FASTBOOTD := true` и вход через `Меню → Перезагрузка → Fastboot` (`VID_18D1&PID_4EE0`) подтверждены на устройстве; на Windows старый драйвер Xiaomi 2016 года требует выбора `Android Bootloader Interface` (код 28); сама команда `fastboot flash system` **вживую на GSI ещё не прогонялась** |

> ⚠️ **КРИТИЧЕСКИЕ ПРАВИЛА БЕЗОПАСНОСТИ ПЕРЕД ПРОШИВКОЙ GSI:**
> - **Сделайте резервную копию (`Backup`):** сохраните `Boot`, `Persist`, `Modem` и `EFS`. Они заблокированы от случайной очистки в `twrp.flags` и `partition.cpp`, никогда не пытайтесь форматировать их принудительно.
> - **Не трогайте `Cust` при обычной прошивке GSI:** активные динамические разделы (`system_ext` и др.) хранят экстенты на `cust`.
> - **`Format Data` полностью стирает ваши данные:** выполнение **Очистка → Форматировать Data (`yes`)** безвозвратно удаляет все файлы во внутренней памяти (`/sdcard`), фото, загрузки, приложения и ключи шифрования.

---

### Способ 1: Прошивка через OrangeFox `Install Image` (без ПК)

Подходит, если распакованный `.img` помещается в текущий объём `/dev/block/mapper/system`:

1. Скопируйте распакованный `.img` файл GSI (если он в `.img.xz`, предварительно распакуйте) на MicroSD или во внутреннюю память.
2. В OrangeFox перейдите в **Файлы / Установка → Установить образ (`Install Image`)**.
3. Выберите `.img` → отметьте **`System Image`** (`/dev/block/mapper/system`) → свайпните для прошивки.
4. *(Только при смене базы ROM или по требованию GSI)*: выполните **Очистка → Форматировать Data (`yes`)** *(⚠️ **удаляет все пользовательские данные в `/data` и `/sdcard`**)*.
5. Нажмите **Перезагрузка → Система**.

<details>
<summary>🧪 Экспериментально / для опытных: расширение <code>system</code> через встроенный <code>lptools</code> (вживую с GSI не тестировалось)</summary>

> ⚠️ **Важно:** синтаксис `/system/bin/lptools` проверен прямо в нашей сборке (`Usage: /system/bin/lptools resize <partition name> <newsize>`), **однако живое изменение размера с последующей прошивкой GSI `> 1.33 GiB` внутри TWRP не тестировалось**. Не меняйте размеры вслепую без проверки свободного пула.

1. Проверьте свободный остаток пула в **Терминале OrangeFox**:

```bash
lptools free
```

2. Только если `Free space` хватает на нужный размер *(пример для `3.5 GiB` = `3758096384` байт; после изменения размера перезагрузите recovery перед записью `System Image`)*:

```bash
lptools resize system 3758096384
```

</details>

---

### Способ 2: Через встроенный `fastbootd` (с ПК, для крупных GSI `1.5 – 3.5+ ГБ`)

В [`BoardConfig.mk`](BoardConfig.mk) включён `TW_INCLUDE_FASTBOOTD := true` и встроен `/system/bin/fastbootd`.

1. **Вход в `fastbootd` из OrangeFox:** нажмите **Меню → Перезагрузка → Fastboot** (или `adb shell twrp reboot fastboot`).
   - *Проверено на `tulip`:* этот пункт запускает `fastbootd` с USB ID `VID_18D1&PID_4EE0`. **Команда `adb reboot fastboot` на загрузчике `tulip` НЕ запускает `fastbootd` — всегда входите через меню OrangeFox или `twrp reboot fastboot`.**
2. **Нюанс драйвера на Windows (`PID_4EE0`):** если `fastboot devices` пустой, старый драйвер Xiaomi 2016 года (`android_winusb.inf`) не знает `PID_4EE0` (в Диспетчере устройств висит `Redmi Note 6 Pro` с **Кодом 28**). Откройте **Диспетчер устройств → Обновить драйвер → Найти на компьютере → Выбрать из списка → Устройство Android → `Android Bootloader Interface`**.
3. *(Стандартный сценарий AOSP `fastbootd` — живая прошивка GSI на `tulip` ещё не тестировалась)* Проверьте связь и прошейте `system`:

```bash
fastboot devices
fastboot getvar is-userspace
fastboot getvar is-logical:system
fastboot flash system gsi_system.img
```

> ⚠️ **НЕ удаляйте `product` (`fastboot delete-logical-partition product`) вслепую!**
> Проверка на живом `tulip` (`InfinityX`) показала, что раздел `/dev/block/mapper/product` (`~598 MiB`) реально содержит **`app/`, `priv-app/`, `framework/`, `overlay/`, `lib/`, `lib64/`**. При этом в пуле `qti_dynamic_partitions` **уже свободно `~2.28 GiB`**, что позволяет расширить `system` до `~3.61 GiB` **вообще не трогая `product`**. Удалять `product` допустимо только если ваш GSI прямо этого требует, свободного пула не хватает, и вы понимаете, что для возврата на обычный динамический ROM потом понадобится полная прошивка ROM-архива для пересоздания `product`.

4. **Возврат в OrangeFox и `Format Data`:**
   - ⚠️ Аудит на устройстве подтвердил, что из обычного загрузчика `tulip` (`aboot`) команда **`fastboot reboot recovery` загружает Android OS вместо рекавери**. Используйте кнопку **`Reboot to Recovery`** прямо на экране `fastbootd` телефона (либо зажмите **Громкость Вверх + Питание** при перезагрузке).
   - При чистой установке GSI выполните **Очистка → Форматировать Data** *(⚠️ **удаляет все личные данные**)* и загрузитесь в систему.

---

<a id="flash-guide"></a>
## ⚡ Безопасная проверка и прошивка рекавери

> **Всегда качайте актуальный билд по ссылке релиза:** [`https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)

### Безопасный тест без перезаписи (в ОЗУ)

```bash
fastboot boot recovery.img
```

*(Особенность загрузчика `tulip`: перед повторным `fastboot boot` подряд выполните `fastboot reboot bootloader`.)*

### Постоянная прошивка

1. **Через Fastboot с ПК:**

```bash
fastboot flash recovery recovery.img
```

*(После `fastboot reboot` на `tulip` зажмите **Громкость Вверх + Питание**, либо из системы выполните `adb reboot recovery`.)*

2. **Или прошейте `.zip` архив прямо из текущего TWRP/OrangeFox:** **Установка → выбрать `OrangeFox-R12.0_F2FS-FBEv2-Unofficial-tulip.zip` → свайп**.

---

<a id="kernel-a17"></a>
## ⚙️ Ядро A17 и аппаратный аудит

- **Рабочее ядро:** Android 17 `Linux 4.19.325-cip136-st20-SouthWest-NG-0.23.0` (вшито в [`prebuilt/Image.gz-dtb`](prebuilt/Image.gz-dtb), `19,428,196` байт, оставлен единственный DTB `SDM 636 PM660 + PM660L MTP E7T` для `tulip` через [`ci/trim_dtb.py`](ci/trim_dtb.py)).
- **Жёсткий контроль в CI:** на этапах подготовки и постпроверки `Validate size` сверяются SHA-256 ядра, строка версии, наличие единственного DTB `E7T` внутри итогового `recovery.img`, длина cmdline `< 512` байт и сжатый ramdisk `<= 33 MiB`.
- **Проверенные драйверы и подсистемы:** `NVTCapacitiveTouchScreen` (`NVT-ts`, `msmgpio 67`, `1080x2280`), панель `mdss_dsi_nt36672a_e7t_shenchao_fhdplus_video`, `QPNP SMB2` + `FG Gen3` (`power_supply/battery`, `bms`, `usb`), `qti-haptics`, `dwc3` USB FunctionFS (`ffs.adb`, `ffs.mtp`, `ffs.fastboot`), `F2FS` + `EXT4` + Device Mapper (`dm-0`..`dm-4`).

---

<a id="fixes"></a>
## 🛠️ Полный список исправлений

| Узел | Было ранее | Исправление в сборке |
| :--- | :--- | :--- |
| **Дешифрование FBEv2 (проверено на A17)** | Память не расшифровывалась, настройки сбрасывались, заставка висла | Рабочие QTI `keymaster@3.0`/`gatekeeper@1.0`/`qseecomd`, системный VINTF `manifest.xml`, защита от понижения SPL в `prepdecrypt`, снимок Keystore2 и `fscrypt_reload_de_keys` (A12–A16 и PIN ждут проверки) |
| **Прошивка GSI** | Риск неверного пути при записи образов | Безопасный маппинг `/system_image` → `/dev/block/mapper/system` и `/vendor_image` → `/dev/block/mapper/vendor` в [`twrp.flags`](recovery/root/system/etc/twrp.flags) + `TW_INCLUDE_FASTBOOTD := true` |
| **Авторство, аватар и шрифт** | Светлая тема, стандартная иконка и старая шапка `credits` | `OF_MAINTAINER := Skylake159`, тема `Black.xml` (`#000000` + `#ed6f02`), круглое фото автора и обновлённый `/twres/credits.txt` (шрифт `36px` `credits_box` и DonationAlerts уже в `main` для следующей сборки CI) |
| **Разблокировка свайпом** | Слайдер скрывался за 48px-зоной | Видимый свайп-бар по умолчанию (`real_gestures_enable=0`, `navbar_disable=0`) + увеличенная зона fallback-жеста (`240px`) |
| **Сенсор (`NVT-ts`) и пробуждение** | Конфликт пробуждения экрана | Включены `TW_NO_SCREEN_BLANK := true` + `FOX_NO_BLANK_DT2W := 1` (удалён `TW_SCREEN_BLANK_ON_BOOT`) |
| **Заряд батареи (`0%`)** | Отсутствие HAL давало `0%` и спам логов | Включён `TW_USE_LEGACY_BATTERY_SERVICES := true` с `/sys/class/power_supply/battery` |
| **MTP и имя устройства** | Ошибка `mtp.gs0` и имя `tulip` в Windows | Настроен `ffs.mtp` (`18D1:4EE2`) + патч `mtp_MtpServer.cpp` (`Xiaomi` / `Redmi Note 6 Pro`) |
| **Динамика и циклы падений** | `AB_OTA_UPDATER := true` по умолчанию и сбой `qti-vibrator` | Задано `AB_OTA_UPDATER := false` в [`device.mk`](device.mk), убран битый vibrator HAL и лишние тяжёлые ассеты |

---

<a id="partitions"></a>
## 🔒 Безопасность разделов и форматирование

- **`/cust` (`mmcblk0p63`):** доступен в меню `Wipe`. Так как динамический `system_ext` (`dm-4`) занимает экстенты на `cust`, патч в `TWPartition::Wipe` ([`ci/apply_ci_patches.py`](ci/apply_ci_patches.py)) безопасно вызывает `PartitionManager.Unmap_Super_Devices()` перед форматированием `/cust`.
- **Защита критических разделов (`modem`, `persist`, `efs`, загрузчик):** разделы `persist`, `persist_image`, `firmware`, `modem`, `bluetooth`, `dsp`, `efs1`, `efs2`, `efsc`, `efsg`, `aboot`, `cmnlib`, `tz`, `rpm`, `keymaster`, `devcfg` скрыты из очистки/прошивки (`canbewiped=0`) **и** жёстко заблокированы в `partition.cpp`, но полностью поддерживают **резервное копирование и восстановление (`backup=1`)**.

---

<a id="whyred"></a>
## ⚠️ Важно для владельцев Redmi Note 5 Pro (`whyred`) и `bouquet`

> **Предупреждение о совместимости:** данная сборка OrangeFox R12.0 / TWRP предназначена **строго для Xiaomi Redmi Note 6 Pro (`tulip`)**. **Redmi Note 5 Pro (`whyred`) этим проектом НЕ поддерживается** — **НЕ прошивайте `recovery.img` от `tulip` на `whyred`**.

- **Почему здесь упоминаются запросы Redmi Note 5 Pro TWRP, Redmi Note 5 Pro OrangeFox и `bouquet`?** Единые прошивки семейства **`bouquet`** (Android 15/16/17) часто собираются на общей платформе `SDM636` для `whyred` и `tulip`.
- **Как `tulip` связан с `whyred` (`Error 1`):** внутри унифицированных ZIP-архивов `bouquet` обычно зашита разметка раздела `cust` от `whyred` (`832 MiB`) вместо точного размера `cust` у `tulip` (`871,366,656` байт), из-за чего при установке на Redmi Note 6 Pro возникает ошибка `Error 1: Block device cust size is too small`.
- Для безопасного исправления заголовков ZIP-прошивок `bouquet` под `tulip` используйте отдельный профильный проект автора: **[`Vektor010/bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix)**.

---

<a id="cloud-build"></a>
## ☁️ Облачная сборка и persistent cache

1. Откройте **[Actions → Build OrangeFox R12.0 (tulip) → Run workflow](https://github.com/Vektor010/OrangeFox-tulip-R12/actions/workflows/build_ofox.yml)**.
2. Выберите `manifest_branch` (`fox_16.0`), `build_type` (`Unofficial`/`Beta`) и `skip_fbe_decryption` (`false` по умолчанию для работы FBEv2).
3. Используется постоянный `ccache` (`-M 6G`) и `GOCACHE` со скользящими ключами `github.run_id` и безопасной очисткой в пределах `10 GiB`.
4. При включённом `create_release` артефакты публикуются строго в тег **`R12.0-A17`**.

---

<a id="author"></a>
## 👤 Автор сборки, донат и связанные проекты

- **Автор (`OF_MAINTAINER`):** **`Skylake159`** (GitHub: [`Vektor010`](https://github.com/Vektor010))
- **Последний релиз (Unofficial `R12.0-A17`):** [`releases/tag/R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)
- **Поддержать проект / Донат:** **[`donationalerts.com/r/nexcorepc`](https://www.donationalerts.com/r/nexcorepc)**
- **Telegram:** [`@skylake159`](https://t.me/skylake159) · **Канал:** [`@nexcorepc`](https://t.me/nexcorepc)
- **Связанный патчер для `bouquet` / `whyred`:** [`Vektor010/bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix) (исправляет `Error 1`, вызванную геометрией `cust` от `whyred` в общих сборках `bouquet`).

---

<a id="topics"></a>
## 🏷️ GitHub-теги (Topics)

`orangefox` · `twrp` · `orangefox-r12` · `fox-16` · `tulip` · `redmi-note-6-pro` · `redmi-note-5-pro` · `whyred` · `bouquet` · `sdm636` · `fbev2` · `encryption-fix` · `dynamic-partitions` · `gsi` · `fastbootd` · `f2fs` · `skylake159` · `android-recovery` · `github-actions`

---

<div align="center">

![Разделитель](assets/branding/cyber_60fps_divider.svg)

### 🌐 Наши группы, новости и соцсети · NexCore PC / Vektor010

> Подписывайтесь, чтобы не пропускать новые сборки, утилиты, конфиги и обновления:

[![Telegram](https://img.shields.io/badge/Telegram-%40nexcorepc-050814?style=for-the-badge&logo=telegram&logoColor=00F5FF)](https://t.me/nexcorepc/)
[![Author](https://img.shields.io/badge/Telegram-%40skylake159-050814?style=for-the-badge&logo=telegram&logoColor=10B981)](https://t.me/skylake159)
[![GitHub](https://img.shields.io/badge/GitHub-Vektor010-050814?style=for-the-badge&logo=github&logoColor=00F0FF)](https://github.com/Vektor010)
[![Donate](https://img.shields.io/badge/Donate-nexcorepc-050814?style=for-the-badge&logo=ko-fi&logoColor=F59E0B)](https://www.donationalerts.com/r/nexcorepc)

<br>

<sub>Если репозиторий оказался полезен — поставьте ⭐ Star и присоединяйтесь к нашему Telegram-сообществу!</sub>

</div>
