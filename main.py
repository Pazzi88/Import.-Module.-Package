from datetime import datetime
from functools import wraps
from application.salary import calculate_salary
from application.db.people import get_employees
from pathlib import Path

LAST_RUN_FILE = Path(__file__).with_name("last_run.txt")
LOG_FILE = Path(__file__).with_name("app.log")

def logger(path: Path):
    def __logger(old_function):
        @wraps(old_function)
        def new_function(*args, **kwargs):
            result = old_function(*args, **kwargs)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            line = (
                f"{timestamp} | func: {old_function.__name__} | "
                f"args: {args} | kwargs: {kwargs} | return: {result}\n"
            )
            with path.open("a", encoding="utf-8") as log_file:
                log_file.write(line)
            return result

        return new_function

    return __logger

calculate_salary = logger(LOG_FILE)(calculate_salary)
get_employees = logger(LOG_FILE)(get_employees)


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
    print(f"Логи записываются в {LOG_FILE.name}")