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
from environment.tableControls import tableControls
from tests.navigation import navigationRepository
from tests.expensesPage import expensesRepository

from datetime import datetime
from enum import Enum

import time
import types
import random


### 
class expensesMethods:

	def __init__(self, browser):
		self.browser = browser
		#if not (isinstance(browser, type(webdriver)) and browser is not None):
		#	raise Exception("The browser instance is not valid !!!")
		self.expensesRepository = expensesRepository.expensesRepository()
		self.navigationRepository = navigationRepository.navigationRepository()

	def goToTheExpensesPage(self):
		# Click the 'Databases' button to open the dropdown navigation for the extra buttons
		buttonControls.clickOnElement(self.browser, self.navigationRepository.databasesDropdown["ID"], By.ID)
		# Click the 'Expenses' button
		buttonControls.clickOnElement(self.browser, self.navigationRepository.expensesButton["ID"], By.ID) # to move to the navigations areas

	def addANewExpenseEntry(self, name, cost, whoMadeIt, wasItPlanned, comment):
		# Add a value in the 'Name' input box
		inputControls.addValueToInput(self.browser, name, self.expensesRepository.addNewExpenseNameInput["ID"])
		# Add a value in the 'Cost' input box
		inputControls.addValueToInput(self.browser, cost, self.expensesRepository.addNewExpenseCostInput["ID"])
		# Add a value in the 'Who made the purchase?' input box
		inputControls.addValueToInput(self.browser, whoMadeIt, self.expensesRepository.addNewExpenseWhoInput["ID"])
		if (wasItPlanned == True):
			# Place a tick in the 'Was it planned?' checkbox
			buttonControls.clickOnElement(self.browser, self.expensesRepository.addNewExpensePlannedCheckbox["ID"])
		# Add a value in the 'Comment' text field
		inputControls.addValueToInput(self.browser, comment, self.expensesRepository.addNewExpenseCommentTextarea["ID"])
		# Click on the 'Add entry' button
		buttonControls.clickOnElement(self.browser, self.expensesRepository.addNewExpenseAddEntryButton["ID"])
		# Click on the 'Table refresh' button
		buttonControls.clickOnElement(self.browser, self.expensesRepository.tableRefreshButton["CSS"], By.CSS_SELECTOR)

	def addSeveralNewExpenseEntries(self, howManyToAdd):
		i = 1 # Create the iterator and set the value to 1
		expenseCommentList = [] # Create the list object
		listOfFood = ["Supă de găluște din griș", "Supă de pui", "Supă de roșii cu crutoane", "Ciorbă de burtă", "Ciorba de perișoare", "Ciorbă de pește", "Ciorbă de lobodă", "Ciorbă de fasole cu afumătură", "Ciorbă de cartofi", "Borș de găină moldovenesc", "Salată de varză", "Salată de roșii", "Salată de sfeclă cu hrean", "Salată de castraveți", "Salată orientală", "Snitzel de porc", "Friptură de pui", "Aripioare de pui", "Cartofi prajiți", "Pui cu avocado", "Paste Milanese", "Pizza Peperonni", "Pizza Hawaii", "Pizza Quatro Stagioni", "Lülə kabab", "Șaorma", "Pui tikka masala", "Babic", "Caltabos", "Cârnați de Pleșcoi", "Fasole bătută", "Sarmale în foi de varză", "Sarmale în foi de viță", "Jumări", "Salată de boeuf", "Ardei umpluți", "Ciulama", "Chiftele de pește", "Colțunași", "Frigărui", "Momițe", "Musaca", "Ostropel", "Papricaș", "Tocăniță de berbecuț", "Varză à la Cluj", "Mititei", "Papanași", "Plăcintă dobrogeană", "Plăcintă cu mere", "Pască", "Mucenici muntenești", "Gogoși", "Cremșnit", "Cozonac", "Amandină", "Savarină", "Vargabeleș"] 
		while i <= howManyToAdd:
			# Create the dateString object with the proper format needed
			dateString = datetime.now().strftime("%B %d, %Y %H:%M:%S.%f")[:-3]
			time.sleep(0.1)
			# Add a new entry in the dictionary
			expenseCommentList.append((random.choice(listOfFood), i**2, "Bubu Automation " + str(i), random.choice([True, False]), "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.\nComment added at " + dateString))
			# Itterator
			i += 1
		for tup in expenseCommentList:
			# Add a new comment entry using the needed values
			self.addANewExpenseEntry(tup[0], tup[1], tup[2], tup[3], tup[4])
		# Click on the 'Table refresh' button
		buttonControls.clickOnElement(self.browser, self.expensesRepository.tableRefreshButton["ID"], By.ID)

	def verifyTheTotalAmountSpent(self, totalAmount):
		# Ensure that the navigation pages elements are still visible (because the table was not deleted)
		customAssertions.verifyElementExistsAndIsVisible(self.browser, self.expensesRepository.inputTotalValueSpent["ID"])
		# Validate that the subtitle of the page has the expected value
		customAssertions.verifyInputValueIsExactly(self.browser, totalAmount, self.expensesRepository.inputTotalValueSpent["ID"])

	def deleteACertainExpenseEntry(self, id):
		# Add the value of the 'ID' for the entry to be deleted
		inputControls.addValueToInput(self.browser, id, self.expensesRepository.deleteCertainEntryInput["ID"])
		# Click on the 'Delete certain entry' button
		buttonControls.clickOnElement(self.browser, self.expensesRepository.deleteCertainEntryButton["ID"], By.ID)

	def deleteSeveralExpenseEntries(self, fromValue, toValue):
		# Repete the action for the range (toValue is not inclussive)
		for i in range(fromValue, toValue):
			# Perform the action of deleting a certain entry by it's 'ID'
			self.deleteACertainExpenseEntry(i)

	def deleteAllExpenseEntries(self, acceptBool):
		# Click on the 'Delete entire table' button
		buttonControls.clickOnElement(self.browser, self.expensesRepository.deleteEntireTableButton["ID"], By.ID)
		# Sleep step - only used for debugging purposes
		time.sleep(0.5)
		# Wait for the alert to be displayed and assign it to a variable
		alert = customAssertions.waitForAnAlertDialogueToBeDisplayed(self.browser, "Are you sure you want to delete the entire DB content ? (this action cannot be undone...)")
		# In case the acceptBoolean value is TRUE, perform the following actions
		if (acceptBool == True):
			# Accept the alert
			alert.accept()
			# Refresh the browser to ensure that the grid is updated properly
			self.browser.refresh()
			# Ensure that the navigation pages elements are not visible (because the table does not have any pages)
			customAssertions.verifyElementDoesNotExist(self.browser, self.expensesRepository.tableNavigation["CSS"] + " a:first-child", By.CSS_SELECTOR)
		else:
			# Dismiss the alert
			alert.dismiss()
			# Refresh the browser to ensure that the grid is updated properly
			self.browser.refresh()
			# Ensure that the navigation pages elements are still visible (because the table was not deleted)
			customAssertions.verifyElementExistsAndIsVisible(self.browser, self.expensesRepository.tableNavigation["CSS"] + " a:first-child", By.CSS_SELECTOR)

	def updateAnExpenseEntry(self, id, name, cost, whoMadeIt, wasItPlanned, comment):
		# Ensure that the navigation pages elements are visible (at least one page available, at least one entry available)
		customAssertions.verifyElementExistsAndIsVisible(self.browser, self.expensesRepository.tableNavigation["CSS"] + " a:first-child", By.CSS_SELECTOR)
		# Add a value in the 'Update - ID' input box
		inputControls.addValueToInput(self.browser, id, self.expensesRepository.updateCertainEntryIdInput["ID"])
		# Add a value in the 'Update - Name' input box
		inputControls.addValueToInput(self.browser, name, self.expensesRepository.updateCertainEntryNameInput["ID"])
		# Add a value in the 'Update - Cost' input box
		inputControls.addValueToInput(self.browser, cost, self.expensesRepository.updateCertainEntryAmountInput["ID"])
		# Add a value in the 'Update - Who made the purchase?' input box
		inputControls.addValueToInput(self.browser, whoMadeIt, self.expensesRepository.updateCertainEntryWhoInput["ID"])
		if (wasItPlanned == True):
			# Place a tick in the 'Update - Was it planned?' checkbox
			buttonControls.clickOnElement(self.browser, self.expensesRepository.updateCertainEntryPlannedCheckbox["ID"])
		# Add a value in the 'Update - Comment' text field
		inputControls.addValueToInput(self.browser, comment, self.expensesRepository.updateCertainEntryCommentTextarea["ID"])
		# Click on the 'Update entry' button
		buttonControls.clickOnElement(self.browser, self.expensesRepository.updateCertainEntryUpdateEntryButton["ID"])
		# Click on the 'Table refresh' button
		buttonControls.clickOnElement(self.browser, self.expensesRepository.tableRefreshButton["CSS"], By.CSS_SELECTOR)

	def verifyTableEntry(self, id, dateTime, name, cost, whoMadeIt, wasItPlanned, comment):
		# Ensure that the navigation pages elements are visible (at least one page available, at least one entry available)
		table = tableControls.expectTableToExist(self.browser, self.expensesRepository.table["ID"], By.ID)
		# Ensure that the navigation pages elements are visible (at least one page available, at least one entry available)
		customAssertions.verifyElementExistsAndIsVisible(self.browser, self.expensesRepository.tableNavigation["CSS"] + " a:first-child", By.CSS_SELECTOR)
		tableControls.expectTableHeaderHasCertainValues(self.browser, table)
		expectedRowValues = [id, dateTime, name, cost, whoMadeIt, wasItPlanned, comment]
		tableControls.expectTableHasARowWithSpecificValues(self.browser, table, expectedRowValues)