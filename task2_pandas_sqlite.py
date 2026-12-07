"""Задача 2. sqlite3 + pandas: Students, новые студенты, таблица Cars, выгрузка в xlsx."""
import shutil
import sqlite3

import pandas as pd

from common import BASE_DIR, OUT_DIR

# 2.1 Работаем с копией Students.db, чтобы исходный файл не менялся
DB_PATH = OUT_DIR / "Students.db"
shutil.copy(BASE_DIR / "Students.db", DB_PATH)

# 2.2 Подключение
con = sqlite3.connect(DB_PATH)

# 2.3 Таблица Students в датафрейм
students = pd.read_sql("SELECT * FROM Students", con)
print("Students до добавления:\n", students, "\n")

# 2.4 Добавляем трёх новых студентов
new_students = pd.DataFrame(
    {
        "Student_id": [205, 206, 207],
        "Student_name": ["Мария", "Олег", "Светлана"],
        "School_id": [1, 2, 3],
    }
)
new_students.to_sql("Students", con, if_exists="append", index=False)

# 2.5 Таблица Cars (Student_Id соответствует добавленным студентам)
cars = pd.DataFrame({"Car": ["Toyota", "BMW", "Lada"], "Student_Id": [205, 206, 207]})
cars.to_sql("Cars", con, if_exists="replace", index=False)

# 2.6 Student_Name + Car, вывод и запись в xlsx
result = pd.read_sql(
    """
    SELECT s.Student_name AS Student_Name, c.Car
    FROM Cars c JOIN Students s ON s.Student_id = c.Student_Id
    """,
    con,
)
print(result)
result.to_excel(OUT_DIR / "task2.xlsx", index=False)
con.close()
