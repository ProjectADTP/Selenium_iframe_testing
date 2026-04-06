#Импорт модуля time для работы с задержками
import time
# Импорт необходимых модулей Selenium для работы с Chrome
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.keys import Keys
# Импорт webdriver-manager для автоматической установки драйвера Chrome последней версии
from webdriver_manager.chrome import ChromeDriverManager
# Импорт данных для заполнения форм
from constants_data import LOCATORS, CONFIG, TEST_CASES


def get_options(): # Опции драйвера с отключенными разрешениями и уведомлениями
    options = webdriver.ChromeOptions()
    # Не открывать браузер (режим headless)
    #options.add_argument("--headless")
    options.add_experimental_option("excludeSwitches", ['enable-automation'])
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_setting_values.geolocation": 2,
        "profile.default_content_setting_values.media_stream": 2,
        "translate": {"enabled": False},
    }
    options.add_experimental_option("prefs", prefs)
    return options


def clear_field(input_field):
    input_field.send_keys(Keys.CONTROL + 'a')
    input_field.send_keys(Keys.DELETE)


def input_text(driver, input_field, text, mode):
    # Включение стиля текста
    driver.find_element(*mode).click()
    time.sleep(0.5)
    # Ввод текста в поле
    input_field.send_keys(text)
    time.sleep(0.5)
    # Выключение стиля текста
    driver.find_element(*mode).click()


def test_text(driver, locator, test_case, mode):
    # Получение поля по локатору
    input_field = driver.find_element(*locator)
    # Очистка поля
    clear_field(input_field)
    # Ввод данных в поле
    input_text(driver, input_field, test_case, mode)
    # Проверка содержимого поля
    check_changed_text(input_field, test_case)


def check_changed_text(input_field, result):
    # Сравнение выведенного текста с ожидаемым
    current_result = input_field.text
    assert current_result == result, \
        f"Сообщения должны совпадать!Ожидалось: {result}, получено :{current_result}"


def main(): # Основная программа
    driver = None
    try:
        # Получение web драйвера браузера Chrome
        driver = webdriver.Chrome(
            options=get_options(),
            service=ChromeService(ChromeDriverManager().install())
        )
        # Переход на указанную страницу в браузере
        driver.get(CONFIG.get('base_url'))
        # Установка размера окна браузера в разрешение 1920x1080 (FHD)
        driver.set_window_size(*CONFIG.get('window_size'))
        print("Сайт открыт\n")
        time.sleep(3)

        # Сменить область на iframe
        driver.switch_to.frame(driver.find_element(*LOCATORS.get('iframe')))

        # Проверка корректности жирного шрифта
        test_text(
            driver,
            LOCATORS.get('input_field'),
            TEST_CASES.get('message')['test_bold'],
            LOCATORS.get('toolbars')['bold_button']
        )
        print('Проерка корректности жирного шрифта завершена')
        time.sleep(1)

        # Проверка корректности курсива
        test_text(
            driver,
            LOCATORS.get('input_field'),
            TEST_CASES.get('message')['test_italic'],
            LOCATORS.get('toolbars')['italic_button']
        )
        print('Проерка корректности курсива завершена')
        time.sleep(1)

        # Проверка корректности перечёркнутого текста
        test_text(
            driver,
            LOCATORS.get('input_field'),
            TEST_CASES.get('message')['test_strike'],
            LOCATORS.get('toolbars')['strike_button']
        )
        print('Проерка корректности перечёркнутого текста завершена')
        time.sleep(1)

        # Проверка корректности подчёркнутого текста
        test_text(
            driver,
            LOCATORS.get('input_field'),
            TEST_CASES.get('message')['test_underline'],
            LOCATORS.get('toolbars')['underline_button']
        )
        print('Проерка корректности подчёркнутого текста завершена')

    finally:
        if driver:
            time.sleep(1) #Задержка
            driver.quit() # Закрытие браузера
            print("\nСайт закрыт")
        else:
            print("Драйвер отсутсвует")


if __name__ == '__main__':
    main()