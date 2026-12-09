<div align="center">

# 🛠️ OrangeFox R12.0 (`tulip`) · Техническая архитектура и аппаратный аудит

[![English](https://img.shields.io/badge/Language-English-0F766E.svg?style=flat-square)](TECHNICAL.md)
[![Русский](https://img.shields.io/badge/Язык-Русский-6D28D9.svg?style=flat-square)](TECHNICAL.ru.md)
[![Назад в README](https://img.shields.io/badge/Назад-README-10B981?style=flat-square)](../README.ru.md)

![Разделитель](../assets/branding/cyber_60fps_divider.svg)

</div>

> В этом документе собраны низкоуровневые замеры с устройства, разбор патчей криптографии/ELF, логика защиты разделов и детали облачной сборки, вынесенные из [`README.ru.md`](../README.ru.md), чтобы главная страница оставалась понятной новичкам.

---

## 1. Аудит ядра A17 и аппаратных подсистем

- **Встроенное ядро:** `Linux 4.19.325-cip136-st20-SouthWest-NG-0.23.0` (`prebuilt/Image.gz-dtb`, `19,428,196` байт, `GPL-2.0-only`). Установленный источник: `sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng` (ветка `bouquet`, коммит `53e100cb852422ab6d555e83b6b2d7f1b6276448`, поверх `pix106` `0.23.0`), AOSP Clang `22.0.2` (`r596125`), конфиг `sdm660_defconfig + whyred.config + tulip.config` (см. [`KERNEL_SOURCE.md`](KERNEL_SOURCE.md) и [`prebuilt/Image.gz-dtb.ikconfig`](../prebuilt/Image.gz-dtb.ikconfig); побайтовая воспроизводимость не проверялась).
- **Обрезка до одного DTB (`ci/trim_dtb.py`):** вырезает лишние DTB и оставляет единственный профиль `tulip` `SDM 636 PM660 + PM660L MTP E7T`; CI проверяет SHA-256 ядра, строку версии, единственный DTB `E7T` внутри итогового `recovery.img`, длину cmdline `< 512` байт и сжатый ramdisk `<= 34,603,008` байт (`33 MiB`).
- **Проверенные драйверы и HAL:**
  - Дисплей и сенсор: `mdss_dsi_nt36672a_e7t_shenchao_fhdplus_video` (`1080x2280`, `440 dpi`) + `NVTCapacitiveTouchScreen` (`NVT-ts`, `msmgpio 67`) с `TW_NO_SCREEN_BLANK := true` и `FOX_NO_BLANK_DT2W := 1`.
  - Питание и батарея: `QPNP SMB2` + `FG Gen3` через `TW_USE_LEGACY_BATTERY_SERVICES := true` и `/sys/class/power_supply/battery` (устраняет `0%` заряда и спам из-за отсутствия `health@2.1`).
  - USB FunctionFS (`init.recovery.usb.rc`): `ffs.adb`, `ffs.mtp` (`18D1:4EE2`), `ffs.fastboot` (`18D1:4EE0`), а также патч `mtp_MtpServer.cpp` для корректного имени `Xiaomi` / `Redmi Note 6 Pro`.
  - Хранилище и Device Mapper: `F2FS`, `EXT4`, `qti_dynamic_partitions` (`dm-0`..`dm-4`), `AB_OTA_UPDATER := false`.

---

## 2. Инженерный разбор починки дешифрования FBEv2

<div align="center">

![Цепочка дешифрования FBEv2](../assets/branding/fbev2_chain_ru.svg)

</div>

Для запуска дешифрования на холодном старте в `fox_16.0` (`SDM636`) устранены 5 связанных проблем:

1. **Замена битых криптобинарников от `fox_12.1`:** прежние блобы (`tedomi2705`) ссылались на отсутствующие `/sbin/linker64` и `libclang_rt.ubsan_standalone-aarch64-android.so`, не совпадали по символам с `libpuresoftkeymasterdevice.so` и искали `/vendor/firmware_mnt/image/keymaster.mdt`. Заменены на проверенные по байтам бинарники QTI `qseecomd`, `android.hardware.keymaster@3.0-service` и `android.hardware.gatekeeper@1.0-service` с живого `/vendor` `tulip`, стандартным `/system/bin/linker64` и `/dev/binderfs`.
2. **Устранение гонки запуска служб:** из `init.recovery.qcom.rc` удалён преждевременный `start qseecomd/keymaster/gatekeeper`, чтобы `init.recovery.qcom_decrypt.rc` запускал их строго после выставления `crypto.ready=1` скриптом `prepdecrypt`.
3. **Согласование Keymaster `-38` / `-62` на Android 16 и 17:** загрузчик Qualcomm `aboot` передаёт в QSEE TA значения `OS_VERSION` и `OS_PATCH_LEVEL` из заголовка `recovery.img`, а Keymaster 3.0 отклоняет как несовпадение свойств в `configure()` (`-38`), так и откат более новых keyblob (`-62` → `-38`). Начиная с **Build 19**, `BoardConfig.mk` задаёт `--os_version 17.0.0 --os_patch_level 2026-12` (`0x220001ac`), `PLATFORM_SECURITY_PATCH := 2026-12-01`, а `ci/apply_ci_patches.py` удерживает в `prepdecrypt.sh` значения `17 / 2026-12-01` (плюс `use_mapper` `/dev/block/mapper/*`), полностью совпадая с keyblob от живой Android 17 `InfinityX 4.3`.
4. **Зависание заставки из-за отсутствующего системного VINTF-манифеста:** в `fox_16.0` отсутствовал `/system/etc/vintf/manifest.xml` (`android.hidl.manager@1.2::IServiceManager/default`), поэтому `hwservicemanager` ставил `hwservicemanager.disabled=true` и останавливался. Добавление `manifest.xml` (`3,402` Б) и `compatibility_matrix.xml` (`71,968` Б) полностью решило зависание.
5. **Keystore2 SQLite в Android 16/17 + лимит `33 MiB`:** интегрированы `KeystoreInfo::backupDatabase` (`sqlite3_backup`) и `fscrypt_reload_de_keys`, удалён преждевременный `copySqliteDb` из `twrp.cpp`, проведён ELF-аудит и удалены 17 неиспользуемых библиотек (`6,951,488` Б без сжатия, `0` пропущенных символов).

**Проверенные живые метрики (`Build 17` на Android 16 `InfinityX 3.12` и `Build 19` на Android 17 `InfinityX 4.3`):**
- `Build 19` (`Android 17`, без блокировки экрана): `ro.build.version.release=17`, `ro.build.version.security_patch=2026-12-01`, `twrp.decrypt.done=true`, `twrp.all.users.decrypted=true`, `keystore.crash_count=0`, `init.svc.keymaster-3-0=running`, открытые `/sdcard` и `/sdcard/Fox`, планировщик `mmcblk0` `[mq-deadline]` (`read_ahead_kb=512`, `iostats=0`).
- `Build 17` (`Android 16`, без пароля и с паролем): `ro.orangefox.variant=F2FS-FBEv2`, проверен интерактивный ввод пароля, `0` строк `^E:` в `/tmp/recovery.log`, `sys.usb.config=mtp,adb`.
- **Не проверялось:** PIN/пароль на Android 17 для `Build 19`, а также шифрованные прошивки Android 12–16 конкретно на заголовке `17.0.0 / 2026-12-01` из `Build 19`.
- **Благодарность (`FBEv2` и база ядра):** особая благодарность [`xyz-sundram`](https://github.com/xyz-sundram) ([`@sundramsg`](https://t.me/sundramsg) · [`sundrams-playground`](https://github.com/sundrams-playground)) за предоставленные деревья `bouquet`, исходные патчи дешифрования `FBEv2` / `Keystore2` и ядро `SouthWest-NG 4.19.325` (на базе `pix106`).

---

## 3. Динамические разделы, `lptools` и аудит `fastbootd`

### Замеры реального устройства (`6357460b`, `InfinityX 3.12` Android 16, 64 ГБ)

*(Точные размеры логических разделов задаёт текущая прошивка и вариант памяти; цифры приведены как измеренный пример и не универсальны.)*

| Узел раздела | Измеренный размер | Примечание |
| :--- | :--- | :--- |
| `/dev/block/bootdevice/by-name/system` | `5,220,859,904` Б (`~4.86 GiB`) | Физическая база пула `super` |
| `/dev/block/bootdevice/by-name/vendor` | `2,147,483,648` Б (`2.0 GiB`) | Участник пула `super` |
| `/dev/block/bootdevice/by-name/cust` | `871,366,656` Б (`~831 MiB`) | Участник пула `super` (`mmcblk0p63`) |
| `/dev/block/mapper/system` | `1,425,793,024` Б (`~1.33 GiB`) | Выделено `InfinityX`; цель `/system_image` в `twrp.flags` |
| `/dev/block/mapper/system_ext` | `1,018,413,056` Б (`~971 MiB`) | Логический раздел |
| `/dev/block/mapper/product` | `626,683,904` Б (`~598 MiB`) | Содержит `app/`, `priv-app/`, `framework/`, `overlay/`, `lib/`, `lib64/` |
| `/dev/block/mapper/vendor` | `712,097,792` Б (`~679 MiB`) | Цель `/vendor_image` в `twrp.flags` |
| `/dev/block/mapper/odm` | `233,472` Б (`228 KiB`) | Логический раздел |
| `/system/bin/lptools free` | `2,453,708,800` Б (`~2.28 GiB`) | Свободный остаток в `qti_dynamic_partitions` |

### Подтверждённое поведение `fastbootd`, bootloader и `lptools`

- **`lptools` (`/system/bin/lptools`, `110,968` Б):**
  - `Usage: /system/bin/lptools <create|remove|resize|replace|map|unmap|free|unlimited-group|clear-cow>`
  - `Usage: /system/bin/lptools resize <partition name> <newsize>`
  - Живой ресайз с прошивкой крупного GSI **не выполнялся**.
- **`fastbootd` (`TW_INCLUDE_FASTBOOTD := true`, `/system/bin/fastbootd` `2,123,392` Б):**
  - `twrp reboot fastboot` (кнопка меню **Reboot → Fastboot**) штатно запускает `fastbootd` с USB ID `USB\VID_18D1&PID_4EE0` (`Class_FF&SubClass_42&Prot_03`).
  - Команда `adb reboot fastboot` на `tulip` **не переводит** телефон в `fastbootd`.
  - Старые драйверы Xiaomi для Windows (`android_winusb.inf`, `11/03/2016`) не содержат `PID_4EE0` и дают `DEVPKEY_Device_ProblemCode: 28`, пока вручную не назначить `Android Bootloader Interface` в Диспетчере устройств.
  - Из обычного загрузчика `aboot` команда `fastboot reboot recovery` возвращает `OKAY`, но **загружает Android OS вместо рекавери**.

---

## 4. Защита разделов и облачный CI

- **Защита в `partition.cpp` (`ci/apply_ci_patches.py`):**
  - `Is_Protected_Tulip_Partition` жёстко блокирует `Wipe`, `Repair`, `Resize` и прошивку (`canbewiped=0`, `Can_Flash_Img = false`) для `/modem`, `/persist`, `/persist_image`, `/efs1`, `/efs2`, `/efsc`, `/efsg`, `/firmware`, `/bluetooth`, `/dsp`, `/aboot`, `/cmnlib`, `/tz`, `/rpm`, `/keymaster`, `/devcfg`, оставляя `backup=1`.
  - `TWPartition::Wipe` перед очисткой `/cust` безопасно вызывает `PartitionManager.Unmap_Super_Devices()`.
- **GitHub Actions CI (`.github/workflows/build_ofox.yml`):**
  - Постоянный `ccache` (`-M 6G`, `compression=true`, `CCACHE_COMPILERCHECK=content`) и `GOCACHE` со скользящими ключами `github.run_id`, `restore-keys` и безопасной очисткой в пределах `10 GiB`.
  - `ci/apply_ci_patches.py` применяет тёмно-оранжевую тему (`#000000` + `#ed6f02`), видимый слайдер разблокировки (`real_gestures_enable=0`), круглое фото `maintainer.png`, компактный `credits.txt`, стиль `credits_box` (`34px`) и криптопатчи.
