"""Учебный триаж обезличенных событий Windows Event ID 4625.

Инструмент только читает CSV и выводит агрегированную статистику.
Он не блокирует учётные записи, не меняет настройки и не подключается к сети.
"""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path


def load_failed_logons(path: Path) -> Counter[tuple[str, str]]:
    """Вернуть количество событий 4625 по паре источник/пользователь."""
    counts: Counter[tuple[str, str]] = Counter()
    with path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("event_id") != "4625":
                continue
            source = row.get("source", "unknown")
            user = row.get("user", "unknown")
            counts[(source, user)] += 1
    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description="Учебный триаж Windows Event ID 4625")
    parser.add_argument("csv_file", type=Path, help="CSV с полями timestamp,event_id,source,user,host")
    parser.add_argument("--threshold", type=int, default=3, help="Порог повторяемости для вывода")
    args = parser.parse_args()

    counts = load_failed_logons(args.csv_file)
    if not counts:
        print("События Event ID 4625 не найдены.")
        return

    print("Источник | Пользователь | Количество | Учебная оценка")
    print("---------|--------------|------------|----------------")
    for (source, user), count in counts.most_common():
        assessment = "нужен дополнительный анализ" if count >= args.threshold else "единичные/редкие события"
        print(f"{source} | {user} | {count} | {assessment}")


if __name__ == "__main__":
    main()
