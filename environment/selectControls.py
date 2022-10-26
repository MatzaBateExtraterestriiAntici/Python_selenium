from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from environment.parseJSON import readJSON

from environment.scrollControls import scrollControls
from environment.browser import UI
from environment.log import logger

class selectControls():

	timeToWait = readJSON().shortTimeToWaitForElementsToAppear

	def getTheSelectElement(driver, locatorValue, method):
		# Wait until the element is present
		WebDriverWait(driver, selectControls.timeToWait).until(EC.presence_of_element_located((method, locatorValue)))
		logger().addInfoToLog(("Wait until the element is present in the DOM. Element found, details: '{method}' using the value '{locatorValue}', time to wait '{timeToWait}'").format(method = str(method), locatorValue = str(locatorValue), timeToWait = str(selectControls.timeToWait)))
		# Create the element object
		element = driver.find_element(method, locatorValue)
		# Ensure that the element is scrolled in the middle of the screen
		scrollControls.scrollElementToMiddleOfTheScreen(driver, element)
		# Wait until the element is visible
		WebDriverWait(driver, selectControls.timeToWait).until(EC.visibility_of_element_located((method, locatorValue)))
		logger().addInfoToLog(("Wait until the element is visible on the screen. Element found, details: '{method}' using the value '{locatorValue}', time to wait '{timeToWait}'").format(method = str(method), locatorValue = str(locatorValue), timeToWait = str(selectControls.timeToWait)))
		# Create the select object
		select = Select(element)
		# Return the select object
		return select

	def returnACertainAttributeForTheSelectedValue(select, attributeValue):
		try:
			# Return the first selected option attribute
			valueText = select.first_selected_option.get_attribute(attributeValue) # all_selected_options
			logger().addInfoToLog(("The value selected is: '{valueText}'.").format(valueText = str(valueText)))
			return valueText
		except:
			# In case no option is selected, return the value 'None'
			return None 

	def performActionOnSelectObjectType(driver, locatorValue, method, optionValue = None, index = None):
		# Create the select object
		select = selectControls.getTheSelectElement(driver, locatorValue, method)
		if (optionValue != None):
			# Select a certain option using the visible text
			select.select_by_visible_text(optionValue)
			logger().addInfoToLog(("Select a certain option based on the visible text, option text to use: '{optionValue}'").format(optionValue = str(optionValue)))
		if (index != None):
			# Select a certain option using the index 
			select.select_by_index(index)
			logger().addInfoToLog(("Select a certain option based on the index value, index value to use: '{index}'").format(index = str(index)))
		# Return the first selected option 'text' attribute
		return selectControls.returnACertainAttributeForTheSelectedValue(select, "text")

	def validateTheSelectedValue(driver, optionValue, locatorValue, method = By.ID):
		try:
			# Create the select object
			select = selectControls.getTheSelectElement(driver, locatorValue, method)
			# Return the first selected option 'text' attribute
			actualValue = selectControls.returnACertainAttributeForTheSelectedValue(select, "text")
			# Validate that the proper option has been selected
			assert actualValue == optionValue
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
		except AssertionError:
			UI.closeTheBrowserInstance(driver)
			# In case the element does not have the expected value, raise an exception with the proper information.
			logger().addErrorToLog("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = optionValue))
			raise AssertionError("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = optionValue))
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")

	def selectOptionByValue(driver, optionValue, locatorValue, method = By.ID): # method = By.ID
		try:
			# Select the needed option using the 'Visible text'
			actualValue = selectControls.performActionOnSelectObjectType(driver, locatorValue, method, optionValue = optionValue)
			# Validate that the proper option has been selected
			assert actualValue == optionValue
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
		except AssertionError:
			UI.closeTheBrowserInstance(driver)
			# In case the element does not have the expected value, raise an exception with the proper information.
			logger().addErrorToLog("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = optionValue))
			raise AssertionError("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = optionValue))
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")

	def selectOptionByIndex(driver, index, optionValue, locatorValue, method = By.ID): # method = By.ID
		try:
			# Select the needed option using the 'Index'
			actualValue = selectControls.performActionOnSelectObjectType(driver, locatorValue, method, optionValue = None, index = index)
			# Validate that the proper option has been selected
			assert actualValue == optionValue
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
		except AssertionError:
			UI.closeTheBrowserInstance(driver)
			# In case the element does not have the expected value, raise an exception with the proper information.
			logger().addErrorToLog("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = optionValue))
			raise AssertionError("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = optionValue))
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")