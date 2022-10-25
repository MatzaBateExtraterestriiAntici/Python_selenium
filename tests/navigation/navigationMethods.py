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
from tests.navigation import navigationRepository

from environment.parseJSON import readJSON

import time
import types


### 
class navigationMethods:
	
	def __init__(self, browser):
		self.browser = browser
		#if not (isinstance(browser, type(webdriver)) and browser is not None):
		#	raise Exception("The browser instance is not valid !!!")
		self.navigationRepository = navigationRepository.navigationRepository()
		self.timeToWait = readJSON().mediumTimeToWaitForElementsToAppear

	def goToAllThePages(self):
		def waitForNavigationMenuAndHeaderImage(wait):
			wait.until(EC.visibility_of_element_located((By.ID, 'navigationMenu')))
			wait.until(EC.visibility_of_element_located((By.ID, 'headerImage')))

		for idValue in (self.navigationRepository.listsButton["ID"], self.navigationRepository.modalsButton["ID"], self.navigationRepository.calculationsButton["ID"], self.navigationRepository.databasesDropdown["ID"], self.navigationRepository.contactButton["ID"], self.navigationRepository.mapsButton["ID"], self.navigationRepository.aboutButton["ID"], self.navigationRepository.homeButton["ID"]):
			buttonControls.clickOnElement(self.browser, idValue, By.ID)
			if idValue == "navigationMenuDatabasesDropdown":
				for idValueOther in (self.navigationRepository.commentsButton["ID"], self.navigationRepository.expensesButton["ID"], self.navigationRepository.employeesButton["ID"]):
					buttonControls.clickOnElement(self.browser, idValueOther, By.ID)
					waitForNavigationMenuAndHeaderImage(WebDriverWait(self.browser, self.timeToWait))
					buttonControls.clickOnElement(self.browser, idValue, By.ID)
			else:
				waitForNavigationMenuAndHeaderImage(WebDriverWait(self.browser, self.timeToWait))