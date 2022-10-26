from environment.browser import UI

from tests.navigation import navigationTests as NT
from tests.expensesPage import expensesTests as ET
from tests.homePage import homeTests as HT
from tests.calculationsPage import calculationsTests as CT

_ui = UI.createBrowserInstance()

NT.navigationTests(_ui).navigateToAllPages()
HT.homeTests(_ui).validateHomePageContent()
CT.calculationsTests(_ui).validateCalculationsPageContent()

UI.closeTheBrowserInstance(_ui)