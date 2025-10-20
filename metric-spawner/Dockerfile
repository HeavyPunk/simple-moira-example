# Используем официальный Python образ
FROM python:3.11-slim

# Установка рабочей директории внутри контейнера
WORKDIR /app

# Копируем зависимости и устанавливаем их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем само приложение
COPY app.py .

# Открываем порт для Flask (по умолчанию 8000)
EXPOSE 8000

# Запускаем приложение
CMD ["python", "app.py"]

