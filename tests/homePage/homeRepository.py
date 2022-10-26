#
class homeRepository():
	
	titlePageContainer = {
		"number": 1,
		"description": "Title page container", 
		"ID": "contentPageContainer",
		"class": "titleContainerInside smallerWidth",
		"CSS": "#contentPageContainer",
		"XPATH": "//div[@id='contentPageContainer']",
		"controlType": "div",
		"value": "Test Travels"
		}

	subTitlePageContainer = {
		"number": 2,
		"description": "Sub-Title page container", 
		"ID": "contentPageContainer",
		"class": "demoTextForAllPages",
		"CSS": "#contentPageContainer.demoTextForAllPages",
		"XPATH": "//div[@id='contentPageContainer' and @class='demoTextForAllPages']",
		"controlType": "div",
		"value": "This is a demo website for test purposes only"
		}

	subTitlePageContainer = {
		"number": 3,
		"description": "Container for the text on the home page", 
		"ID": "contentPageContainer",
		"class": "theOneWithSpacingAbove",
		"CSS": "#contentPageContainer.theOneWithSpacingAbove",
		"XPATH": "//div[@id='contentPageContainer' and @class='theOneWithSpacingAbove']",
		"controlType": "div",
		"value": "\n                Test site\n                This is a website created for testing purposes.\n                I will use this website to show how UI automation can complement manual testing.\n                \n                other text here ....\n                \n                \n                This test is created for test purposes only!!!\n            "
		}

	goToGoogleButton = {
		"number": 4,
		"description": "Go to google button", 
		"ID": "homePageGoToGoogleButton",
		"class": None,
		"CSS": "#homePageGoToGoogleButton",
		"XPATH": "//div[@id='homePageGoToGoogleButton']",
		"controlType": "input",
		"value": "Simply go to google"
		}