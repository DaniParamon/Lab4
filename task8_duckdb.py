"""Задача 8. DuckDB: аналитика прямо по Parquet без загрузки в pandas."""
import sqlite3
import time

import duckdb
import pandas as pd

from common import OUT_DIR, make_big_df

# Сохраняем 200 000 строк из задачи 6 в Parquet
parquet_path = OUT_DIR / "data.parquet"
df = make_big_df(200_000)
df.to_parquet(parquet_path, index=False)

QUERY = "SELECT category, COUNT(*) AS cnt, AVG(amount) AS avg_amount FROM {src} GROUP BY category ORDER BY category"

# 8.1 Подключение к DuckDB
con = duckdb.connect()

# 8.2 и 8.3 SQL по Parquet, результат в DataFrame
t0 = time.perf_counter()
duck_result = con.sql(QUERY.format(src=f"'{parquet_path.as_posix()}'")).df()
t_duck = time.perf_counter() - t0
print(duck_result)
print(f"DuckDB по Parquet: {t_duck:.3f} с")

# 8.4 Цепочка pandas -> SQLite -> pandas
t0 = time.perf_counter()
db_path = OUT_DIR / "chain.db"
db_path.unlink(missing_ok=True)
sqlite_con = sqlite3.connect(db_path)
pd.read_parquet(parquet_path).to_sql("t", sqlite_con, index=False)
chain_result = pd.read_sql(QUERY.format(src="t"), sqlite_con)
t_chain = time.perf_counter() - t0
sqlite_con.close()
print(f"pandas -> SQLite -> pandas: {t_chain:.3f} с")
print(f"DuckDB быстрее в {t_chain / t_duck:.0f} раз")
