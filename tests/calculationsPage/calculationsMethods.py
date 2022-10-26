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
from tests.calculationsPage import calculationsRepository

import time
import types


### 
class calculationsMethods:

	def __init__(self, browser):
		self.browser = browser
		self.calculationsRepository = calculationsRepository.calculationsRepository()
		self.navigationRepository = navigationRepository.navigationRepository()
		self.elementInputsToVerifyById = [
				self.calculationsRepository.celsiusInput["ID"],
				self.calculationsRepository.farenheitInput["ID"],
				self.calculationsRepository.kilogramsToPoundsInput["ID"],
				self.calculationsRepository.kilogramsToStonesInput["ID"],
				self.calculationsRepository.litresToGallonsInput["ID"],
				self.calculationsRepository.litresToPintsInput["ID"],
				self.calculationsRepository.metersToFeetInput["ID"],
				self.calculationsRepository.metersToInchesInput["ID"],
				self.calculationsRepository.listOfCitiesSelect["ID"],
				self.calculationsRepository.clearAllOnThePageButton["ID"]
			]
		self.elementButtonsToVerifyByCSS = [
				self.calculationsRepository.convertToFarenheitButton["CSS"],
				self.calculationsRepository.convertToCelsiusButton["CSS"],
				self.calculationsRepository.convertToPoundsButton["CSS"],
				self.calculationsRepository.convertToStonesButton["CSS"],
				self.calculationsRepository.convertToGallonsButton["CSS"],
				self.calculationsRepository.convertToPintsButton["CSS"],
				self.calculationsRepository.convertToFeetButton["CSS"],
				self.calculationsRepository.convertToInchesButton["CSS"]
			]
		self.elementResultsToVerifyById = [
				self.calculationsRepository.celsiusResult["ID"],
				self.calculationsRepository.farenheitResult["ID"],
				self.calculationsRepository.kilogramsToPoundsResult["ID"],
				self.calculationsRepository.kilogramsToStonesResult["ID"],
				self.calculationsRepository.litresToGallonsResult["ID"],
				self.calculationsRepository.litresToPintsResult["ID"],
				self.calculationsRepository.metersToFeetResult["ID"],
				self.calculationsRepository.metersToInchesResult["ID"],
				self.calculationsRepository.listOfCitiesSelect["ID"],
				self.calculationsRepository.clearAllOnThePageButton["ID"]
			]

	def goToTheCalculationsPage(self):
		# 
		buttonControls.clickOnElement(self.browser, self.navigationRepository.calculationsButton["ID"], By.ID) # to move to the navigations areas

	def verifyTheContentOfThePage(self):
		# List of elements to verify css value
		elementsCSS = [ "h2", "p:nth-child(2)", "img", "p:nth-child(4)", "ol"]
		for css in elementsCSS:
			# Verify that the subtitle of the page exists and is visible
			customAssertions.verifyElementExistsAndIsVisible(self.browser, ".theOneWithSpacingAbove " + css, By.CSS_SELECTOR)
		# Validate that the subtitle of the page has the expected value
		customAssertions.verifyTextContentIsExactly(self.browser, "Calculations", ".theOneWithSpacingAbove h2", By.CSS_SELECTOR)

		for ele in self.elementInputsToVerifyById:
			# Verify that the element exists and is visible
			customAssertions.verifyElementExistsAndIsVisible(self.browser, ele, By.ID)

		for ele in self.elementButtonsToVerifyByCSS:
			# Verify that the element exists and is visible
			customAssertions.verifyElementExistsAndIsVisible(self.browser, ele, By.CSS_SELECTOR)

	def testTheConversionsInputBoxes(self):
		# Create local lists of elements
		elementInputsForConversion = list(self.elementInputsToVerifyById)
		elementResultsForConversion = list(self.elementResultsToVerifyById)

		# Create the list of expected values for each type of available conversion
		valuesToAddVerify = [
			("123", "253.4"),
			("123", "50.55555555555556"),
			("123", "271.21500000000003"),
			("123", "19.37007874015748"),
			("123", "32.49669749009247"),
			("123", "259.899"),
			("123", "403.56300000000005"),
			("123", "4842.509999999999")
		]

		# Remove the last two elements
		elementInputsForConversion.pop(-1)
		elementInputsForConversion.pop(-1)
		elementResultsForConversion.pop(-1)
		elementResultsForConversion.pop(-1)

		# For each elementInput in the list of inputs perform the conversion actions and validate the result value
		for eleInput in elementInputsForConversion:
			inputControls.addValueToInput(self.browser, valuesToAddVerify[elementInputsForConversion.index(eleInput)][0], eleInput)
			buttonControls.clickOnElement(self.browser, self.elementButtonsToVerifyByCSS[elementInputsForConversion.index(eleInput)], By.CSS_SELECTOR)
			customAssertions.verifyTextContentIsExactly(self.browser, valuesToAddVerify[elementInputsForConversion.index(eleInput)][1], elementResultsForConversion[elementInputsForConversion.index(eleInput)])

		# Create the list of expected values for degree conversions	
		valuesToAddVerify = [
			("37", "98.6"),
			("38", "100.4"),
			("39", "102.2"),
			("40", "104"),
			("41", "105.8")
			]

		# For each element degree conversion result perform the conversion actions and validate the result value
		for valueTup in valuesToAddVerify:
			inputControls.addValueToInput(self.browser, valueTup[0], self.calculationsRepository.celsiusInput["CSS"], By.CSS_SELECTOR)
			buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToFarenheitButton["CSS"], By.CSS_SELECTOR)
			customAssertions.verifyTextContentIsExactly(self.browser, valueTup[1], self.calculationsRepository.celsiusResult["CSS"], By.CSS_SELECTOR)

	def testTheClearAllFieldsButton(self):
		# Click on the 'Clear all inputs' button
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.clearAllOnThePageButton["ID"])
		
		# Create local lists of elements
		elementInputsForConversion = list(self.elementInputsToVerifyById)
		elementResultsForConversion = list(self.elementResultsToVerifyById)

		# Remove the last two elements
		elementInputsForConversion.pop(-1)
		elementInputsForConversion.pop(-1)
		elementResultsForConversion.pop(-1)
		elementResultsForConversion.pop(-1)
		
		# For each elementInput in the list of inputs verify that the input is empty
		for eleInput in elementInputsForConversion:
			customAssertions.verifyTextValueIsExactly(self.browser, None, eleInput, By.ID)
			customAssertions.verifyElementExistsAndButIsNotVisible(self.browser, elementResultsForConversion[elementInputsForConversion.index(eleInput)], By.ID)

		# Ensure that the select control is empty
		selectControls.validateTheSelectedValue(self.browser, None, self.calculationsRepository.listOfCitiesSelect["ID"], By.ID)
		customAssertions.verifyElementExistsAndButIsNotVisible(self.browser, self.calculationsRepository.listOfCitiesResultTextContainer["CSS"], By.CSS_SELECTOR)

	def testTheSelectListByOptionValue(self, valueToSelect, validateStrings):
		# Set a certain value in the select input box (using the visible text of the options)
		selectControls.selectOptionByValue(self.browser, valueToSelect, self.calculationsRepository.listOfCitiesSelect["ID"], By.ID)
		# Validate that the proper text is displayed
		customAssertions.verifyTextValueIsSimilar(self.browser, validateStrings[0], self.calculationsRepository.listOfCitiesResultTextContainer["CSS"] + " a:first-child", By.CSS_SELECTOR)
		customAssertions.verifyTextValueIsSimilar(self.browser, validateStrings[1], self.calculationsRepository.listOfCitiesResultTextContainer["CSS"] + " a:nth-child(2)", By.CSS_SELECTOR)

	def testTheSelectListByIndex(self, indexToSelect, valueOfOption, validateStrings):
		# Set a certain value in the select input box (using the index of the options)
		selectControls.selectOptionByIndex(self.browser, indexToSelect, valueOfOption, self.calculationsRepository.listOfCitiesSelect["ID"], By.ID)
		# Validate that the proper text is displayed
		customAssertions.verifyTextValueIsSimilar(self.browser, validateStrings[0], self.calculationsRepository.listOfCitiesResultTextContainer["CSS"] + " a:first-child", By.CSS_SELECTOR)
		customAssertions.verifyTextValueIsSimilar(self.browser, validateStrings[1], self.calculationsRepository.listOfCitiesResultTextContainer["CSS"] + " a:nth-child(2)", By.CSS_SELECTOR)