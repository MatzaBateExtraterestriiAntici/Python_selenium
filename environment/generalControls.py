from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from environment.scrollControls import scrollControls
from environment.browser import UI

from environment.parseJSON import readJSON
from environment.log import logger

class buttonControls():

	timeToWait = readJSON().shortTimeToWaitForElementsToAppear

	def clickOnElement(driver, locatorValue, method = By.ID):
		try:
			# Wait until the element is present
			WebDriverWait(driver, buttonControls.timeToWait).until(EC.presence_of_element_located((method, locatorValue)))
			# Find the element using the needed method and locator values
			element = driver.find_element(method, locatorValue)
			# Scroll the element in the middle of the screen
			scrollControls.scrollElementToMiddleOfTheScreen(driver, element)
			# Click on the element
			element.click()
			logger().addInfoToLog(("Click on the button, element found using the details: '{method}' using the value '{locatorValue}'").format(method = str(method), locatorValue = str(locatorValue)))
		except TimeoutException:
			UI.closeTheBrowserInstance(driver)
			# In case the timeout occurs, raise an exception with the proper information.
			logger().addErrorToLog("TimeoutException - Sorry, could not find the element '{value}' (ID) in the given time frame.".format(value = locatorValue))
			raise TimeoutException("TimeoutException - Sorry, could not find the element '{value}' (ID) in the given time frame.".format(value = locatorValue))
		except NoSuchElementException:
			UI.closeTheBrowserInstance(driver)
			# In case the element is not found, raise an exception with the proper information.
			logger().addErrorToLog("NoSuchElementException - Sorry, could not find the element '{value}' (ID) present in the DOM.".format(value = locatorValue))
			raise NoSuchElementException("NoSuchElementException - Sorry, could not find the element '{value}' (ID) present in the DOM.".format(value = locatorValue))