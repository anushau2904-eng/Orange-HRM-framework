from configparser import ConfigParser

config = ConfigParser()

config.read("config/config.ini")

# print(config.sections())

class configReader:
    @staticmethod
    def get_url():
        return config.get("URL","base_url")
    @staticmethod
    def get_browser():
        return config.get("BROWSER", "browser")
    
    @staticmethod
    def get_video():
        return config.get("VIDEO","record_video")
    
# print(configReader.get_url())
# print(configReader.get_browser())    
# print(configReader.get_video())


# 
# from configparser import ConfigParser

# config = ConfigParser()

# config.read("config/config.ini")

# class Configreader:
#     @staticmethod
#     def get_url():
#         return config.get("URL","base_url")

# print(Configreader.get_url())
