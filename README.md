# PumpMaster

Платформа для инженерии насосов: подбор центробежных и поршневых насосов,
инженерные расчёты, проектирование, 3D-визуализация, генерация и экспорт CAD-моделей,
машинное обучение, диагностика оборудования, инженерные отчёты и ИИ-ассистент.

Текущий этап — только техническая основа (фундамент). Бизнес-функции и доменные модели
будут реализованы на следующих этапах после анализа требований.

## Стек технологий

- **Бэкенд:** Python 3.12+, Django 6.1.4, Django REST Framework 3.18.3,
  PostgreSQL, psycopg 3, django-environ, django-cors-headers, drf-spectacular,
  django-filter, Celery 5.7, Redis.
- **Фронтенд:** React 19, TypeScript, Vite, React Router, Axios, TanStack Query,
  Zustand, Tailwind CSS, shadcn/ui.
- **Инфраструктура:** Docker, Docker Compose, PostgreSQL, Redis, Celery, Git.
- **Тестирование:** pytest, pytest-django, pytest-cov (бэкенд); Vitest,
  React Testing Library (фронтенд).
- **Качество кода:** Ruff (Python), Prettier + ESLint (frontend).
- **Документация:** OpenAPI/Swagger (drf-spectacular) и Markdown.

## Структура проекта

```
pump_app/
├── backend/                   # Django проект (модульный монолит)
│   ├── config/                # Конфигурация Django (settings, urls, wsgi, asgi)
│   │   └── settings/          # base.py, development.py, production.py, test.py
│   ├── apps/                  # Бизнес-приложения Django
│   │   ├── core               # Gesundheit, стандартные ответы, исключения
│   │   ├── accounts           # Кастомная пользовательская модель (email = логин)
│   │   ├── projects           # Пространства работ (зарезервировано)
│   │   ├── pumps              # Каталог насосов (зарезервировано)
│   │   ├── selection          # Подбор насоса (зарезервировано)
│   │   ├── design             # Проектирование (зарезервировано)
│   │   ├── diagnostics        # Диагностика оборудования (зарезервировано)
│   │   ├── assistant          # ИИ-ассистент (зарезервировано)
│   │   └── reports            # Инженерные отчёты (зарезервировано)
│   ├── engines/               # Вычислительные модули (точки расширения)
│   │   ├── calculations       # Гидравлические расчёты
│   │   ├── ml                 # PyTorch / машинное обучение
│   │   ├── cad                # CadQuery/OpenCascade (STEP, GLB/glTF)
│   │   └── assistant          # LLM-ассистент
│   ├── tests/                 # Бэкенд-тесты (pytest)
│   ├── requirements.txt       # Продакшн-зависимости (закреплены)
│   ├── requirements-dev.txt   # Зависимости разработки и тестирования
│   ├── .env.example           # Шаблон переменных окружения
│   ├── manage.py
│   └── pytest.ini
├── frontend/                  # React + Vite приложение
│   ├── src/
│   │   ├── app/               # Точка входа, роутер, провайдеры
│   │   ├── components/        # shadcn/ui, навигация, статусы
│   │   ├── features/          # Панель управления (заглушка)
│   │   ├── services/          # Централизованный Axios-клиент
│   │   ├── hooks/             # useConnection и т.п.
│   │   ├── stores/            # Zustand сторы
│   │   ├── types/             # Общие TypeScript-типы
│   │   ├── styles/            # Глобальные стили (дизайн-токены)
│   │   └── lib/               # Вспомогательные утилиты
│   ├── index.html
│   ├── vite.config.ts
│   ├── tsconfig.json
│   ├── tailwind.config.js
│   └── package.json
├── infrastructure/
│   └── docker/                # Dockerfile и nginx для бэкенда и фронтенда
├── docs/
│   ├── architecture/          # overview.md, decisions.md
│   └── development/           # workflow.md
├── scripts/
├── tests/                     # Корневые тесты (резерв)
├── docker-compose.yml         # Развёртывание для разработки
├── celery.py                  # Точка входа Celery
├── pyproject.toml             # Ruff / pytest конфигурация
├── .env.example               # Шаблон переменных окружения инфраструктуры
└── .gitignore
```

## Предварительные требования

- Python 3.12+
- Node.js 20+ и npm
- (Опционально) Docker и Docker Compose для контейнерного развёртывания

> **Ограничение окружения:** в данной среде Docker не обнаружен, поэтому
> `docker compose` не был проверен. Все остальные шаги проверены:
> Django `check`, миграции (генерация и валидация графа), бэкенд-тесты,
> сборка фронтенда, фронтенд-тесты, линтинг и форматирование.
> Для проверки Docker выполните `docker compose config` на машине с Docker.

## Установка (без Docker)

### 1. Клонирование / создание проекта

Проект уже развёрнут в рабочей директории `C:\pump_app`.

### 2. Бэкенд (Python)

```powershell
# Создать и активировать виртуальное окружение (рекомендуется)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Установить зависимости разработки (включают продакшн-зависимости)
cd backend
python -m pip install -r requirements-dev.txt
```

### 3. Переменные окружения

```powershell
cd backend
copy .env.example .env
# Отредактируйте .env при необходимости (секреты не коммитить)
```

Файл `.env` уже добавлен в `.gitignore`. Настоящие секреты никогда не коммитятся.

