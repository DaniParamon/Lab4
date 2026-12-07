"""Общие хелперы для лабораторной: пути и генерация тестовых данных."""
from pathlib import Path

import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).parent
OUT_DIR = BASE_DIR / "output"
OUT_DIR.mkdir(exist_ok=True)


def make_employees() -> pd.DataFrame:
    """Небольшая таблица сотрудников для задач 3 и 9."""
    return pd.DataFrame(
        {
            "id": range(1, 9),
            "name": ["Анна", "Борис", "Вера", "Глеб", "Дарья", "Егор", "Жанна", "Илья"],
            "department": ["IT", "IT", "HR", "HR", "Sales", "Sales", "IT", "Finance"],
            "salary": [120000, 95000, 60000, 70000, 80000, 55000, 150000, 90000],
            "hire_date": [
                "2019-03-01", "2021-07-15", "2018-11-20", "2022-01-10",
                "2020-05-05", "2023-02-28", "2016-09-01", "2017-12-12",
            ],
        }
    )


def make_big_df(n: int, seed: int = 42) -> pd.DataFrame:
    """Случайный DataFrame из n строк (фиксированный seed, чтобы данные совпадали)."""
    rng = np.random.default_rng(seed)
    return pd.DataFrame(
        {
            "id": np.arange(n),
            "user_id": rng.integers(1, 10_000, n),
            "category": rng.choice(["A", "B", "C", "D", "E"], n),
            "amount": rng.random(n).round(4) * 1000,
        }
    )
