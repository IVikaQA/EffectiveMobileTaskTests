from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
import time

BASE_URL = "https://www.saucedemo.com"

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Получаем текущий URL')
    def get_current_url(self):
        self.attach_screenshot()
        return self.driver.current_url

    def find_element(self, locator, time=10):
        try:
            return WebDriverWait(self.driver, time).until(
                EC.presence_of_element_located(locator),
                message=f'Не удалось найти элемент с локатором {locator}'
            )
        except Exception as e:
            self.attach_screenshot()
            raise e

    @allure.step(f'Открываем страницу {BASE_URL}')
    def get_url(self, url):
        self.driver.get(url)
        time.sleep(1)

    def attach_screenshot(self):
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name='скриншот',
            attachment_type=allure.attachment_type.PNG
        )
