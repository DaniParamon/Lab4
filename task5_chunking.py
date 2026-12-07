"""Задача 5. Большая таблица events: чтение целиком и по частям."""
import sqlite3
import time
import tracemalloc

import numpy as np
import pandas as pd

from common import OUT_DIR, make_big_df

DB_PATH = OUT_DIR / "events.db"
N_ROWS = 2_000_000

# 5.1 Создаём таблицу events на 2 000 000 строк (пишем порциями, чтобы не раздувать память)
DB_PATH.unlink(missing_ok=True)
con = sqlite3.connect(DB_PATH)
con.execute(
    "CREATE TABLE events (id INTEGER PRIMARY KEY, user_id INTEGER, category TEXT, amount REAL)"
)
step = 200_000
for start in range(0, N_ROWS, step):
    part = make_big_df(step, seed=start)
    part["id"] = np.arange(start, start + step)
    con.executemany("INSERT INTO events VALUES (?, ?, ?, ?)", part.itertuples(index=False))
con.commit()


def peak_memory(func):
    tracemalloc.start()
    t0 = time.perf_counter()
    result = func()
    elapsed = time.perf_counter() - t0
    peak = tracemalloc.get_traced_memory()[1] / 1024**2
    tracemalloc.stop()
    return result, elapsed, peak


# 5.2 Чтение целиком
def read_all():
    df = pd.read_sql("SELECT * FROM events", con)
    return df.groupby("category")["amount"].agg(["count", "sum"])


full, t_full, mem_full = peak_memory(read_all)
print(f"Целиком: {t_full:.2f} с, пик памяти {mem_full:.1f} МБ")


# 5.3 Чтение по частям с агрегацией
def read_chunks():
    total = None
    for chunk in pd.read_sql("SELECT * FROM events", con, chunksize=100_000):
        agg = chunk.groupby("category")["amount"].agg(["count", "sum"])
        total = agg if total is None else total.add(agg, fill_value=0)
    return total


chunked, t_chunk, mem_chunk = peak_memory(read_chunks)
print(f"По частям: {t_chunk:.2f} с, пик памяти {mem_chunk:.1f} МБ")

# 5.4 Агрегация напрямую в SQL и сравнение
sql_agg = pd.read_sql(
    "SELECT category, COUNT(*) AS count, SUM(amount) AS sum FROM events GROUP BY category",
    con,
).set_index("category")

print("\nSQL-агрегация:\n", sql_agg)
print("Совпадает с целиком:", np.allclose(full.sort_index(), sql_agg.sort_index()))
print("Совпадает с чанками:", np.allclose(chunked.sort_index(), sql_agg.sort_index()))
con.close()
