# На полях

Общедоступная лента от новых публикаций к старым. После регистрации создайте запись через /posts/new/. Править её может только автор. В /admin/ есть поиск по заголовку и тексту и фильтры по дате и автору.

Python 3.12, Django 5.2, django-bootstrap4, SQLite. Регистрация по адресу /users/register/, вход через /users/login/. Выход выполняется POST-запросом. Формы защищены CSRF, чужие закрытые объекты возвращают 404.

## Где запущен проект

Для демонстрации проект запущен локально на компьютере студента. Адрес 127.0.0.1 из ответа в СДО работает только на этом компьютере. На учебном сервере проект пока не развёрнут. Для проверки на другом компьютере выполните команды ниже.

## Запуск в Windows PowerShell

В каталоге с manage.py выполните

```powershell
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python manage.py migrate
.venv/Scripts/python manage.py check
.venv/Scripts/python manage.py test
.venv/Scripts/python manage.py createsuperuser
.venv/Scripts/python manage.py runserver 127.0.0.1:8103
```

Откройте http://127.0.0.1:8103/ . В режиме разработки без переменной DJANGO_SECRET_KEY ключ меняется при перезапуске. Войдите заново. Для оформления Bootstrap требуется доступ к CDN.

## Учебный сервер

Создайте проект командой newproject с уникальным именем. Скопируйте содержимое репозитория в выделенный каталог, сохранив серверный .env. В .env укажите следующие параметры.

- DJANGO_SECRET_KEY — уникальная случайная строка. Создайте её командой python -c "import secrets; print(secrets.token_urlsafe(64))".
- DJANGO_DEBUG=False
- DJANGO_ALLOWED_HOSTS — IP сервера,localhost,127.0.0.1 через запятую без пробелов.
- DJANGO_CSRF_TRUSTED_ORIGINS — полный адрес с http:// и выделенным портом без завершающего слеша.
- DJANGO_USE_HTTPS=False для HTTP, True при использовании HTTPS.
- APP_BIND_IP=0.0.0.0 для учебной сети, APP_PORT — первый порт выданного диапазона.
- SQLITE_PATH=/app/data/db.sqlite3

```sh
docker compose up -d --build
docker compose ps
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py test
```

Откройте адрес из DJANGO_CSRF_TRUSTED_ORIGINS. Миграции и сборка статики выполняются при старте. Данные сохраняются в томе data. В чистой базе создайте примеры в /admin/. Для диагностики используйте docker compose logs web. Для остановки выполните docker compose down без удаления тома.

