from environment.log import logger
from tests.calculationsPage import calculationsMethods

### 
class calculationsTests:

	def __init__(self, browser):
		self.browser = browser
		#if not (isinstance(browser, type(webdriver)) and browser is not None):
		#	raise Exception("The browser instance is not valid !!!")
		self.CM = calculationsMethods.calculationsMethods(self.browser)

	def validateCalculationsPageContent(self):
		logger().addInfoToLog("####### Starting the test 'Validate the Calculations page contents'....")
		# Step to go to the Home page
		self.CM.goToTheCalculationsPage()
		# Verify that the content of the Home page is correct
		self.CM.verifyTheContentOfThePage()

	def runConversionTests(self):
		logger().addInfoToLog("####### Starting the test 'Run conversion tests'....") 
		# Step to go to the Calculations page
		self.CM.goToTheCalculationsPage()
		# Step to test the Conversions input boxes
		self.CM.testTheConversionsInputBoxes()
		# Step to clear all the fields on the page
		self.CM.testTheClearAllFieldsButton()

	def runSelectListTests(self):
		logger().addInfoToLog("####### Starting the test 'Run select lists tests'....") 
		# Step to go to the Calculations page
		self.CM.goToTheCalculationsPage()
		# Step to edit the Select list by using an option's value
		self.CM.testTheSelectListByOptionValue("Auckland", [r"Local Time is [0-2][0-9]:[0-5][0-9]:[0-5][0-9]", r"The time in Auckland is currently [0-2][0-9]:[0-5][0-9]:[0-5][0-9]"])
		# Step to edit the Select list by using an index
		self.CM.testTheSelectListByIndex(5, "Bogota (Columbia)", [r"Local Time is [0-2][0-9]:[0-5][0-9]:[0-5][0-9]", r"The time in Bogota \(Columbia\) is currently [0-2][0-9]:[0-5][0-9]:[0-5][0-9]"])
		# Step to clear all the fields on the page
		self.CM.testTheClearAllFieldsButton()
		# Step to edit the Select list by using an option's value
		self.CM.testTheSelectListByOptionValue("Los Angeles", [r"Local Time is [0-2][0-9]:[0-5][0-9]:[0-5][0-9]", r"The time in Los Angeles is currently [0-2][0-9]:[0-5][0-9]:[0-5][0-9]"])
		# Step to edit the Select list by using an option's value
		self.CM.testTheSelectListByOptionValue("Winnipeg", [r"Local Time is [0-2][0-9]:[0-5][0-9]:[0-5][0-9]", r"The time in Winnipeg is currently [0-2][0-9]:[0-5][0-9]:[0-5][0-9]"])
		# Step to clear all the fields on the page
		self.CM.testTheClearAllFieldsButton()