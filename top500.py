import csv
import os

# Путь к файлу
input_file  = r"C:\Users\artem\Downloads\papka\games.csv"
output_file = r"C:\Users\artem\Downloads\papka\ТОП_500_ПО_PEAK_CCU_ПОЛНЫЙ.csv"

csv.field_size_limit(100000000)

print("Читаю весь файл и выбираю топ-500 по Peak CCU…")

# Сохраняем целиком строки топ-500
top_rows = []

with open(input_file, encoding='utf-8', newline='') as f:
    reader = csv.reader(f, quotechar='"', doublequote=True, skipinitialspace=True)
    header = next(reader)                       # сохраняем заголовок
    peak_ccu_list = []

    # Сначала собираем только нужные данные для сортировки
    for row in reader:
        if len(row) < 5:
            continue
        try:
            peak_ccu = int(row[4].strip()) if row[4].strip() else 0
            peak_ccu_list.append((peak_ccu, row))   # сохраняем всю строку
        except:
            continue

print(f"Обработано {len(peak_ccu_list):,} игр")

# Сортируем по Peak CCU по убыванию и берём 500 лучших
peak_ccu_list.sort(reverse=True, key=lambda x: x[0])
top_500_rows = [row for _, row in peak_ccu_list[:500]]

# Записываем результат — все колонки, но только топ-500 игр
with open(output_file, 'w', encoding='utf-8-sig', newline='') as f:
    writer = csv.writer(f, quotechar='"', doublequote=True)
    writer.writerow(header)              # пишем заголовок
    writer.writerows(top_500_rows)       # пишем 500 лучших строк целиком

print("\nГОТОВО!")
print(f"Сохранено 500 самых популярных по онлайну игр со всеми колонками:")
print(output_file)
print("\nПервые 5 игр в топе:")
for i, row in enumerate(top_500_rows[:5], 1):
    print(f"{i}. {row[1]}  →  Peak CCU: {int(row[4]):,} игроков")