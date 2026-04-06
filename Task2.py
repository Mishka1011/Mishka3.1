from collections import Counter
import string

def analyze_text(input_filename, output_filename):
    try:
        with open(input_filename, "r", encoding="utf-8") as f:
            text = f.read()

        lines = text.splitlines()
        words_raw = text.split()

        words_clean = []
        for w in words_raw:
            w_clean = w.lower().strip(string.punctuation)
            if w_clean:
                words_clean.append(w_clean)

        word_freq = Counter(words_clean)
        top5 = word_freq.most_common(5)

        with open(output_filename, "w", encoding="utf-8") as report:
            report.write(f"Строк: {len(lines)}\n")
            report.write(f"Слов: {len(words_raw)}\n")
            report.write(f"Символов: {len(text)}\n\n")
            report.write("5 самых частых слов:\n")
            for word, count in top5:
                report.write(f"  {word}: {count}\n")

        print(f"Отчёт сохранён в {output_filename}")

    except FileNotFoundError:
        print(f"Ошибка: Файл {input_filename} не найден")
    except PermissionError:
        print(f"Ошибка: Нет доступа к файлу {output_filename}")
    except Exception as e:
        print(f"Ошибка: {e}")

analyze_text("example.txt", "analysis_report.txt")