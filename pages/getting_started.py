from helpers import wait_element, wait_elements

class GettingStartedPage:
    
    def __init__(self, driver):
        self.driver = driver

    def check_title_is(self, expected_title):
        #Поиск и проверка открытия страницы Get Started
        page_title =  wait_element(self.driver,("xpath", "//span[@class='breadcrumbs__link' and text()='Getting Started']"))
        assert page_title.text == expected_title

    def check_dropdown_count(self, expected_count):
        #Проверка количества выпадающих списков
        dropdowns = wait_elements(self.driver, ("xpath", "//a[contains(@class, 'menu__link--sublist')]"))
        assert len(dropdowns) == expected_count
