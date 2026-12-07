"""Задача 6. Скорость записи в БД: три способа и сравнение append / replace."""
import sqlite3
import time

from sqlalchemy import create_engine

from common import OUT_DIR, make_big_df

DB_PATH = OUT_DIR / "write_test.db"
DB_PATH.unlink(missing_ok=True)
engine = create_engine(f"sqlite:///{DB_PATH}")
df = make_big_df(200_000)


def timed(label, func):
    t0 = time.perf_counter()
    func()
    print(f"{label}: {time.perf_counter() - t0:.2f} с")


# 6.1 и 6.2 Три способа записи
timed("по умолчанию", lambda: df.to_sql("t_default", engine, if_exists="replace", index=False))

timed(
    "method='multi' + chunksize",
    lambda: df.to_sql(
        "t_multi", engine, if_exists="replace", index=False, method="multi", chunksize=5_000
    ),
)


def native_bulk():
    con = sqlite3.connect(DB_PATH)
    con.execute("DROP TABLE IF EXISTS t_bulk")
    con.execute("CREATE TABLE t_bulk (id INTEGER, user_id INTEGER, category TEXT, amount REAL)")
    con.executemany("INSERT INTO t_bulk VALUES (?, ?, ?, ?)", df.itertuples(index=False))
    con.commit()
    con.close()


timed("sqlite3 executemany", native_bulk)

# 6.3 append и replace
timed("append", lambda: df.to_sql("t_mode", engine, if_exists="append", index=False, chunksize=5_000, method="multi"))
timed("replace", lambda: df.to_sql("t_mode", engine, if_exists="replace", index=False, chunksize=5_000, method="multi"))
