"""Задача 9. ETL-пайплайн: SQLite -> pandas -> SQLite."""
import pandas as pd
from sqlalchemy import create_engine, text

from common import OUT_DIR, make_employees

engine = create_engine(f"sqlite:///{OUT_DIR / 'lab.db'}")

# Исходные данные (если задача 3 ещё не запускалась)
make_employees().to_sql("employees", engine, if_exists="replace", index=False)

# 9.1 Extract: только нужные столбцы и фильтр в SQL
extract_sql = text(
    "SELECT id, name, department, salary, hire_date FROM employees WHERE salary >= :min_salary"
).bindparams(min_salary=60000)
df = pd.read_sql_query(extract_sql, engine, parse_dates=["hire_date"])

# 9.2 Transform: категория зарплаты и стаж
df["salary_category"] = pd.cut(
    df["salary"], bins=[0, 75000, 100000, float("inf")], labels=["low", "medium", "high"], right=False
).astype(str)
df["tenure_years"] = ((pd.Timestamp.today() - df["hire_date"]).dt.days / 365.25).round(1)
df["hire_date"] = df["hire_date"].dt.strftime("%Y-%m-%d")

# 9.3 Load: новая таблица и итоговая агрегация
df.to_sql("employees_enriched", engine, if_exists="replace", index=False)
summary = pd.read_sql_query(
    """
    SELECT department, salary_category, COUNT(*) AS cnt,
           ROUND(AVG(salary)) AS avg_salary, ROUND(AVG(tenure_years), 1) AS avg_tenure
    FROM employees_enriched
    GROUP BY department, salary_category
    ORDER BY department, salary_category
    """,
    engine,
)
print(summary)
