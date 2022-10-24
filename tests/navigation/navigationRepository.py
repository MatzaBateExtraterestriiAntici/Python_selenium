#
class navigationRepository():
	
	navigationMenu = {
		"number": 1,
		"description": "Navigation Menu (header)", 
		"ID": "navigationMenu",
		"class": "scrollmenu",
		"CSS": "#navigationMenu.scrollmenu",
		"XPATH": "//div[@id='navigationMenu' and @class='scrollmenu']",
		"controlType": "div",
		"value": None
		}

	headerImage = {
		"number": 2,
		"description": "Header image", 
		"ID": "headerImage",
		"class": "header-img",
		"CSS": "#headerImage.header-img",
		"XPATH": "//picture[@id='headerImage' and @class='header-img']",
		"controlType": "picture",
		"value": None
		}

	homeButton = {
		"number": 3,
		"description": "Navigation Menu (header) - Home button", 
		"ID": "home",
		"class": None,
		"CSS": "#home",
		"XPATH": "//a[@id='home']",
		"controlType": "a",
		"value": "Home"
		}

	listsButton = {
		"number": 4,
		"description": "Navigation Menu (header) - Lists button", 
		"ID": "lists",
		"class": None,
		"CSS": "#lists",
		"XPATH": "//a[@id='lists']",
		"controlType": "a",
		"value": "Lists"
		}

	modalsButton = {
		"number": 5,
		"description": "Navigation Menu (header) - Modals button", 
		"ID": "modals",
		"class": None,
		"CSS": "#modals",
		"XPATH": "//a[@id='modals']",
		"controlType": "a",
		"value": "Modals"
		}

	calculationsButton = {
		"number": 6,
		"description": "Navigation Menu (header) - Calculations button", 
		"ID": "calculations",
		"class": None,
		"CSS": "#calculations",
		"XPATH": "//a[@id='calculations']",
		"controlType": "a",
		"value": "Calculations"
		}

	databasesDropdown = {
		"number": 7,
		"description": "Navigation Menu (header) - Databases dropdown", 
		"ID": "navigationMenuDatabasesDropdown",
		"class": "dropdown",
		"CSS": "#navigationMenuDatabasesDropdown.dropdown",
		"XPATH": "//div[@id='calculations' and @class='dropdown']",
		"controlType": "div",
		"value": None
		}

	commentsButton = {
		"number": 8,
		"description": "Navigation Menu (header) - Comments button", 
		"ID": "comments",
		"class": None,
		"CSS": "#comments",
		"XPATH": "//a[@id='comments']",
		"controlType": "a",
		"value": "Comments"
		}

	expensesButton = {
		"number": 9,
		"description": "Navigation Menu (header) - Expenses button", 
		"ID": "expenses",
		"class": None,
		"CSS": "#expenses",
		"XPATH": "//a[@id='expenses']",
		"controlType": "a",
		"value": "Expenses"
		}

	employeesButton = {
		"number": 10,
		"description": "Navigation Menu (header) - Employees button", 
		"ID": "employees",
		"class": None,
		"CSS": "#employees",
		"XPATH": "//a[@id='employees']",
		"controlType": "a",
		"value": "Employees"
		}

	contactButton = {
		"number": 11,
		"description": "Navigation Menu (header) - Contact button", 
		"ID": "contact",
		"class": None,
		"CSS": "#contact",
		"XPATH": "//a[@id='contact']",
		"controlType": "a",
		"value": "Contact"
		}

	mapsButton = {
		"number": 12,
		"description": "Navigation Menu (header) - Maps button", 
		"ID": "maps",
		"class": None,
		"CSS": "#maps",
		"XPATH": "//a[@id='maps']",
		"controlType": "a",
		"value": "Maps"
		}

	aboutButton = {
		"number": 13,
		"description": "Navigation Menu (header) - About button", 
		"ID": "about",
		"class": None,
		"CSS": "#about",
		"XPATH": "//a[@id='about']",
		"controlType": "a",
		"value": "About"
		}
