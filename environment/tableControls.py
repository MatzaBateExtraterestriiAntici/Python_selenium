from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from environment.customAssertions import customAssertions
from environment.generalControls import buttonControls

from tests.expensesPage import expensesRepository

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

	def clickOnACertainTableNavigationPage(driver, page):
		cssOfPage = (expensesRepository.expensesRepository().tableNavigation["CSS"] + " a:nth-child({page})").format(page = str(page))
		logger().addInfoToLog(("Switch to the table page number: {page}").format(page = str(page)))	
		customAssertions.verifyElementExistsAndIsVisible(driver, cssOfPage, By.CSS_SELECTOR)
		buttonControls.clickOnElement(driver, cssOfPage, By.CSS_SELECTOR)

	def expectTableHasARowWithSpecificValues(driver, table, expectedRowValues):
		try:
			# Variable used in case an entry is found
			currentPage = 1
			rowsVerified = 0
			foundEntryValues = 0
			verifiedRowValues = []
			tableControls.clickOnACertainTableNavigationPage(driver, currentPage)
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
					# Get the 'textContent' value of the cell
					foundValue = td.get_attribute("textContent")
					# In case the expected row value is 'None' then this column can be skipped and the code below not executed
					if (expectedRowValues[tdsOfRow.index(td)] != None):
						# In case the cell is the 'boolean' one, transform the values from True/False to Yes/No
						if (tdsOfRow.index(td) != 5):
							# Assign the normal value that is expected if the column is not the 'boolean' one
							valueToVerify = expectedRowValues[tdsOfRow.index(td)]  
						else:
							# If the column is the 'boolean' one, transform the value properly
							if (expectedRowValues[tdsOfRow.index(td)] == True):
								# True = Yes
								valueToVerify = "Yes"
							else:
								# False = No
								valueToVerify = "No"
						# In case the cell is the 'dateTimeStamp' one, then allow for a regex match not only a strict equality
						if (tdsOfRow.index(td) == 1):
							assert re.match(valueToVerify, foundValue)
							# In case the match is positive, does not return the value None
							if (re.match(valueToVerify, foundValue) is not None):
								# Itterate the foundEntryValues variable with one
								foundEntryValues += 1
								# Log the action
								logger().addInfoToLog(("Found the value to be equal: {value}").format(value = str(foundValue)))
						# In case the cell is not the 'dateTimeStamp' one
						else:
							# In case that the values are equal
							if (str(foundValue) == str(valueToVerify)):
								# Itterate the foundEntryValues variable with one
								foundEntryValues += 1
								# Log the action
								logger().addInfoToLog(("Found the value to be equal: {value}").format(value = str(foundValue)))
					# Append the current cell's found value to the list verifiedRowValues (used to log the full row values)
					verifiedRowValues.append(str(foundValue))
				# Log all the values of the row that was verified
				logger().addInfoToLog(("Verified the row: {verifiedRowValues}").format(verifiedRowValues = str(verifiedRowValues)))	
				logger().addInfoToLog(("For this row the 'foundEntryValues' is : '{foundEntryValues}' while the expected 'foundEntryValues' should be : '{expectedFoundEntryValues}'").format(foundEntryValues = str(foundEntryValues), expectedFoundEntryValues = str(sum(x is not None for x in expectedRowValues))))
				# In case all expected entries are found, break the execution of the rest of the rows
				if (foundEntryValues == sum(x is not None for x in expectedRowValues)):
					break
				# In case all the expected entries are not found, the execution continues with the next row, so the row variables must be emptied
				verifiedRowValues = []
				foundEntryValues = 0
				rowsVerified += 1
				# In case not all entries expected on the same row were properly found, go to the next page
				if (rowsVerified == 10):
					# Go to the next page
					currentPage += 1
					tableControls.clickOnACertainTableNavigationPage(driver, currentPage)
					### TO ADD CODE ####
					### TO ADD CODE ####
					rowsVerified = 0
			# Log the action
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
