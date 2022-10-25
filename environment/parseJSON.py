# Import the JSON module
import json
  
class readJSON():
	# Opening JSON file
	file = open('.\\config.json')
	# Load the JSON object as a dictionary
	data = json.load(file)
	# Find the needed values from the JSON object
	browserToUse = data['browserToUse']
	pathToDrivers = data['locationOfWebDrivers']
	navigateTo = data['homeAddressToNavigateTo']
	shortTimeToWaitForElementsToAppear = data['shortTimeToWaitForElementsToAppear']
	mediumTimeToWaitForElementsToAppear = data['mediumTimeToWaitForElementsToAppear']
	longTimeToWaitForElementsToAppear = data['longTimeToWaitForElementsToAppear']
	levelOfLogging = data['levelOfLogging']
	# Close the JSON file
	file.close()