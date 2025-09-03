import json
from loggers import logger

class JsonMixin():
    @staticmethod
    def load(file):
        '''
        Reads the data.json file and stores it into a dict named data.
        '''
        try:
            with open(file, 'r') as f:
                data = json.load(f)
            return data
        except FileNotFoundError as e:
            logger.error(f"{e}: JSON file not found.")
        except json.JSONDecodeError as e:
            logger.error(f"{e}: Invalid JSON format in the file.")