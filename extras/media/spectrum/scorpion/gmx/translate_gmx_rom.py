#!/usr/bin/env python3
"""Crea una copia inglesa de la ROM GMX sin mover cadenas ni punteros."""

from pathlib import Path


SOURCE = Path(__file__).resolve().parents[1] / "profgmx6xx043.9226se.rom"
TARGET = SOURCE.with_name("profgmx6xx043.9226se.en.rom")

# Palabras del diccionario CP866 del monitor GMX. Cada traducción debe caber
# en el espacio original y conservar el terminador en su posición original.
TRANSLATIONS = {
    "продолжить": "continue",
    "выполнение": "execution",
    "прерванной": "of paused",
    "программу": "program",
    "запустить": "run",
    "отладчик": "debugger",
    "перейти": "go to",
    "предыдущее": "previous",
    "меню": "menu",
    "печать,": "print,",
    "сохранение": "saving",
    "экрана": "screen",
    "работа": "work",
    "с": "w",
    "дискетой": "floppy",
    "винчестером": "hard disk",
    "настройки": "settings",
    "компьютера": "computer",
    "навигатор": "navigator",
    "слепка": "image",
    "памяти": "memory",
    "загрузка": "loading",
    "раздела": "volume",
    "загрузки": "boot",
    "дискету": "floppy",
    "после": "after",
    "экран": "video",
    "принтера": "printer",
    "напечатать": "print",
    "сохранить": "save",
    "программы": "program",
    "системные": "system",
    "дисководов": "drives",
    "манипуляторов": "controllers",
    "установка": "setting",
    "даты": "date",
    "и": "&",
    "времени": "time",
    "навигатора": "navigator",
    "прочие": "other",
    "функции": "options",
    "антидребезговая": "debounce",
    "задержка": "delay",
    "очистка": "clear",
    "выключать": "disable",
    "монитор": "monitor",
    "стереть": "erase",
    "загрузить": "load",
    "автоматически": "automatically",
    "дискеты": "floppy",
    "включении": "power on",
    "текущий": "current",
    "дисковод": "drive",
    "примонтированных": "mounted",
    "образов": "images",
    "дорожек": "tracks",
    "дисководе": "drive",
    "головок": "heads",
    "скорость": "speed",
    "дисковода": "drive",
    "чередование": "interleave",
    "секторов": "sectors",
    "дискете": "floppy",
    "сектора": "sector",
    "попыток": "retries",
    "вывести": "show",
    "каталог": "catalog",
    "форматировать": "format",
    "нулевой": "zero",
    "дорожки": "track",
    "проверка": "check",
    "отключить": "disable",
    " контроллер": " control",
    "любом ресете": "any reset",
    "модель и серийный": "model and serial",
    "игнорировать защиту": "ignore protection",
    "примонтировать": "mount",
    "отмонтировать": "unmount",
    "синхронизация": "sync",
    "информации": "details",
    "подключенных": "attached",
    "образах": "images",
    "разделами": "volumes",
    "винчестере": "hard disk",
    "создание": "create",
    "удаление": "delete",
    "копирование": "copy",
    "винчестера": "hard disk",
    "автозагрузка": "autoboot",
    "источник": "source",
    "автозагрузки": "autoboot",
    "запускаемый": "startup",
    "автозагрузке": "autoboot",
    "винчестер": "hard disk",
    "идентификация": "identify",
    "идентифицировать": "identify",
    "алгоритм": "method",
    "идентификации": "detection",
    "обращением": "access",
    "является": "is",
    "примонтированный": "mounted",
    "удаленным": "removed",
    "поверхности": "surface",
    "использовать": "use",
    "манипуляторы": "controllers",
    "джойстик": "joystick",
    "направление": "direction",
    "вращения": "rotation",
    "инвертировать": "invert",
    "индикация": "display",
    "цветовая": "color",
    "задействовать": "enable",
    "цветовой": "color",
    "монитора": "monitor",
    "включать": "enable",
    "эмуляция ВГ": "VG emul.",
    "поддержка": "support",
    "загрузчиков": "loaders",
    "использующих": "using",
    "включить": "enable",
    "конфигурацию": "config",
    "с перезагрузкой": "with reboot",
    "блокировать": "block",
    "формирование": "generation",
    "сигнала": "signal",
    "исходного": "initial",
    "состояния": "state",
    "автомонтирование": "automount",
    "запуске": "startup",
    "заданный": "selected",
    "переход": "return",
    "монтировании": "mounting",
    "подтвеждение": "confirmation",
    "действий": "actions",
    "программ": "programs",
    "активным": "active",
    "в": " ",
    "при": "on",
    "сбросе": "reset",
    "звук": "tone",
    "входе": "entry",
    "по": "by",
    "из": "of",
    "защита": "lock",
    "от": "of",
    "записи": "write",
    "только": "only",
    "для": "for",
    "работы": "work",
    "сторон": "sides",
    "размер": "size",
    "ошибке": "error",
    "SD карты": "SD card",
    "SD карту": "SD card",
    "номер": "No.",
    "образ": "image",
    "на": "on",
    "ленты": "tape",
    "о": " ",
    "файл": "file",
    "режим": "mode",
    "перед": "prior",
    "ли": "if",
    "чтение": "read",
    "чтение/запись": "read/write",
    "мышь": "MSE",
    "колеса": "wheel",
    "мыши": "MSE",
    "кнопки": "keys",
    "схема": "mode",
    "бордюр": "border",
    "схеме": "mode",
    "всегда": "always",
    "турбо-режим": "turbo mode",
    "точку": "point",
    "входа": "entry",
    "порты": "ports",
    "работатет": "works",
    "схеме 1": "mode 1",
    "диска": "disk",
    "образа": "image",
    "запуск": "start",
    "ПЗУ Basic 48/128": "BASIC 48/128 ROM",
    "автозапуск": "autostart",
    "или": "or",
    "перезагрузке": "reboot",
    "инциализация": "initialize",
    "панелей": "panels",
    "каждом": "each",
    "старте": "start",
    "настроек": "settings",
}

