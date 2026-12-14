import pytest
from selenium import webdriver
from helpers import wait_element
from pages.main_page import MainPage
from selenium.webdriver.chrome.options import Options

#Предусловие теста - открытие браузера и сайта
@pytest.fixture()
def driver():
    options = Options()
    options.add_argument("--headless") #Запуск браузера в фоновом режиме
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options) #Открытие браузера
    #driver.maximize_window() #Максимизация окна
    main_page = MainPage(driver)
    main_page.open()
    assert "playwright.dev" in driver.current_url #Проверка открытия сайта playwright.dev
    wait_element(driver, ("xpath", "//b[text()='Playwright']")) #Ожидание появления кнопки Playwright
    try:
        yield driver
    finally:
        driver.quit()