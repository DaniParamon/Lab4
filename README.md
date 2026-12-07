# Лабораторная: Pandas и базы данных (01.12.2026)

Интеграция pandas с реляционными БД: sqlite3, SQLAlchemy, chunking, bulk-insert, индексы, DuckDB, ETL.

## Запуск

```bash
pip install -r requirements.txt
python task1_sqlite3.py
```

Все создаваемые файлы (БД, xlsx, parquet) попадают в папку `output/`, она в `.gitignore`.

## Файлы

| Файл | Задача |
|------|--------|
| `task1_sqlite3.py` | 1. test.db, версия SQLite, опыт учителей, вывод данных |
| `task2_pandas_sqlite.py` | 2. Students.db, новые студенты, таблица Cars, task2.xlsx |
| `task3_sqlalchemy_basic.py` | 3. lab.db, employees, read_sql_table и read_sql_query |
| `task4_params.py` | 4. bindparams, фильтр в SQL против pandas, время и память |
| `task5_chunking.py` | 5. events на 2 млн строк, chunksize, сравнение с SQL |
| `task6_fast_write.py` | 6. Три способа записи, append и replace |
| `task7_schema_index.py` | 7. Явная схема, индекс, типы |
| `task8_duckdb.py` | 8. DuckDB по Parquet |
| `task9_etl.py` | 9. ETL-пайплайн |
| `common.py` | Генерация тестовых данных |
| `SQL.txt`, `Students.db` | Исходные данные |

## Результаты замеров (моя машина)

- Задача 5: целиком пик памяти около 490 МБ, по частям около 38 МБ, результаты совпадают с SQL.
- Задача 7: SELECT с индексом быстрее примерно в 240 раз.
