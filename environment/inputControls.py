from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException

from environment.scrollControls import scrollControls
from environment.browser import UI
from environment.log import logger

class inputControls():

	def addValueToInput(driver, valueToAdd, locatorValue, method = By.ID):
		try:
			# Find the element using the needed method and locator values
			element = driver.find_element(method, locatorValue)
			# Scroll the element in the middle of the screen
			scrollControls.scrollElementToMiddleOfTheScreen(driver, element)
			# Click on the element
			element.click()
			# Send the needed value to the element
			element.send_keys(valueToAdd)
			# Get the value of the element
			actualValue = driver.find_element(method, locatorValue).get_attribute("value")
			# Assert that the expected value is equal to the actual value (to be sure there is no difference in data types, cast both to string values)
			assert str(actualValue) == str(valueToAdd)
			logger().addInfoToLog(("Add a specific value to an input. Details: '{method}' using the value '{locatorValue}', text value to add '{valueToAdd}'").format(method = str(method), locatorValue = str(locatorValue), valueToAdd = str(valueToAdd)))
			logger().addInfoToLog(("The value added is: '{actualValue}'.").format(actualValue = str(actualValue)))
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
			logger().addErrorToLog("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = valueToAdd))
			raise AssertionError("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = valueToAdd))
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")