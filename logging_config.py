import logging 
from logging.handlers import RotatingFileHandler

file_handler = RotatingFileHandler(
    r"C:\\Users\\sasia\\app.log",
    maxBytes=5 * 1024 * 1024,
    backupCount=3
)

logging.basicConfig(
    level= logging.INFO,
    format= "%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    handlers= [
        file_handler,
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("student_api")
