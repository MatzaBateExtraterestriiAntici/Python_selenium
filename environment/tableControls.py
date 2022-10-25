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

import re

class tableControls():

	timeToWait = readJSON().mediumTimeToWaitForElementsToAppear

	def expectTableToExist(driver, locatorValue = "table", method = By.ID):
		try:
			# Wait until the element is present
			WebDriverWait(driver, tableControls.timeToWait).until(EC.presence_of_element_located((method, locatorValue)))
			# Find the element using the needed method and locator values
			element = driver.find_element(method, locatorValue)
			# Scroll the element in the middle of the screen
			scrollControls.scrollElementToMiddleOfTheScreen(driver, element)
			# Log action
			logger().addInfoToLog(("The table was found using the details: '{method}' using the value '{locatorValue}'").format(method = str(method), locatorValue = str(locatorValue)))
			# Return the element
			return element
		except TimeoutException:
			# In case the timeout occurs, raise an exception with the proper information.
			errorMessage = "TimeoutException - Sorry, could not find the table element '{value}' (ID) in the given time frame.".format(value = locatorValue)
			logger().addErrorToLog(errorMessage)
			UI.closeTheBrowserInstance(driver)
			raise TimeoutException(errorMessage)
		except NoSuchElementException:
			# In case the element is not found, raise an exception with the proper information.
			errorMessage = "NoSuchElementException - Sorry, could not find the table element '{value}' (ID) present in the DOM.".format(value = locatorValue)
			logger().addErrorToLog(errorMessage)
			UI.closeTheBrowserInstance(driver)
			raise NoSuchElementException(errorMessage)

	def expectTableHeaderHasCertainValues(driver, table, expectedColumnNames = ['ID','DateTimeStamp', 'ItemName', 'Amount', 'WhoMadeIt', 'WasItPlanned', 'Comment']):
		try:
			# Get all child elements of TH tag name (table header) 
			thsOfTable = table.find_elements(By.CSS_SELECTOR, "tbody tr th")
			# Iterate trough all expected column names and assert that the value of the table header column is the proper one
			for ecn in expectedColumnNames:
				assert ecn == thsOfTable[expectedColumnNames.index(ecn)].get_attribute("textContent")
			# Log action
			logger().addInfoToLog(("The table header has the proper values: {expectedColumnNames}").format(expectedColumnNames = str(expectedColumnNames)))
		except NoSuchElementException:
			# In case the element is not found, raise an exception with the proper information.
			errorMessage = "NoSuchElementException - Sorry, could not find the table header column '{value}' (ID) present in the DOM.".format(value = ecn)
			logger().addErrorToLog(errorMessage)
			UI.closeTheBrowserInstance(driver)
			raise NoSuchElementException(errorMessage)
		except AssertionError:
			# In case the element does not have the expected value, raise an exception with the proper information.
			logger().addErrorToLog("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = thsOfTable[expectedColumnNames.index(ecn)].get_attribute("textContent"), expectedValue = ecn))
			UI.closeTheBrowserInstance(driver)
			raise AssertionError("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = thsOfTable[expectedColumnNames.index(ecn)].get_attribute("textContent"), expectedValue = ecn))

	def expectTableHasARowWithSpecificValues(driver, table, expectedRowValues):
		try:
			# Variable used in case an entry is found
			foundEntryValues = 0
			verifiedRowValues = []
			# Get all child elements of TR tag name (table rows)
			trsOfTable = table.find_elements(By.CSS_SELECTOR, "tbody tr")
			# Remove the table header row
			trsOfTable.pop(0)
			# Iterate trough all rows and find each cell of that certain row
			for tr in trsOfTable:
				# Get all child elements of TD tag name (cells of a certain row)
				tdsOfRow = tr.find_elements(By.CSS_SELECTOR, "td")
				# Iterate trough all cells and break the execution if the certain value is found
				for td in tdsOfRow:
					foundValue = td.get_attribute("textContent")
					if (expectedRowValues[tdsOfRow.index(td)] != None):
						if (tdsOfRow.index(td) != 5):
							valueToVerify = expectedRowValues[tdsOfRow.index(td)]  
						else:
							if (expectedRowValues[tdsOfRow.index(td)] == True):
								valueToVerify = "Yes"
							else:
								valueToVerify = "No"
						if (tdsOfRow.index(td) == 1):
							print("aici")
							assert re.match(valueToVerify, foundValue)
							print("am trecut de assert")
							if (re.match(valueToVerify, foundValue) is not None):
								foundEntryValues += 1
								logger().addInfoToLog(("Fouund the value to be equal: {value}").format(value = str(foundValue)))
						else:
							if (str(foundValue) == str(valueToVerify)):
								#assert str(td.get_attribute("textContent")) == str(expectedRowValues[tdsOfRow.index(td)])
								foundEntryValues += 1
								logger().addInfoToLog(("Fouund the value to be equal: {value}").format(value = str(foundValue)))
					verifiedRowValues.append(str(foundValue))
				logger().addInfoToLog(("Verified the row: {verifiedRowValues}").format(verifiedRowValues = str(verifiedRowValues)))	
				if (foundEntryValues == sum(x is not None for x in expectedRowValues)):
					break
				verifiedRowValues = []
				foundEntryValues = 0
			# In case not all entries expected on the same row were properly found, go to the next page
			# Log action
			logger().addInfoToLog(("foundEntryValues is : {foundEntryValues}").format(foundEntryValues = str(foundEntryValues)))
			logger().addInfoToLog(("expected foundEntryValues is : {foundEntryValues}").format(foundEntryValues = str(sum(x is not None for x in expectedRowValues))))
			if (foundEntryValues != sum(x is not None for x in expectedRowValues)):
				# Go to the second page
				foundEntryValues += 1
			# Log action
			logger().addInfoToLog(("A table row was found with the proper values: {expectedRowValues}").format(expectedRowValues = str(expectedRowValues)))
		except NoSuchElementException:
			# In case the element is not found, raise an exception with the proper information.
			errorMessage = "NoSuchElementException - Sorry, could not find the table header column '{value}' (ID) present in the DOM.".format(value = ecn)
			logger().addErrorToLog(errorMessage)
			UI.closeTheBrowserInstance(driver)
			raise NoSuchElementException(errorMessage)
		except AssertionError:
			# In case the element does not have the expected value, raise an exception with the proper information.
			logger().addErrorToLog("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = td.get_attribute("textContent"), expectedValue = expectedRowValues[tdsOfRow.index(td)]))
			UI.closeTheBrowserInstance(driver)
			raise AssertionError("AssertionError - Sorry, the element had the value '{actualValue}' while we were expecting it to have the value '{expectedValue}'.".format(actualValue = td.get_attribute("textContent"), expectedValue = expectedRowValues[tdsOfRow.index(td)]))
