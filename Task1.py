import csv

try:
    with open("sales.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)
        total_revenue = 0
        for row in reader:
            product = row[0]
            quantity = int(row[1])
            price = float(row[2])
            total = quantity * price
            total_revenue += total
            print(f"{product}: {quantity} x {price} = {total}")
        print(f"\nОбщая выручка: {total_revenue}")

except FileNotFoundError:
    print("Ошибка: Файл sales.csv не найден")
except ValueError:
    print("Ошибка: Некорректные числовые данные в файле")
except Exception as e:
    print(f"Непредвиденная ошибка: {e}")