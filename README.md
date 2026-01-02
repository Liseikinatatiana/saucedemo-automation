# Автоматизация тестирования логина Saucedemo

Проект автоматизирует 5 сценариев тестирования логина на сайте [https://www.saucedemo.com/](https://www.saucedemo.com/) с использованием Python, Selenium, Pytest, Allure и Docker.

## 🚀 Быстрый старт

### 1. Локальный запуск (без Docker)

**Предварительные условия:** Установите Python 3.10 и Chrome.

```bash
# 1. Клонируйте репозиторий
git clone <your-repo-url>
cd saucedemo-automation

# 2. Установите зависимости
pip install -r requirements.txt

# 3. Запустите все тесты
pytest tests/ -v

# 4. Запустите тесты с генерацией отчета Allure
pytest tests/ -v --alluredir=./allure-results
allure serve ./allure-results
```

2. Запуск в Docker контейнере

Предварительные условия: Установите Docker.

```bash
# 1. Соберите Docker образ
docker build -t saucedemo-tests .

# 2. Запустите тесты в контейнере
docker run --rm saucedemo-tests

# 3. Запустите тесты и сохраните результаты Allure локально
docker run --rm -v $(pwd)/allure-results:/app/allure-results saucedemo-tests

## Просмотр отчетов Allure

1. **Сгенерируйте результаты тестов:**
```bash
python -m pytest tests/test_login.py -v --alluredir=allure-results
