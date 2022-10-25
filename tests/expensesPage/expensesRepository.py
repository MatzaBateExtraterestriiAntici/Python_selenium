#
class expensesRepository():
	
	addNewExpenseNameInput = {
		"number": 1,
		"description": "Input Box - Add a new expense - Item Name", 
		"ID": "inputBoxForAddingExpensesItemName",
		"class": "inputBoxForAddingExpenses",
		"CSS": "#inputBoxForAddingExpensesItemName.inputBoxForAddingExpenses",
		"XPATH": "//input[@id='inputBoxForAddingExpensesItemName' and @class='inputBoxForAddingExpenses' and @name='itemName']",
		"controlType": "input",
		"value": None
		}

	addNewExpenseCostInput = {
		"number": 2,
		"description": "Input Box - Add a new expense - Item Cost", 
		"ID": "inputBoxForAddingExpensesCost",
		"class": "inputBoxForAddingExpenses",
		"CSS": "#inputBoxForAddingExpensesCost.inputBoxForAddingExpenses",
		"XPATH": "//input[@id='inputBoxForAddingExpensesCost' and @class='inputBoxForAddingExpenses' and @name='amount']",
		"controlType": "input",
		"value": None
		}

	addNewExpenseWhoInput = {
		"number": 3,
		"description": "Input Box - Add a new expense - Item Who made the purchase", 
		"ID": "inputBoxForAddingExpensesWho",
		"class": "inputBoxForAddingExpenses",
		"CSS": "#inputBoxForAddingExpensesWho.inputBoxForAddingExpenses",
		"XPATH": "//input[@id='inputBoxForAddingExpensesWho' and @class='inputBoxForAddingExpenses' and @name='whoMadeIt']",
		"controlType": "input",
		"value": None
		}

	addNewExpensePlannedCheckbox = {
		"number": 4,
		"description": "Checkbox - Add a new expense - Was it planned?", 
		"ID": "inputBoxForAddingExpensesPlannedChk",
		"class": "inputBoxForAddingExpenses",
		"CSS": "#inputBoxForAddingExpensesPlannedChk.inputBoxForAddingExpenses",
		"XPATH": "//input[@id='inputBoxForAddingExpensesPlannedChk' and @class='inputBoxForAddingExpenses' and @name='wasItPlanned']",
		"controlType": "input",
		"value": None
		}

	addNewExpenseCommentTextarea = {
		"number": 5,
		"description": "Textarea - Add a new expense - Comment", 
		"ID": "inputBoxForAddingExpensesComment",
		"class": "inputBoxForAddingExpensesComment",
		"CSS": "#inputBoxForAddingExpensesComment.inputBoxForAddingExpensesComment",
		"XPATH": "//input[@id='inputBoxForAddingExpensesComment' and @class='inputBoxForAddingExpensesComment' and @name='comment']",
		"controlType": "textarea",
		"value": None
		}

	addNewExpenseAddEntryButton = {
		"number": 6,
		"description": "Textarea - Add a new expense - Comment", 
		"ID": "addEntryToExpensesDBButton",
		"class": "addEntryToExpensesDBButton",
		"CSS": "#addEntryToExpensesDBButton",
		"XPATH": "//input[@id='addEntryToExpensesDBButton' and @name='submit']",
		"controlType": "input",
		"value": "Add entry"
		}

	tableTitle = {
		"number": 7,
		"description": "Table title", 
		"ID": "tableTitleDiv",
		"class": None,
		"CSS": "#tableTitleDiv",
		"XPATH": "//div[@id='tableTitleDiv']",
		"controlType": "div",
		"value": None
		}

	table = {
		"number": 8,
		"description": "Table", 
		"ID": "table",
		"class": None,
		"CSS": "#table",
		"XPATH": "//table[@id='table']",
		"controlType": "table",
		"value": None
		}

	tableNavigation = {
		"number": 9,
		"description": "Table navigation control", 
		"ID": "nav",
		"class": None,
		"CSS": "#nav",
		"XPATH": "//div[@id='nav']",
		"controlType": "div",
		"value": None
		}

	tableRefreshButton = {
		"number": 10,
		"description": "Button - Refresh table - Expenses", 
		"ID": "refreshTableButton",
		"class": None,
		"CSS": "#refreshTableButton",
		"XPATH": "//input[@id='refreshTableButton']",
		"controlType": "button",
		"value": None
		}

	inputFirstEntryRegisteredAt = {
		"number": 11,
		"description": "Input box (disabled) - First entry registered at", 
		"ID": "inputBoxForDisplayingFirstExpenseRegistered",
		"class": "addUpdateDeleteInputBox",
		"CSS": "#inputBoxForDisplayingFirstExpenseRegistered.addUpdateDeleteInputBox",
		"XPATH": "//input[@id='inputBoxForDisplayingFirstExpenseRegistered' and @class='addUpdateDeleteInputBox' and @name='showFirstDate']",
		"controlType": "input",
		"value": None
		}

	inputTotalValueSpent = {
		"number": 12,
		"description": "Input box (disabled) - Total value spent", 
		"ID": "inputBoxForDisplayingTotalValue",
		"class": "addUpdateDeleteInputBox",
		"CSS": "#inputBoxForDisplayingTotalValue.addUpdateDeleteInputBox",
		"XPATH": "//input[@id='inputBoxForDisplayingTotalValue' and @class='addUpdateDeleteInputBox' and @name='showTotalAmount']",
		"controlType": "input",
		"value": None
		}

	inputLastEntryRegisteredAt = {
		"number": 13,
		"description": "Input box (disabled) - Last entry registered at", 
		"ID": "inputBoxForDisplayingLastExpenseRegistered",
		"class": "addUpdateDeleteInputBox",
		"CSS": "#inputBoxForDisplayingLastExpenseRegistered.addUpdateDeleteInputBox",
		"XPATH": "//input[@id='inputBoxForDisplayingLastExpenseRegistered' and @class='addUpdateDeleteInputBox' and @name='showLastDate']",
		"controlType": "input",
		"value": None
		}

	deleteEntireTableButton = {
		"number": 14,
		"description": "Delete the entire Expenses table button", 
		"ID": "deleteEntireTableButton",
		"class": None,
		"CSS": "#deleteEntireTableButton",
		"XPATH": "//input[@id='deleteEntireTableButton' and @name='deleteEntireTableButton']",
		"controlType": "input",
		"value": "Delete entire table"
		}

	deleteCertainEntryButton = {
		"number": 15,
		"description": "Delete a certain Expense entry button", 
		"ID": "deleteCommentsByIdButton",
		"class": None,
		"CSS": "#deleteCommentsByIdButton",
		"XPATH": "//input[@id='deleteCommentsByIdButton' and @name='submit']",
		"controlType": "input",
		"value": "Delete entry"
		}

	deleteCertainEntryInput = {
		"number": 16,
		"description": "Delete a certain Expense entry input", 
		"ID": "inputBoxForDeletingExpensesById",
		"class": "addUpdateDeleteInputBox",
		"CSS": "#inputBoxForDeletingExpensesById.addUpdateDeleteInputBox",
		"XPATH": "//input[@id='inputBoxForDeletingExpensesById' and @class='addUpdateDeleteInputBox' and @name='idToDelete']",
		"controlType": "input",
		"value": None
		}

	updateCertainEntryIdInput = {
		"number": 17,
		"description": "Update a certain Expense entry ID input", 
		"ID": "inputBoxForUpdatingExpensesId",
		"class": "inputBoxForUpdatingExpenses",
		"CSS": "#inputBoxForUpdatingExpensesId.inputBoxForUpdatingExpenses",
		"XPATH": "//input[@id='inputBoxForUpdatingExpensesId' and @class='inputBoxForUpdatingExpenses' and @name='idToEdit']",
		"controlType": "input",
		"value": None
		}

	updateCertainEntryNameInput = {
		"number": 18,
		"description": "Update a certain Expense entry Name input", 
		"ID": "inputBoxForUpdatingExpensesName",
		"class": "inputBoxForUpdatingExpenses",
		"CSS": "#inputBoxForUpdatingExpensesName.inputBoxForUpdatingExpenses",
		"XPATH": "//input[@id='inputBoxForUpdatingExpensesName' and @class='inputBoxForUpdatingExpenses' and @name='itemName']",
		"controlType": "input",
		"value": None
		}

	updateCertainEntryAmountInput = {
		"number": 19,
		"description": "Update a certain Expense entry Amount input", 
		"ID": "inputBoxForUpdatingExpensesAmount",
		"class": "inputBoxForUpdatingExpenses",
		"CSS": "#inputBoxForUpdatingExpensesAmount.inputBoxForUpdatingExpenses",
		"XPATH": "//input[@id='inputBoxForUpdatingExpensesAmount' and @class='inputBoxForUpdatingExpenses' and @name='amount']",
		"controlType": "input",
		"value": None
		}

	updateCertainEntryWhoInput = {
		"number": 20,
		"description": "Update a certain Expense entry Who made the purchase input", 
		"ID": "inputBoxForUpdatingExpensesWho",
		"class": "inputBoxForUpdatingExpenses",
		"CSS": "#inputBoxForUpdatingExpensesWho.inputBoxForUpdatingExpenses",
		"XPATH": "//input[@id='inputBoxForUpdatingExpensesWho' and @class='inputBoxForUpdatingExpenses' and @name='whoMadeIt']",
		"controlType": "input",
		"value": None
		}

	updateCertainEntryPlannedCheckbox = {
		"number": 21,
		"description": "Update a certain Expense entry Wast it planned? checkbox", 
		"ID": "checkBoxForUpdatingExpenses",
		"class": "inputBoxForUpdatingExpenses",
		"CSS": "#checkBoxForUpdatingExpenses.inputBoxForUpdatingExpenses",
		"XPATH": "//input[@id='checkBoxForUpdatingExpenses' and @class='inputBoxForUpdatingExpenses' and @name='wasItPlanned']",
		"controlType": "input",
		"value": None
		}

	updateCertainEntryCommentTextarea = {
		"number": 22,
		"description": "Update a certain Expense entry Comment textarea", 
		"ID": "textAreaForUpdatingComments",
		"class": "inputBoxForUpdatingExpenses",
		"CSS": "#textAreaForUpdatingComments.inputBoxForUpdatingExpenses",
		"XPATH": "//input[@id='textAreaForUpdatingComments' and @class='inputBoxForUpdatingExpenses']",
		"controlType": "textarea",
		"value": None
		}

	updateCertainEntryUpdateEntryButton = {
		"number": 23,
		"description": "Update a certain Expense entry Update button", 
		"ID": "updateEntryForExpensesDBButton",
		"class": None,
		"CSS": "#updateEntryForExpensesDBButton",
		"XPATH": "//input[@id='updateEntryForExpensesDBButton' and @name='submit']",
		"controlType": "input",
		"value": None
		}