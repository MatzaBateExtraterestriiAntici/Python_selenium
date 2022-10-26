from environment.browser import UI

from tests.navigation import navigationTests as NT
from tests.calculationsPage import calculationsTests as CT
from tests.commentsPage import commentsTests as CMT
from tests.expensesPage import expensesTests as ET
from tests.homePage import homeTests as HT
from tests.modalsPage import modalsTests as MT

_ui = UI.createBrowserInstance()

CMT.commentsTests(_ui).runCommentsTests()
NT.navigationTests(_ui).navigateToAllPages()
CT.calculationsTests(_ui).runConversionTests()
CT.calculationsTests(_ui).runSelectListTests()
MT.modalsTests(_ui).runAllModalTests()
HT.homeTests(_ui).validateHomePageContent()
CMT.commentsTests(_ui).runCommentsTests()
ET.expensesTests(_ui).runExpensesTests()

UI.closeTheBrowserInstance(_ui)