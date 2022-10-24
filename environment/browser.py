from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from datetime import datetime

import time

from environment.parseJSON import readJSON
from environment.log import logger

class UI():
	def createBrowserInstance():
		nameOfBrowser = readJSON().browserToUse
		pathToDrivers = readJSON().pathToDrivers
		address = readJSON().navigateTo

		# Create the driver object
		if nameOfBrowser == "Firefox":
			driver = webdriver.Firefox(executable_path=pathToDrivers+r'geckodriver.exe')
		if nameOfBrowser == "Opera":
			driver = webdriver.Opera(executable_path=pathToDrivers+r'operadriver.exe')
		if nameOfBrowser == "InternetExplorer":
			driver = webdriver.Ie(executable_path=pathToDrivers+r'IEDriverServer.exe')
		if nameOfBrowser == "Edge":
			driver = webdriver.Remote(executable_path=pathToDrivers+r'msedgedriver.exe')
		else:
			driver = webdriver.Chrome(executable_path=pathToDrivers+r'chromedriver.exe')

		logger().addInfoToLog("####### The browser type chosen was: " + nameOfBrowser)

		# Ensure all cookies are deleted
		driver.delete_all_cookies()
		# Ensure that the window is maximized
		driver.maximize_window()
		# Go to the required address
		driver.get(address)
		logger().addInfoToLog("####### Successfully created the browser....")
		return driver

	def closeTheBrowserInstance(driver):
		# Close the browser
		print("Closing the browser now ......")
		driver.close()
		logger().addInfoToLog("####### The browser has been closed....")

	
	




#System.setProperty("webdriver.chrome.driver", ".\\Driver\\chromedriver.exe");
#System.setProperty("webdriver.gecko.driver", ".\\Driver\\geckodriver.exe");
#System.setProperty("webdriver.edge.driver", ".\\Driver\\msedgedriver.exe");
#System.setProperty("webdriver.opera.driver", ".\\Driver\\operadriver.exe");
#System.setProperty("webdriver.ie.driver", ".\\Driver\\IEDriverServer.exe");