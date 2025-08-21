from datetime import datetime
from application.salary import *
from application.db.people import *

if __name__ == "__main__":
    now = datetime.now()
    print(f"[{now:%Y-%m-%d %H:%M:%S}] Запуск dirty_main.py")

    print(f"[{now:%Y-%m-%d %H:%M:%S}] Вызов get_employees()")
    get_employees()

    print(f"[{now:%Y-%m-%d %H:%M:%S}] Вызов calculate_salary()")
    calculate_salary()