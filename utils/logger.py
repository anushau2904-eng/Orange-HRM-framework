import logging
import os

def get_logger():

    #Creates Variable
    log_dir = "logs"

    #Creates directory ,if not exist
    os.makedirs(log_dir, exist_ok=True)

    #python creates logger object orangehrm logger 
    # at this point logger --level is not set & Handler = []
    logger = logging.getLogger("orangehrm")

     #since the handler is blank it will enter into this 
     # block and setting level of adding messages,above info will be ignored
    if not logger.handlers:
        logger.setLevel(logging.INFO)

        # I know where to write gog
        file_handler = logging.FileHandler(os.path.join(log_dir,"automation.log"))

        #creating formatting rule
        formatter = logging.Formatter( "%(asctime)s - %(levelname)s - %(message)s")

        #attching formating rule to handler,now handler 
        # knows ,when wrting logs use this format
        file_handler.setFormatter(formatter)

        #before logger ,filehandler serperate objects ,now logger know where to send the mesages
        logger.addHandler(file_handler)

    return logger

# logging → built-in Python module
# getLogger() → creates/gets a logger
# logger.info() / logger.error() → you send messages
# setLevel(INFO) → filtering mechanism
# FileHandler → where logs are written
# Formatter → how logs look
# addHandler() → connects logger to destination
# logger.handlers → built-in list of attached handlers
# if not logger.handlers → prevents duplicate logging