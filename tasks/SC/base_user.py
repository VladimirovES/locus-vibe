import logging
import os

from dotenv import load_dotenv

from locust import HttpUser, constant_pacing, events

from config import cfg, logger


from http_clients.our_fancy_api.facade import OurFancyApi
from tasks.SC.data import prepare_test_data

from tasks.global_events import on_locust_init

load_dotenv()






class AuthUser:
    auth_token = None

    @staticmethod
    def get_auth_token():
        OurFancyApi().users



class BaseUserSC(HttpUser):
    abstract = True
    host = cfg.api_host
    wait_time = constant_pacing(cfg.pacing_sec)

    _class_instances = {}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        class_name = self.__class__.__name__
        if class_name not in BaseUserSC._class_instances:
            BaseUserSC._class_instances[class_name] = 0
        BaseUserSC._class_instances[class_name] += 1

        self.instance_id = f"{class_name}_{BaseUserSC._class_instances[class_name]}"

    def on_start(self):
        class_name = self.__class__.__name__
        logger.info(f"Starting task class: {class_name} [ID: {self.instance_id}]")

        if hasattr(self.__class__, "weight"):
            logger.debug(f"Class weight: {self.__class__.weight}")

        task_methods = [
            m
            for m in dir(self.__class__)
            if hasattr(getattr(self.__class__, m), "locust_task_weight")
        ]
        if task_methods:
            logger.debug(
                f"{class_name} has {len(task_methods)} task methods: {', '.join(task_methods)}"
            )

        # ApiClient
        self.fancy = OurFancyApi(auth_token=AuthUser.auth_token, session=self.client)

    def on_stop(self):
        logger.info(
            f"Stopping task class: {self.__class__.__name__} [ID: {self.instance_id}]"
        )
