import logging

logging.basicConfig(filemode="a", filename="app.log", level=logging.DEBUG, 
    format="%(asctime)s - %(levelname)s - %(message)s")

logger = logging.getLogger(__name__)