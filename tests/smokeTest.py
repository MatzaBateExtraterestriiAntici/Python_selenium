from environment.browser import UI

from tests.navigation import navigationTests as NT
from tests.expensesPage import expensesTests as ET
from tests.homePage import homeTests as HT

_ui = UI.createBrowserInstance()

#NT.navigationTests(_ui).navigateToAllPages()
#HT.homeTests(_ui).validateHomePageText()
ET.expensesTests(_ui).goToTheExpensesPage()
ET.expensesTests(_ui).deleteAllExpensesEntries()
ET.expensesTests(_ui).addAFewExpenseEntries()
ET.expensesTests(_ui).addANewExpenseEntry()
ET.expensesTests(_ui).updateAnExpenseEntry()

UI.closeTheBrowserInstance(_ui)