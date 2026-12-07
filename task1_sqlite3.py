"""Задача 1. БД test.db через sqlite3: создание, версия, опыт, вывод данных."""
import sqlite3
from datetime import date, datetime

from common import BASE_DIR, OUT_DIR

DB_PATH = OUT_DIR / "test.db"

# 1.1 Создаём БД и таблицы из SQL.txt
DB_PATH.unlink(missing_ok=True)
con = sqlite3.connect(DB_PATH)
con.executescript((BASE_DIR / "SQL.txt").read_text(encoding="utf-8"))

# 1.2 Версия БД
print("Версия SQLite:", con.execute("SELECT sqlite_version()").fetchone()[0])

# 1.3 Опыт работы (полных лет с даты начала работы)
today = date.today()
for teacher_id, joining in con.execute("SELECT Teacher_Id, Joining_Date FROM Teacher").fetchall():
    start = datetime.strptime(joining, "%Y-%m-%d").date()
    years = today.year - start.year - ((today.month, today.day) < (start.month, start.day))
    con.execute("UPDATE Teacher SET Experience = ? WHERE Teacher_Id = ?", (years, teacher_id))
con.commit()

# 1.4А Данные по школам и учителям
print("\n=== 1.4А Данные по школе ===")
for row in con.execute("SELECT * FROM School"):
    print(f"ID школы: {row[0]}\nНазвание школы: {row[1]}\nКоличество мест: {row[2]}\n")

print("=== 1.4А Данные по учителю ===")
for row in con.execute("SELECT * FROM Teacher"):
    print(
        f"ID Учителя: {row[0]}\nИмя учителя: {row[1]}\nID школы: {row[2]}\n"
        f"Дата начала работы: {row[3]}\nСпециализация: {row[4]}\n"
        f"Зарплата: {row[5]}\nОпыт работы: {row[6]}\n"
    )

# 1.4Б Учителя вместе с названием школы
print("=== 1.4Б Учитель + школа ===")
query = """
SELECT t.Teacher_Id, t.Teacher_Name, t.School_Id, s.School_Name,
       t.Joining_Date, t.Speciality, t.Salary, t.Experience
FROM Teacher t JOIN School s ON s.School_Id = t.School_Id
"""
for row in con.execute(query):
    print(
        f"ID Учителя: {row[0]}\nИмя учителя: {row[1]}\nID школы: {row[2]}\n"
        f"Название школы: {row[3]}\nДата начала работы: {row[4]}\n"
        f"Специализация: {row[5]}\nЗарплата: {row[6]}\nОпыт работы: {row[7]}\n"
    )

con.close()
