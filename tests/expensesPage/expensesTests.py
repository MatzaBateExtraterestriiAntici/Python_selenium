from environment.log import logger
from tests.expensesPage import expensesMethods

### 
class expensesTests:

	def __init__(self, browser):
		self.browser = browser
		self.EM = expensesMethods.expensesMethods(self.browser)

	def goToTheExpensesPage(self):
		logger().addInfoToLog("####### Starting the test 'Go to the Expenses page'....")
		# Go to the 'Expenses' page
		self.EM.goToTheExpensesPage()

	def addANewExpenseEntry(self):
		logger().addInfoToLog("####### Starting the test 'Add one new Expense entry'....")
		# Add a new entry ### addANewExpenseEntry(name, cost, whoMadeIt, wasItPlanned, comment)
		self.EM.addANewExpenseEntry("Ciorba de burta", 22.23, "Bubu automation", True, "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.")

	def addExpenseEntries(self):
		logger().addInfoToLog("####### Starting the test 'Add several Expense entries'....")
		# Add several new entries
		self.EM.addSeveralNewExpenseEntries(40)

	def addAFewExpenseEntries(self):
		logger().addInfoToLog("####### Starting the test 'Add several Expense entries'....")
		# Add several new entries
		self.EM.addSeveralNewExpenseEntries(15)

	def validateTotalAmountSpent(self, expectedValue):
		logger().addInfoToLog("####### Starting the test 'Validate the total spent amount'....")
		# Add several new entries
		self.EM.verifyTheTotalAmountSpent(expectedValue)

	def deleteAllExpensesEntries(self):
		logger().addInfoToLog("####### Starting the test 'Delete all Expense entries'....")
		# Do not delete all the entries on the 'Expenses' page
		self.EM.deleteAllExpenseEntries(False)
		# Delete all the entries on the 'Expenses' page
		self.EM.deleteAllExpenseEntries(True)

	def deleteOnlyCertainExpenseEntries(self):
		logger().addInfoToLog("####### Starting the test 'Delete certain Expense entries only'....")
		# Delete only certain entries on the 'Expenses' page
		self.EM.deleteSeveralExpenseEntries(1, 6)

	def updateAnExpenseEntry(self):
		logger().addInfoToLog("####### Starting the test 'Update an Expense entry'....")
		self.EM.updateAnExpenseEntry(87, "UPDATED Ciorba de burta", "23.23", "UPDATED Bubu automation", False, "UPDATED Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.")
	
	def verifyTableEntries(self):	
		logger().addInfoToLog("####### Starting the test 'Verify the table and ensure a certain entry exists'....")
		self.EM.verifyTableEntry(None, None, "UPDATED Ciorba de burta", "23.23", "UPDATED Bubu automation", False, "UPDATED Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.")
		self.EM.verifyTableEntry(None, r"2022-[0-1][0-9]-[0-3][0-9] [0-2][0-9]:[0-5][0-9]:[0-5][0-9]", None, "23.23", None, None, None)
		self.EM.verifyTableEntry(None, None, None, "23.23", None, None, None)
		self.EM.verifyTableEntry(87, None, None, None, None, None, None)
		self.EM.verifyTableEntry(87, r"2022-[0-1][0-9]-[0-3][0-9] [0-2][0-9]:[0-5][0-9]:[0-5][0-9]", "UPDATED Ciorba de burta", "23.23", "UPDATED Bubu automation", False, "UPDATED Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.")

	def runExpensesTests(self):
		self.goToTheExpensesPage()
		self.addANewExpenseEntry()
		self.deleteAllExpensesEntries()
		self.addExpenseEntries() # This will add 40 entruies and create a total amount of "22140"
		self.deleteOnlyCertainExpenseEntries()  # This will change the total amount to "22085"
		self.validateTotalAmountSpent("22085") # expectedValue = "22140" (if the deleteOnlyCertainExpenseEntries() method is not run)
		self.addExpenseEntries() # This will add 40 more entruies 
		self.addAFewExpenseEntries() # This will add 15 more entries
		self.updateAnExpenseEntry() # This will update the entry 87
		self.verifyTableEntries() # This will verify that the entry 87 has the proper values
