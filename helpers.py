from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

WAIT_TIME = 5

#Явное ожидание элемента (ожидает появления одного кликабельного элемента)
def wait_element(driver, locator):
    return WebDriverWait(driver, WAIT_TIME).until(
        EC.element_to_be_clickable(locator)
    )

# Явное ожидание нескольких элементов
def wait_elements(driver, locator):
    return WebDriverWait(driver, WAIT_TIME).until(
        EC.presence_of_all_elements_located(locator)
    )