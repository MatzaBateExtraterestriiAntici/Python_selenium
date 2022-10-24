import os
import logging
from datetime import datetime

from environment.parseJSON import readJSON

class logger():

	def __init__(self):
		self.levelOfLogging = readJSON().levelOfLogging
		if (self.levelOfLogging == "INFO"):
			self.levelOfLogging = logging.INFO
		elif (self.levelOfLogging == "DEBUG"):
			self.levelOfLogging = logging.DEBUG
		path = os.getcwd() + "\\logs"
		isExist = os.path.exists(path)
		if not isExist:
		   # Create a new directory because it does not exist
		   os.makedirs(path)
		self.logFile = datetime.now().strftime(path+"\\logfile_%H_%M_%S_%d_%m_%Y.log")
		#print("The log file used for this test execution is :" + self.logFile)
		logging.basicConfig(filename=self.logFile, encoding='utf-8', level=self.levelOfLogging, format="%(message)s", filemode="w")

	def addInfoToLog(self, message):
		logging.info(datetime.now().strftime("%d %B %Y - %H:%M:%S.%f")[:-3] + " [INFO] " + message)

	def addDebugToLog(self, message):
		logging.debug(datetime.now().strftime("%d %B %Y - %H:%M:%S.%f")[:-3] + " [DEBUG] " + message)

	def addWarningToLog(self, message):
		logging.warning(datetime.now().strftime("%d %B %Y  %H:%M:%S.%f")[:-3] + " [WARNING] " + message)

	def addErrorToLog(self, message):
		logging.error(datetime.now().strftime("%d %B %Y - %H:%M:%S.%f")[:-3] + " [ERROR] " + message)
