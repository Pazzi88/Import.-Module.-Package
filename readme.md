Домашнее задание к лекции 1. «Import. Module. Package»

структура программы «Бухгалтерия»:
accounting/
├─ main.py
├─ dirty_main.py
├─ requirements.txt
├─ last_run.txt
├─ application/
│  ├─ __init__.py
│  ├─ salary.py
│  └─ db/
│     ├─ __init__.py
│     └─ people.py
└─ bot/
   └─ bot.py

Как запустить
1 pip install -r requirements.txt
2 python main.py - Создастся файл last_run.txt с ISO-датой последнего запуска.
3 export TELEGRAM_BOT_TOKEN=токен
python bot/bot.py - Запустить бота
4 В Телеграме отправьте боту /start или /status — он ответит временем последнего запуска main.py