import allure
from pages.BasePage import BasePage
from pages.LoginPage import LoginPage
from tests.conftest import browser
import time

BASE_URL = "https://www.saucedemo.com"
EXPECTED_INVENTORY_URL = "https://www.saucedemo.com/inventory.html"
EMPTY_LOGIN_PASSWORD_ERROR = "Epic sadface: Username is required"
WRONG_LOGIN_OR_PASSWORD_ERROR = "Epic sadface: Username and password do not match any user in this service"
PRODUCTS_PAGE_TITLE = "Products"
LOCKED_USER_ERROR = "Epic sadface: Sorry, this user has been locked out."

@allure.suite('Проверка формы авторизации')
@allure.title('Успешный логин (standard_user / secret_sauce)')
def test_success_login_and_password(browser):
    BasePage(browser).get_url(BASE_URL)  # Используем BasePage
    login_page = LoginPage(browser)
    login_page.enter_login('standard_user')
    login_page.enter_password('secret_sauce')
    login_page.click_login()
    page_title = login_page.check_successful_login()
    assert PRODUCTS_PAGE_TITLE in page_title, \
        f"Ожидался заголовок '{PRODUCTS_PAGE_TITLE}', но получено: {page_title}"
    current_url = login_page.get_current_url()  # ИСПРАВЛЕНО: get_current_url() вместо get_url()
    assert EXPECTED_INVENTORY_URL in current_url, \
        f"Ожидался переход на '{EXPECTED_INVENTORY_URL}', но перешли на: {current_url}"

@allure.suite('Проверка формы авторизации')
@allure.title('Логин с пустыми полями')
def test_empty_login_and_password(browser):
    BasePage(browser).get_url(BASE_URL)
    login_page = LoginPage(browser)
    login_page.click_login()
    time.sleep(2)
    error_text = login_page.get_error_text()
    print(f'Текст ошибки: {error_text}')
    assert EMPTY_LOGIN_PASSWORD_ERROR in error_text, \
        f"Ожидалась ошибка при пустых полях, но получено: {error_text}"

@allure.suite('Проверка формы авторизации')
@allure.title('Логин с неверным паролем')
def test_incorrect_password_login(browser):
    BasePage(browser).get_url(BASE_URL)
    login_page = LoginPage(browser)
    login_page.enter_login('standard_user')
    login_page.enter_password('secret_sauSe')
    login_page.click_login()
    time.sleep(2)
    error_text = login_page.get_error_text()
    assert WRONG_LOGIN_OR_PASSWORD_ERROR in error_text, \
        f"Ожидалась ошибка '{WRONG_LOGIN_OR_PASSWORD_ERROR}', но получено: {error_text}"

@allure.suite('Проверка формы авторизации')
@allure.title('Логин заблокированного пользователя (locked_out_user)')
def test_locked_user_login(browser):
    BasePage(browser).get_url(BASE_URL)
    login_page = LoginPage(browser)
    login_page.enter_login('locked_out_user')
    login_page.enter_password('secret_sauce')
    login_page.click_login()
    time.sleep(2)
    error_text = login_page.get_error_text()
    print(f'Текст ошибки: {error_text}')
    assert LOCKED_USER_ERROR in error_text, \
        f"Ожидалась ошибка '{LOCKED_USER_ERROR}', но получено: {error_text}"

@allure.suite('Проверка формы авторизации')
@allure.title('Логин пользователем performance_glitch_user')
def test_performance_glitch_user_login(browser):
    BasePage(browser).get_url(BASE_URL)
    login_page = LoginPage(browser)
    login_page.enter_login('performance_glitch_user')
    login_page.enter_password('secret_sauce')
    login_page.click_login()
    time.sleep(10)
    page_title = login_page.check_successful_login()
    assert PRODUCTS_PAGE_TITLE in page_title, \
        f"Ожидался заголовок '{PRODUCTS_PAGE_TITLE}', но получено: {page_title}"

    current_url = login_page.get_current_url()
    assert EXPECTED_INVENTORY_URL in current_url, \
        f"Ожидался переход на '{EXPECTED_INVENTORY_URL}', но перешли на: {current_url}"