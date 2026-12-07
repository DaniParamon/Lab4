"""Задача 3. SQLAlchemy: lab.db, таблица employees, чтение двумя способами."""
import pandas as pd
from sqlalchemy import create_engine

from common import OUT_DIR, make_employees

# 3.1 SQLite-файл lab.db
engine = create_engine(f"sqlite:///{OUT_DIR / 'lab.db'}")

# 3.2 и 3.3 Датафрейм employees и запись через to_sql
employees = make_employees()
employees.to_sql("employees", engine, if_exists="replace", index=False)

# 3.4 Чтение: read_sql_table и read_sql_query
print("read_sql_table:\n", pd.read_sql_table("employees", engine), "\n")
print("read_sql_query:\n", pd.read_sql_query("SELECT * FROM employees", engine))
