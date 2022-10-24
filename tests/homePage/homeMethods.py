from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException

from environment.browser import UI
from environment.customAssertions import customAssertions
from environment.generalControls import buttonControls
from environment.selectControls import selectControls
from environment.inputControls import inputControls
from environment.scrollControls import scrollControls
from tests.homePage import homeRepository
from tests.navigation import navigationRepository

import time
import types


### 
class homeMethods:
	def __init__(self, browser):
		self.browser = browser
		#if not (isinstance(browser, type(webdriver)) and browser is not None):
		#	raise Exception("The browser instance is not valid !!!")
		self.homeRepository = homeRepository.homeRepository()
		self.navigationRepository = navigationRepository.navigationRepository()

	def goToTheHomePage(self):
		# 
		buttonControls.clickOnElement(self.browser, self.navigationRepository.homeButton["ID"]) # to move to the navigations areas

	def verifyTheTextOfThePage(self):
		# Click on the subtitle of the page
		buttonControls.clickOnElement(self.browser, ".theOneWithSpacingAbove", By.CSS_SELECTOR)
		# Validate that the subtitle of the page has the expected value
		customAssertions.verifyTextContentIsExactly(self.browser, self.homeRepository.subTitlePageContainer["value"], ".theOneWithSpacingAbove", By.CSS_SELECTOR)