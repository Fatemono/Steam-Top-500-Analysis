import csv
import mysql.connector
from mysql.connector import Error

PASSWORD = "Artem5***2"  # ← замени на свой реальный пароль

csv_file = r"C:\ProgramData\MySQL\MySQL Server 8.0\Uploads\top500_clean.csv"  # ← твой путь

try:
    connection = mysql.connector.connect(
        host='localhost',
        database='steam_analysis',
        user='root',
        password=PASSWORD
    )

    cursor = connection.cursor()
    cursor.execute("TRUNCATE TABLE games")  # очищаем таблицу

    with open(csv_file, encoding='utf-8-sig') as f:
        reader = csv.reader(f)
        next(reader)  # пропускаем заголовок
        

        insert_query = """
        INSERT INTO games 
        (AppID, Name, `Release date`, `Estimated owners`, `Peak CCU`, `Required age`, Price,
        `Supported languages`, Windows, Mac, Linux, Positive, Negative,
        Developers, Publishers, Categories, Genres)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        count = 0
        for row in reader:
            if len(row) == 17:
                cursor.execute(insert_query, row)
                count += 1

        connection.commit()
        print(f"УСПЕХ! Загружено {count} строк в таблицу games")

except Error as e:
    print(f"Ошибка: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()