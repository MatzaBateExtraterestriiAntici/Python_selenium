from environment.log import logger
from tests.navigation import navigationMethods

### 
class navigationTests:

	def __init__(self, browser):
		self.browser = browser
		#if not (isinstance(browser, type(webdriver)) and browser is not None):
		#	raise Exception("The browser instance is not valid !!!")
		self.NM = navigationMethods.navigationMethods(self.browser)

	def navigateToAllPages(self):
		logger().addInfoToLog("####### Starting the test 'Navigate to all pages of the site'....")
		# Step to go trough all the pages
		self.NM.goToAllThePages()