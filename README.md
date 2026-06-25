# Dockerized Web App

Небольшое web-приложение на Flask, 
которое запускается внутри Docker-контейнера.

Проект сделан для практики Docker, Dockerfile
и запуска приложения в контейнере.

## Структура проекта

```text
dockerized-web-app
├── app.py
├── Dockerfile
├── .dockerignore
├── README.md
└── requirements.txt
```

## Что делает приложение

Приложение запускает простой web-сервер на Flask.

В проекте есть два маршрута:

```text
/   главная страница
/health проверка состояния приложения
```

Главная страница возвращает простую HTML-страницу.

Маршрут `/health` возвращает JSON:

```json
{
    "status": "ok"
}
```

## Dockerfile

В проекте используется образ:

```text
python:3.12-slim
```

Dockerfile делает следующие шаги:

- создаёт рабочую директорию `.app`;
- копирует файл `requirements.txt`;
- устанавливает зависимости;
- копирует файл `app.py`;
- открывает порт `5000`;
- запускает приложение.

## Запуск

Собрать Docker image:

```bash
docker build -t dockerized-web-app . 
```

Запустить контейнер:

```bash
docker run -d --name dockerized-web-app -p 5000:5000 dockerized-web-app 
```

Открыть приложение в браузере:

```text
http://localhost:5000
```

Проверить `health` через `curl`:

```bash
curl http://localhost:5000/health
```

## Логи контейнера

Посмотреть логи:

```bash
docker logs dockerized-web-app
```

Следить за логами:
```bash
docker logs -f dockerized-web-app
```

## Остановка

Остановить контейнер:

```bash
docker stop dockerized-web-app
```
Удалить контейнер:

```bash
docker rm dockerized-web-app
```

Удалить image:

```bash
docker rmi dockerized-web-app
```