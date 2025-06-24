import os

from locust import events
from locust_influxdb_listener import InfluxDBListener

from config import logger, cfg, Config

from my_codegen.utils.base_url import BaseUrlSingleton



@events.init.add_listener
def on_locust_init(environment, **kwargs):
    logger.info("=== Initializing Locust environment ===")
    InfluxDBListener(env=environment, influxDbSettings=cfg.influx_settings)
    Config.api_host = environment.host or os.getenv('BASE_URL')
    BaseUrlSingleton.set_base_url(Config.api_host)
    logger.info(f"Установлен API хост: {Config.api_host}")

