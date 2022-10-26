#
class calculationsRepository():
	
	celsiusInput = {
		"number": 1,
		"description": "Input Box - Celsius", 
		"ID": "celsiusInputBox",
		"class": None,
		"CSS": "#celsiusInputBox",
		"XPATH": "//input[@id='celsiusInputBox']",
		"controlType": "input",
		"value": None
		}

	farenheitInput = {
		"number": 2,
		"description": "Input Box - Farenheit", 
		"ID": "fahrenheitInputBox",
		"class": None,
		"CSS": "#fahrenheitInputBox",
		"XPATH": "//input[@id='fahrenheitInputBox']",
		"controlType": "input",
		"value": None
		}

	kilogramsToPoundsInput = {
		"number": 3,
		"description": "Input Box - Kilograms to Pounds", 
		"ID": "kilogramsToPoundsInputBox",
		"class": None,
		"CSS": "#kilogramsToPoundsInputBox",
		"XPATH": "//input[@id='kilogramsToPoundsInputBox']",
		"controlType": "input",
		"value": None
		}

	kilogramsToStonesInput = {
		"number": 4,
		"description": "Input Box - Kilograms to Stones", 
		"ID": "kilogramsToStonesInputBox",
		"class": None,
		"CSS": "#kilogramsToStonesInputBox",
		"XPATH": "//input[@id='kilogramsToStonesInputBox']",
		"controlType": "input",
		"value": None
		}

	litresToGallonsInput = {
		"number": 5,
		"description": "Input Box - Liters to Gallons", 
		"ID": "litresToGallonsInputBox",
		"class": None,
		"CSS": "#litresToGallonsInputBox",
		"XPATH": "//input[@id='litresToGallonsInputBox']",
		"controlType": "input",
		"value": None
		}

	litresToPintsInput = {
		"number": 6,
		"description": "Input Box - Liters to Pints", 
		"ID": "litresToPintsInputBox",
		"class": None,
		"CSS": "#litresToPintsInputBox",
		"XPATH": "//input[@id='litresToPintsInputBox']",
		"controlType": "input",
		"value": None
		}

	metersToFeetInput = {
		"number": 7,
		"description": "Input Box - Meters to Feet", 
		"ID": "metersToFeetInputBox",
		"class": None,
		"CSS": "#metersToFeetInputBox",
		"XPATH": "//input[@id='metersToFeetInputBox']",
		"controlType": "input",
		"value": None
		}

	metersToInchesInput = {
		"number": 8,
		"description": "Input Box - Meters to Inches", 
		"ID": "metersToInchesInputBox",
		"class": None,
		"CSS": "#metersToInchesInputBox",
		"XPATH": "//input[@id='metersToInchesInputBox']",
		"controlType": "input",
		"value": None
		}

	celsiusResult = {
		"number": 9,
		"description": "Result - Celsius", 
		"ID": "celsiusToFarenheitResult",
		"class": None,
		"CSS": "#celsiusToFarenheitResult",
		"XPATH": "//input[@id='celsiusToFarenheitResult']",
		"controlType": "output",
		"value": None
		}

	farenheitResult = {
		"number": 10,
		"description": "Result - Farenheit", 
		"ID": "farenheitToCelsiusResult",
		"class": None,
		"CSS": "#farenheitToCelsiusResult",
		"XPATH": "//input[@id='farenheitToCelsiusResult']",
		"controlType": "output",
		"value": None
		}

	kilogramsToPoundsResult = {
		"number": 11,
		"description": "Result - Kilograms to Pounds", 
		"ID": "kilogramsToPoundsResult",
		"class": None,
		"CSS": "#kilogramsToPoundsResult",
		"XPATH": "//input[@id='kilogramsToPoundsResult']",
		"controlType": "output",
		"value": None
		}

	kilogramsToStonesResult = {
		"number": 12,
		"description": "Result - Kilograms to Stones", 
		"ID": "kilogramsToStonesResult",
		"class": None,
		"CSS": "#kilogramsToStonesResult",
		"XPATH": "//input[@id='kilogramsToStonesResult']",
		"controlType": "output",
		"value": None
		}

	litresToGallonsResult = {
		"number": 13,
		"description": "Result - Liters to Gallons", 
		"ID": "litresToGallonsResult",
		"class": None,
		"CSS": "#litresToGallonsResult",
		"XPATH": "//input[@id='litresToGallonsResult']",
		"controlType": "output",
		"value": None
		}

	litresToPintsResult = {
		"number": 14,
		"description": "Result - Liters to Pints", 
		"ID": "litresToPintsResult",
		"class": None,
		"CSS": "#litresToPintsResult",
		"XPATH": "//input[@id='litresToPintsResult']",
		"controlType": "output",
		"value": None
		}

	metersToFeetResult = {
		"number": 15,
		"description": "Result - Meters to Feet", 
		"ID": "metersToFeetResult",
		"class": None,
		"CSS": "#metersToFeetResult",
		"XPATH": "//input[@id='metersToFeetResult']",
		"controlType": "output",
		"value": None
		}

	metersToInchesResult = {
		"number": 16,
		"description": "Result - Meters to Inches", 
		"ID": "metersToInchesResult",
		"class": None,
		"CSS": "#metersToInchesResult",
		"XPATH": "//input[@id='metersToInchesResult']",
		"controlType": "output",
		"value": None
		}

	convertToFarenheitButton = {
		"number": 17,
		"description": "Button - Convert to Farenheit", 
		"ID": None,
		"class": "buttonsForConvertingOnTheCalculationsPage",
		"CSS": "#celsiusInputBox + .buttonsForConvertingOnTheCalculationsPage",
		"XPATH": "//input[contains(@value, 'Convert to Fahrenheit')]",
		"controlType": "input",
		"value": "Convert to Fahrenheit"
		}

	convertToCelsiusButton = {
		"number": 18,
		"description": "Button - Convert to Celsius", 
		"ID": None,
		"class": "buttonsForConvertingOnTheCalculationsPage",
		"CSS": "#fahrenheitInputBox + .buttonsForConvertingOnTheCalculationsPage",
		"XPATH": "//input[contains(@value, 'Convert to Celsius')]",
		"controlType": "input",
		"value": "Convert to Celsius"
		}

	convertToPoundsButton = {
		"number": 19,
		"description": "Button - Convert to Pounds", 
		"ID": None,
		"class": "buttonsForConvertingOnTheCalculationsPage",
		"CSS": "#kilogramsToPoundsInputBox + .buttonsForConvertingOnTheCalculationsPage",
		"XPATH": "//input[contains(@value, 'Convert to Pounds')]",
		"controlType": "input",
		"value": "Convert to Pounds"
		}

	convertToStonesButton = {
		"number": 20,
		"description": "Button - Convert to Stones", 
		"ID": None,
		"class": "buttonsForConvertingOnTheCalculationsPage",
		"CSS": "#kilogramsToStonesInputBox + .buttonsForConvertingOnTheCalculationsPage",
		"XPATH": "//input[contains(@value, 'Convert to Stones')]",
		"controlType": "input",
		"value": "Convert to Stones"
		}

	convertToGallonsButton = {
		"number": 21,
		"description": "Button - Convert to Gallons", 
		"ID": None,
		"class": "buttonsForConvertingOnTheCalculationsPage",
		"CSS": "#litresToGallonsInputBox + .buttonsForConvertingOnTheCalculationsPage",
		"XPATH": "//input[contains(@value, 'Convert to Gallons')]",
		"controlType": "input",
		"value": "Convert to Gallons"
		}

	convertToPintsButton = {
		"number": 22,
		"description": "Button - Convert to Pints", 
		"ID": None,
		"class": "buttonsForConvertingOnTheCalculationsPage",
		"CSS": "#litresToPintsInputBox + .buttonsForConvertingOnTheCalculationsPage",
		"XPATH": "//input[contains(@value, 'Convert to Pints')]",
		"controlType": "input",
		"value": "Convert to Pints"
		}

	convertToFeetButton = {
		"number": 23,
		"description": "Button - Convert to Feet", 
		"ID": None,
		"class": "buttonsForConvertingOnTheCalculationsPage",
		"CSS": "#metersToFeetInputBox + .buttonsForConvertingOnTheCalculationsPage",
		"XPATH": "//input[contains(@value, 'Convert to Feet')]",
		"controlType": "input",
		"value": "Convert to Feet"
		}

	convertToInchesButton = {
		"number": 24,
		"description": "Button - Convert to Inches", 
		"ID": None,
		"class": "buttonsForConvertingOnTheCalculationsPage",
		"CSS": "#metersToInchesInputBox + .buttonsForConvertingOnTheCalculationsPage",
		"XPATH": "//input[contains(@value, 'Convert to Inches')]",
		"controlType": "input",
		"value": "Convert to Inches"
		}

	clearAllOnThePageButton = {
		"number": 25,
		"description": "Button - Clear all elements on the page", 
		"ID": "buttonClearAllFieldsOnCalculationsPage",
		"class": None,
		"CSS": "#buttonClearAllFieldsOnCalculationsPage",
		"XPATH": "//input[@id = 'buttonClearAllFieldsOnCalculationsPage']",
		"controlType": "input",
		"value": "Clear all fields on the page"
		}

	listOfCitiesSelect = {
		"number": 26,
		"description": "Select - List of cities control", 
		"ID": "listOfCitiesSelectControl",
		"class": None,
		"CSS": "#listOfCitiesSelectControl",
		"XPATH": "//input[@id = 'listOfCitiesSelectControl' and contains(@name, 'listOfCities')]", 
		"controlType": "select",
		"value": None
		}

	listOfCitiesSummertimeCheckbox = {
		"number": 27,
		"description": "Checkbox - List of cities 'Is it summertime?'", 
		"ID": "checkBoxDaylightSavings",
		"class": None,
		"CSS": "#checkBoxDaylightSavings",
		"XPATH": "//input[@id = 'checkBoxDaylightSavings' and @name = 'chkDaylightSaving']", 
		"controlType": "input",
		"value": None
		}

	listOfCitiesResultTextContainer = {
		"number": 27,
		"description": "Text Container - List of cities result", 
		"ID": "timeInDifferentCities",
		"class": None,
		"CSS": "#timeInDifferentCities",
		"XPATH": "//input[@id = 'timeInDifferentCities'", 
		"controlType": "div",
		"value": None
		}
		