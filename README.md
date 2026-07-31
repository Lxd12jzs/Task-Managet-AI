# Task Manager with AI

Простой REST API для управления задачами с AI-ассистентом на базе Ollama.

## Описание

Этот проект — учебное приложение для освоения:
- Работы с SQLite в Python
- Создания REST API на FastAPI
- Интеграции локальных LLM через Ollama
- Написания тестов с pytest

Приложение позволяет создавать задачи, просматривать их список, удалять и просить AI объяснить задачу простыми словами.

## Стек технологий

- **Python 3.10+**
- **FastAPI** — веб-фреймворк для API
- **SQLite** — легковесная база данных
- **Ollama** — запуск локальных LLM-моделей
- **pytest** — тестирование
- **uvicorn** — ASGI-сервер

## Структура проекта

```text
task-manager-ai/
├── database.py       # Работа с SQLite (CRUD для задач)
├── main.py           # FastAPI эндпоинты
├── module2_tasks.py  # LLM-клиент (call_ollama_sync)
├── test_main.py      # Тесты API
├── requirements.txt  # Зависимости
└── README.md         # Описание проекта
```