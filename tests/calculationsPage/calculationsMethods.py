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
		#if not (isinstance(browser, type(webdriver)) and browser is not None):
		#	raise Exception("The browser instance is not valid !!!")
		self.calculationsRepository = calculationsRepository.calculationsRepository()
		self.navigationRepository = navigationRepository.navigationRepository()

	def goToTheCalculationsPage(self):
		# 
		buttonControls.clickOnElement(self.browser, self.navigationRepository.calculationsButton["ID"], By.ID) # to move to the navigations areas

	def testTheConversionsInputBoxes(self):
		scrollControls.scrollElementToMiddleOfTheScreen(self.browser, self.browser.find_element(By.ID, "celsiusInputBox"))

		buttonControls.clickOnElement(self.browser, "buttonsForConvertingOnTheCalculationsPage", By.CLASS_NAME)
		customAssertions.verifyTextContentIsExactly(self.browser, "32", self.calculationsRepository.celsiusResult["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "123", self.calculationsRepository.celsiusInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToFarenheitButton["CSS"], By.CSS_SELECTOR)
		customAssertions.verifyTextContentIsExactly(self.browser, "253.4", self.calculationsRepository.celsiusResult["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "123", self.calculationsRepository.farenheitInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToCelsiusButton["XPATH"], By.XPATH)
		customAssertions.verifyTextContentIsExactly(self.browser, "50.55555555555556", self.calculationsRepository.farenheitResult["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "123", self.calculationsRepository.kilogramsToPoundsInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToPoundsButton["XPATH"], By.XPATH)
		customAssertions.verifyTextContentIsExactly(self.browser, "271.21500000000003", self.calculationsRepository.kilogramsToPoundsResult["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "123", self.calculationsRepository.kilogramsToStonesInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToStonesButton["XPATH"], By.XPATH)
		customAssertions.verifyTextContentIsExactly(self.browser, "19.37007874015748", self.calculationsRepository.kilogramsToStonesResult["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "123", self.calculationsRepository.litresToGallonsInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToGallonsButton["XPATH"], By.XPATH)
		customAssertions.verifyTextContentIsExactly(self.browser, "32.49669749009247", self.calculationsRepository.litresToGallonsCelsius["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "7843.4", self.calculationsRepository.litresToGallonsInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToGallonsButton["CSS"], By.CSS_SELECTOR)
		customAssertions.verifyTextContentIsExactly(self.browser, "2072.2324966974898", self.calculationsRepository.litresToGallonsCelsius["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "999", self.calculationsRepository.litresToGallonsInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToGallonsButton["CSS"], By.CSS_SELECTOR)
		customAssertions.verifyTextContentIsExactly(self.browser, "263.9365918097754", self.calculationsRepository.litresToGallonsCelsius["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "123", self.calculationsRepository.litresToPintsInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToPintsButton["XPATH"], By.XPATH)
		customAssertions.verifyTextContentIsExactly(self.browser, "259.899", self.calculationsRepository.litresToPintsResult["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "123", self.calculationsRepository.metersToFeetInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToFeetButton["XPATH"], By.XPATH)
		customAssertions.verifyTextContentIsExactly(self.browser, "403.56300000000005", self.calculationsRepository.metersToFeetResult["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "123", self.calculationsRepository.metersToInchesInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToInchesButton["XPATH"], By.XPATH)
		customAssertions.verifyTextContentIsExactly(self.browser, "4842.509999999999", self.calculationsRepository.metersToInchesResult["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "37", self.calculationsRepository.celsiusInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToInchesButton["class"], By.CLASS_NAME)
		customAssertions.verifyTextContentIsExactly(self.browser, "98.6", self.calculationsRepository.celsiusResult["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "38", self.calculationsRepository.celsiusInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToInchesButton["class"], By.CLASS_NAME)
		customAssertions.verifyTextContentIsExactly(self.browser, "100.4", self.calculationsRepository.celsiusResult["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "39", self.calculationsRepository.celsiusInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToInchesButton["class"], By.CLASS_NAME)
		customAssertions.verifyTextContentIsExactly(self.browser, "102.2", self.calculationsRepository.celsiusResult["ID"], By.ID)

		inputControls.addValueToInput(self.browser, "40", self.calculationsRepository.celsiusInput["ID"])
		buttonControls.clickOnElement(self.browser, self.calculationsRepository.convertToFarenheitButton["XPATH"], By.XPATH)
		customAssertions.verifyTextContentIsExactly(self.browser, "104", self.calculationsRepository.celsiusResult["ID"], By.ID)

		time.sleep(1)

	def testTheClearAllFieldsButton(self):
		buttonControls.clickOnElement(self.browser, "buttonClearAllFieldsOnCalculationsPage")
		# to add validations

	def testTheSelectListByOptionValue(self, valueToSelect, validateStrings):
		selectControls.selectOptionByValue(self.browser, valueToSelect, "listOfCitiesSelectControl", By.ID)
		customAssertions.verifyTextValueIsSimilar(self.browser, validateStrings[0], "#timeInDifferentCities a:first-child", By.CSS_SELECTOR)
		customAssertions.verifyTextValueIsSimilar(self.browser, validateStrings[1], "#timeInDifferentCities a:nth-child(2)", By.CSS_SELECTOR)

	def testTheSelectListByIndex(self, indexToSelect, valueOfOption, validateStrings):
		selectControls.selectOptionByIndex(self.browser, indexToSelect, valueOfOption, "listOfCitiesSelectControl", By.ID)
		customAssertions.verifyTextValueIsSimilar(self.browser, validateStrings[0], "#timeInDifferentCities a:first-child", By.CSS_SELECTOR)
		customAssertions.verifyTextValueIsSimilar(self.browser, validateStrings[1], "#timeInDifferentCities a:nth-child(2)", By.CSS_SELECTOR)