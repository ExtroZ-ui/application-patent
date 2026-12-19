## Как запустить в Windows

Убедитесь, что PostgreSQL запущен. В PowerShell выполните

```powershell
.\.envpy\Scripts\python.exe app.py
```

Откройте [анкету](http://127.0.0.1:5052). Оставьте окно PowerShell открытым. Чтобы остановить сервер, нажмите Ctrl+C.

## Первая настройка на другом компьютере

Установите Python 3.11 или новее и PostgreSQL. Откройте PowerShell в папке проекта и установите зависимости.

```powershell
python -m venv .envpy
.\.envpy\Scripts\python.exe -m pip install -r requirements.txt
.\.envpy\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
```

Последняя команда выводит случайный ключ. Скопируйте его в `SECRET_KEY` ниже.

В pgAdmin подключитесь к серверу PostgreSQL, откройте Query Tool для базы `postgres` и выполните один раз

```sql
CREATE DATABASE patent_app;
```

Создайте файл `.env` рядом с `app.py`. Укажите порт, пользователя и пароль своего PostgreSQL. Пользователю нужны права на создание таблиц в базе.

```dotenv
PGHOST=127.0.0.1
PGPORT=5432
PGDATABASE=patent_app
PGUSER=postgres
PGPASSWORD=пароль
SECRET_KEY=случайный_ключ
PORT=5052
```

Запустите приложение командой из первого раздела. При первом запуске оно само создаст таблицу и добавит начальные данные.

## Как всё устроено

- `app.py` связывает компоненты и регистрирует маршруты Flask.
- `views.py` принимает ответы с формы и показывает страницы анкеты и карты.
- `controllers.py` передаёт сведения анкеты и запрос карты соответствующим сервисам.
- `services.py` проверяет ответы, отбирает пункты и считает сроки.
- `models.py` описывает анкету, карту и её пункты.
- `repositories.py` работает с сеансом Flask и PostgreSQL. Ответы остаются в подписанном cookie браузера.
- `templates/` и `static/` отвечают за страницы и оформление.
- `schema.sql` создаёт таблицу и заполняет её при первом запуске.
