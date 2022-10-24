#
class commentsRepository():
	
	addNewCommentNameInput = {
		"number": 1,
		"description": "Input Box - Add a new comment - Name", 
		"ID": "inputBoxForAddingCommentsName",
		"class": "inputBoxForAddingComments",
		"CSS": "#inputBoxForAddingCommentsName.inputBoxForAddingComments",
		"XPATH": "//input[@id='inputBoxForAddingCommentsName' and @class='inputBoxForAddingComments' and @name='fullname']",
		"controlType": "input",
		"value": None
		}

	addNewCommentCommentInput = {
		"number": 2,
		"description": "Input Box - Add a new comment - Comment", 
		"ID": "inputBoxForAddingCommentsComment",
		"class": "inputBoxForAddingComments forComments",
		"CSS": "#inputBoxForAddingCommentsComment.inputBoxForAddingComments.forComments",
		"XPATH": "//textarea[@id='inputBoxForAddingCommentsComment' and @class='inputBoxForAddingComments forComments' and @name='comment']",
		"controlType": "textarea",
		"value": None
		}

	addNewCommentButton = {
		"number": 3,
		"description": "Button - Add a new comment", 
		"ID": "addEntryToCommentsDBButton",
		"class": None,
		"CSS": "#addEntryToCommentsDBButton",
		"XPATH": "//input[@id='addEntryToCommentsDBButton' and @name='submit' and @value='Add entry']",
		"controlType": "input",
		"value": "Add entry"
		}

	tableTitle = {
		"number": 4,
		"description": "Table title", 
		"ID": "tableTitleDiv",
		"class": None,
		"CSS": "#tableTitleDiv",
		"XPATH": "//div[@id='tableTitleDiv']",
		"controlType": "div",
		"value": None
		}

	table = {
		"number": 5,
		"description": "Table", 
		"ID": "table",
		"class": None,
		"CSS": "#table",
		"XPATH": "//table[@id='table']",
		"controlType": "table",
		"value": None
		}

	tableNavigation = {
		"number": 6,
		"description": "Table navigation control", 
		"ID": "nav",
		"class": None,
		"CSS": "#nav",
		"XPATH": "//div[@id='nav']",
		"controlType": "div",
		"value": None
		}

	tableRefreshButton = {
		"number": 7,
		"description": "Table refresh button", 
		"ID": "refreshTableButton",
		"class": None,
		"CSS": "#refreshTableButton",
		"XPATH": "//button[@id='refreshTableButton']",
		"controlType": "button",
		"value": None
		}

	deleteEntireTableButton = {
		"number": 8,
		"description": "Delete the entire table button", 
		"ID": "deleteEntireTableButton",
		"class": None,
		"CSS": "#deleteEntireTableButton",
		"XPATH": "//input[@id='deleteEntireTableButton' and @name='deleteEntireTableButton']",
		"controlType": "input",
		"value": "Delete entire table"
		}

	deleteCertainEntryButton = {
		"number": 9,
		"description": "Delete certain entry button", 
		"ID": "deleteCommentsByIdButton",
		"class": None,
		"CSS": "#deleteCommentsByIdButton",
		"XPATH": "//input[@id='deleteCommentsByIdButton' and @name='submit']",
		"controlType": "input",
		"value": "Delete entry"
		}

	deleteCertainEntryInput = {
		"number": 10,
		"description": "Delete certain entry input", 
		"ID": "inputBoxForDeletingCommentsById",
		"class": "addUpdateDeleteInputBox",
		"CSS": "#inputBoxForDeletingCommentsById.addUpdateDeleteInputBox",
		"XPATH": "//input[@id='inputBoxForDeletingCommentsById' and @class='addUpdateDeleteInputBox' and @name='idToDelete']",
		"controlType": "input",
		"value": None
		}