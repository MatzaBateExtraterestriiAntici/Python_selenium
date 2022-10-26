from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.alert import Alert
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException

from environment.browser import UI
from environment.parseJSON import readJSON
from environment.scrollControls import scrollControls
from environment.log import logger

import re

class customAssertions():

	shortTimeToWait = readJSON().shortTimeToWaitForElementsToAppear

	def waitUntilTheElementIsPresentAndVisible(driver, locatorValue, method, returnContent, whatAttributeToReturn = None):
		# Wait until the element is present
		WebDriverWait(driver, customAssertions.shortTimeToWait).until(EC.presence_of_element_located((method, locatorValue)))
		logger().addInfoToLog(("Wait until the element is present in the DOM. Element found, details: '{method}' using the value '{locatorValue}', time to wait '{shortTimeToWait}'").format(method = str(method), locatorValue = str(locatorValue), shortTimeToWait = str(customAssertions.shortTimeToWait)))
		# Wait until the element is visible
		WebDriverWait(driver, customAssertions.shortTimeToWait).until(EC.visibility_of_element_located((method, locatorValue)))
		logger().addInfoToLog(("Wait until the element is visible on the screen. Element found, details: '{method}' using the value '{locatorValue}', time to wait '{shortTimeToWait}'").format(method = str(method), locatorValue = str(locatorValue), shortTimeToWait = str(customAssertions.shortTimeToWait)))
		# Get the WebDriver element
		element = driver.find_element(method, locatorValue)
		# Scroll the element in the middle of the screen
		scrollControls.scrollElementToMiddleOfTheScreen(driver, element)
		# Only perform this step if the returnContent bool is True
		if (returnContent == True):
			# Get the specified attribute value of the elememnt
			foundValue = element.get_attribute(whatAttributeToReturn)
			logger().addInfoToLog(("Return a certain attribute value. Details: '{method}' using the value '{locatorValue}', attribute value to be returned '{whatAttributeToReturn}'").format(method = str(method), locatorValue = str(locatorValue), whatAttributeToReturn = str(whatAttributeToReturn)))
			logger().addInfoToLog(("The found value is: '{value}'.").format(value = str(foundValue)))
			# Return the specified attribute value of the elememnt
			return foundValue

	def waitUntilTheElementIsPresentButAssureItIsNotVisible(driver, locatorValue, method):
		# Wait until the element is present
		WebDriverWait(driver, customAssertions.shortTimeToWait).until(EC.presence_of_element_located((method, locatorValue)))
		logger().addInfoToLog(("Wait until the element is present in the DOM. Element found, details: '{method}' using the value '{locatorValue}', time to wait '{shortTimeToWait}'").format(method = str(method), locatorValue = str(locatorValue), shortTimeToWait = str(customAssertions.shortTimeToWait)))
		# Wait to ensure that the element does not become visible
		WebDriverWait(driver, customAssertions.shortTimeToWait).until_not(EC.visibility_of_element_located((method, locatorValue)))
		logger().addInfoToLog(("Ensure that the element is NOT visible on the screen. Element is not visible, details: '{method}' using the value '{locatorValue}', time to wait '{shortTimeToWait}'").format(method = str(method), locatorValue = str(locatorValue), shortTimeToWait = str(customAssertions.shortTimeToWait)))

	def verifyTextValueIsExactly(driver, expectedValue, locatorValue, method = By.ID):
		try:
			actualValue = customAssertions.waitUntilTheElementIsPresentAndVisible(driver, locatorValue, method, True, "text")
			assert str(actualValue).strip() == str(expectedValue).strip()
			logger().addInfoToLog(("Assert that the found text value is exactly the same with the expected one. Expected: '{expectedValue}', actual value: '{actualValue}'").format(expectedValue = str(expectedValue), actualValue = str(actualValue)))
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
			logger().addErrorToLog("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = expectedValue))
			raise AssertionError("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = expectedValue))
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")

	def verifyTextValueIsSimilar(driver, expectedValue, locatorValue, method = By.ID):
		try:
			actualValue = customAssertions.waitUntilTheElementIsPresentAndVisible(driver, locatorValue, method, True, "text")
			assert re.match(expectedValue, actualValue)
			logger().addInfoToLog(("Assert that the found text value is similar to the expected one. Expected: '{expectedValue}', actual value: '{actualValue}'").format(expectedValue = str(expectedValue), actualValue = str(actualValue)))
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
			logger().addErrorToLog("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = expectedValue))
			raise AssertionError("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = expectedValue))
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")
	
	def verifyTextContentIsExactly(driver, expectedValue, locatorValue, method = By.ID):
		try:
			actualValue = customAssertions.waitUntilTheElementIsPresentAndVisible(driver, locatorValue, method, True, "textContent")
			assert actualValue == expectedValue
			logger().addInfoToLog(("Assert that the found text content value is exactly the same with the expected one. Expected: '{expectedValue}', actual value: '{actualValue}'").format(expectedValue = str(expectedValue), actualValue = str(actualValue)))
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
			logger().addErrorToLog("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = expectedValue))
			raise AssertionError("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = expectedValue))
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")

	def verifyInputValueIsExactly(driver, expectedValue, locatorValue, method = By.ID):
		try:
			actualValue = customAssertions.waitUntilTheElementIsPresentAndVisible(driver, locatorValue, method, True, "value")
			assert actualValue == expectedValue
			logger().addInfoToLog(("Assert that the found input value is exactly the same with the expected one. Expected: '{expectedValue}', actual value: '{actualValue}'").format(expectedValue = str(expectedValue), actualValue = str(actualValue)))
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
			logger().addErrorToLog("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = expectedValue))
			raise AssertionError("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = actualValue, expectedValue = expectedValue))
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")

	def verifyElementExistsAndIsVisible(driver, locatorValue, method = By.ID):
		try:
			customAssertions.waitUntilTheElementIsPresentAndVisible(driver, locatorValue, method, False)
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
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")

	def verifyElementExistsAndButIsNotVisible(driver, locatorValue, method = By.ID):
		try:
			customAssertions.waitUntilTheElementIsPresentButAssureItIsNotVisible(driver, locatorValue, method)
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
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")

	def verifyElementDoesNotExist(driver, locatorValue, method = By.ID):
		try:
			WebDriverWait(driver, customAssertions.shortTimeToWait).until_not(EC.presence_of_element_located((method, locatorValue)))
			logger().addInfoToLog(("Wait until the element does NOT exist in the DOM. Element not present anymore, details: '{method}' using the value '{locatorValue}', time to wait '{shortTimeToWait}'").format(method = str(method), locatorValue = str(locatorValue), shortTimeToWait = str(customAssertions.shortTimeToWait)))
		except TimeoutException:
			UI.closeTheBrowserInstance(driver)
			# In case the timeout occurs, raise an exception with the proper information.
			logger().addErrorToLog("TimeoutException - Sorry, the element '{value}' (ID) has still been present during the given time frame.".format(value = locatorValue))
			raise TimeoutException("TimeoutException - Sorry, the element '{value}' (ID) has still been present during the given time frame.".format(value = locatorValue))
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")

	def waitForAnAlertDialogueToBeDisplayed(driver, expectedValue):
		try:
			alert = WebDriverWait(driver, readJSON().mediumshortTimeToWaitForElementsToAppear).until(EC.alert_is_present())
			logger().addInfoToLog(("Wait until an alert is displayed. Alert present, details: '{text}'").format(text = str(alert.text)))
			actualValue = alert.text
			assert actualValue == expectedValue
			return alert
		except TimeoutException:
			UI.closeTheBrowserInstance(driver)
			# In case the timeout occurs, raise an exception with the proper information.
			logger().addErrorToLog("TimeoutException - Sorry, the alert has not been displayed during the given time frame.")
			raise TimeoutException("TimeoutException - Sorry, the alert has not been displayed during the given time frame.")
		except:
			UI.closeTheBrowserInstance(driver)
			# Otherwise add a generic message and hope for the best.
			logger().addErrorToLog("Sorry, there was a catastrophic failure with your test !")
			raise Exception("Sorry, there was a catastrophic failure with your test !")
