from environment.log import logger
from tests.modalsPage import modalsMethods

### 
class modalsTests:

    def __init__(self, browser):
        self.browser = browser
        #if not (isinstance(browser, type(webdriver)) and browser is not None):
        #   raise Exception("The browser instance is not valid !!!")
        self.MM = modalsMethods.modalsMethods(self.browser)

    def runFirstModalTests(self):
        logger().addInfoToLog("####### Starting the test 'First modal on the page'....")
        # Step to go to the Modals page
        self.MM.goToTheModalsPage()
        # Step to test the first modal on the page
        self.MM.testTheFirstModal()

    def runSecondModalTests(self):
        logger().addInfoToLog("####### Starting the test 'Second modal on the page'....")
        # Step to go to the Modals page
        self.MM.goToTheModalsPage()
        # Step to test the second modal on the page
        self.MM.testTheSecondModal()

    def runThirdModalTests(self):
        logger().addInfoToLog("####### Starting the test 'Third modal on the page'....")
        # Step to go to the Modals page
        self.MM.goToTheModalsPage()
        # Step to test the third modal on the page
        self.MM.testTheThirdModal()

    def runAllModalTests(self):
        # Step to go to the Modals page
        self.MM.goToTheModalsPage()
        # Step to test the first modal on the page
        self.MM.testTheFirstModal()
        # Step to test the second modal on the page
        self.MM.testTheSecondModal()
        # Step to test the third modal on the page
        self.MM.testTheThirdModal()
