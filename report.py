import csv
import math

totals = {}

with open("expenses.csv", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")
    for row in reader:
        try:
            category = row["категория"].strip()
            amount = float(row["сумма"].replace(",", "."))
            if not category or not math.isfinite(amount):
                raise ValueError
        except (ValueError, AttributeError):
            print(f"Пропущена строка {reader.line_num}: ошибка в данных")
            continue
        totals[category] = totals.get(category, 0) + amount

with open("report.csv", "w", encoding="utf-8-sig", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["категория", "итого"])
    for category, total in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        writer.writerow([category, f"{total:.2f}"])
        print(f"{category}: {total:.2f}")
    writer.writerow(["ВСЕГО", f"{sum(totals.values()):.2f}"])

print(f"ВСЕГО: {sum(totals.values()):.2f}")
