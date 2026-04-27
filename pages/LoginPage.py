import allure
from pages.BasePage import BasePage
from selenium.webdriver.common.by import By
import time


class LoginPageLocators:
    LOGIN_FIELD = (By.ID, 'user-name')
    PASSWORD_FIELD = (By.ID, 'password')
    LOGIN_BUTTON = (By.ID, 'login-button')

    # ИСПРАВЛЕНО: Используем XPath локаторы
    ERROR_TEXT = (By.XPATH, '//*[@data-test="error"]')
    PRODUCTS_TITLE = (By.XPATH, '//span[@class="title"]')


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        time.sleep(1)
        self.check_page()

    def check_page(self):
        self.find_element(LoginPageLocators.LOGIN_FIELD)
        self.find_element(LoginPageLocators.PASSWORD_FIELD)
        self.find_element(LoginPageLocators.LOGIN_BUTTON)

    @allure.step('Нажимаем кнопку "Login"')
    def click_login(self):
        self.find_element(LoginPageLocators.LOGIN_BUTTON).click()
        time.sleep(1)

    @allure.step('Получаем текст ошибки')
    def get_error_text(self):
        time.sleep(2)
        self.attach_screenshot()
        return self.find_element(LoginPageLocators.ERROR_TEXT, time=10).text

    @allure.step('Вводим логин: {login}')
    def enter_login(self, login):
        element = self.find_element(LoginPageLocators.LOGIN_FIELD)
        element.clear()
        element.send_keys(login)
        self.attach_screenshot()

    @allure.step('Вводим пароль: {password}')
    def enter_password(self, password):
        element = self.find_element(LoginPageLocators.PASSWORD_FIELD)
        element.clear()
        element.send_keys(password)
        self.attach_screenshot()

    @allure.step('Проверяем успешную авторизацию')
    def check_successful_login(self):
        time.sleep(3)
        self.attach_screenshot()
        return self.find_element(LoginPageLocators.PRODUCTS_TITLE, time=15).text
