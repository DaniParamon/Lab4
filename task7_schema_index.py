"""Задача 7. Явная схема, индекс, замер SELECT и типы pandas против SQL."""
import sqlite3
import time

from common import OUT_DIR, make_big_df

DB_PATH = OUT_DIR / "schema_test.db"
DB_PATH.unlink(missing_ok=True)
con = sqlite3.connect(DB_PATH)

# 7.1 Таблица с явной схемой
con.execute(
    """
    CREATE TABLE orders (
        id       INTEGER PRIMARY KEY,
        user_id  INTEGER NOT NULL,
        category TEXT    NOT NULL,
        amount   REAL    NOT NULL
    )
    """
)
df = make_big_df(1_000_000)
con.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", df.itertuples(index=False))
con.commit()


def select_time(repeats=200):
    t0 = time.perf_counter()
    for uid in range(1, repeats + 1):
        con.execute("SELECT COUNT(*), SUM(amount) FROM orders WHERE user_id = ?", (uid,)).fetchone()
    return time.perf_counter() - t0


# 7.3 Замер без индекса, затем 7.2 создание индекса и замер с ним
t_no_index = select_time()
con.execute("CREATE INDEX idx_orders_user_id ON orders(user_id)")
t_index = select_time()
print(f"Без индекса: {t_no_index:.3f} с")
print(f"С индексом:  {t_index:.3f} с (быстрее в {t_no_index / t_index:.0f} раз)")

# 7.4 Типы pandas и то, что получилось в SQLite
print("\nТипы pandas:\n", df.dtypes)
print("\nТипы в таблице SQLite:")
for _, name, sql_type, *_ in con.execute("PRAGMA table_info(orders)"):
    print(f"{name}: {sql_type}")
con.close()
