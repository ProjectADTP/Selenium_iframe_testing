from selenium.webdriver.common.by import By


CONFIG = {
    'base_url': 'https://www.lambdatest.com/selenium-playground/iframe-demo/',
    'window_size': (1920, 1080)
}


LOCATORS = {
    'iframe': (By.ID, "iFrame1"),
    'toolbars':  {
        'bold_button': (By.XPATH, "//button[@title='Bold']"),
        'italic_button': (By.XPATH, "//button[@title='Italic']"),
        'strike_button': (By.XPATH, "//button[@title='Strike through']"),
        'underline_button': (By.XPATH, "//button[@title='Underline']")
        },
    'input_field': (By.XPATH, "//div[@class='rsw-ce']")
}


TEST_CASES = {
    'message': {
        'test_bold': 'Bold',
        'test_italic': 'Italic',
        'test_strike': 'Strike',
        'test_underline': 'Underline',
    }
}
