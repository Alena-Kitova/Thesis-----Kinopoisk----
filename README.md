#### Документация проекта Кинопоиск

# 1. Общая информация
Проект представляет собой набор автоматизированных тестов для веб‑сервиса «Кинопоиск», охватывающих:

UI‑тесты (проверка пользовательского интерфейса через Selenium);
API‑тесты (проверка REST‑эндпоинтов через requests).
Цель: обеспечение качества функционала поиска фильмов по различным критериям.

# 2. Структура проекта

Thesis-----Kinopoisk----/
├── Thesis_Kinopoisk/
│   ├── __init__.py
│   ├── config.py  
│   ├── conftest.py  
│   ├── Pages/
│   │   ├── __init__.py
│   │   ├── api_kinopoisk.py
│   │   └── ui_kinopoisk.py
│   └── Tests/
│       ├── __init__.py
│       ├── test_api_kinopoisk.py
│       └── test_ui_kinopoisk.py
├── pytest.ini            
├── README.md
└── requirements.txt

# 3. Предварительные требования:

Перед запуском тестов убедитесь, что у вас установлены следующие компоненты:
*   **Python 3.6+**
*   **pip** (менеджер пакетов Python)
*   **Selenium** (`pip install selenium`)
*   **pytest** (`pip install pytest`)
*   **allure-pytest** (`pip install allure-pytest`)
*   **Web Driver**.
*   **Установка зависимостей**
   ```bash
   pip install -r requirements.txt
   ```

# 4. Конфигурация тестов
## 4.1. config.py
Содержит базовые URL и настройки:

BASE_URL — основной URL Кинопоиска;
BASE_URL_API — URL API;
API_KEY — ключ для доступа к API;
BROWSER — браузер для UI‑тестов.
## 4.2. pytest.ini
Регистрирует маркеры:

ini
[tool:pytest]
markers =
    ui: Тесты UI
    api: Тесты API

# 5. Описание компонентов
## 5.1. Pages/api_kinopoisk.py
Класс APIKinopoisk реализует методы для работы с API:

films_by_director() — поиск по режиссёру;
search_films_by_keywords() — поиск по ключевым словам;
search_films_by_genre() — поиск по жанру;
и другие (см. код).
## 5.2. Pages/ui_kinopoisk.py
Класс UIKinopoisk абстрагирует взаимодействие с UI:

open() — открытие страницы;
search() — ввод запроса в поиск;
get_search_results() — получение результатов поиска;
wait_for_elements() — ожидание элементов.
## 5.3. conftest.py
Фикстура driver() — инициализация браузера;
Фикстура kinopoisk_page() — создание экземпляра UIKinopoisk;
Параметр --test-type для выбора режима запуска.

# 6. Запуск тестов
## 6.1. Основные команды
Все тесты:
   ```bash
      pytest -v
   ```
Только UI‑тесты:
   ```bash
      pytest -m "ui" -v
   ```
Только API‑тесты:
   ```bash
      pytest -m "api" -v
   ```
Тесты с генерацией отчета Allure:
   ```bash
   pytest --alluredir=./allure-results
   ```
Просмотр отчета Allure:
   ```bash
      allure serve ./allure-results
   ```

# 7. Описание тестов
## 7.1. API‑тесты (test_api_kinopoisk.py)
Проверяют:
* Поиск по режиссёру (test_films_by_director)
  Статус 200;
  Наличие результатов;
* Соответствие имени режиссёра.
  Поиск по ключевым словам (test_search_films_by_keywords)
  Статус 200;
* Наличие фильмов с указанным словом.
  Поиск по жанру (test_search_films_by_genre)
  Статус 200;
* Наличие жанра в результатах.
  Некорректные запросы (смайлики, спецсимволы, пробелы)
  Ожидаемый статус 400;
* Отсутствие результатов.
  Ошибки API
  POST вместо GET → статус 500;
  Неверный API‑ключ → статус 401.
## 7.2. UI‑тесты (test_ui_kinopoisk.py)
Проверяют:
* Поиск на кириллице (test_cyrillic_search)
  Ввод запроса;
  Наличие результатов с совпадением по тексту.
* Поиск на латинице (test_latin_text)
  Аналогично выше.
* Поиск по году (test_by_year)
* Фильтрация по году выпуска.
* Поиск с иероглифами (test_hieroglyphs_text)
* Обработка нелатинских символов.
* Частичный поиск (test_partial_search)
* Нахождение фильмов по подстроке.
* Пустой запрос (test_empty_search)
* Проверка наличия кнопок «Случайный фильм» или «Навигатор».

### Репозиторий: [https://github.com/Alena-Kitova/Thesis-----Kinopoisk----]
