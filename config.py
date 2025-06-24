import logging
import os

import faker as faker
from locust_influxdb_listener import InfluxDBSettings

from dotenv import load_dotenv

logger = logging.getLogger(__name__)
fake = faker.Faker()
load_dotenv()

from functools import wraps
from locust.exception import RescheduleTask
import time



class Config:
    conf_name = 'Liis'
    pacing_sec = 2
    api_host = os.getenv('BASE_URL')

    influx_settings = InfluxDBSettings(
        host="localhost",
        port=8086,
        user="admin",
        pwd="password",
        database="locust",
        interval_ms=1000,
        additional_tags={"test_name": "api_test"}
    )



def handle_assertions(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        start_time = time.time()
        test_name = func.__name__

        class MockResponse:
            def __init__(self, status_code=200):
                self.status_code = status_code
                self.headers = {}
                self.url = f"test://{test_name}"

        try:
            result = func(self, *args, **kwargs)
            self.environment.events.request.fire(
                request_type="TEST",
                name=test_name,
                response_time=int((time.time() - start_time) * 1000),
                response_length=0,
                response=MockResponse(200),
                context={},
                exception=None
            )
            return result

        except AssertionError as e:
            self.environment.events.request.fire(
                request_type="TEST",
                name=test_name,
                response_time=int((time.time() - start_time) * 1000),
                response_length=0,
                response=MockResponse(500),  # Response с ошибкой
                context={},
                exception=e
            )
            logger.error(f"Assertion error in {test_name}: {str(e)}")
            return None

        except Exception as e:
            self.environment.events.request.fire(
                request_type="TEST",
                name=test_name,
                response_time=int((time.time() - start_time) * 1000),
                response_length=0,
                response=MockResponse(500),
                context={},
                exception=e
            )
            logger.error(f"Unexpected error in {test_name}: {str(e)}")
            return None

    return wrapper


cfg = Config()

