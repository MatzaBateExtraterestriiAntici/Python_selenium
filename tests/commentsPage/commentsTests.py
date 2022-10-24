from environment.log import logger
from tests.commentsPage import commentsMethods

### 
class commentsTests:

	def __init__(self, browser):
		self.browser = browser
		#if not (isinstance(browser, type(webdriver)) and browser is not None):
		#	raise Exception("The browser instance is not valid !!!")
		self.CMM = commentsMethods.commentsMethods(self.browser)

	def goToTheCommentsPage(self):
		logger().addInfoToLog("####### Starting the test 'Go to the Comments page'....")
		# Go to the 'Comments' page
		self.CMM.goToTheCommentsPage()

	def addANewCommentEntry(self):
		logger().addInfoToLog("####### Starting the test 'Add only one comment entry'....")
		# Add a new entry
		self.CMM.addANewCommentEntry("Bubu test", "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.")

	def addCommentEntries(self):
		logger().addInfoToLog("####### Starting the test 'Add several comment entries'....")
		# Add several new entries
		self.CMM.addSeveralNewEntries()

	def deleteAllCommentEntries(self):
		logger().addInfoToLog("####### Starting the test 'Delete all comment entries'....")
		# Do not delete all the entries on the 'Comments' page
		self.CMM.deleteAllEntries(False)
		# Delete all the entries on the 'Comments' page
		self.CMM.deleteAllEntries(True)

	def deleteOnlyCertainCommentEntries(self):
		logger().addInfoToLog("####### Starting the test 'Delete only certain comment entries'....")
		# Delete only certain entries on the 'Comments' page
		self.CMM.deleteSeveralEntries(1, 6)

	def runCommentsTests(self):
		# Go to the 'Comments' page
		self.goToTheCommentsPage()
		# Add a new entry
		self.addANewCommentEntry()
		# Delete all the entries on the 'Comments' page
		self.deleteAllCommentEntries()
		# Add several new entries
		self.addCommentEntries()
		# Delete only certain entries on the 'Comments' page
		self.deleteOnlyCertainCommentEntries()

