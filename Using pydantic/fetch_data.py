import json
import requests
from config import settings
from requests.adapters import HTTPAdapter, Retry
from loggers import logger


def fetch_data(city: str) -> None:
    '''
    It takes city as input and fetch data of that city from url and saves the data into data.json file
    '''
    max_retries: int = 3
    url = f"{settings.WEATHER_URL}?key={settings.API_KEY}&q={city}"

    s = requests.Session()

    retries = Retry(total=max_retries, backoff_factor=1, status_forcelist=[401, 502, 503, 504])
    s.mount('http://', HTTPAdapter(max_retries=retries))

    try:
        response = s.get(url)

        file = "data.json"

        with open(file, 'w') as f:
            json.dump(response.json(), f, indent=4)
            logger.info(f"Data saved into {file}")

        return file
    except requests.exceptions.RequestException as e:
        logger.error(f"{e}")
