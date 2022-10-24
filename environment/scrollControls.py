from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

class scrollControls():

	def scrollElementToMiddleOfTheScreen(driver, element):
		scriptToExecute = """ 
			arguments[0].scrollIntoView({
			    behavior: 'auto',
			    block: 'center',
			    inline: 'center'
			});
		"""
		driver.execute_script(scriptToExecute, element)