import json
import csv
from datetime import datetime

def log(message):
    with open("converter_log.txt", "a", encoding="utf-8") as logfile:
        logfile.write(f"{datetime.now()} - {message}\n")

def load_json(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        log(f"Ошибка загрузки JSON: {e}")
        return None

def load_csv(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader)
    except Exception as e:
        log(f"Ошибка загрузки CSV: {e}")
        return None

def load_txt_table(filename):
    try:
        data = []
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
            if not lines:
                return None
            headers = lines[0].strip().split("\t")
            for line in lines[1:]:
                values = line.strip().split("\t")
                if len(values) == len(headers):
                    row = {headers[i]: values[i] for i in range(len(headers))}
                    data.append(row)
        return data
    except Exception as e:
        log(f"Ошибка загрузки TXT: {e}")
        return None

def save_json(data, filename):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        log(f"Сохранён JSON: {filename}")
        return True
    except Exception as e:
        log(f"Ошибка сохранения JSON: {e}")
        return False

def save_csv(data, filename):
    try:
        if not data:
            return False
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        log(f"Сохранён CSV: {filename}")
        return True
    except Exception as e:
        log(f"Ошибка сохранения CSV: {e}")
        return False

def save_txt_table(data, filename):
    try:
        if not data:
            return False
        headers = list(data[0].keys())
        with open(filename, "w", encoding="utf-8") as f:
            f.write("\t".join(headers) + "\n")
            for row in data:
                f.write("\t".join(str(row[h]) for h in headers) + "\n")
        log(f"Сохранён TXT: {filename}")
        return True
    except Exception as e:
        log(f"Ошибка сохранения TXT: {e}")
        return False

def convert_file(input_file, output_file, from_fmt, to_fmt):
    data = None
    if from_fmt == "JSON":
        data = load_json(input_file)
    elif from_fmt == "CSV":
        data = load_csv(input_file)
    elif from_fmt == "TXT":
        data = load_txt_table(input_file)
    else:
        log(f"Неизвестный формат: {from_fmt}")
        return False

    if data is None:
        return False

    if to_fmt == "JSON":
        return save_json(data, output_file)
    elif to_fmt == "CSV":
        return save_csv(data, output_file)
    elif to_fmt == "TXT":
        return save_txt_table(data, output_file)
    else:
        log(f"Неизвестный формат: {to_fmt}")
        return False
print("Конвертер форматов")
print("Доступные форматы: JSON, CSV, TXT")

from_fmt = input("Из какого формата? ").upper()
to_fmt = input("В какой формат? ").upper()
input_file = input("Введите имя входного файла: ")
output_file = input("Введите имя выходного файла: ")

if convert_file(input_file, output_file, from_fmt, to_fmt):
    print("Конвертация выполнена успешно!")
else:
    print("Ошибка при конвертации. Подробности в converter_log.txt")