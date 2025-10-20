from flask import Flask, request
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Создание метрики: счётчик количества запросов от пользователей
USER_REQUESTS = Counter(
    'user_requests_total', 
    'Total number of requests received from users',
    ['endpoint']  # можно добавить лейблы
)

@app.route('/')
def home():
    USER_REQUESTS.labels(endpoint='/').inc()
    return "Hello, user!"

@app.route('/hello')
def hello():
    USER_REQUESTS.labels(endpoint='/hello').inc()
    return "Hello from /hello!"

# Эндпоинт для отдачи метрик
@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)

