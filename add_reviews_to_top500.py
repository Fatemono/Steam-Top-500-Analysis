import csv
import json
import time
import requests
import os

# Путь к нашему топ-500 файлу (полный, с всеми колонками)
input_file  = r"C:\Users\artem\Downloads\papka\ТОП_500_ПО_PEAK_CCU_ПОЛНЫЙ.csv"
output_file = r"C:\Users\artem\Downloads\papka\ТОП_500_С_РЕАЛЬНЫМИ_ОТЗЫВАМИ.csv"

print("Добавляю реальные отзывы (Positive/Negative) в топ-500…")

# Читаем топ-500
with open(input_file, encoding='utf-8-sig', newline='') as f:
    reader = csv.reader(f)
    header = next(reader)
    
    # Находим индексы колонок (на всякий случай)
    try:
        appid_idx = header.index('AppID')
        positive_idx = header.index('Positive') if 'Positive' in header else None
        negative_idx = header.index('Negative') if 'Negative' in header else None
    except ValueError:
        print("Ошибка: нет колонки AppID!")
        exit()
    
    rows = list(reader)

# Добавляем/обновляем колонки Positive и Negative
if 'Positive' not in header:
    header.append('Positive')
    header.append('Negative')
    header.append('Total_Reviews')
    header.append('Review_Percent')  # % положительных

updated_rows = []
for row in rows:
    appid = row[appid_idx].strip()
    url = f"https://store.steampowered.com/appreviews/{appid}?json=1&language=all&num_per_page=0&purchase_type=all"
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        summary = data.get('query_summary', {})
        
        pos = summary.get('total_positive', 0)
        neg = summary.get('total_negative', 0)
        total = summary.get('total_reviews', 0)
        percent = round(pos / total * 100, 1) if total > 0 else 0
        
        # Добавляем/обновляем
        if positive_idx is not None:
            row[positive_idx] = pos
            row[negative_idx] = neg
        else:
            row.extend([pos, neg, total, percent])
            
        print(f"{row[1]} (AppID {appid}): {pos:,} положительных, {neg:,} отрицательных ({percent}%)")
        
    except Exception as e:
        print(f"Ошибка для {appid}: {e}")
        row.extend([0, 0, 0, 0])
    
    updated_rows.append(row)
    
    time.sleep(0.6)  # задержка, чтобы не получить бан (600 мс безопасно)

# Сохраняем
with open(output_file, 'w', encoding='utf-8-sig', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(updated_rows)

print("\nГОТОВО! Новый файл с реальными отзывами:")
print(output_file)