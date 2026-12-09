<!-- 1. Project Banner & 2. Language Switch -->
<div align="center">

<a href="https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17">
  <img src="assets/branding/hero_orangefox_r12.jpg" width="820" alt="OrangeFox R12.0 · Xiaomi Redmi Note 6 Pro (tulip) · Дешифрование FBEv2"/>
</a>

# 🦊 OrangeFox R12.0 · Redmi Note 6 Pro (`tulip`)

**Понятный сенсорный Recovery для новичков · Дешифрование FBEv2 (проверено на Android 16 и 17) · Ядро Android 17 и GSI**

<a id="language-switch"></a>

[![English](https://img.shields.io/badge/Language-English-0F766E.svg?style=flat-square)](README.md)
[![Русский](https://img.shields.io/badge/Язык-Русский-6D28D9.svg?style=flat-square)](README.ru.md)

[![FBEv2](https://img.shields.io/badge/FBEv2_Дешифрование-ПРОВЕРЕНО_(A16_%26_A17)-10B981?style=flat-square&logo=shield&logoColor=FFFFFF)](#encryption-fix)
[![Release](https://img.shields.io/badge/Unofficial_Release-R12.0--A17-0F766E?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)
[![Device](https://img.shields.io/badge/Устройство-Redmi_Note_6_Pro_(tulip)-D97706?style=flat-square&logo=xiaomi&logoColor=FFFFFF)](#compatibility)

![Разделитель](assets/branding/cyber_60fps_divider.svg)

</div>

> **Быстрый переход:** [Скачать Recovery](#download) · [Первая установка](#installation) · [Прошивка GSI](#gsi-guide) · [Фикс шифрования](#encryption-fix) · [Частые вопросы](#faq) · [Для разработчиков](docs/TECHNICAL.ru.md)

<details>
<summary>📋 Полное содержание (нажмите, чтобы раскрыть)</summary>

1. [Баннер и переключение языка](#language-switch)
2. [О проекте и для чего это нужно](#about)
3. [Главные возможности](#features)
4. [Исправление шифрования (`FBEv2`)](#encryption-fix)
5. [Скачать Recovery](#download)
6. [Пошаговая установка (для новичков)](#installation)
7. [Инструкция по прошивке GSI](#gsi-guide)
8. [Совместимость и важное про `whyred`](#compatibility)
9. [Важные предупреждения](#warnings)
10. [FAQ и решение проблем](#faq)
11. [Список изменений (Changelog)](#changelog)
12. [Инструкция по сборке](#build)
13. [Авторы и благодарности](#credits)
14. [Лицензия](#license)

</details>

---

<a id="about"></a>
## 📱 О проекте (`OrangeFox Recovery R12.0`)

**OrangeFox Recovery R12.0** (`fox_16.0`) — это современное сенсорное кастомное рекавери для **Xiaomi Redmi Note 6 Pro (`tulip`)** с поддержкой **ядра Android 17** и **динамических разделов**.

Если говорить просто: рекавери запускается отдельно от обычного Android и позволяет безопасно:
- **Устанавливать кастомные прошивки (`.zip`) и образы систем GSI (`.img`).**
- **Делать резервные копии (Backup)** системы и уникальных данных связи телефона (IMEI / Modem / EFS).
- **Восстанавливать телефон**, если сам Android перестал загружаться.

- **Сложные термины простыми словами:**
  - **Прошивка (`.zip`):** полный архив Android именно под `tulip` со всеми драйверами и системными файлами.
  - **GSI (`.img`):** «универсальный» образ только самой системы Android, который ставится поверх существующего vendor на телефоне.
  - **Обычный `fastboot` vs `fastbootd`:** обычный `fastboot` (кролик Xiaomi) служит для прошивки самого `recovery.img`; а **`fastbootd`** запускается прямо из OrangeFox и нужен ПК для автоматического расширения динамических разделов под крупные GSI.

> 🧑‍💻 *Интересуют подробности ядра, библиотек, ELF-аудита и облачной сборки? Откройте [Техническую документацию для разработчиков](docs/TECHNICAL.ru.md).*

---

<a id="features"></a>
## ✨ Главные возможности

| Возможность | Что это даёт пользователю |
| :--- | :--- |
| **Рабочее дешифрование FBEv2** | Автоматически открывает внутреннюю память на зашифрованных **Android 17** (без блокировки экрана проверено на Build 19) и **Android 16** (с паролем и без на Build 17) |
| **Ядро Android 17 (`4.19.325`)** | Плавный экран, рабочий тачскрин (`NVT-ts`), точный процент батареи, передача файлов по USB (`MTP`) и ускоренный ввод/вывод eMMC (`mq-deadline`, `512 КБ`) |
| **Динамика + `fastbootd`** | Безопасные пути для прошивки динамических разделов и встроенный режим `fastbootd` для больших GSI |
| **Защита от кирпича** | Важнейшие разделы `Persist`, `Modem`, `EFS` и загрузчик заблокированы от случайной очистки (при этом `Backup` работает) |
| **Удобный интерфейс** | Чёрно-оранжевая тема, видимый ползунок разблокировки свайпом и оформленная страница автора `Skylake159` |

---

<a id="encryption-fix"></a>
## 🔐 Исправление шифрования (`FBEv2`)

### Что это меняет на практике

На старых рекавери при зашифрованной прошивке папки во внутренней памяти превращались в случайный набор букв (`u9aBx...`), а все настройки OrangeFox сбрасывались после перезагрузки. Здесь память расшифровывается автоматически при запуске, поэтому работают бэкапы, загрузки, MTP на ПК и сохранение настроек в `/sdcard/Fox`.

<div align="center">

![Схема дешифрования FBEv2](assets/branding/fbev2_chain_ru.svg)

</div>

### Честный статус проверки

| Сценарий | Статус | Подробности |
| :--- | :--- | :--- |
| **Android 16 (`InfinityX 3.12`), без блокировки экрана** | 🟢 **ПРОВЕРЕНО** | Проверено на `Build 16/17` при холодном старте (`twrp.decrypt.done=true`, `/data/media/0` открыт, `0` ошибок в `recovery.log`) |
| **Android 16 (`InfinityX 3.12`), с паролем экрана** | 🟢 **ПРОВЕРЕНО** | Проверено на `Build 17`: Recovery запрашивает пароль, расшифровывает `/data` и открывает все папки |
| **Android 17 (`InfinityX 4.3`, `SDK 37`), без блокировки экрана** | 🟢 **ПРОВЕРЕНО** | Проверено на **`Build 19`** при холодном старте (выравнивание Keymaster `17.0.0 / 2026-12-01`, `twrp.decrypt.done=true`, открытые `/sdcard` и `/sdcard/Fox`) |
| **Android 17 (`SDK 37`), с PIN / паролем экрана** | ⚪ **ЕЩЁ НЕ ПРОВЕРЕНО** | Без пароля Android 17 проверен на `Build 19`; проверка ввода PIN/пароля на Android 17 ожидает живого теста |
| **Зашифрованные ROM Android 12–15** | ⚪ **ЕЩЁ НЕ ПРОВЕРЕНО** | Заголовок `17.0.0 / 2026-12-01` и фиксация `prepdecrypt` теоретически совместимы с более старыми ключами снизу вверх, ждём живых отчётов на A12–A15 |

<details>
<summary>Что делать, если вместо папок всё равно видны случайные символы?</summary>

1. **Что потребуется:** сам телефон (и при необходимости MicroSD или ПК).
2. **Что проверить:** зайдите в **Меню → О программе** и убедитесь, что вариант сборки указан как **`F2FS-FBEv2`** (а не `NoEnc`).
3. **Что сделать:** если в Android стоял PIN или графический ключ и ввод пароля не открывает память, временно снимите пароль блокировки экрана в настройках Android, перезагрузитесь обратно в OrangeFox либо скопируйте важные файлы через USB в самой системе.
4. **Как понять, что сработало:** откройте **Файлы** в OrangeFox — должны отображаться обычные папки `Download`, `DCIM`, `Pictures`, `Fox`.
5. **Если не помогло:** перепроверьте релиз [`R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17) — возможно, на разделе `recovery` в памяти телефона всё ещё остался старый образ `NoEnc`.

</details>

---

<a id="download"></a>
## 📥 Скачать Recovery

> **Актуальная ссылка на скачивание:**
> **[`https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)**

| Файл на странице релиза | Для чего скачивать |
| :--- | :--- |
| **`recovery.img`** | Для **первой установки с ПК** через `fastboot` (`fastboot flash recovery recovery.img`) |
| **`OrangeFox-R12.0_F2FS-FBEv2-Unofficial-tulip.zip`** | Для **обновления прямо из уже установленного** TWRP или OrangeFox (`Установка → .zip`) |
| **`SHA256SUMS.txt`** | Контрольные суммы для проверки целостности скачанных файлов |

---

<a id="installation"></a>
## ⚙️ Пошаговая установка (для новичков)

> [!TIP]
> **Впервые прошиваете `tulip`?** Во втором проекте автора **[`Vektor010/bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix)** есть подробные шпаргалки и инструкции для новичков:
> [С чего начать](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/ru/GETTING_STARTED.md) · [Драйверы Windows](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/drivers/README.md) · [Справочник Fastboot](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/ru/FASTBOOT_CHEAT_SHEET.md) · [Устройство разделов (`super`/`cust`)](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/ru/PARTITIONS_EXPLAINED.md) · [Бэкап IMEI/Persist](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/ru/BACKUP_AND_RESTORE.md) · [Гайд по GSI](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/ru/GSI_INSTALLATION.md)

### 1. Первая установка через ПК (Fastboot)

1. **Что потребуется:** компьютер, USB-кабель, [утилиты `platform-tools` (`fastboot` / `adb`)](https://developer.android.com/tools/releases/platform-tools) и **разблокированный загрузчик** на `tulip`.
2. **Что скачать:** файл **`recovery.img`** со страницы [`R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17) в папку с `fastboot.exe`.
3. **Что сделать:**
   - Выключите телефон, затем зажмите **Громкость Вниз + Питание** до появления экрана `FASTBOOT`.
   - Подключите к ПК и сначала проверьте запуск в оперативной памяти (ничего не перезаписывает):

```bash
fastboot boot recovery.img
```

   - Когда убедитесь, что всё запустилось, снова зайдите в Fastboot (**Перезагрузка → Bootloader**) и прошейте постоянно:

```bash
fastboot flash recovery recovery.img
```

4. **Какие кнопки нажать:** при перезагрузке сразу зажмите **Громкость Вверх + Питание** и держите до логотипа OrangeFox. *(Важно: на `tulip` команда `fastboot reboot recovery` в обычном загрузчике запускает Android вместо рекавери!)*
5. **Как понять, что прошло успешно:** открывается интерфейс OrangeFox, работает сенсор, отображается реальный заряд в `%`, а в **Файлах** видны ваши папки.
6. **Что делать при ошибке:** если ПК пишет `< waiting for any device >`, смените USB-кабель/порт на USB 2.0 или установите драйвер Xiaomi/Google Android Bootloader. Если второй подряд `fastboot boot` зависает, выполните `fastboot reboot bootloader` перед запуском.

---

### 2. Обновление внутри TWRP / OrangeFox (без ПК)

1. **Что потребуется:** уже установленный TWRP или OrangeFox на `tulip`.
2. **Что скачать:** **`OrangeFox-R12.0_F2FS-FBEv2-Unofficial-tulip.zip`**, скопировать во внутреннюю память или на MicroSD.
3. **Что сделать:** открыть архив в рекавери, прошить и перезагрузиться обратно в Recovery.
4. **Какие кнопки нажать:** **Файлы (или Установка) → выберите `OrangeFox-R12.0_F2FS-FBEv2-Unofficial-tulip.zip` → Свайп для установки → Перезагрузка в Recovery**.
5. **Как понять, что прошло успешно:** после перезагрузки в **Меню → О программе** версия **`R12.0`**, вариант **`F2FS-FBEv2`**.
6. **Что делать при ошибке:** если архив не открывается или ругается на файл, перекачайте `.zip` и сверьте сумму с `SHA256SUMS.txt`. Никогда не шейте архивы от других моделей Xiaomi.

---

### 3. Обязательный бэкап перед экспериментами (`Backup`)

> ⚠️ **Сначала всегда делайте копию важных разделов перед прошивкой ROM или GSI!**

1. **Что потребуется:** свободное место `4–8 ГБ` на MicroSD/USB-OTG (лучше всего) или во внутренней памяти.
2. **Что скачать:** ничего дополнительно скачивать не нужно.
3. **Что сделать:** сохранить разделы связи, калибровок и загрузки.
4. **Какие кнопки нажать:** **Резервное копирование (`Backup`)** → отметьте **`Boot`**, **`Persist`**, **`Modem`**, **`EFS`** (при желании и **`Data`**) → нажмите **Выбор хранилища** (`MicroSD` / `USB-OTG`) → **Свайп для создания копии**.
5. **Как понять, что прошло успешно:** в конце появится сообщение без ошибок (`Backup Completed`), а в папке `/Fox/BACKUPS/` появится копия с датой.
6. **Что делать при ошибке:** если не хватает места, снимите галочку с `Data` и сохраните только `Boot`, `Persist`, `Modem`, `EFS` (они весят меньше `200 МБ`) либо выберите MicroSD.

---

### 4. Установка обычной прошивки (`.zip`)

1. **Что потребуется:** архив кастомной прошивки (`.zip`), собранной строго для `tulip` (`Redmi Note 6 Pro`).
2. **Что скачать:** файл прошивки `.zip` (и `GApps`/`Magisk`, если требует автор прошивки).
3. **Что сделать:** установить архив прошивки и при переходе с другого ROM очистить данные.
4. **Какие кнопки нажать:**
   - **Файлы → выберите ROM `.zip` → Свайп для установки**.
   - *(Только при смене прошивки)*: **Очистка → Форматировать Data (`Format Data`)** → введите **`yes`** *(⚠️ **удаляет все личные файлы, фото, приложения и `/sdcard`**)*.
   - **Перезагрузка → Система**.
5. **Как понять, что прошло успешно:** установка завершается с `0` ошибок (`status 0`), а через `2–5` минут загружается экран приветствия Android.
6. **Что делать при ошибке:** если ZIP-прошивка `bouquet` выдаёт `Error 1: Block device cust size is too small`, перейдите к разделу [совместимости с `whyred` / `bouquet`](#compatibility).

---

<a id="gsi-guide"></a>
## 🚀 Инструкция по прошивке GSI

> 📖 *Нужна ещё более простая инструкция по GSI для новичков с драйверами и наглядной схемой разделов? Откройте [Пошаговый гайд по GSI в `bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/ru/GSI_INSTALLATION.md).*

### Почему размер `system` на разных прошивках разный?

На `tulip` работают **динамические разделы** (`qti_dynamic_partitions` поверх `system`, `vendor` и `cust`). Текущий размер логического `system` задаёт **установленная сейчас прошивка**:
- Например, на замеренном `InfinityX 3.12` (Android 16, `64 ГБ`) под `system` было выделено **`~1.33 GiB`**, а **`~2.28 GiB`** оставалось свободными в общем пуле. *(Это пример конкретного ROM, а не постоянное число для всех прошивок и объёмов памяти!)*
- Кнопка **`Install Image` в OrangeFox** пишет образ в текущий размер `system` (`<= текущему объёму`), тогда как **`fastbootd`** может динамически расширять `system` для больших GSI.

### Таблица выбора способа

| Способ | Что нужно | Когда выбирать | Реальный статус аудита |
| :--- | :--- | :--- | :--- |
| **Способ 1: OrangeFox `Install Image`** | Без ПК | GSI `.img` влезает в текущий размер `system` (например, `<= 1.33 GiB` на тестовой разметке) | 🟢 **Путь проверен:** `/system_image` безопасно пишет в `/dev/block/mapper/system`, метаданные `super` не затираются |
| **Способ 2: Встроенный `fastbootd`** | ПК и USB | Крупные GSI (`1.5 – 3.5+ ГБ`), которым нужно расширение `system` | 🟡 **Частично проверен:** вход в `fastbootd` (`Меню → Перезагрузка → Fastboot`, `VID_18D1&PID_4EE0`) проверен на телефоне; сама `fastboot flash system` **вживую на GSI не тестировалась** |

---

### Способ 1: Установка GSI через OrangeFox `Install Image` (без ПК)

1. **Что потребуется:** разблокированный загрузчик, OrangeFox и GSI `.img`, который по размеру не больше текущего `system`.
2. **Что скачать:** скачайте GSI и **распакуйте** архив (`.img.xz` → `.img`), чтобы получился обычный `.img` файл.
3. **Что сделать:** скопируйте `.img` на MicroSD или во внутреннюю память, прошейте как `System Image`, очистите Data при смене базы и перезагрузитесь.
4. **Какие кнопки нажать:**
   - **Файлы → Установить образ (`Install Image`)** → выберите `gsi.img` → отметьте **`System Image`** → **Свайп для прошивки**.
   - **Очистка → Форматировать Data** → введите **`yes`** *(⚠️ **безвозвратно стирает все фото, загрузки, приложения и `/sdcard`**)* → **Перезагрузка → Система**.
5. **Как понять, что прошло успешно:** запись завершается без ошибки размера, и запускается система GSI.
6. **Что делать при ошибке:** если появляется ошибка `Size of image is larger than target device`, значит ваш `.img` больше текущего `system` — используйте **Способ 2 (`fastbootd`)** ниже.

<details>
<summary>🧪 Экспериментально (без ПК, для опытных): расширение <code>system</code> через <code>lptools</code></summary>

> ⚠️ **Не тестировалось на живом GSI:** синтаксис `/system/bin/lptools resize <partition name> <newsize>` проверен в нашем образе, **но живое изменение размера с прошивкой крупного GSI без ПК не проверялось**.

```bash
lptools free
lptools resize system 3758096384
```

*(Выполняйте только убедившись в наличии свободного места в `lptools free`; после ресайза перезагрузите recovery перед прошивкой `System Image`.)*

</details>

---

### Способ 2: Установка крупного GSI (`1.5 – 3.5+ ГБ`) через `fastbootd` (с ПК)

> *(Примечание: запуск самого режима `fastbootd` из меню OrangeFox проверен на `tulip`; команды `fastboot flash system` ниже соответствуют стандарту AOSP `fastbootd` и **вживую на GSI у нас ещё не прогонялись**.)*

1. **Что потребуется:** ПК с `platform-tools`, USB-кабель и распакованный GSI `.img`.
2. **Что скачать:** нужный вам ARM64 A/B GSI `.img` (`treble_arm64_bvN` / `bgN`).
3. **Что сделать:**
   - Переведите телефон в **`fastbootd` из меню OrangeFox** *(не используйте `adb reboot fastboot` — загрузчик `tulip` не запускает `fastbootd` этой командой!)*.
   - Подключите к ПК и проверьте определение:

```bash
fastboot devices
fastboot getvar is-userspace
```

   - Прошейте GSI в динамический `system`:

```bash
fastboot flash system gsi_system.img
```

4. **Какие кнопки нажать (на телефоне):**
   - Для входа в `fastbootd`: **Меню → Перезагрузка → Fastboot**.
   - После прошивки нажмите **`Reboot to Recovery`** прямо на экране `fastbootd` *(⚠️ **не** используйте `fastboot reboot recovery` из обычного загрузчика — на `tulip` он грузит Android OS!)*.
   - Вернувшись в OrangeFox: **Очистка → Форматировать Data** (`yes` — ⚠️ **стирает все личные данные!**) → **Перезагрузка → Система**.
5. **Как понять, что прошло успешно:** `fastboot getvar is-userspace` отвечает `yes`, `fastboot flash system` завершается `OKAY`, а после Format Data стартует GSI.
6. **Что делать при ошибке:**
   - **На Windows висит `< waiting for any device >`:** старый драйвер Xiaomi 2016 года не знает `PID_4EE0` (Код 28). Откройте **Диспетчер устройств → `Redmi Note 6 Pro` → Обновить драйвер → Найти на компьютере → Выбрать из списка → Устройство Android → `Android Bootloader Interface`**.
   - **Про команду `delete-logical-partition product`:** ⚠️ **НЕ удаляйте `product` вслепую!** На проверенных прошивках `tulip` (`InfinityX`) `/dev/block/mapper/product` (`~598 MiB`) содержит рабочие `app`, `priv-app`, `framework` и `overlay`, а свободных `~2.28 GiB` и так хватает для расширения `system` до `~3.61 GiB` без удаления `product`. Плюс после удаления `product` для возврата на обычный ROM придётся заново шить полный динамический ROM-архив.

---

<a id="compatibility"></a>
## 📋 Совместимость и важное про `whyred`

| Устройство / Кодовое имя | Статус поддержки | Примечание |
| :--- | :--- | :--- |
| **Xiaomi Redmi Note 6 Pro (`tulip`)** | 🟢 **ПОДДЕРЖИВАЕТСЯ** | Целевое устройство сборки (`SDM636`, `E7T`, динамические разделы) |
| **Xiaomi Redmi Note 5 Pro (`whyred`)** | 🔴 **НЕ ПОДДЕРЖИВАЕТСЯ** | **НЕ прошивайте `recovery.img` от `tulip` на `whyred`!** Другой экран и разметка |

### ⚠️ Важно для владельцев Redmi Note 5 Pro (`whyred`) и сборок `bouquet`

Пользователи, которые ищут **Redmi Note 5 Pro TWRP** или **Redmi Note 5 Pro OrangeFox**, часто сталкиваются с объединёнными прошивками **`bouquet`** (Android 15/16/17) на общей базе `whyred` + `tulip`:
- Внутри единых ZIP-архивов `bouquet` обычно зашит размер `cust` от `whyred` (`832 MiB`) вместо точного размера `cust` на `tulip` (`871,366,656` байт), из-за чего на Redmi Note 6 Pro возникает ошибка **`Error 1: Block device cust size is too small`**.
- Для безопасного исправления такого ROM-архива под `tulip` используйте отдельный проект автора: **[`Vektor010/bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix)**.

---

<a id="warnings"></a>
## ⚠️ Важные предупреждения

1. **`Format Data` полностью удаляет личные файлы:** предварительно перенесите фото, документы и бэкапы на ПК или MicroSD.
2. **Не прошивайте образы от `whyred` или других моделей:** используйте файлы строго для `tulip`.
3. **Никогда не стирайте `Persist`, `Modem`, `EFS` и разделы загрузчика:** их повреждение ведёт к потере IMEI, связи, Wi-Fi и датчиков.
4. **Не трогайте `Cust` при обычной установке GSI или ROM:** в нём хранятся части активных динамических разделов.
5. **Не путайте `fastboot` и `fastbootd`:** обычный `fastboot` (кролик Xiaomi) нужен для прошивки самого `recovery.img`; **`fastbootd`** (включается из меню OrangeFox **Меню → Перезагрузка → Fastboot**) нужен только для прошивки и расширения `system` под крупные GSI.

---

<a id="faq"></a>
## ❓ FAQ и решение проблем

<details>
<summary>Почему версия R12.0, а не R12.1?</summary>

`R12.0` — актуальная новейшая версия ядра самого проекта OrangeFox (`fox_16.0`, база Android 16/17), она новее веток `R11.1`/`R11.3`. Версии `R12.1` у разработчиков OrangeFox не существует.

</details>

<details>
<summary>Рекавери стоит на заставке 15–20 секунд — это зависание?</summary>

Нет, для Snapdragon 636 при включённом шифровании `FBEv2` и полной графической теме `~15–20` секунд на старте это норма. Если заставка не пропадает больше минуты, проверьте, что вы прошили актуальную сборку с [`R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17).

</details>

<details>
<summary>Почему в fastbootd на Windows висит "&lt; waiting for any device &gt;"?</summary>

Старый драйвер Xiaomi 2016 года не знает USB ID режима `fastbootd` (`VID_18D1&PID_4EE0`). Откройте **Диспетчер устройств → `Redmi Note 6 Pro` (Код 28) → Обновить драйвер → Найти на компьютере → Выбрать из списка → Устройство Android → `Android Bootloader Interface`**.

</details>

<details>
<summary>Команда `fastboot reboot recovery` загрузила обычный Android вместо OrangeFox!</summary>

Загрузчик Xiaomi `tulip` (`aboot`) игнорирует флаг перезагрузки в рекавери для этой команды. После прошивки зажмите **Громкость Вверх + Питание**, а из `fastbootd` нажимайте **`Reboot to Recovery`** прямо на экране телефона.

</details>

<details>
<summary>Прошивка выдала "Error 1: Block device cust size is too small"</summary>

В архиве `bouquet` прописан заголовок `cust` от `whyred`. Исправьте сам ZIP прошивки утилитой [`Vektor010/bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix).

</details>

---

<a id="changelog"></a>
## 📝 Список изменений (Changelog)

- **Build 19 (`R12.0-A17` · `F2FS-FBEv2` · Актуальная):**
  - Выровнены заголовок `recovery.img` (`17.0.0 / 2026-12`, `0x220001ac`), `PLATFORM_SECURITY_PATCH := 2026-12-01`, `BOOT_SECURITY_PATCH := 2026-12-01` и фиксация `prepdecrypt.sh` (`17` / `2026-12-01`) — устранено зависание заставки `-38` на Android 17 и подтверждена холодная расшифровка `FBEv2` без блокировки экрана на **Android 17 (`InfinityX 4.3`, `SDK 37`)**.
  - В `init.recovery.qcom.rc` включён планировщик `mq-deadline`, `read_ahead_kb=512` и `iostats=0` для eMMC, убран дубль `androidboot.super_partition=system` в cmdline, ускорена синхронизация CI (`repo sync -j16`).
  - Шрифт `credits_font` уменьшен до `34px`, а текст `credits.txt` сделан компактнее для экранов `1080x2280`.
- **Build 17 (`F2FS-FBEv2`):**
  - Подтверждено дешифрование `FBEv2` на **Android 16 (`InfinityX 3.12`)** как без блокировки экрана, так и с паролем (QTI криптослужбы, системный VINTF `manifest.xml`, защита SPL в `prepdecrypt`, снимок `Keystore2` и `fscrypt_reload_de_keys`).
  - Удалены 17 лишних библиотек, чтобы ramdisk помещался в лимит `tulip` (`33 MiB`).
  - Исправлены пути `/system_image` и `/vendor_image` на `/dev/block/mapper/*` в `twrp.flags`.
  - Встроено живое ядро `4.19.325-cip136-st20-SouthWest-NG-0.23.0` (единственный DTB `E7T`), фикс пробуждения `NVT-ts`, процента заряда батареи, `ffs.mtp` (`Xiaomi / Redmi Note 6 Pro`), видимый слайдер свайпа, защита критических разделов и стиль `credits_box` экрана «Подробнее».

---

<a id="build"></a>
## 🛠️ Инструкция по сборке

Проще всего собрать образ в облаке без настройки Linux на ПК:
1. Откройте **[Actions → Build OrangeFox R12.0 (tulip) → Run workflow](https://github.com/Vektor010/OrangeFox-tulip-R12/actions/workflows/build_ofox.yml)**.
2. Оставьте `manifest_branch = fox_16.0` и `skip_fbe_decryption = false` (включает дешифрование FBEv2).
3. Скачайте готовые `.img` и `.zip` из Artifacts (или в релизе `R12.0-A17`, если отмечен `create_release`).

*(Подробности локального дерева устройства, `ccache` и скриптов патчинга вынесены в [`docs/TECHNICAL.ru.md`](docs/TECHNICAL.ru.md).)*

---

<a id="credits"></a>
## 👥 Авторы и благодарности

- **Сопровождающий сборки (`OF_MAINTAINER`):** **`Skylake159`** ([`Vektor010`](https://github.com/Vektor010))
- **Особая благодарность (файлы шифрования `FBEv2` и ядро Android 17):** **[`xyz-sundram`](https://github.com/xyz-sundram)** ([`@sundramsg`](https://t.me/sundramsg) · [`sundrams-playground`](https://github.com/sundrams-playground)) — за предоставленную базу деревьев `bouquet`, исходные патчи дешифрования `FBEv2` / `Keystore2` (`ofox-bouquet`) и ядро [`SouthWest-NG 4.19.325`](https://github.com/sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng), благодаря которым заработало дешифрование на Android 16 и 17.
- **Поддержать проект:** **[`donationalerts.com/r/nexcorepc`](https://www.donationalerts.com/r/nexcorepc)**
- **Исходные проекты:** команда **OrangeFox Recovery** (`fox_16.0`), **TeamWin Recovery Project (`TWRP`)** и **[`pix106`](https://github.com/pix106)** (база ядра `SouthWest-NG 0.23.0`).

---

<a id="license"></a>
## 📄 Лицензия

Репозиторий использует многолицензионную схему **REUSE (`v3.3`)** — подробности в [`LICENSE`](LICENSE), [`REUSE.toml`](REUSE.toml), [`LICENSES/`](LICENSES/) и [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md):

- **CI-скрипты сборки, `device.mk` и дистрибуция OrangeFox:** [`GPL-3.0-or-later`](LICENSES/GPL-3.0-or-later.txt) (для `device.mk`, `ci/trim_dtb.py`, `.github/workflows/build_ofox.yml` и собранных образов OrangeFox согласно [`gitlab.com/OrangeFox`](https://gitlab.com/OrangeFox)).
- **Файлы дерева со встроенным `Apache-2.0`:** [`Apache-2.0`](LICENSES/Apache-2.0.txt) только для файлов со встроенным `Apache-2.0` SPDX-заголовком (`Android.bp`, `Android.mk`, `AndroidProducts.mk`, `BoardConfig.mk`, `fox_tulip.mk`, `twrp_tulip.mk`, `vendorsetup.sh`, с восстановленными upstream-копирайтами AOSP/TWRP/SebaUbuntu/OrangeFox); конфиги без SPDX (`recovery.fstab`, `system.prop`, `twrp.flags`, `system/etc/vintf/*`) имеют статус **`UNKNOWN`** ([`LicenseRef-Unconfirmed-Upstream`](LICENSES/LicenseRef-Unconfirmed-Upstream.txt)), а [`ci/apply_ci_patches.py`](ci/apply_ci_patches.py) остаётся в статусе **`PENDING`** (лицензия фрагментов `xyz-sundram` не подтверждена).
- **Инициализационные скрипты (`init.recovery`):** [`BSD-3-Clause`](LICENSES/BSD-3-Clause.txt) для `recovery/root/init.recovery.qcom.rc` и `recovery/root/init.recovery.usb.rc` (`The Linux Foundation`, `OrangeFox`, `Vektor010`).
- **Встроенное ядро (`prebuilt/Image.gz-dtb` и `.ikconfig`):** [`GPL-2.0-only`](LICENSES/GPL-2.0-only.txt) — источник установлен: [`sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng`](https://github.com/sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng) (ветка `bouquet`, коммит `53e100cb852422ab6d555e83b6b2d7f1b6276448`, автор `xyz-sundram` поверх `pix106` `0.23.0`); подробности в [`docs/KERNEL_SOURCE.md`](docs/KERNEL_SOURCE.md). Побайтовая воспроизводимость **не проверялась**, прикрепление полного исходного архива к релизу по GPL-2.0 Section 3 остаётся в статусе **`PENDING`**.
- **Оригинальная документация и векторные SVG (`README*.md`, `docs/`, `assets/branding/*.svg`):** [`CC-BY-4.0`](LICENSES/CC-BY-4.0.txt) *(сторонние знаки OrangeFox/Xiaomi в `hero_orangefox_r12.jpg` и портрет `maintainer.png` исключены).*
- **Проприетарные vendor-бинарники (`recovery/root/`):** **`PENDING`** — собственность Qualcomm Technologies, Inc. / Xiaomi Inc. ([`LicenseRef-Proprietary-Qualcomm-Xiaomi`](LICENSES/LicenseRef-Proprietary-Qualcomm-Xiaomi.txt)); запись в `THIRD_PARTY_NOTICES.md` **НЕ** даёт права на распространение.

---

**GitHub-теги (Topics):** `orangefox` · `twrp` · `orangefox-r12` · `fox-16` · `tulip` · `redmi-note-6-pro` · `redmi-note-5-pro` · `whyred` · `bouquet` · `sdm636` · `fbev2` · `encryption-fix` · `dynamic-partitions` · `gsi` · `fastbootd` · `f2fs` · `skylake159` · `android-recovery` · `github-actions`

<div align="center">

![Разделитель](assets/branding/cyber_60fps_divider.svg)

### 🌐 Наши группы, новости и соцсети · Vektor010

> Подписывайтесь, чтобы не пропускать новые сборки, утилиты, конфиги и обновления:

<br>

<a href="https://t.me/nexcorepc/"><img src="https://img.shields.io/badge/Telegram-%40nexcorepc-050814?style=for-the-badge&logo=telegram&logoColor=00F5FF" alt="Telegram @nexcorepc"/></a> &nbsp;&nbsp; <a href="https://github.com/Vektor010"><img src="https://img.shields.io/badge/GitHub-Vektor010-050814?style=for-the-badge&logo=github&logoColor=00F0FF" alt="GitHub Vektor010"/></a> &nbsp;&nbsp; <a href="https://www.donationalerts.com/r/nexcorepc"><img src="https://img.shields.io/badge/Donate-nexcorepc-050814?style=for-the-badge&logo=ko-fi&logoColor=F59E0B" alt="Donate nexcorepc"/></a>

<br><br>

<sub>Если репозиторий оказался полезен — поставьте ⭐ Star на <a href="https://github.com/Vektor010/OrangeFox-tulip-R12">Vektor010/OrangeFox-tulip-R12</a> и присоединяйтесь к нашему Telegram-сообществу!</sub>

</div>
