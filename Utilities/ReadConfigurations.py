from configparser import ConfigParser


def read_configuration(category,key):      #When this method is called to read data from config.ini file the user need to provide the category & key
    config=ConfigParser()                  #This class coming from python
    config.read("Configurations/config.ini")
    return config.get(category,key)       #Will return the category & key value
