from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from environment.browser import UI
from environment.customAssertions import customAssertions
from environment.generalControls import buttonControls
from environment.selectControls import selectControls
from environment.inputControls import inputControls
from environment.scrollControls import scrollControls
from tests.modalsPage import modalsRepository

import time # Used only for waiting - for debug purposes - TO REMOVE

############################################
##### Methods used for the MODALS page #####
############################################
class modalsMethods:
	def __init__(self, browser):
		self.browser = browser
		#if not (isinstance(browser, type(webdriver)) and browser is not None):
		#	raise Exception("The browser instance is not valid !!!")
		self.modalsPageRepository = modalsRepository.modalsPageRepository()

	def goToTheModalsPage(self):
		buttonControls.clickOnElement(self.browser, "modals") # to move to the navigations areas

	def testTheFirstModal(self):
		# Click on the open first modal button
		buttonControls.clickOnElement(self.browser, self.modalsPageRepository.openFirstModalButton["ID"])
		WebDriverWait(self.browser, 5).until(EC.visibility_of_element_located((By.ID, self.modalsPageRepository.firstModalImageOfCat["ID"])))
		# Click the remove image of cat button
		buttonControls.clickOnElement(self.browser, self.modalsPageRepository.firstModalRemoveImageOfCat["ID"])
		# Ensure that the image of the cat is not displayed anymore
		WebDriverWait(self.browser, 5).until_not(EC.visibility_of_element_located((By.ID, self.modalsPageRepository.firstModalImageOfCat["ID"])))
		WebDriverWait(self.browser, 5).until(EC.invisibility_of_element_located((By.ID, self.modalsPageRepository.firstModalImageOfCat["ID"])))
		# Click on the closing button for the firs modal
		buttonControls.clickOnElement(self.browser, "#modalElement .close", By.CSS_SELECTOR)

	def testTheSecondModal(self): 
		# Click on the open second modal button
		buttonControls.clickOnElement(self.browser, self.modalsPageRepository.openSecondModalButton["ID"])
		# Wait for the cat image and ensure it is not displayed
		WebDriverWait(self.browser, 5).until_not(EC.visibility_of_element_located((By.ID, self.modalsPageRepository.firstModalImageOfCat["ID"])))
		# Click on the closing button for the second modal
		buttonControls.clickOnElement(self.browser, "#modalElementSecond .close", By.CSS_SELECTOR)

		# Click on the open second modal button
		buttonControls.clickOnElement(self.browser, self.modalsPageRepository.openSecondModalButton["ID"], By.ID)

		# Select the option "Hungary" and verify the proper text is displayed
		selectControls.selectOptionByValue(self.browser, "Hungary", self.modalsPageRepository.secondModalCountriesSelectControl["ID"], By.ID)
		textToVerify = "The local curency is: 'Hungarian Forint'"
		customAssertions.verifyInputValueIsExactly(self.browser, textToVerify, self.modalsPageRepository.secondModalCountriesTextarea["ID"], By.ID)
		WebDriverWait(self.browser, 5).until(EC.text_to_be_present_in_element_value((By.ID, self.modalsPageRepository.secondModalCountriesTextarea["ID"]), textToVerify))

		# Select the first index option and verify that the text is displayed
		selectControls.selectOptionByIndex(self.browser, 1, "United States of America", self.modalsPageRepository.secondModalCountriesSelectControl["ID"], By.ID)
		WebDriverWait(self.browser, 5).until(EC.text_to_be_present_in_element_value((By.ID, self.modalsPageRepository.secondModalCountriesTextarea["ID"]), "The local currency is: 'US Dollar'"))

		# Select the option "BMW" and verify that the proper text is displayed
		selectControls.selectOptionByValue(self.browser, "BMW", self.modalsPageRepository.secondModalCarSelectControl["ID"], By.ID)
		textToVerify = "Bayerische Flugzeugwerke AG was formed in 1916. This company was renamed to Bayerische Motoren Werke (BMW) in 1922. However the name BMW dates back to 1913, when the original company to use the name was founded by Karl Rapp (initially as Rapp Motorenwerke GmbH). BMW's first product was a straight-six aircraft engine called the BMW IIIa, designed in the spring of 1917 by engineer Max Friz. Following the end of World War I, BMW remained in business by producing motorcycle engines, farm equipment, household items and railway brakes. The local currency is: ''ompany produced its first motorcycle, the BMW R 32 in 1923."
		customAssertions.verifyInputValueIsExactly(self.browser, textToVerify, self.modalsPageRepository.secondModalCarTextarea["ID"], By.ID)

		# Select the index zero and verify that no text is displayed
		selectControls.selectOptionByIndex(self.browser, 0, '', self.modalsPageRepository.secondModalCarSelectControl["ID"], By.ID)
		customAssertions.verifyInputValueIsExactly(self.browser, '', self.modalsPageRepository.secondModalCarTextarea["ID"], By.ID)

		# Select the third index option and verify that the text is displayed
		selectControls.selectOptionByIndex(self.browser, 3, "Opel", self.modalsPageRepository.secondModalCarSelectControl["ID"], By.ID)
		textToVerify = "The local currency is: ''ompany was founded in RÃ¼sselsheim, Hesse, Germany, on 21 January 1862, by Adam Opel. In the beginning, Opel produced sewing machines. In 1888, production was relocated from a cowshed to a more spacious building in RÃ¼sselsheim. Opel launched a new product in 1886: he began to sell high-wheel bicycles, also known as penny-farthings. Opel's two sons participated in high-wheel bicycle races, thus promoting this means of transportation. The production of high-wheel bicycles soon exceeded the production of sewing machines. At the time of Opel's death in 1895, he was the leader in both markets."
		customAssertions.verifyInputValueIsExactly(self.browser, textToVerify, self.modalsPageRepository.secondModalCarTextarea["ID"], By.ID)

		# Click on the closing button for the second modal
		buttonControls.clickOnElement(self.browser, "#modalElementSecond .close", By.CSS_SELECTOR)

	def testTheThirdModal(self):
		# Click on the open third modal button
		buttonControls.clickOnElement(self.browser, self.modalsPageRepository.openThirdModalButton["ID"])
		# Assign the value of the is displayed attribute for the cat image
		catImage = self.browser.find_element(By.XPATH, "//img[contains(@src, 'images/cat1.jpg')]").is_displayed()
		# Move through the images until the image of the cat is displayed
		while (catImage == False):
			# Move to the next image
		    buttonControls.clickOnElement(self.browser, "nextImageButton", By.CLASS_NAME)
		    # Reevaluate if the image of the cat is displayed
		    catImage = self.browser.find_element(By.XPATH, "//img[contains(@src, 'images/cat1.jpg')]").is_displayed()

		# Create a script variable
		scriptToExecute = """ 
		$image = document.evaluate(\"//img[contains(@src, 'images/cat1.jpg')]\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
		$image.style.width = '50%';
		$image.style.paddingLeft = '250px';
		"""
		# Run the script
		self.browser.execute_script(scriptToExecute)

		time.sleep(1) # Only for debug purposes - TO REMOVE

		# Click on the closing button for the third modal
		buttonControls.clickOnElement(self.browser, "#modalElementThird .close", By.CSS_SELECTOR)