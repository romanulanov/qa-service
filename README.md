# Cервис для вопросов и ответов

## Репозиторий

Клонируйте репозиторий в папку с проектом. 
```bush 
git clone https://github.com/romanulanov/qa-service.git
```

## Важное ! Файл `.env`
Для работы сайта необходимо создать файл `.env`, вида

- `ALLOWED_HOSTS` — необходимо указать список хостов, с которых разрешены запросы.
- `DEBUG` — дебаг-режим. Поставьте `True`.
- `POSTGRES_DB` — имя базы данных, которую будет использовать Django.
- `POSTGRES_USER` — пользователь PostgreSQL с правами на эту БД.
- `POSTGRES_PASSWORD` — пароль этого пользователя.
- `POSTGRES_HOST` — имя контейнера с БД в Docker Compose (обычно db).
- `POSTGRES_PORT` — порт PostgreSQL (по умолчанию 5432).
- `SECRET_KEY` — секретный ключ проекта. Он отвечает за шифрование на сайте. Например, им зашифрованы все пароли на вашем сайте.

```sh
ALLOWED_HOSTS=127.0.0.1,localhost,web
DEBUG=True
POSTGRES_DB=qa_service
POSTGRES_HOST=db
POSTGRES_PASSWORD=super_secret_password
POSTGRES_PORT=5432
POSTGRES_USER=qa_user
SECRET_KEY=django-insecure-@a3b#+8_$1z99@czrm#^cib5jclss_2b7(9c-pzkr+3(e)#z5q
```

## Как запустить API-сервис

Для запуска сайта нужно использовать команду:
```sh
docker-compose up --build
```
Все эндпоинты доступны по адресу: `http://127.0.0.1:8000/api/`

### Вопросы

- `GET /questions/` — список всех вопросов, отсортированных по дате создания.
- `POST /questions/` — создание нового вопроса.
  - Параметры: `text` (строка, обязательный).
  - Ответ: созданный вопрос с его `id` и `text`.

- `GET /questions/{id}/` — получить детали конкретного вопроса по `id`.
- `DELETE /questions/{id}/` — удалить вопрос по `id`.

### Ответы

- `GET /questions/{id}/answers/` — список ответов на конкретный вопрос.
- `POST /questions/{id}/answers/` — создать новый ответ для вопроса.
  - Параметры: `text` (строка, обязательный).
  - Ответ: созданный ответ с его `id` и `text`.

- `DELETE /answers/{id}/` — удалить конкретный ответ по `id`.

## Логгирование

Django логгирует все ошибки и информационные сообщения в консоль и в файл `qa_service.log`.  
В `settings.py` настроено логирование для:
- самого Django (`django`),
- приложения `questions`.
Это позволяет отслеживать важные события и ошибки как в консоли, так и в лог-файле.

## Тесты

Тесты проекта расположены в `questions/tests.py`. Они запустятся автоматически при сборке докер-образа после создания базы данных.
Для их отдельного запуска используйте:

```sh
docker-compose run web python manage.py test questions
```