**Тестовое задание** по автоматизации тестирования UI и API веб-приложения, расположенного по URL https://www.saucedemo.com

**Задача:** Необходимо на Python написать проект c тестами, где реализовать следующие пункты:

* Использовать версию Python: 3.10
* Использовать Selenium
* Подключить Allure
* Проверять корректность URL и отображение элементов
* Добавить Dockerfile для запуска тестов в контейнере
* Все зависимости — в requirements.txt
* Короткая инструкция по запуску — в README.md

**Технологический стек** проекта: Python 3.10, Pytest, Selenium, Allure, Docker.

**Установка зависимостей** проекта:
1. Перейти в папку проекта и вызвать команду в терминале: `pip install -r requirements.txt`

**Запуск тестов в PyCharm:**
1. Чтобы запустить все тесты нужно открыть терминал и ввести команду: `pytest`
2. Чтобы запустить конкретный файл нужно в терминале ввести команду: `pytest tests/LoginTests.py`
3. Чтобы запустить конкретный тест нужно в терминале ввести команду: `pytest tests/test_login.py::test_success_login_and_password`
4. Чтобы запустить тесты с сохранением отчета в Linux/Max: `docker run --rm -v "$(pwd)/allure-results:/app/allure-results" saucedemo-tests`
5. Чтобы запустить тесты с сохранением отчета в Windows CMD: `docker run --rm -v "%cd%/allure-results:/app/allure-results" saucedemo-tests`


**Просмотр отчета** Allure в PyCharm:
1. Запустить тест или тесты, чтобы сгенерировался отчет
2. Чтобы увидеть отчет: Открыть терминал и ввести команду `allure serve allure-results`

**Запуск тестов в Docker:**
1. Установить Docker на компьютер
2. Создать в корне проекта Dockerfile и прописать нужные для работы инструкции
3. Сборка Docker-образа: `docker build -t saucedemo-tests .`
4. Пересобрать образ Docker: `docker build -t effective-tests .`
5. Запустить один конкретный тест: 
`docker run --rm effective-tests pytest tests/LoginTests_test.py::test_success_login_and_password`
`docker run --rm effective-tests pytest tests/LoginTests_test.py::test_empty_login_and_password`
`docker run --rm effective-tests pytest tests/LoginTests_test.py::test_incorrect_password_login`
`docker run --rm effective-tests pytest tests/LoginTests_test.py::test_locked_user_login`
`docker run --rm effective-tests pytest tests/LoginTests_test.py::test_performance_glitch_user_login`
4. Запуск тестов в контейнере: `docker run --rm effective-tests`
