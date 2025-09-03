from utils import JsonMixin
from fetch_data import fetch_data
from loggers import logger
from toolz import pipe

def read_summary(data: list) -> dict:
    '''
    Stores the required summary in a dictionary and returns it.
    '''
    
    city = data["location"]["name"]
    temp = data["current"]["temp_c"]
    humidity = data["current"]["humidity"]
    description = data["current"]["condition"]["text"]

    summary = {"City": city, "Temperature": temp, "Humidity": humidity, "Description": description}

    return summary

def main():
    city: str = input("Enter the city name: ")

    try:
        summary = pipe(
                city,
                fetch_data,
                JsonMixin.load,
                read_summary
        )

    except Exception as e:
        logger.error(f"Error: {e}")

    print(summary)

main()