import os
import logging
from datetime import datetime

from environment.parseJSON import readJSON

class logger():

	def __init__(self):
		# Get the value of the 'levelOfLogging' from the config.json
		self.levelOfLogging = readJSON().levelOfLogging
		if (self.levelOfLogging == "INFO"):
			self.levelOfLogging = logging.INFO
		elif (self.levelOfLogging == "DEBUG"):
			self.levelOfLogging = logging.DEBUG
		# Create the Logs directory path (current working directory and \Logs)
		path = os.getcwd() + "\\logs"
		# Check if the Logs directory exists or not 
		isExist = os.path.exists(path)
		if not isExist:
		   # Create a new directory because it does not exist
		   os.makedirs(path)
		# Create the name of the log file
		self.logFile = datetime.now().strftime(path+"\\%d_%m_%Y_%H_%M_%S___logfile_.log")
		# Set the configuration settings of the logging feature
		# filemode="w" -> write to the same file if one is already existing
		logging.basicConfig(filename=self.logFile, encoding='utf-8', level=self.levelOfLogging, format="%(message)s", filemode="w")

	def addInfoToLog(self, message):
		logging.info(datetime.now().strftime("%d %B %Y - %H:%M:%S.%f")[:-3] + " [INFO] " + message)

	def addDebugToLog(self, message):
		logging.debug(datetime.now().strftime("%d %B %Y - %H:%M:%S.%f")[:-3] + " [DEBUG] " + message)

	def addWarningToLog(self, message):
		logging.warning(datetime.now().strftime("%d %B %Y  %H:%M:%S.%f")[:-3] + " [WARNING] " + message)

	def addErrorToLog(self, message):
		logging.error(datetime.now().strftime("%d %B %Y - %H:%M:%S.%f")[:-3] + " [ERROR] " + message)