DATES = {
    "Вс": "Su", "Пн": "Mo", "Вт": "Tu", "Ср": "We",
    "Чт": "Th", "Пт": "Fr", "Сб": "Sa",
    "Января": "Jan", "Февраля": "Feb",
    "Марта": "March", "Апреля": "April", "Мая": "May",
    "Июня": "June", "Июля": "July", "Августа": "August",
    "Сентября": "Sep", "Октября": "October",
    "Ноября": "Nov", "Декабря": "Dec",
}


def main():
    source = SOURCE.read_bytes()
    assert len(source) == 512 * 1024
    result = bytearray(source)
    changed = 0
    for start, end, translations in (
        (0x5892d, 0x58994, DATES),
        (0x68822, 0x68fc0, TRANSLATIONS),
    ):
      for russian, english in translations.items():
        old = russian.encode("cp866")
        new = english.encode("cp866")
        if len(new) > len(old):
            raise ValueError(f"La traducción excede el espacio de {russian!r}")
        positions = []
        pos = start
        while (pos := source.find(old, pos, end)) != -1:
            before = source[pos - 1] if pos > start else 0
            after = source[pos + len(old)] if pos + len(old) < end else 0
            if (before in (0, 32) or russian.startswith(" ")) and after in (0, 32, 44, 46, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57):
                positions.append(pos)
            pos += 1
        if not positions:
            raise ValueError(f"No se encontró la cadena esperada: {russian!r}")
        for pos in positions:
            # El monitor recorre el diccionario contando terminadores NUL.
            # Rellenar con NUL aquí alteraría los índices de todas las ayudas.
            result[pos : pos + len(old)] = new.ljust(len(old), b" ")
            changed += 1
    assert len(result) == len(source)
    assert [i for i, value in enumerate(result) if value == 0] == [
        i for i, value in enumerate(source) if value == 0
    ]
    TARGET.write_bytes(result)
    print(f"{TARGET}: {changed} cadenas traducidas, {len(result)} bytes")


if __name__ == "__main__":
    main()
