# Marketplace API

RESTful API для маркетплейса, разработанный на FastAPI с поддержкой управления продуктами, покупками и статистикой.

## 📋 Описание модулей

### 1. **Products** (`src/modules/products/`)
Управление каталогом товаров.
- **controller.py** — API endpoints для продуктов (создание, получение, обновление)
- **service.py** — бизнес-логика работы с продуктами
- **model.py** — ORM модель базы данных
- **schemas.py** — Pydantic схемы для валидации

### 2. **Purchase** (`src/modules/purchase/`)
Управление закупками и покупками товаров.
- **controller.py** — API endpoints для покупок
- **model.py** — ORM модель для отслеживания закупок

### 3. **Statistics** (`src/modules/statistics/`)
Аналитика и статистика по продажам.
- **controller.py** — API endpoint для получения статистики
- **service.py** — расчет метрик и аналитики

### 4. **Analytics** (`src/modules/analytics/`)
AI-powered аналитика и предсказания спроса на товары.
- **controller.py** — API endpoint для анализа товаров
- **service.py** — бизнес-логика анализа с использованием AI моделей

## 🗄️ Инфраструктура

### Database (`src/infra/db/`)
Конфигурация подключения и работы с PostgreSQL через SQLAlchemy.

### AI (`src/infra/ai/`)
Модули для интеграции с AI сервисами и предсказаний спроса.
- **manager.py** — управление сохранением и загрузкой ML моделей
- **trainer.py** — компонент для обучения моделей
- **train_model.py** — скрипт обучения нейронной сети на исторических данных
- **dataset_builder.py** — построение датасетов для обучения из данных БД
- **predictor.py** — предсказание спроса на основе обученной модели
- **models/** — директория с сохраненными ML моделями (Keras/TensorFlow)

## 🚀 Быстрый старт

### Требования
- Python 3.x
- PostgreSQL
- pip

### Установка зависимостей
```bash
pip install -r requirements.txt
```

### Конфигурация
Создайте файл `.env` на основе `.env.example`:
```bash
cp .env.example .env
```

Заполните переменные окружения:
```
SERVER_PORT=18800
DB_HOST=localhost
DB_PORT=5432
DB_USER=your_db_user
DB_PASS=your_db_password
DB_NAME=marketplace
```

### Миграции БД
```bash
# Применить миграции
alembic upgrade head

# Создать новую миграцию
alembic revision --autogenerate -m "description"
```

### Заполнение тестовых данных
```bash
python seed/seed.py
```

### Запуск приложения

**Локально:**
```bash
python src/index.py
```

**Через Docker:**
```bash
# Dev окружение
docker-compose -f docker-compose.dev.yaml up

# Prod окружение
docker-compose -f docker-compose.prod.yaml up
```

Приложение будет доступно по адресу: `http://localhost:18800`

## 🧪 Тестирование

Запуск тестов API:
```bash
python test/api_test.py
```

## 📡 API Endpoints

- `POST /api/v1/products` — создать товар
- `GET /api/v1/products` — получить все товары
- `POST /api/v1/purchase/buy` — купить товар (параметры: `product_id`, `quantity`)
- `GET /api/v1/statistics` — получить статистику по продажам
- `GET /api/v1/analytics/{product_id}` — получить AI анализ спроса на товар

## 📁 Структура проекта

```
.
├── src/
│   ├── app.py              # FastAPI приложение
│   ├── index.py            # Точка входа
│   ├── constants.py        # Конфигурация
│   ├── modules/            # Бизнес-логика
│   │   ├── products/       # Управление товарами
│   │   ├── purchase/       # Управление закупками
│   │   ├── statistics/     # Статистика по продажам
│   │   └── analytics/      # AI анализ спроса
│   ├── routes/             # API routes
│   │   └── v1/             # API v1 endpoints
│   └── infra/              # Инфраструктура
│       ├── db/             # БД конфигурация и сессии
│       └── ai/             # AI модели и предсказания
│           └── models/     # Сохраненные ML модели
├── seed/                   # Скрипты для заполнения БД
├── test/                   # Тесты
├── alembic/                # Миграции БД
├── requirements.txt        # Зависимости
└── docker-compose*.yaml    # Docker конфигурация
```

## 🤖 Machine Learning & Прогнозирование

API содержит встроенный модуль для предсказания спроса на товары на основе исторических данных:

- **Обучение моделей** — использует Keras/TensorFlow для обучения нейронных сетей на основе цены, количества товара и истории продаж
- **Предсказание спроса** — эндпоинт `/api/v1/analytics/{product_id}` возвращает прогноз спроса для товара
- **Управление моделями** — модели сохраняются в `src/infra/ai/models/` и могут быть переобучены

### Обучение модели

Для обучения модели на текущих данных БД:
```bash
python src/infra/ai/train_model.py
```

## 🛠️ Технологический стек

- **FastAPI** — фреймворк для REST API
- **SQLAlchemy** — ORM
- **PostgreSQL** — база данных
- **Alembic** — миграции БД
- **Uvicorn** — ASGI сервер
- **Pydantic** — валидация данных
- **Keras/TensorFlow** — построение и обучение ML моделей
- **NumPy/Pandas** — обработка данных для ML
