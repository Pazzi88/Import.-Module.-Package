from datetime import datetime
from application.salary import calculate_salary
from application.db.people import get_employees
from pathlib import Path

LAST_RUN_FILE = Path(__file__).with_name("last_run.txt")


def _save_last_run(ts: datetime) -> None:
    LAST_RUN_FILE.write_text(ts.isoformat(timespec="seconds"), encoding="utf-8")


if __name__ == "__main__":
    now = datetime.now()
    print(f"[{now:%Y-%m-%d %H:%M:%S}] Запуск main.py")

    print(f"[{now:%Y-%m-%d %H:%M:%S}] Вызов get_employees()")
    get_employees()

    print(f"[{now:%Y-%m-%d %H:%M:%S}] Вызов calculate_salary()")
    calculate_salary()

    _save_last_run(now)
    print(f"Время последнего запуска сохранено в {LAST_RUN_FILE.name}")