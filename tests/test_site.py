import pytest
from pages.main_page import MainPage
from pages.getting_started import GettingStartedPage

#Тест_1 Открытие страницы Get Started
def test_open_GetStarted(driver):
    main_page = MainPage(driver)
    main_page.click_Get_Started()
    getting_started_page = GettingStartedPage(driver)
    getting_started_page.check_title_is("Getting Started")

#Тест_2 Переход на главную страницу
def test_main_page(driver):
    main_page = MainPage(driver)
    main_page.click_playwright()
    main_page.check_title_is()
   
#Тест_3 Проверка соответствия наличия выпадающих списков
def test_dropdown_count(driver):
    main_page = MainPage(driver)
    main_page.click_Get_Started()
    getting_started_page = GettingStartedPage(driver)
    getting_started_page.check_title_is("Getting Started")
    getting_started_page.check_dropdown_count(5)
