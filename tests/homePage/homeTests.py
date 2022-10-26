from environment.log import logger
from tests.homePage import homeMethods

### 
class homeTests:

	def __init__(self, browser):
		self.browser = browser
		#if not (isinstance(browser, type(webdriver)) and browser is not None):
		#	raise Exception("The browser instance is not valid !!!")
		self.HM = homeMethods.homeMethods(self.browser)

	def validateHomePageContent(self):
		logger().addInfoToLog("####### Starting the test 'Validate the Home page contents'....")
		# Step to go to the Home page
		self.HM.goToTheHomePage()
		# Verify that the content of the Home page is correct
		self.HM.verifyTheContentOfThePage()