# Навык Алисы

Вебхук для навыка Яндекс Алисы (FastAPI).

## Локальный запуск

```bash
pip install -r requirements.txt
uvicorn alice_main:app --reload
```

## Деплой на Render

1. Репозиторий подключён к Render.
2. Build: `pip install -r requirements.txt`
3. Start: `uvicorn alice_main:app --host 0.0.0.0 --port $PORT`
4. URL сервиса вставьте в настройках навыка Алисы как вебхук.
