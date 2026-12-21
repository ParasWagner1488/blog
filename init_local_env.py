"""Создать .env для локального Docker Compose, сохранив существующие настройки."""
import os
from pathlib import Path
import secrets


def main():
    directory = Path(__file__).resolve().parent
    sample = (directory / ".env.example").read_text(encoding="utf-8")
    marker = "DJANGO_SECRET_KEY=\n"
    if sample.count(marker) != 1:
        raise SystemExit("Проверьте строку DJANGO_SECRET_KEY в .env.example")
    config = sample.replace(marker, f"DJANGO_SECRET_KEY={secrets.token_urlsafe(64)}\n")
    try:
        # O_EXCL защищает в том числе .env, который создаёт newproject.
        fd = os.open(directory / ".env", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        print("Файл .env уже есть. Настройки сохранены без изменений.")
        return
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        stream.write(config)
    print("Создан локальный .env. Запустите docker compose up -d --build")


if __name__ == "__main__":
    main()
