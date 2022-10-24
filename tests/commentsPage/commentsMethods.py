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
from tests.commentsPage import commentsRepository

from datetime import datetime

import time
import types


### 
class commentsMethods:

	def __init__(self, browser):
		self.browser = browser
		#if not (isinstance(browser, type(webdriver)) and browser is not None):
		#	raise Exception("The browser instance is not valid !!!")
		self.commentsRepository = commentsRepository.commentsRepository()
		self.navigationRepository = navigationRepository.navigationRepository()

	def goToTheCommentsPage(self):
		# Click the 'Databases' button to open the dropdown navigation for the extra buttons
		buttonControls.clickOnElement(self.browser, self.navigationRepository.databasesDropdown["ID"], By.ID)
		# Click the 'Comments' button
		buttonControls.clickOnElement(self.browser, self.navigationRepository.commentsButton["ID"], By.ID) # to move to the navigations areas

	def addANewCommentEntry(self, name, comment):
		# Add a value in the 'Name' input box
		inputControls.addValueToInput(self.browser, name, self.commentsRepository.addNewCommentNameInput["ID"])
		# Add a value in the 'Comment' text field
		inputControls.addValueToInput(self.browser, comment, self.commentsRepository.addNewCommentCommentInput["ID"])
		# Click on the 'Add new comment' button
		buttonControls.clickOnElement(self.browser, self.commentsRepository.addNewCommentButton["CSS"], By.CSS_SELECTOR)

	def addSeveralNewEntries(self):
		i = 1 # Create the iterator and set the value to 1
		commentsDictionary = {} # Create the dictionary object
		while i < 6:
			# Create the dateString object with the proper format needed
			dateString = datetime.now().strftime("%B %d, %Y %H:%M:%S.%f")[:-3]
			time.sleep(0.1)
			# Add a new entry in the dictionary
			commentsDictionary["Bubu " + str(i)] = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.\nComment added at " + dateString
			# Itterator
			i += 1
		for index, (key, value) in enumerate(commentsDictionary.items()):
			# Add a new comment entry using the needed values
			self.addANewCommentEntry(key, value)
		# Click on the 'Table refresh' button
		buttonControls.clickOnElement(self.browser, self.commentsRepository.tableRefreshButton["ID"], By.ID)

	def deleteACertainEntry(self, id):
		# Add the value of the 'ID' for the entry to be deleted
		inputControls.addValueToInput(self.browser, id, self.commentsRepository.deleteCertainEntryInput["ID"])
		# Click on the 'Delete certain entry' button
		buttonControls.clickOnElement(self.browser, self.commentsRepository.deleteCertainEntryButton["ID"], By.ID)

	def deleteSeveralEntries(self, fromValue, toValue):
		# Repete the action for the range (toValue is not inclussive)
		for i in range(fromValue, toValue):
			# Perform the action of deleting a certain entry by it's 'ID'
			self.deleteACertainEntry(i)

	def deleteAllEntries(self, acceptBool):
		# Click on the 'Delete entire table' button
		buttonControls.clickOnElement(self.browser, self.commentsRepository.deleteEntireTableButton["ID"], By.ID)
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
			customAssertions.verifyElementDoesNotExist(self.browser, self.commentsRepository.tableNavigation["CSS"] + " a:first-child", By.CSS_SELECTOR)
		else:
			# Dismiss the alert
			alert.dismiss()
			# Refresh the browser to ensure that the grid is updated properly
			self.browser.refresh()
			# Ensure that the navigation pages elements are still visible (because the table was not deleted)
			customAssertions.verifyElementExistsAndIsVisible(self.browser, self.commentsRepository.tableNavigation["CSS"] + " a:first-child", By.CSS_SELECTOR)
		