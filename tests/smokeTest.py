from environment.browser import UI

from tests.navigation import navigationTests as NT
from tests.expensesPage import expensesTests as ET
from tests.homePage import homeTests as HT

_ui = UI.createBrowserInstance()

NT.navigationTests(_ui).navigateToAllPages()
HT.homeTests(_ui).validateHomePageText()

UI.closeTheBrowserInstance(_ui)