from helpers import wait_element

class MainPage:

	def __init__(self, driver):
		self.driver = driver

	def open(self):
		self.driver.get("https://playwright.dev/")

	def click_Get_Started(self):
		get_started = self.driver.find_element("xpath", "//a[@href='/docs/intro']") #Поиск кнопки Get Started 
		get_started.click() #Нажатие на кнопку Get Started
	
	def click_playwright(self):
		button_playwright = self.driver.find_element("xpath", "//b[text()='Playwright'] | //img[@alt='Playwright logo']") #Поиск кнопки Playwright

	def check_title_is(self):
		get_started = wait_element(self.driver, ("xpath", "//a[@href='/docs/intro']")) #Ожидание появления кнопки Get Started
		assert get_started.is_displayed() #Проверка наличия кнопки
	
