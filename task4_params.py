"""Задача 4. Параметризованные запросы, фильтр в SQL против фильтра в pandas."""
import time
import tracemalloc

import pandas as pd
from sqlalchemy import create_engine, text

from common import OUT_DIR, make_big_df

engine = create_engine(f"sqlite:///{OUT_DIR / 'lab.db'}")

# Таблица побольше, чтобы разница была заметна
big = make_big_df(1_000_000)
big.to_sql("big", engine, if_exists="replace", index=False, chunksize=100_000, method="multi")

# 4.1 Параметр через text().bindparams()
query = text("SELECT * FROM big WHERE category = :cat AND amount > :min_amount").bindparams(
    cat="A", min_amount=900
)


def measure(func):
    """Возвращает (результат, секунды, пик памяти в МБ)."""
    tracemalloc.start()
    t0 = time.perf_counter()
    result = func()
    elapsed = time.perf_counter() - t0
    peak = tracemalloc.get_traced_memory()[1] / 1024**2
    tracemalloc.stop()
    return result, elapsed, peak


def filter_in_pandas():
    df = pd.read_sql_query(text("SELECT * FROM big"), engine)
    return df[(df["category"] == "A") & (df["amount"] > 900)]


def filter_in_sql():
    return pd.read_sql_query(query, engine)


# 4.2 и 4.3 Сравнение времени и памяти
res_pd, t_pd, mem_pd = measure(filter_in_pandas)
res_sql, t_sql, mem_sql = measure(filter_in_sql)

print(f"pandas: {len(res_pd)} строк, {t_pd:.2f} с, пик памяти {mem_pd:.1f} МБ")
print(f"SQL:    {len(res_sql)} строк, {t_sql:.2f} с, пик памяти {mem_sql:.1f} МБ")
