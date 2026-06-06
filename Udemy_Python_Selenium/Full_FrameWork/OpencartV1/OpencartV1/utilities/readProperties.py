import configparser
import os


config = configparser.RawConfigParser()
config.read(os.path.abspath(os.curdir) + "\\configurations\\config.ini")
config.read("E:\\Python_2024_13\\Udemy_Python_Selenium\\Full_FrameWork\\OpencartV1\\OpencartV1\\configurations\\config.ini")
# E:\Python_2024_13\Udemy_Python_Selenium\Full_FrameWork\OpencartV1\OpencartV1\configurations>




class ReadConfig:
    @staticmethod
    def getApplicationURL():
        url = config.get("commonInfo", "baseURL")
        return url

    @staticmethod
    def getUseremail():
        username = config.get("commonInfo", "email")
        return username

    @staticmethod
    def getPassword():
        password = config.get("commonInfo", "password")
        return password