### 4. Проверка конфигурации Django

```powershell
python manage.py check
```

Ожидаемый результат: `System check identified no issues (0 silenced).`

### 5. Миграции

Кастомная пользовательская модель (`accounts.User`) объявлена до первой миграции.

```powershell
python manage.py makemigrations          # сгенерировать миграции
python manage.py migrate                 # применить миграции
```

> Примечание: PostgreSQL недоступен в текущей среде, поэтому реальное
> подключение к БД не проверялось. Конфигурация использует PostgreSQL через
> переменные окружения (`config/settings/base.py`). Для локального запуска
> тестов используется тестовая конфигурация с SQLite
> (`config/settings/test.py`).

### 6. Запуск сервера разработки

```powershell
python manage.py runserver
```

API доступно по адресу `http://localhost:8000/api/v1/`.

## Запуск через Docker Compose

```powershell
# Скопировать пример переменных окружения
copy .env.example .env

# Собрать и запустить все сервисы
docker compose up --build

# Сервисы:
#   backend  -> http://localhost:8000
#   frontend -> http://localhost:5173
#   db       -> PostgreSQL (внутренняя сеть, порт не проброшен)
#   redis    -> Redis (внутренняя сеть)
#   worker   -> Celery worker
```

Остановка:

```powershell
docker compose down
```

Для проверки конфигурации без запуска:

```powershell
docker compose config
```

## База данных и миграции

- Бекенд использует **PostgreSQL** (через переменные окружения `POSTGRES_*`).
- Данные PostgreSQL хранятся в именованном томе Docker (`pumpmaster_postgres_data`).
- Кастомная пользовательская модель `accounts.User` (email в качестве идентификатора)
  объявлена перед первой миграцией.
- Рабочий процесс миграций:
  1. `python manage.py makemigrations <app>` — создать миграции после изменения моделей.
  2. `python manage.py migrate` — применить миграции.
  3. `python manage.py makemigrations --check --dry-run` — проверить, нет ли неотслеженных изменений.

> Спекулятивные модели насосов, параметры и связи не создаются — они будут
  разработаны отдельно после анализа требований.

## Тестирование

### Бэкенд

```powershell
cd backend
python -m pytest tests -q --ds=config.settings.test --create-db
```

### Фронтенд

```powershell
cd frontend
npm test
```

### Покрытие (бэкенд)

```powershell
cd backend
python -m pytest tests --cov=apps --cov=engines --cov-report=html
```

## Линтинг и форматирование

### Python (Ruff)

```powershell
cd backend
python -m ruff check .
python -m ruff format --check .
```

### Frontend (ESLint + Prettier)

```powershell
cd frontend
npm run lint      # ESLint
npx prettier --check src   # Проверка форматирования
npx prettier --write src   # Автоформатирование
```

## Документация API (OpenAPI / Swagger / ReDoc)

После запуска бэкенда:

- **Схема OpenAPI (JSON):** `http://localhost:8000/api/schema/`
- **Swagger UI:** `http://localhost:8000/api/docs/`
- **ReDoc:** `http://localhost:8000/api/redoc/`

Все эндпоинты befindenся под версионированным пространством имён `/api/v1/`.
Минимальный эндпоинт проверки работоспособности: `GET /api/v1/health/`.

## Архитектура

Подробности см. в каталоге `docs/`:

- `docs/architecture/overview.md` — модульный монолит, границы модулей,
  потоки взаимодействия, правила зависимостей, стратегия расширения.
- `docs/architecture/decisions.md` — ключевые технологические решения
  (Django, React, PostgreSQL, Celery, Redis, Three.js, разделение генерации CAD
  и браузерной визуализации).
- `docs/development/workflow.md` — процесс разработки и соглашения.

## Коммуникация фронтенд ↔ бэкенд

Фронтенд использует централизованный Axios-клиент (`src/services/api.ts`),
базовый URL берётся из централизованной конфигурации (`src/env.ts`),
переменная окружения `VITE_API_BASE_URL` (по умолчанию `http://localhost:8000`).
Все запросы идут под `/api/v1/`. Индикатор статуса соединения опрашивает
`/api/v1/health/`.

## Фоновые задачи (Celery + Redis)

Celery настроен с брокером и бэкендом результатов на Redis. Минимальная
тестовая задача `debug_task` (`celery.py`) позволяет проверить работу очереди.
Специализированные воркеры (ML, CAD) можно добавить позже без переписывания.

Запуск воркера:

```powershell
celery -A pumpmaster worker -l info
```

## Roadmap следующих этапов

1. Этап 2 — каталог насосов и параметры (модель `apps.pumps`, справочники).
2. Этап 3 — подбор насоса (приложение `apps.selection` + `engines.calculations`).
3. Этап 4 — проектирование и CAD (`apps.design` + `engines.cad`, STEP/GLB).
4. Этап 5 — диагностика и ML (`apps.diagnostics` + `engines.ml`, PyTorch).
5. Этап 6 — ИИ-ассистент (`apps.assistant` + `engines.assistant`, LLM).
6. Этап 7 — инженерные отчёты (`apps.reports`).
7. Этап 8 — Three.js-визуализация в браузере (отдельно от CAD-ядра).

## Авторство и лицензия

Внутренний проект. Лицензия определяется отдельно.
